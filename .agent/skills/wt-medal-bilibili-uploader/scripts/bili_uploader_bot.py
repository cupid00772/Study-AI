"""Dedicated Chrome CDP (port 9334) uploader for Bilibili Creator Center (2026 live-verified DOM).

Verified against member.bilibili.com/platform/upload/video/frame on 2026-12-23:
- Video file input: input[type="file"][accept*=".mp4"] (no iframe)
- Cover modal: .cover-empty-pill / .cover-slot -> check label.sync-checkbox -> input[accept*="image/jpeg"] -> div.button.submit ("完成")
- Title: input.input-val[placeholder="请输入稿件标题"]
- Required declaration (* 创作声明): input[placeholder*="创作声明"] -> .bcc-option ("内容无需标注")
- Partition (* 分区): .selector-container .select-controller -> .item-cont-main ("游戏")
- Tags: clear auto-populated chips (.tag-pre-wrp .label-item-v2-container .close), then Enter each tag
- Description: div.ql-editor[data-placeholder*="填写更全面的相关信息"]
- Schedule (* 定时发布, >=5 min & <=15 days, 5-min steps): .time-container .switch-container -> .date-picker-date / .date-picker-timer
- Dynamic (粉丝动态): expand 更多设置 -> div.ql-editor[data-placeholder*="有趣的动态描述"]
- Collections (加入合集): skipped gracefully if account < Lv2
- Submit: span.submit-add ("立即投稿") -> verify "稿件投递成功"
"""

from __future__ import annotations

import argparse
import datetime
import json
import os
import pathlib
import re
import subprocess
import sys
import time
import urllib.request
from typing import Any

from playwright.sync_api import Page, sync_playwright

from bili_config import (
    get_bili_config,
    load_bili_history,
    save_bili_history_entry,
    update_bili_stopped_reason,
)

UPLOAD_URL = "https://member.bilibili.com/platform/upload/video/frame"
EDIT_URL = "https://member.bilibili.com/platform/upload/video/frame?type=edit&bvid={bvid}"
MANAGE_URL = "https://member.bilibili.com/platform/upload-manager/article"
CHAPTER_URL = "https://member.bilibili.com/platform/upload-manager/article/chapterSetting?bvid={bvid}"


def get_cdp_url(port: int) -> str:
    return f"http://127.0.0.1:{port}"


def is_cdp_ready(cdp_url: str, timeout: float = 1.5) -> bool:
    try:
        with urllib.request.urlopen(f"{cdp_url}/json/version", timeout=timeout) as resp:
            return resp.status == 200
    except Exception:
        return False


def ensure_bili_chrome_cdp() -> str:
    cfg = get_bili_config()
    port = int(cfg["bili_cdp_port"])
    cdp_url = get_cdp_url(port)
    if is_cdp_ready(cdp_url):
        return cdp_url

    profile_dir = pathlib.Path(cfg["bili_chrome_profile"])
    profile_dir.mkdir(parents=True, exist_ok=True)
    cmd = [
        cfg["chrome_exe"],
        f"--remote-debugging-port={port}",
        f"--user-data-dir={profile_dir}",
        "--no-first-run",
        "--no-default-browser-check",
        UPLOAD_URL,
    ]
    creationflags = 0
    if os.name == "nt":
        creationflags = (
            getattr(subprocess, "DETACHED_PROCESS", 0)
            | getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0)
        )
    subprocess.Popen(
        cmd,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        stdin=subprocess.DEVNULL,
        creationflags=creationflags,
        close_fds=True,
    )
    deadline = time.time() + 20.0
    while time.time() < deadline:
        if is_cdp_ready(cdp_url):
            return cdp_url
        time.sleep(0.5)
    raise RuntimeError(f"Bilibili Chrome CDP did not become ready at {cdp_url} within 20s")


def get_bili_page(context, target_url: str) -> Page:
    for p in context.pages:
        if "member.bilibili.com" in p.url or "passport.bilibili.com" in p.url:
            p.bring_to_front()
            return p
    page = context.pages[0] if context.pages else context.new_page()
    page.goto(target_url, wait_until="domcontentloaded", timeout=60000)
    page.bring_to_front()
    return page


def check_login_or_captcha(page: Page) -> str | None:
    """Return 'LOGIN_REQUIRED', 'CAPTCHA_REQUIRED', or None (resilient to SPA redirects)."""
    for _ in range(5):
        try:
            url = (page.url or "").lower()
            if "passport.bilibili.com" in url or "/login" in url:
                return "LOGIN_REQUIRED"
            txt = page.evaluate("() => document.body ? document.body.innerText.slice(0, 4000) : ''")
            if any(k in txt for k in ("扫码登录", "密码登录", "登录后继续")):
                return "LOGIN_REQUIRED"
            if any(k in txt for k in ("请完成安全验证", "向右拖动滑块", "点击验证")):
                return "CAPTCHA_REQUIRED"
            if page.locator(".geetest_panel, .geetest_widget, iframe[src*='captcha']").count() > 0:
                return "CAPTCHA_REQUIRED"
            return None
        except Exception:
            time.sleep(0.8)
    return "LOGIN_REQUIRED" if "passport.bilibili.com" in (page.url or "").lower() else None


def dismiss_tips(page: Page) -> None:
    for btn in page.locator('button:has-text("知道了"), .bcc-button:has-text("知道了")').all():
        try:
            if btn.is_visible():
                btn.click()
                time.sleep(0.5)
        except Exception:
            pass
    page.evaluate(
        """() => {
            const tip = document.querySelector('.submit-auto-tips .v-popover');
            if (tip) tip.style.display = 'none';
        }"""
    )


def cdp_set_file_input(context, page: Page, file_path: str, selector: str) -> None:
    """Attach large MP4 via CDP DOM.setFileInputFiles (bypasses Playwright 50 MB transfer limit)."""
    cdp = context.new_cdp_session(page)
    cdp.send("DOM.enable")
    eval_res = cdp.send(
        "Runtime.evaluate",
        {"expression": f"document.querySelector({json.dumps(selector)})"},
    )
    obj_id = eval_res.get("result", {}).get("objectId")
    if obj_id:
        cdp.send("DOM.setFileInputFiles", {"files": [file_path], "objectId": obj_id})
    cdp.detach()
    if not obj_id:
        raise RuntimeError(f"Could not locate {selector} via CDP")


