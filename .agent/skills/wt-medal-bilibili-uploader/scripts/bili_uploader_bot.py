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
MANAGE_URL = "https://member.bilibili.com/platform/upload-manager/article"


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

    args = parser.parse_args()
    if args.cmd == "inspect":
        return cmd_inspect(args)
    return cmd_upload(args)


if __name__ == "__main__":
    raise SystemExit(main())
