"""Sequential, filename-keyed resumable YouTube Studio uploader & scheduler."""

from __future__ import annotations

import argparse
import datetime
import json
import os
import pathlib
import sys
import time
from typing import Any

from playwright.sync_api import Page, sync_playwright

from config_loader import (
    get_config,
    load_upload_history,
    save_upload_history_entry,
    update_history_stopped_reason,
)
from yt_studio_bot import STUDIO_URL, check_login_required, ensure_chrome_cdp, get_studio_page


def dismiss_modals(page: Page) -> None:
    """Close any leftover confirmation or upload dialogs cleanly."""
    selectors = [
        "ytcp-uploads-still-processing-dialog #close-button",
        "ytcp-video-share-dialog #close-button",
        "ytcp-uploads-still-processing-dialog ytcp-button:has-text('知道了')",
        "tp-yt-paper-dialog ytcp-button:has-text('知道了')",
        "ytcp-button:has-text('知道了')",
        "button:has-text('知道了')",
        "ytcp-uploads-dialog #close-button",
    ]
    for _ in range(5):
        clicked = False
        for sel in selectors:
            for loc in page.locator(sel).all():
                try:
                    if loc.is_visible():
                        loc.click()
                        clicked = True
                        time.sleep(1.0)
                        break
                except Exception:
                    pass
            if clicked:
                break
        if not clicked:
            has_backdrop = page.evaluate(
                "() => !!document.querySelector('tp-yt-iron-overlay-backdrop.opened')"
            )
            if has_backdrop:
                page.keyboard.press("Escape")
                time.sleep(0.8)
            else:
                break


def check_daily_limit(page: Page) -> str | None:
    txt = page.evaluate("() => document.body ? document.body.innerText : ''")
    for marker in ("已達每日上傳上限", "每日上傳數量上限", "Daily upload limit", "reached the daily limit"):
        if marker in txt:
            return marker
    return None


def goto_studio_home(page: Page) -> None:
    try:
        page.goto(STUDIO_URL, wait_until="domcontentloaded", timeout=45000)
    except Exception:
        page.goto(STUDIO_URL, wait_until="commit", timeout=45000)