def upload_dual_ratio_cover(page: Page, cover_path: str) -> None:
    if not cover_path or not os.path.exists(cover_path):
        raise FileNotFoundError(f"Cover file missing: {cover_path}")
    page.locator(".cover-empty-pill, .cover-slot").first.scroll_into_view_if_needed()
    page.locator(".cover-empty-pill, .cover-slot").first.click()
    page.locator(".cover-editor").first.wait_for(state="visible", timeout=15000)
    time.sleep(0.8)

    # Ensure 双比例同步改动 is checked before uploading so BOTH 4:3 and 16:9 update together
    page.evaluate(
        """() => {
            const lbl = Array.from(document.querySelectorAll('.cover-editor label.sync-checkbox, .cover-editor label'))
                .find(e => (e.innerText || '').includes('双比例同步改动'));
            if (!lbl) return;
            const inp = lbl.querySelector('input[type="checkbox"]');
            if (inp && inp.checked) return;
            if (!lbl.className.includes('checked') && !lbl.className.includes('active')) {
                lbl.click();
            }
        }"""
    )
    time.sleep(0.4)

    img_in = page.locator('input[type="file"][accept*="image/jpeg"]').first
    img_in.set_input_files(cover_path)
    time.sleep(2.0)

    done_cov = page.locator('.cover-editor div.button.submit:has-text("完成")').first
    done_cov.click(force=True)
    time.sleep(1.5)

    # Wait for Bilibili CDN image to populate .cover-content
    deadline = time.time() + 15.0
    while time.time() < deadline:
        has_cdn = page.evaluate(
            """() => {
                const cc = document.querySelector('.cover-content');
                if (!cc) return false;
                return Array.from(cc.querySelectorAll('[style*="background"]'))
                    .some(el => (el.style.backgroundImage || '').includes('biliimg.com'));
            }"""
        )
        if has_cdn:
            return
        time.sleep(0.6)


def set_schedule_datetime(page: Page, sched_date: str, sched_time: str) -> tuple[str, str]:
    """Select YYYY-MM-DD and HH:MM (5-minute increments) in live .d-time-container."""
    y, m, d = [int(x) for x in sched_date.split("-")]
    hh, mm = [int(x) for x in sched_time.split(":")]
    if mm % 5 != 0:
        raise ValueError(f"Bilibili timer only supports 5-minute increments, got {sched_time!r}")
    target_month_title = f"{y}年{m}月"
    hh_s, mm_s = f"{hh:02d}", f"{mm:02d}"

    sw = page.locator(".time-container .switch-container").first
    sw.scroll_into_view_if_needed()
    if "switch-container-active" not in (sw.get_attribute("class") or ""):
        sw.click()
        time.sleep(0.6)

    # 1. Date picker
    page.locator(".date-picker-date").first.click()
    time.sleep(0.5)
    for _ in range(3):
        cur_title = page.locator(".date-picker-container .date-picker-nav-title").first.inner_text().strip()
        if cur_title == target_month_title:
            break
        page.locator(".date-picker-container .next-btn-month").first.click()
        time.sleep(0.4)
    cur_title = page.locator(".date-picker-container .date-picker-nav-title").first.inner_text().strip()
    if cur_title != target_month_title:
        raise RuntimeError(f"Could not navigate date picker to {target_month_title} (at {cur_title!r})")

    day_cells = page.locator(".date-picker-container .date-wrp .date-picker-body-item:not(.date-item-disabled)")
    matched_day = day_cells.filter(has_text=re.compile(rf"^\s*{d}\s*$")).first
    matched_day.click()
    time.sleep(0.4)

    # 2. Time picker (hour column 0, minute column 1)
    page.locator(".date-picker-timer").first.click()
    time.sleep(0.5)
    cols = page.locator(".time-picker-container .time-picker-panel-select-wrp")
    h_opt = cols.nth(0).locator(".time-picker-panel-select-item:not(.time-select-disabled)").filter(
        has_text=re.compile(rf"^\s*{hh_s}\s*$")
    ).first
    h_opt.scroll_into_view_if_needed()
    h_opt.click()
    time.sleep(0.3)

    m_opt = cols.nth(1).locator(".time-picker-panel-select-item:not(.time-select-disabled)").filter(
        has_text=re.compile(rf"^\s*{mm_s}\s*$")
    ).first
    m_opt.scroll_into_view_if_needed()
    m_opt.click()
    time.sleep(0.3)

    page.locator("h3.section-title-content-main:has-text('定时发布')").first.click()
    time.sleep(0.3)

    actual_date = page.locator(".date-picker-date .date-show").first.inner_text().strip()
    actual_time = page.locator(".date-picker-timer .date-show").first.inner_text().strip()
    if actual_date != sched_date or actual_time != f"{hh_s}:{mm_s}":
        raise RuntimeError(
            f"Schedule verification failed: got {actual_date} {actual_time}, expected {sched_date} {hh_s}:{mm_s}"
        )
    return actual_date, actual_time


def cmd_inspect(args: argparse.Namespace) -> int:
    cfg = get_bili_config()
    cdp_url = ensure_bili_chrome_cdp()
    with sync_playwright() as p:
        browser = p.chromium.connect_over_cdp(cdp_url)
        context = browser.contexts[0]
        page = get_bili_page(context, MANAGE_URL)
        try:
            page.goto(MANAGE_URL, wait_until="domcontentloaded", timeout=60000)
        except Exception:
            page.goto(MANAGE_URL, wait_until="commit", timeout=30000)
        time.sleep(3.5)

        gate = check_login_or_captcha(page)
        if gate == "LOGIN_REQUIRED":
            print("STATUS: LOGIN_REQUIRED")
            print(f"Please scan QR code to sign in to Bilibili in profile: {cfg['bili_chrome_profile']}")
            return 2
        if gate == "CAPTCHA_REQUIRED":
            print("STATUS: CAPTCHA_REQUIRED")
            return 4

        txt = page.evaluate("() => (document.body.innerText || '').slice(0, 6000)")
        state = {"status": "OK", "url": page.url, "checked_at": datetime.datetime.now().astimezone().isoformat(), "text_head": txt[:2500]}
        out_path = pathlib.Path(args.out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"STATUS: OK | saved={out_path}")
        for line in [ln.strip() for ln in txt.splitlines() if ln.strip()][:28]:
            print(" ", line)
        return 0


def fill_and_optionally_submit(
    context,
    page: Page,
    item: dict[str, Any],
    shots_dir: pathlib.Path,
    confirm_submit: bool,
    wait_upload_complete: bool = True,
) -> dict[str, Any]:
    idx = item["index"]
    fn = item["filename"]
    video_path = item["video_path"]
    if not os.path.exists(video_path):
        raise FileNotFoundError(f"Video file missing: {video_path}")

    try:
        page.goto(UPLOAD_URL, wait_until="domcontentloaded", timeout=60000)
    except Exception:
        page.goto(UPLOAD_URL, wait_until="commit", timeout=30000)
    time.sleep(3.0)
    gate = check_login_or_captcha(page)
    if gate:
        return {"status": gate}

    page.set_viewport_size({"width": 1280, "height": 900})
    page.mouse.move(700, 300)

    # 1. Inject large MP4 via CDP
    cdp_set_file_input(context, page, video_path, 'input[type="file"][accept*=".mp4"]')
    title_in = page.locator('input.input-val[placeholder="请输入稿件标题"]').first
    title_in.wait_for(state="visible", timeout=45000)
    time.sleep(2.5)
    dismiss_tips(page)

    # 2. Cover (dual-ratio synced)
    if item.get("cover_16x9"):
        upload_dual_ratio_cover(page, item["cover_16x9"])

    # 3. Title
    title_in.scroll_into_view_if_needed()
    title_in.click()
    page.keyboard.press("Control+a")
    page.keyboard.press("Backspace")
    title_in.fill(item["title"])
    time.sleep(0.3)

    # 4. Creative declaration (* 创作声明 -> 内容无需标注)
    decl = page.locator('input[placeholder*="创作声明"]').first
    decl.scroll_into_view_if_needed()
    decl.click()
    time.sleep(0.5)
    page.locator('.bcc-option:has-text("内容无需标注")').first.click()
    time.sleep(0.3)

    # 5. Partition (* 分区 -> 游戏)
    pq = page.locator(".selector-container .select-controller").first
    pq.scroll_into_view_if_needed()
    if pq.inner_text().strip() != "游戏":
        pq.click()
        time.sleep(0.5)
        page.locator(".item-cont-main").filter(has_text=re.compile(r"^\s*游戏\s*$")).first.click()
        time.sleep(0.4)

    # 6. Tags (clear auto-populated tags first, then verify each curated tag is actually inserted)
    tag_in = page.locator('input.input-val[placeholder*="按回车键Enter创建标签"]').first
    tag_in.scroll_into_view_if_needed()
    for _ in range(15):
        closed = page.evaluate(
            """() => {
                const btn = document.querySelector('.tag-pre-wrp .label-item-v2-container .close');
                if (btn) { btn.dispatchEvent(new MouseEvent('click', {bubbles: true})); return true; }
                return false;
            }"""
        )
        if not closed:
            break
        time.sleep(0.15)
    for tag in item["tags"]:
        for attempt in range(3):
            cur_tags = page.evaluate(
                """() => Array.from(document.querySelectorAll('.tag-pre-wrp .label-item-v2-content')).map(e => e.innerText.trim())"""
            )
            if tag in cur_tags:
                break
            tag_in.click()
            tag_in.fill(tag)
            time.sleep(0.3)
            tag_in.press("Enter")
            # Wait briefly for Vue chip render
            deadline_t = time.time() + 2.0
            while time.time() < deadline_t:
                cur_tags = page.evaluate(
                    """() => Array.from(document.querySelectorAll('.tag-pre-wrp .label-item-v2-content')).map(e => e.innerText.trim())"""
                )
                if tag in cur_tags:
                    break
                time.sleep(0.15)
            if tag in cur_tags:
                break
            if attempt == 2:
                # Close any autocomplete popup and retry once more with blur/Escape
                page.keyboard.press("Escape")
                time.sleep(0.3)

    # 7. Description
    desc_el = page.locator('div.ql-editor[data-placeholder*="填写更全面的相关信息"]').first
    desc_el.scroll_into_view_if_needed()
    desc_el.click()
    page.keyboard.press("Control+a")
    page.keyboard.press("Backspace")
    page.keyboard.insert_text(item["description"])
    time.sleep(0.3)

    # 8. Schedule datetime (if READY_TO_SCHEDULE)
    sched_date_now = None
    sched_time_now = None
    if item.get("status") == "READY_TO_SCHEDULE":
        sched_date_now, sched_time_now = set_schedule_datetime(
            page, item["schedule_date"], item["schedule_time"]
        )

    # 9. Expand 更多设置 & fill 粉丝动态
    dismiss_tips(page)
    dyn_el = page.locator('div.ql-editor[data-placeholder*="有趣的动态描述"]').first
    if not (dyn_el.count() > 0 and dyn_el.is_visible()):
        more = page.get_by_text("更多设置", exact=False).first
        more.scroll_into_view_if_needed()
        more.click()
        time.sleep(0.8)
    if dyn_el.count() > 0 and dyn_el.is_visible() and item.get("dynamic"):
        dyn_el.scroll_into_view_if_needed()
        dyn_el.click()
        page.keyboard.press("Control+a")
        page.keyboard.press("Backspace")
        page.keyboard.insert_text(item["dynamic"])
        time.sleep(0.3)

    # 10. Pre-submit assertions
    actual_title = title_in.input_value().strip()
    actual_decl = decl.input_value().strip()
    actual_fenqu = pq.inner_text().strip()
    actual_tags = page.evaluate(
        """() => Array.from(document.querySelectorAll('.tag-pre-wrp .label-item-v2-content')).map(e => e.innerText.trim())"""
    )
    if actual_title != item["title"]:
        raise RuntimeError(f"Title mismatch: {actual_title!r} != {item['title']!r}")
    if actual_decl != "内容无需标注":
        raise RuntimeError(f"Declaration mismatch: {actual_decl!r}")
    if actual_fenqu != "游戏":
        raise RuntimeError(f"Partition mismatch: {actual_fenqu!r}")
    if set(actual_tags) != set(item["tags"]):
        raise RuntimeError(f"Tags mismatch: {actual_tags} != {item['tags']}")

    # 11. Wait for upload transfer completion before submitting (safest against dropped files)
    if wait_upload_complete:
        deadline = time.time() + 1800.0
        last_line = ""
        while time.time() < deadline:
            prog_txt = page.evaluate(
                """() => {
                    const t = document.body.innerText || '';
                    const done = /上传完成/.test(t) && !/剩余时间/.test(t);
                    const m = t.match(/已经上传[：:]\\s*[^\\n]+/);
                    return { done, line: m ? m[0].slice(0, 80) : '' };
                }"""
            )
            if prog_txt.get("done"):
                print(f"  [#{idx:02d}] 上传完成", flush=True)
                break
            line = prog_txt.get("line", "")
            if line and line != last_line:
                print(f"  [#{idx:02d}] {line}", flush=True)
                last_line = line
            time.sleep(4.0)
        else:
            raise TimeoutError(f"Upload did not finish within 30 minutes for #{idx:02d}")

    shots_dir.mkdir(parents=True, exist_ok=True)
    pre_shot = shots_dir / f"bili_pre_submit_{idx:02d}.png"
    try:
        page.screenshot(path=str(pre_shot), timeout=15000)
    except Exception as exc:
        print(f"  [WARN] pre_shot skipped for #{idx:02d}: {exc}", flush=True)

    if not confirm_submit:
        print(f"  [DRY-RUN] #{idx:02d} verified & ready -> {pre_shot}", flush=True)
        return {
            "status": "DRY_RUN_READY",
            "index": idx,
            "filename": fn,
            "title": actual_title,
            "partition_name": actual_fenqu,
            "schedule_date": sched_date_now,
            "schedule_time": sched_time_now,
            "screenshot": str(pre_shot),
        }

    gate = check_login_or_captcha(page)
    if gate:
        return {"status": gate}

    submit_btn = page.locator("span.submit-add").first
    submit_btn.scroll_into_view_if_needed()
    submit_btn.click()
    time.sleep(4.0)

    gate = check_login_or_captcha(page)
    if gate:
        return {"status": gate}

    post_shot = shots_dir / f"bili_post_submit_{idx:02d}.png"
    try:
        page.screenshot(path=str(post_shot), timeout=15000)
    except Exception as exc:
        print(f"  [WARN] post_shot skipped for #{idx:02d}: {exc}", flush=True)
    txt_after = page.evaluate("() => (document.body.innerText || '').slice(0, 3000)")
    if not any(k in txt_after for k in ("稿件投递成功", "发布成功", "投稿成功", "已提交")):
        raise RuntimeError(
            f"Submit confirmation not detected for #{idx:02d}; inspect {post_shot}. Head: {txt_after[:240]!r}"
        )

    return {
        "status": "SUBMITTED",
        "index": idx,
        "filename": fn,
        "title": actual_title,
        "tags": actual_tags,
        "partition_name": actual_fenqu,
        "schedule_date": sched_date_now,
        "schedule_time": sched_time_now,
        "screenshot": str(post_shot),
        "uploaded_at": datetime.datetime.now().astimezone().isoformat(),
    }