def upload_one_item(context, page: Page, item: dict[str, Any], shots_dir: pathlib.Path) -> dict[str, Any]:
    idx = item["index"]
    fn = item["filename"]
    video_path = item["video_path"]
    title = item["title"]
    description = item["description"]
    playlists = item["playlists"]
    sched_date = item["schedule_date"]
    sched_time = item["schedule_time"]

    if not os.path.exists(video_path):
        raise FileNotFoundError(f"Video file missing: {video_path}")

    dismiss_modals(page)
    if (
        "studio.youtube.com" not in page.url
        or "/video/" in page.url
        or "videos/upload" in page.url
        or page.evaluate("() => !!document.querySelector('tp-yt-iron-overlay-backdrop.opened')")
    ):
        goto_studio_home(page)
    page.wait_for_selector("ytcp-button.ytcpAppHeaderCreateIcon, #upload-icon", timeout=25000)
    time.sleep(1.5)

    upload_icon = page.locator("#upload-icon").first
    if upload_icon.count() > 0 and upload_icon.is_visible():
        upload_icon.click()
    else:
        page.locator("ytcp-button.ytcpAppHeaderCreateIcon, button[aria-label='建立']").first.click()
        time.sleep(0.8)
        page.locator("tp-yt-paper-item#text-item-0, ytcp-ve:has-text('上傳影片'), ytcp-ve:has-text('Upload videos')").first.click()

    page.wait_for_selector("ytcp-uploads-file-picker", state="visible", timeout=15000)
    time.sleep(0.8)

    if limit_msg := check_daily_limit(page):
        dismiss_modals(page)
        return {"status": "DAILY_LIMIT", "message": limit_msg}

    cdp = context.new_cdp_session(page)
    cdp.send("DOM.enable")
    eval_res = cdp.send(
        "Runtime.evaluate",
        {
            "expression": """(() => {
                function findFileInput(root) {
                    const d = root.querySelector && root.querySelector('input[type="file"]');
                    if (d) return d;
                    const all = root.querySelectorAll ? root.querySelectorAll('*') : [];
                    for (const el of all) {
                        if (el.shadowRoot) {
                            const f = findFileInput(el.shadowRoot);
                            if (f) return f;
                        }
                    }
                    return null;
                }
                return findFileInput(document);
            })()"""
        },
    )
    obj_id = eval_res.get("result", {}).get("objectId")
    if not obj_id:
        raise RuntimeError("Could not locate input[type='file'] objectId via CDP")
    cdp.send("DOM.setFileInputFiles", {"files": [video_path], "objectId": obj_id})
    cdp.detach()

    deadline_open = time.time() + 45.0
    while time.time() < deadline_open:
        if limit_msg := check_daily_limit(page):
            dismiss_modals(page)
            return {"status": "DAILY_LIMIT", "message": limit_msg}
        tb = page.locator("ytcp-uploads-dialog #title-textarea #textbox").first
        if tb.count() > 0 and tb.is_visible():
            break
        time.sleep(1.0)
    else:
        raise TimeoutError("Upload details dialog did not open within 45s")

    time.sleep(2.0)

    # 1. Title
    title_box = page.locator("ytcp-uploads-dialog #title-textarea #textbox").first
    title_box.click()
    page.keyboard.press("Control+a")
    page.keyboard.press("Backspace")
    page.keyboard.insert_text(title)
    time.sleep(0.5)
    actual_title = title_box.inner_text().strip()
    if actual_title != title:
        title_box.fill(title)
        time.sleep(0.5)
        actual_title = title_box.inner_text().strip()
    if actual_title != title:
        raise RuntimeError(f"Title mismatch: {actual_title!r} != {title!r}")

    # 2. Description
    desc_box = page.locator("ytcp-uploads-dialog #description-textarea #textbox").first
    desc_box.click()
    page.keyboard.press("Control+a")
    page.keyboard.press("Backspace")
    page.keyboard.insert_text(description)
    time.sleep(0.5)
    actual_desc = desc_box.inner_text().strip()
    if actual_desc != description.strip():
        desc_box.fill(description)
        time.sleep(0.5)
        actual_desc = desc_box.inner_text().strip()
    if actual_desc != description.strip():
        raise RuntimeError(f"Description length mismatch: {len(actual_desc)} != {len(description.strip())}")

    # 3. Playlists (enforce exact set; handles hidden duplicate roots & new YouTube Studio class names)
    pl_dlg_sel = "ytcp-playlist-dialog, tp-yt-paper-dialog.ytcpPlaylistDialogDialog, tp-yt-paper-dialog.ytcp-playlist-dialog"
    pl_trig = page.locator("ytcp-uploads-dialog ytcp-video-metadata-playlists ytcp-dropdown-trigger").first
    pl_trig.scroll_into_view_if_needed()
    time.sleep(0.5)
    try:
        pl_trig.click(timeout=8000)
    except Exception:
        pl_trig.click(force=True)

    # Poll until a playlist dialog actually contains visible playlist labels (avoid failing on hidden root nodes)
    pl_deadline = time.time() + 25.0
    found_pls: list[str] = []
    retried_open = False
    while time.time() < pl_deadline:
        found_pls = page.evaluate(
            """() => {
                const dlgs = Array.from(document.querySelectorAll(
                    'ytcp-playlist-dialog, tp-yt-paper-dialog.ytcpPlaylistDialogDialog, tp-yt-paper-dialog.ytcp-playlist-dialog'
                ));
                for (const dlg of dlgs) {
                    const labels = Array.from(dlg.querySelectorAll('label.ytcp-checkbox-label, ytcp-checkbox-group label'))
                        .filter(el => el.offsetParent !== null || dlg.hasAttribute('opened'));
                    if (labels.length > 0) {
                        const listEl = dlg.querySelector('#playlists-list, tp-yt-iron-list, ytcp-checkbox-group');
                        if (listEl && listEl.scrollHeight > listEl.clientHeight) {
                            listEl.scrollTop = listEl.scrollTop ? 0 : listEl.scrollHeight;
                        }
                        return labels.map(l => l.innerText.trim()).filter(Boolean);
                    }
                }
                return [];
            }"""
        )
        if found_pls and all(p_name in found_pls for p_name in playlists):
            break
        if not found_pls and not retried_open and time.time() > pl_deadline - 16.0:
            retried_open = True
            page.evaluate(
                """() => {
                    const t = document.querySelector('ytcp-uploads-dialog ytcp-video-metadata-playlists ytcp-dropdown-trigger');
                    (t?.querySelector('.dropdown-trigger, button, [role="button"]') || t)?.click();
                }"""
            )
        time.sleep(0.7)

    missing_pls = [p_name for p_name in playlists if p_name not in found_pls]
    if missing_pls:
        raise RuntimeError(f"Playlists missing in Studio dialog: {missing_pls} (found={found_pls})")

    page.evaluate(
        """(targets) => {
            const dlgs = Array.from(document.querySelectorAll(
                'ytcp-playlist-dialog, tp-yt-paper-dialog.ytcpPlaylistDialogDialog, tp-yt-paper-dialog.ytcp-playlist-dialog'
            ));
            let dlg = dlgs.find(d => d.querySelectorAll('label.ytcp-checkbox-label, ytcp-checkbox-group label').length > 0 && (d.offsetParent !== null || d.hasAttribute('opened')));
            if (!dlg) dlg = dlgs.find(d => d.querySelectorAll('label.ytcp-checkbox-label, ytcp-checkbox-group label').length > 0);
            if (!dlg) return;
            for (const lbl of dlg.querySelectorAll('label.ytcp-checkbox-label, ytcp-checkbox-group label')) {
                const name = lbl.innerText.trim();
                if (!name) continue;
                const cb = lbl.querySelector('ytcp-checkbox-lit');
                const checked = cb ? (cb.hasAttribute('checked') || cb.getAttribute('aria-checked') === 'true') : false;
                const want = targets.includes(name);
                if (checked !== want) {
                    lbl.click();
                }
            }
        }""",
        playlists,
    )
    time.sleep(0.5)

    clicked_done = page.evaluate(
        """() => {
            const dlgs = Array.from(document.querySelectorAll(
                'ytcp-playlist-dialog, tp-yt-paper-dialog.ytcpPlaylistDialogDialog, tp-yt-paper-dialog.ytcp-playlist-dialog'
            ));
            for (const dlg of dlgs) {
                const btns = Array.from(dlg.querySelectorAll('.done-button, ytcp-button, button'));
                const done = btns.find(b => /完成|Done/.test((b.innerText || '').trim()));
                if (done) {
                    done.click();
                    return true;
                }
            }
            return false;
        }"""
    )
    time.sleep(0.8)
    if not clicked_done:
        page.keyboard.press("Escape")
        time.sleep(0.6)

    # 4. Audience: Not made for kids
    not_kids = page.locator("ytcp-uploads-dialog tp-yt-paper-radio-button[name='VIDEO_MADE_FOR_KIDS_NOT_MFK']").first
    not_kids.scroll_into_view_if_needed()
    not_kids.click()
    time.sleep(0.4)

    # 5. Next -> Visibility
    sched_sel = "ytcp-uploads-dialog #second-container-expand-button, ytcp-uploads-dialog #schedule-radio-button, ytcp-uploads-dialog tp-yt-paper-radio-button[name='SCHEDULE']"
    next_deadline = time.time() + 30.0
    while time.time() < next_deadline:
        if page.locator(sched_sel).count() > 0 and page.locator(sched_sel).first.is_visible():
            break
        next_btn = page.locator("ytcp-uploads-dialog #next-button").first
        if next_btn.count() > 0 and next_btn.is_visible():
            is_dis = next_btn.evaluate("b => b.hasAttribute('disabled') || b.getAttribute('aria-disabled') === 'true'")
            if not is_dis:
                next_btn.click()
                time.sleep(1.5)
                continue
        time.sleep(0.8)

    # 6. Expand Schedule & set Date + Time
    page.wait_for_selector(sched_sel, timeout=20000)
    dp_trig = page.locator("ytcp-uploads-dialog #datepicker-trigger").first
    if not (dp_trig.count() > 0 and dp_trig.is_visible()):
        sched_btn = page.locator(sched_sel).first
        sched_btn.scroll_into_view_if_needed()
        sched_btn.click()
        time.sleep(1.0)

    date_trigger = page.locator("ytcp-uploads-dialog #datepicker-trigger").first
    date_trigger.wait_for(state="visible", timeout=15000)
    date_trigger.click()
    time.sleep(0.7)
    date_input = page.locator("ytcp-date-picker input, tp-yt-paper-dialog ytcp-date-picker input").first
    existing_date = date_input.input_value() if date_input.count() > 0 else ""

    y, m, d = [int(x) for x in sched_date.split("-")]
    if "年" in existing_date:
        formatted_date = f"{y}年{m}月{d}日"
    elif "/" in existing_date:
        formatted_date = f"{y}/{m}/{d}"
    else:
        formatted_date = datetime.date(y, m, d).strftime("%b %d, %Y").replace(" 0", " ")

    date_input.click()
    page.keyboard.press("Control+a")
    page.keyboard.insert_text(formatted_date)
    page.keyboard.press("Enter")
    time.sleep(0.7)

    time_input = page.locator("ytcp-uploads-dialog ytcp-datetime-picker input, ytcp-uploads-dialog #time-of-day-trigger input").first
    hh, mm = [int(x) for x in sched_time.split(":")]
    time_input.click()
    time.sleep(0.7)
    items = page.evaluate(
        "() => Array.from(document.querySelectorAll('tp-yt-paper-item')).map(e => e.innerText.trim()).filter(Boolean)"
    )
    if hh == 12:
        candidates = [f"中午12:{mm:02d}", f"下午12:{mm:02d}", f"12:{mm:02d}", f"12:{mm:02d} PM"]
    elif hh == 0:
        candidates = [f"午夜12:{mm:02d}", f"上午12:{mm:02d}", f"00:{mm:02d}", f"12:{mm:02d} AM"]
    elif hh > 12:
        h12 = hh - 12
        candidates = [f"下午{h12}:{mm:02d}", f"晚上{h12}:{mm:02d}", f"{hh:02d}:{mm:02d}", f"{h12}:{mm:02d} PM"]
    else:
        candidates = [f"清晨{hh}:{mm:02d}", f"上午{hh}:{mm:02d}", f"凌晨{hh}:{mm:02d}", f"{hh:02d}:{mm:02d}", f"{hh}:{mm:02d} AM"]

    picked = next((c for c in candidates if c in items), None)
    if picked:
        page.locator(f"tp-yt-paper-item:text-is('{picked}')").first.click()
        time.sleep(0.7)
    else:
        page.keyboard.press("Control+a")
        page.keyboard.insert_text(candidates[0])
        page.keyboard.press("Enter")
        time.sleep(0.7)

    final_time = time_input.input_value()
    if sched_time == "12:00" and ("午夜" in final_time or "AM" in final_time):
        raise RuntimeError(f"Time remained midnight/AM: {final_time!r}")
    if sched_time == "18:00" and any(k in final_time for k in ("清晨", "上午", "AM")):
        raise RuntimeError(f"Time set to AM instead of PM: {final_time!r}")

    video_url = page.evaluate(
        """() => {
            const dlg = document.querySelector('ytcp-uploads-dialog');
            const a = dlg ? dlg.querySelector('a[href*="youtu.be/"], a[href*="youtube.com/watch"]') : null;
            return a ? a.href : '';
        }"""
    )

    # 7. Wait for upload to finish 100%
    deadline = time.time() + 1800
    last_status = ""
    while time.time() < deadline:
        if limit_msg := check_daily_limit(page):
            dismiss_modals(page)
            return {"status": "DAILY_LIMIT", "message": limit_msg}
        status_info = page.evaluate(
            """() => {
                const dlg = document.querySelector('ytcp-uploads-dialog');
                if (!dlg) return {text: '', btnDisabled: true};
                const prog = dlg.querySelector('.progress-label, ytcp-video-upload-progress');
                const text = prog ? prog.innerText.replace(/\\s+/g, ' ').trim() : '';
                const btn = dlg.querySelector('#done-button');
                const btnDisabled = btn ? (btn.hasAttribute('disabled') || btn.getAttribute('aria-disabled') === 'true') : true;
                return {text, btnDisabled};
            }"""
        )
        st_text = status_info.get("text", "")
        if st_text != last_status:
            print(f"  [#{idx:02d}] {st_text} (done_disabled={status_info.get('btnDisabled')})", flush=True)
            last_status = st_text
        uploading_pct = (
            ("上傳中" in st_text and "%" in st_text and "100%" not in st_text)
            or ("已上傳" in st_text and "%" in st_text and "100%" not in st_text)
            or ("Uploading" in st_text and "%" in st_text and "100%" not in st_text)
        )
        if not status_info.get("btnDisabled") and not uploading_pct and st_text:
            if any(k in st_text for k in ["上傳完畢", "處理", "檢查", "Upload complete", "Processing", "Checks complete", "100%"]):
                break
        time.sleep(3.0)
    else:
        raise TimeoutError(f"Upload did not reach 100% within 30 minutes (last: {last_status!r})")

    done_btn = page.locator("ytcp-uploads-dialog #done-button").first
    done_btn.click()
    time.sleep(2.5)

    warn_btn = page.locator(
        "ytcp-prechecks-warning-dialog #secondary-action-button, "
        "ytcp-prechecks-warning-dialog ytcp-button:has-text('仍要發布'), "
        "ytcp-prechecks-warning-dialog ytcp-button:has-text('仍要')"
    ).first
    if warn_btn.count() > 0 and warn_btn.is_visible():
        warn_btn.click()
        time.sleep(2.0)

    try:
        page.locator(
            "ytcp-uploads-still-processing-dialog #close-button, "
            "ytcp-uploads-still-processing-dialog ytcp-button:has-text('知道了'), "
            "ytcp-video-share-dialog #close-button"
        ).first.wait_for(state="visible", timeout=10000)
    except Exception:
        pass
    time.sleep(1.0)

    shots_dir.mkdir(parents=True, exist_ok=True)
    shot = shots_dir / f"scheduled_{sched_date}_{sched_time.replace(':', '')}_{idx:02d}.png"
    try:
        page.screenshot(path=str(shot), timeout=12000, animations="disabled")
    except Exception as shot_exc:
        print(f"  [WARN] #{idx:02d} post-schedule screenshot skipped: {shot_exc}", flush=True)

    dismiss_modals(page)
    try:
        page.locator("ytcp-uploads-dialog").first.wait_for(state="hidden", timeout=10000)
    except Exception:
        pass
    time.sleep(2.0)

    return {
        "status": "COMPLETED",
        "index": idx,
        "filename": fn,
        "title": title,
        "playlists": playlists,
        "schedule_date": sched_date,
        "schedule_time": final_time,
        "video_url": video_url,
        "screenshot": str(shot),
        "uploaded_at": datetime.datetime.now().astimezone().isoformat(),
    }