def cmd_upload(args: argparse.Namespace) -> int:
    cfg = get_bili_config()
    work_dir = pathlib.Path(cfg["work_dir"])
    shots_dir = work_dir / "bili_shots"

    items = json.loads(pathlib.Path(args.payloads).read_text(encoding="utf-8"))
    history = load_bili_history(work_dir)
    cdp_url = ensure_bili_chrome_cdp()
    done_this_run = 0

    with sync_playwright() as p:
        browser = p.chromium.connect_over_cdp(cdp_url)
        context = browser.contexts[0]
        page = get_bili_page(context, UPLOAD_URL)

        for item in items:
            idx = item["index"]
            fn = item["filename"]
            if item.get("status") not in ("READY_TO_SCHEDULE", "READY_IMMEDIATE"):
                print(f"[SKIP] #{idx:02d} status={item.get('status')}: {fn}")
                continue
            if fn in history:
                print(f"[SKIP] #{idx:02d} already in bilibili_history.json: {fn}")
                continue
            if args.limit and done_this_run >= args.limit:
                print(f"[LIMIT] Reached --limit={args.limit}, stopping cleanly.")
                break

            print(
                f"\n=== Bilibili Upload #{idx:02d}: {item['title']} "
                f"({item.get('schedule_date') or 'IMMEDIATE'} {item.get('schedule_time') or ''}) ===",
                flush=True,
            )
            res = fill_and_optionally_submit(
                context,
                page,
                item,
                shots_dir,
                confirm_submit=args.confirm_submit,
                wait_upload_complete=not args.no_wait_upload,
            )
            st = res.get("status")
            if st in ("LOGIN_REQUIRED", "CAPTCHA_REQUIRED"):
                print(f"STATUS: {st}", flush=True)
                update_bili_stopped_reason(work_dir, f"{st}_AT_{idx:02d}_{fn}")
                return 2 if st == "LOGIN_REQUIRED" else 4

            if st == "SUBMITTED":
                save_bili_history_entry(work_dir, fn, res)
                history[fn] = res
                done_this_run += 1
                print(f"[DONE] #{idx:02d} -> SUBMITTED ({res['schedule_date']} {res['schedule_time']})", flush=True)
            elif st == "DRY_RUN_READY":
                done_this_run += 1
            time.sleep(3.0)

    update_bili_stopped_reason(
        work_dir, "DRY_RUN_COMPLETED" if not args.confirm_submit else "BATCH_COMPLETED"
    )
    print(f"Done. Processed {done_this_run} item(s) (confirm_submit={args.confirm_submit}).")
    return 0


def bili_chapter_weighted_len(text: str) -> int:
    """Match Bilibili chapter editor sg(str) length: CJK/non-ASCII=2 units, ASCII=1, ceil(units/2)."""
    units = sum(2 if ord(ch) > 255 else 1 for ch in text)
    return (units + 1) // 2


def format_sec_ts(sec: int) -> str:
    sec = max(0, int(sec))
    h, rem = divmod(sec, 3600)
    m, s = divmod(rem, 60)
    if h > 0:
        return f"{h:02d}:{m:02d}:{s:02d}"
    return f"{m:02d}:{s:02d}"


def fetch_bili_archives(page: Page, max_pages: int = 15) -> list[dict[str, Any]]:
    """Fetch published + scheduled (进行中) archives from authenticated Creator Center."""
    if "member.bilibili.com" not in (page.url or ""):
        try:
            page.goto(MANAGE_URL, wait_until="domcontentloaded", timeout=60000)
        except Exception:
            page.goto(MANAGE_URL, wait_until="commit", timeout=30000)
        time.sleep(2.5)
    return page.evaluate(
        """async (maxPages) => {
            const out = [];
            for (let pn = 1; pn <= maxPages; pn++) {
                const r = await fetch(
                    `https://member.bilibili.com/x/web/archives?status=is_pubing,pubed,not_pubed&pn=${pn}&ps=20&coop=1&interactive=1&client_type=1`,
                    { credentials: 'include' }
                ).then(x => x.json());
                const items = (r.data && r.data.arc_audits) || [];
                for (const it of items) {
                    const a = it.Archive || {};
                    out.push({
                        aid: a.aid,
                        bvid: a.bvid,
                        title: a.title || '',
                        state: a.state,
                        state_desc: a.state_desc || '',
                        dtime: a.dtime || 0,
                        duration: a.duration || 0,
                        desc: a.desc || '',
                    });
                }
                if (items.length < 20) break;
            }
            return out;
        }""",
        max_pages,
    )


def fetch_video_chapter_state(page: Page, bvid: str) -> dict[str, Any]:
    """Query Bilibili view + allcards APIs for a video's cid, duration, and existing chapter cards."""
    return page.evaluate(
        """async (bvid) => {
            const v = await fetch(
                `https://api.bilibili.com/x/web-interface/view?bvid=${encodeURIComponent(bvid)}&source=creative_center_player`,
                { credentials: 'include' }
            ).then(r => r.json());
            const d = v.data || {};
            const aid = d.aid || 0;
            const cid = d.cid || ((d.pages && d.pages[0] && d.pages[0].cid) || 0);
            const duration = d.duration || 0;
            if (!aid || !cid) {
                return { ok: false, error: v.message || 'missing aid/cid', aid, cid, duration, existing_count: 0, existing_chapters: [] };
            }
            const ac = await fetch(
                `https://member.bilibili.com/x/web/allcards?aid=${aid}&cid=${cid}`,
                { credentials: 'include' }
            ).then(r => r.json());
            const catalog = (ac.data && ac.data.catalog) || [];
            const chEntry = catalog.find(c => c.type === 2) || null;
            const cards = (chEntry && chEntry.cards) || [];
            return {
                ok: true,
                aid,
                cid,
                duration,
                title: d.title || '',
                existing_count: cards.length,
                existing_chapters: cards,
                permanent: chEntry ? chEntry.permanent : null,
            };
        }""",
        bvid,
    )


def prepare_chapters_for_bili(
    chapters: list[dict[str, Any]], video_duration: int
) -> tuple[list[dict[str, Any]], list[str], str | None]:
    """Validate & adjust chapter list against live Bilibili 章节管理 rules (2-10 chapters, <=16w, >=5s)."""
    notes: list[str] = []
    if len(chapters) < 2:
        return [], notes, "SKIP_SINGLE_CHAPTER"
    if len(chapters) > 10:
        return [], notes, f"ERROR_CHAPTER_COUNT:{len(chapters)}>10"
    if video_duration and video_duration <= 60:
        return [], notes, f"SKIP_TOO_SHORT:{video_duration}s"

    adjusted = [dict(c) for c in chapters]
    if video_duration and video_duration > 60:
        last = adjusted[-1]
        if int(last["start_sec"]) > video_duration - 5:
            new_sec = video_duration - 5
            if new_sec - int(adjusted[-2]["start_sec"]) < 5:
                return [], notes, f"ERROR_FINAL_GAP_UNFIXABLE:dur={video_duration}s"
            old_ts = last["time"]
            last["start_sec"] = new_sec
            last["time"] = format_sec_ts(new_sec)
            notes.append(f"Adjusted last chapter {old_ts} -> {last['time']} (dur={video_duration}s, >=5s rule)")

    for i, ch in enumerate(adjusted):
        title = str(ch["title"]).strip()
        wlen = bili_chapter_weighted_len(title)
        if not title:
            return [], notes, f"ERROR_EMPTY_TITLE:{i}"
        if wlen > 16:
            return [], notes, f"ERROR_TITLE_TOO_LONG:{wlen}>16:{title}"
        if any(ord(c) > 0xFFFF for c in title):
            return [], notes, f"ERROR_EMOJI_IN_TITLE:{title}"
        s = int(ch["start_sec"])
        nxt = int(adjusted[i + 1]["start_sec"]) if i + 1 < len(adjusted) else (video_duration or s + 10)
        if nxt - s < 5:
            return [], notes, f"ERROR_SHORT_GAP:{ch['time']}({nxt - s}s<5s)"

    return adjusted, notes, None


def sync_chapters_for_video(
    page: Page,
    bvid: str,
    idx: int,
    chapters: list[dict[str, Any]],
    shots_dir: pathlib.Path,
    confirm_submit: bool,
    default_show_app: bool | None = None,
) -> dict[str, Any]:
    """Open Bilibili 章节管理 for bvid, populate via 章节文本编辑器, and optionally click 保存."""
    url = CHAPTER_URL.format(bvid=bvid)
    try:
        page.goto(url, wait_until="domcontentloaded", timeout=60000)
    except Exception:
        page.goto(url, wait_until="commit", timeout=30000)
    time.sleep(2.5)
    gate = check_login_or_captcha(page)
    if gate:
        return {"status": gate}

    page.set_viewport_size({"width": 1280, "height": 900})
    fl = page.frame_locator('iframe[src*="scene=chapter"]')
    ed_btn = fl.locator("text=章节文本编辑器").first
    ed_btn.wait_for(state="visible", timeout=25000)
    time.sleep(1.0)

    ed_btn.click()
    ta = fl.locator("textarea.text-area").first
    ta.wait_for(state="visible", timeout=10000)
    chapters_text = "\n".join(f"{c['time']} {c['title']}" for c in chapters)
    ta.click()
    ta.fill(chapters_text)
    time.sleep(0.4)

    convert_btn = fl.locator('button.save-button:has-text("转换成章节列表")').first
    convert_btn.click()
    time.sleep(1.5)

    # Ensure modal closed cleanly (if still open, validation failed)
    if ta.is_visible():
        err_txt = fl.locator("body").inner_text()[:800]
        raise RuntimeError(f"Chapter text editor validation failed for {bvid}: {err_txt!r}")

    # Verify converted card count
    card_count = fl.locator(".chapter-box-card").count()
    if card_count != len(chapters):
        raise RuntimeError(
            f"Converted chapter card count mismatch for {bvid}: got {card_count}, expected {len(chapters)}"
        )

    # Optional: toggle 播放器默认展示章节 (App default display) if explicitly requested
    if default_show_app is not None:
        chk = fl.locator(".chapter-manager-checkbox").first
        if chk.count() > 0:
            is_on = chk.locator(".chapter-manager-checkbox-selected").count() > 0
            if is_on != default_show_app:
                chk.click()
                time.sleep(0.4)

    shots_dir.mkdir(parents=True, exist_ok=True)
    if not confirm_submit:
        shot = shots_dir / f"bili_chapter_dryrun_{idx:02d}_{bvid}.png"
        try:
            page.screenshot(path=str(shot), timeout=15000)
        except Exception as exc:
            print(f"  [WARN] dryrun screenshot skipped for {bvid}: {exc}", flush=True)
        return {
            "status": "DRY_RUN_READY",
            "bvid": bvid,
            "chapters_count": card_count,
            "chapters_text": chapters_text,
            "screenshot": str(shot),
        }

    save_btn = fl.locator(".chapter-manager-save-btn").first
    save_btn.wait_for(state="visible", timeout=10000)
    save_btn.click()
    time.sleep(2.5)

    # Verify persistence via /x/web/allcards
    verified_count = 0
    for _ in range(5):
        st = fetch_video_chapter_state(page, bvid)
        verified_count = int(st.get("existing_count") or 0)
        if verified_count == len(chapters):
            break
        time.sleep(1.5)

    shot = shots_dir / f"bili_chapter_saved_{idx:02d}_{bvid}.png"
    try:
        page.screenshot(path=str(shot), timeout=15000)
    except Exception:
        pass

    if verified_count != len(chapters):
        raise RuntimeError(
            f"Chapter save verification failed for {bvid}: allcards returned {verified_count}, expected {len(chapters)}"
        )

    return {
        "status": "CHAPTERS_SAVED",
        "bvid": bvid,
        "chapters_count": verified_count,
        "chapters_text": chapters_text,
        "screenshot": str(shot),
        "chapters_synced_at": datetime.datetime.now().astimezone().isoformat(),
    }