def safe_accept_dialog(dialog) -> None:
    try:
        dialog.accept()
    except Exception:
        pass


def main() -> int:
    cfg = get_config()
    work_dir = pathlib.Path(cfg["work_dir"])

    parser = argparse.ArgumentParser(description="Resumable YouTube Studio batch uploader")
    parser.add_argument("--payloads", default=str(work_dir / "batch_payloads_new.json"))
    parser.add_argument("--limit", type=int, default=0, help="Optional max uploads this run (0 = all)")
    args = parser.parse_args()

    items = json.loads(pathlib.Path(args.payloads).read_text(encoding="utf-8"))
    uploaded_map = load_upload_history(work_dir)
    shots_dir = work_dir / "upload_shots"

    cdp_url = ensure_chrome_cdp()
    uploaded_this_run = 0

    with sync_playwright() as p:
        browser = p.chromium.connect_over_cdp(cdp_url)
        context = browser.contexts[0]
        page = get_studio_page(context)
        page.on("dialog", safe_accept_dialog)
        if check_login_required(page):
            print("STATUS: LOGIN_REQUIRED")
            return 2

        for item in items:
            idx = item["index"]
            fn = item["filename"]
            if item.get("status") != "READY_TO_UPLOAD":
                print(f"[HOLD] #{idx:02d} skipped (status={item.get('status')}): {fn}")
                continue
            if fn in uploaded_map:
                print(f"[SKIP] #{idx:02d} already uploaded: {fn}")
                continue
            if args.limit and uploaded_this_run >= args.limit:
                print(f"[LIMIT] Reached --limit={args.limit}, stopping cleanly.")
                update_history_stopped_reason(work_dir, f"LIMIT_REACHED_{uploaded_this_run}")
                print(f"Batch upload paused at limit! Uploaded this run: {uploaded_this_run}")
                return 0

            print(
                f"\n=== Uploading #{idx:02d}: {item['title']} ({item['schedule_date']} {item['schedule_time']}) ===",
                flush=True,
            )
            res = None
            for attempt in range(2):
                try:
                    res = upload_one_item(context, page, item, shots_dir)
                    break
                except Exception as exc:
                    print(f"  [WARN] #{idx:02d} attempt {attempt+1} failed: {exc}", flush=True)
                    try:
                        shots_dir.mkdir(parents=True, exist_ok=True)
                        err_shot = shots_dir / f"fail_{idx:02d}_attempt{attempt+1}.png"
                        page.screenshot(path=str(err_shot))
                        print(f"  [WARN] saved failure screenshot: {err_shot}", flush=True)
                    except Exception:
                        pass
                    dismiss_modals(page)
                    goto_studio_home(page)
                    time.sleep(3.0)
                    if attempt == 1:
                        update_history_stopped_reason(work_dir, f"FAILED_AT_{idx:02d}_{fn}: {exc}")
                        return 1

            if res and res.get("status") == "DAILY_LIMIT":
                print(f"STOPPED: DAILY_UPLOAD_LIMIT ({res.get('message')})", flush=True)
                update_history_stopped_reason(work_dir, f"DAILY_UPLOAD_LIMIT_AT_{idx:02d}_{fn}")
                return 3

            if res and res.get("status") == "COMPLETED":
                save_upload_history_entry(work_dir, fn, res)
                uploaded_map[fn] = res
                uploaded_this_run += 1
                print(
                    f"[DONE] #{idx:02d} -> {res.get('video_url')} ({res.get('schedule_date')} {res.get('schedule_time')})",
                    flush=True,
                )
            time.sleep(3.0)

    update_history_stopped_reason(work_dir, "ALL_READY_COMPLETED")
    print(f"Batch upload finished! Uploaded this run: {uploaded_this_run}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