def cmd_chapters(args: argparse.Namespace) -> int:
    cfg = get_bili_config()
    work_dir = pathlib.Path(cfg["work_dir"])
    shots_dir = work_dir / "bili_shots"

    # Load one or more payload files (later files win on duplicate filename)
    items_by_title: dict[str, dict[str, Any]] = {}
    for pf in args.payloads:
        p = pathlib.Path(pf)
        if not p.exists():
            raise FileNotFoundError(f"Payload file not found: {p}")
        for it in json.loads(p.read_text(encoding="utf-8")):
            items_by_title[it["title"]] = it

    bvid_filter = set(args.bvid or [])
    history = load_bili_history(work_dir)
    cdp_url = ensure_bili_chrome_cdp()

    counts = {
        "saved": 0,
        "dry_run": 0,
        "skipped_existing": 0,
        "skipped_single": 0,
        "errors": 0,
    }

    with sync_playwright() as p:
        browser = p.chromium.connect_over_cdp(cdp_url)
        context = browser.contexts[0]
        page = get_bili_page(context, MANAGE_URL)
        try:
            page.goto(MANAGE_URL, wait_until="domcontentloaded", timeout=60000)
        except Exception:
            page.goto(MANAGE_URL, wait_until="commit", timeout=30000)
        time.sleep(3.0)

        gate = check_login_or_captcha(page)
        if gate == "LOGIN_REQUIRED":
            print("STATUS: LOGIN_REQUIRED")
            return 2
        if gate == "CAPTCHA_REQUIRED":
            print("STATUS: CAPTCHA_REQUIRED")
            return 4

        archives = fetch_bili_archives(page)
        matched_pairs: list[tuple[dict[str, Any], dict[str, Any]]] = []
        for arc in archives:
            if bvid_filter and arc["bvid"] not in bvid_filter:
                continue
            item = items_by_title.get(arc["title"])
            if item:
                matched_pairs.append((arc, item))
        matched_pairs.sort(key=lambda pair: int(pair[1].get("index", 9999)))

        print(
            f"Found {len(archives)} Bilibili archive(s), matched {len(matched_pairs)} payload(s) "
            f"(confirm_submit={args.confirm_submit}, overwrite={args.overwrite}).",
            flush=True,
        )

        processed = 0
        for arc, item in matched_pairs:
            if args.limit and processed >= args.limit:
                print(f"[LIMIT] Reached --limit={args.limit}, stopping cleanly.")
                break

            idx = int(item.get("index", 0))
            bvid = arc["bvid"]
            title = arc["title"]
            state_desc = arc.get("state_desc", "")
            raw_chapters = item.get("chapters") or []

            st_info = fetch_video_chapter_state(page, bvid)
            dur = int(st_info.get("duration") or arc.get("duration") or 0)
            existing_cnt = int(st_info.get("existing_count") or 0)

            if existing_cnt > 0 and not args.overwrite:
                print(f"  [SKIP_EXISTING] #{idx:02d} {bvid} ({state_desc}) already has {existing_cnt} chapters | {title}")
                counts["skipped_existing"] += 1
                continue

            adj_chapters, notes, reason = prepare_chapters_for_bili(raw_chapters, dur)
            if reason == "SKIP_SINGLE_CHAPTER":
                print(f"  [SKIP_SINGLE]   #{idx:02d} {bvid} ({state_desc}) only 1 spawn (Bilibili requires 2-10) | {title}")
                counts["skipped_single"] += 1
                continue
            if reason:
                print(f"  [ERROR]         #{idx:02d} {bvid} ({state_desc}) {reason} | {title}")
                counts["errors"] += 1
                continue

            print(
                f"\n=== Chapter Sync #{idx:02d} {bvid} [{state_desc}] ({len(adj_chapters)} ch, {dur}s): {title} ===",
                flush=True,
            )
            for n in notes:
                print(f"  [NOTE] {n}", flush=True)
            for c in adj_chapters:
                print(f"    {c['time']} {c['title']}", flush=True)

            try:
                res = sync_chapters_for_video(
                    page,
                    bvid=bvid,
                    idx=idx,
                    chapters=adj_chapters,
                    shots_dir=shots_dir,
                    confirm_submit=args.confirm_submit,
                    default_show_app=args.default_show_app,
                )
            except Exception as exc:
                print(f"  [ERROR] #{idx:02d} {bvid}: {exc}", flush=True)
                counts["errors"] += 1
                continue

            st = res.get("status")
            if st in ("LOGIN_REQUIRED", "CAPTCHA_REQUIRED"):
                print(f"STATUS: {st}", flush=True)
                return 2 if st == "LOGIN_REQUIRED" else 4

            if st == "CHAPTERS_SAVED":
                counts["saved"] += 1
                processed += 1
                fn = item["filename"]
                if fn in history:
                    rec = dict(history[fn])
                    rec.update(
                        {
                            "bvid": bvid,
                            "chapters_synced": True,
                            "chapters_count": res["chapters_count"],
                            "chapters_synced_at": res["chapters_synced_at"],
                        }
                    )
                    save_bili_history_entry(work_dir, fn, rec)
                    history[fn] = rec
                print(f"  [SAVED] #{idx:02d} {bvid} -> {res['chapters_count']} chapters verified via allcards", flush=True)
            elif st == "DRY_RUN_READY":
                counts["dry_run"] += 1
                processed += 1
                print(f"  [DRY-RUN] #{idx:02d} {bvid} converted {res['chapters_count']} chapters -> {res['screenshot']}", flush=True)
            time.sleep(1.5)

    print(f"\nChapter Sync Summary: {json.dumps(counts, ensure_ascii=False)}")
    return 1 if counts["errors"] > 0 else 0


def edit_description_for_video(
    page: Page,
    arc: dict[str, Any],
    idx: int,
    new_desc: str,
    shots_dir: pathlib.Path,
    confirm_submit: bool,
) -> dict[str, Any]:
    """Open Bilibili edit page for bvid, replace ONLY description, preserve title/decl/schedule, and submit."""
    bvid = arc["bvid"]
    expected_title = arc["title"]
    orig_dtime = int(arc.get("dtime") or 0)
    url = EDIT_URL.format(bvid=bvid)
    try:
        page.goto(url, wait_until="domcontentloaded", timeout=60000)
    except Exception:
        page.goto(url, wait_until="commit", timeout=30000)
    time.sleep(2.5)
    gate = check_login_or_captcha(page)
    if gate:
        return {"status": gate}

    page.set_viewport_size({"width": 1280, "height": 900})
    title_in = page.locator('input.input-val[placeholder="请输入稿件标题"]').first
    title_in.wait_for(state="visible", timeout=25000)
    time.sleep(1.5)
    dismiss_tips(page)

    actual_title = title_in.input_value().strip()
    if actual_title != expected_title:
        raise RuntimeError(f"Edit title mismatch on {bvid}: {actual_title!r} != {expected_title!r}")

    decl_in = page.locator('input[placeholder*="创作声明"]').first
    actual_decl = decl_in.input_value().strip() if decl_in.count() > 0 else ""
    if actual_decl != "内容无需标注":
        raise RuntimeError(f"Declaration mismatch on {bvid}: {actual_decl!r}")

    # Capture original schedule UI state if scheduled (dtime > 0)
    orig_sched_str = None
    if orig_dtime > 0:
        sw = page.locator(".time-container .switch-container").first
        if "switch-container-active" not in (sw.get_attribute("class") or ""):
            raise RuntimeError(f"Scheduled video {bvid} lost active schedule switch on edit page!")
        sd = page.locator(".date-picker-date .date-show").first.inner_text().strip()
        st = page.locator(".date-picker-timer .date-show").first.inner_text().strip()
        orig_sched_str = f"{sd} {st}"

    # Replace description cleanly in Quill editor
    desc_el = page.locator('div.ql-editor[data-placeholder*="填写更全面的相关信息"]').first
    desc_el.scroll_into_view_if_needed()
    desc_el.click()
    page.keyboard.press("Control+a")
    page.keyboard.press("Backspace")
    page.keyboard.insert_text(new_desc)
    time.sleep(0.4)

    live_desc = desc_el.inner_text().strip()
    if "空降坐标" in live_desc or "00:00" in live_desc:
        raise RuntimeError(f"Description still contains timestamps on {bvid}: {live_desc!r}")
    if "本局战绩" not in live_desc:
        raise RuntimeError(f"Description missing expected body on {bvid}: {live_desc!r}")

    # Re-verify schedule untouched before submit
    if orig_dtime > 0:
        sw = page.locator(".time-container .switch-container").first
        if "switch-container-active" not in (sw.get_attribute("class") or ""):
            raise RuntimeError(f"Scheduled switch deactivated after edit on {bvid}!")
        sd = page.locator(".date-picker-date .date-show").first.inner_text().strip()
        st = page.locator(".date-picker-timer .date-show").first.inner_text().strip()
        if f"{sd} {st}" != orig_sched_str:
            raise RuntimeError(f"Schedule drifted on {bvid}: {sd} {st} != {orig_sched_str}")

    shots_dir.mkdir(parents=True, exist_ok=True)
    if not confirm_submit:
        shot = shots_dir / f"bili_desc_dryrun_{idx:02d}_{bvid}.png"
        try:
            page.screenshot(path=str(shot), timeout=15000)
        except Exception:
            pass
        return {
            "status": "DRY_RUN_READY",
            "bvid": bvid,
            "schedule": orig_sched_str,
            "screenshot": str(shot),
        }

    gate = check_login_or_captcha(page)
    if gate:
        return {"status": gate}

    submit_btn = page.locator("span.submit-add").first
    submit_btn.scroll_into_view_if_needed()
    submit_btn.click()
    time.sleep(3.5)

    gate = check_login_or_captcha(page)
    if gate:
        return {"status": gate}

    txt_after = page.evaluate("() => (document.body.innerText || '').slice(0, 3000)")
    if not any(k in txt_after for k in ("稿件投递成功", "修改成功", "提交成功", "投稿成功", "发布成功")):
        shot = shots_dir / f"bili_desc_err_{idx:02d}_{bvid}.png"
        try:
            page.screenshot(path=str(shot), timeout=15000)
        except Exception:
            pass
        raise RuntimeError(f"Edit submit confirmation missing on {bvid} (inspect {shot}): {txt_after[:240]!r}")

    return {
        "status": "DESC_UPDATED",
        "bvid": bvid,
        "schedule": orig_sched_str,
        "desc_cleaned_at": datetime.datetime.now().astimezone().isoformat(),
    }


def cmd_clean_desc(args: argparse.Namespace) -> int:
    cfg = get_bili_config()
    work_dir = pathlib.Path(cfg["work_dir"])
    shots_dir = work_dir / "bili_shots"

    items_by_title: dict[str, dict[str, Any]] = {}
    for pf in args.payloads:
        p = pathlib.Path(pf)
        if not p.exists():
            raise FileNotFoundError(f"Payload file not found: {p}")
        for it in json.loads(p.read_text(encoding="utf-8")):
            items_by_title[it["title"]] = it

    bvid_filter = set(args.bvid or [])
    history = load_bili_history(work_dir)
    cdp_url = ensure_bili_chrome_cdp()

    counts = {"updated": 0, "dry_run": 0, "skipped_clean": 0, "errors": 0}

    with sync_playwright() as p:
        browser = p.chromium.connect_over_cdp(cdp_url)
        context = browser.contexts[0]
        page = get_bili_page(context, MANAGE_URL)
        try:
            page.goto(MANAGE_URL, wait_until="domcontentloaded", timeout=60000)
        except Exception:
            page.goto(MANAGE_URL, wait_until="commit", timeout=30000)
        time.sleep(3.0)

        gate = check_login_or_captcha(page)
        if gate == "LOGIN_REQUIRED":
            print("STATUS: LOGIN_REQUIRED")
            return 2
        if gate == "CAPTCHA_REQUIRED":
            print("STATUS: CAPTCHA_REQUIRED")
            return 4

        archives = fetch_bili_archives(page)
        matched: list[tuple[dict[str, Any], dict[str, Any]]] = []
        for arc in archives:
            if bvid_filter and arc["bvid"] not in bvid_filter:
                continue
            item = items_by_title.get(arc["title"])
            if item:
                matched.append((arc, item))
        matched.sort(key=lambda pair: int(pair[1].get("index", 9999)))

        print(
            f"Found {len(archives)} archive(s), matched {len(matched)} payload(s) "
            f"(confirm_submit={args.confirm_submit}).",
            flush=True,
        )

        processed = 0
        for arc, item in matched:
            if args.limit and processed >= args.limit:
                print(f"[LIMIT] Reached --limit={args.limit}, stopping cleanly.")
                break

            idx = int(item.get("index", 0))
            bvid = arc["bvid"]
            title = arc["title"]
            live_desc = arc.get("desc") or ""
            new_desc = item.get("description") or ""

            if "空降坐标" in new_desc:
                print(f"  [ERROR] #{idx:02d} {bvid} payload description still contains 空降坐标!", flush=True)
                counts["errors"] += 1
                continue

            if "空降坐标" not in live_desc and not args.force:
                print(f"  [SKIP_CLEAN] #{idx:02d} {bvid} ({arc.get('state_desc')}) already clean | {title}")
                counts["skipped_clean"] += 1
                continue

            print(
                f"\n=== Clean Desc #{idx:02d} {bvid} [{arc.get('state_desc')}] (dtime={arc.get('dtime')}): {title} ===",
                flush=True,
            )
            try:
                res = edit_description_for_video(
                    page,
                    arc=arc,
                    idx=idx,
                    new_desc=new_desc,
                    shots_dir=shots_dir,
                    confirm_submit=args.confirm_submit,
                )
            except Exception as exc:
                print(f"  [ERROR] #{idx:02d} {bvid}: {exc}", flush=True)
                counts["errors"] += 1
                continue

            st = res.get("status")
            if st in ("LOGIN_REQUIRED", "CAPTCHA_REQUIRED"):
                print(f"STATUS: {st}", flush=True)
                return 2 if st == "LOGIN_REQUIRED" else 4

            if st == "DESC_UPDATED":
                counts["updated"] += 1
                processed += 1
                fn = item["filename"]
                if fn in history:
                    rec = dict(history[fn])
                    rec.update(
                        {
                            "bvid": bvid,
                            "desc_cleaned": True,
                            "desc_cleaned_at": res["desc_cleaned_at"],
                        }
                    )
                    save_bili_history_entry(work_dir, fn, rec)
                    history[fn] = rec
                print(f"  [UPDATED] #{idx:02d} {bvid} (sched={res.get('schedule')})", flush=True)
            elif st == "DRY_RUN_READY":
                counts["dry_run"] += 1
                processed += 1
                print(f"  [DRY-RUN] #{idx:02d} {bvid} (sched={res.get('schedule')}) -> {res['screenshot']}", flush=True)
            time.sleep(2.0)

    print(f"\nClean Desc Summary: {json.dumps(counts, ensure_ascii=False)}")
    return 1 if counts["errors"] > 0 else 0


def main() -> int:
    cfg = get_bili_config()
    work_dir = pathlib.Path(cfg["work_dir"])

    parser = argparse.ArgumentParser(description="Bilibili Creator Center CDP Uploader (2026 DOM)")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_ins = sub.add_parser("inspect")
    p_ins.add_argument("--out", default=str(work_dir / "bili_state.json"))

    p_up = sub.add_parser("upload")
    p_up.add_argument("--payloads", default=str(work_dir / "bili_payloads_new.json"))
    p_up.add_argument("--limit", type=int, default=0, help="Max clips per run (0 = all)")
    p_up.add_argument("--confirm-submit", action="store_true", help="Actually click submit")
    p_up.add_argument("--no-wait-upload", action="store_true", help="Submit without waiting for 100%% upload")

    p_ch = sub.add_parser("chapters", help="Sync native Bilibili 章节管理 progress-bar chapters")
    p_ch.add_argument(
        "--payloads",
        nargs="+",
        default=[str(work_dir / "bili_payloads_new.json")],
        help="One or more bili_payloads*.json files",
    )
    p_ch.add_argument("--bvid", nargs="*", default=None, help="Optional filter for specific BV IDs")
    p_ch.add_argument("--limit", type=int, default=0, help="Max videos to process per run (0 = all)")
    p_ch.add_argument("--overwrite", action="store_true", help="Overwrite videos that already have chapters")
    p_ch.add_argument("--confirm-submit", action="store_true", help="Actually click 保存 and verify")
    p_ch.add_argument(
        "--default-show-app",
        dest="default_show_app",
        action="store_true",
        default=None,
        help="Enable 播放器默认展示章节 (App default progress bar)",
    )

    p_cd = sub.add_parser("clean-desc", help="Remove 空降坐标 from existing Bilibili video descriptions")
    p_cd.add_argument(
        "--payloads",
        nargs="+",
        default=[str(work_dir / "bili_payloads_new.json")],
        help="One or more bili_payloads*.json files",
    )
    p_cd.add_argument("--bvid", nargs="*", default=None, help="Optional filter for specific BV IDs")
    p_cd.add_argument("--limit", type=int, default=0, help="Max videos to edit per run (0 = all)")
    p_cd.add_argument("--force", action="store_true", help="Edit even if live desc has no 空降坐标")
    p_cd.add_argument("--confirm-submit", action="store_true", help="Actually submit edits (triggers re-review)")

    args = parser.parse_args()
    if args.cmd == "inspect":
        return cmd_inspect(args)
    if args.cmd == "chapters":
        return cmd_chapters(args)
    if args.cmd == "clean-desc":
        return cmd_clean_desc(args)
    return cmd_upload(args)


if __name__ == "__main__":
    raise SystemExit(main())
