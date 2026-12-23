"""Apply Style B custom thumbnails and Scheme B (EN default + ZH-TW translation) in YouTube Studio via CDP."""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import time
from typing import Any

from playwright.sync_api import Page, sync_playwright

from config_loader import get_config, load_upload_history
from yt_studio_bot import ensure_chrome_cdp


def extract_video_id(url_or_href: str) -> str:
    m = re.search(r"(?:youtu\.be/|/video/)([A-Za-z0-9_-]{11})", url_or_href or "")
    return m.group(1) if m else ""


def attach_thumbnail(ctx, page: Page, thumb_path: str) -> None:
    cdp = ctx.new_cdp_session(page)
    cdp.send("DOM.enable")
    res = cdp.send(
        "Runtime.evaluate",
        {
            "expression": """(() => {
                function findInput(root) {
                    if (!root) return null;
                    const up = root.querySelector && root.querySelector('ytcp-thumbnail-uploader input#file-loader');
                    if (up) return up;
                    for (const el of (root.querySelectorAll ? root.querySelectorAll('*') : [])) {
                        if (el.tagName && el.tagName.toLowerCase() === 'input' && el.id === 'file-loader') return el;
                        if (el.shadowRoot) {
                            const f = findInput(el.shadowRoot);
                            if (f) return f;
                        }
                    }
                    return null;
                }
                return findInput(document);
            })()"""
        },
    )
    obj_id = res.get("result", {}).get("objectId")
    if not obj_id:
        cdp.detach()
        raise RuntimeError("Could not locate ytcp-thumbnail-uploader input#file-loader")
    cdp.send("DOM.setFileInputFiles", {"files": [thumb_path], "objectId": obj_id})
    cdp.detach()


def safe_eval(page: Page, expr: str, retries: int = 5) -> Any:
    for i in range(retries):
        try:
            return page.evaluate(expr)
        except Exception:
            if i == retries - 1:
                raise
            time.sleep(1.5)


def set_box(page: Page, selector: str, text: str) -> None:
    box = page.locator(selector).first
    box.click()
    time.sleep(0.15)
    page.keyboard.press("Control+a")
    page.keyboard.press("Backspace")
    time.sleep(0.1)
    page.keyboard.insert_text(text)
    time.sleep(0.25)


def set_lang_english(page: Page, lang_loc) -> bool:
    cur = lang_loc.inner_text().replace("\n", " ")
    if "英文" in cur or "English" in cur:
        return True
    lang_loc.scroll_into_view_if_needed()
    time.sleep(0.3)
    lang_loc.locator("ytcp-dropdown-trigger, .dropdown-trigger, button").first.click()
    time.sleep(0.9)
    ok = safe_eval(
        page,
        """() => {
            for (const el of document.querySelectorAll('tp-yt-paper-item')) {
                const t = (el.innerText || '').trim();
                if ((t === '英文' || t === 'English') && el.offsetParent) {
                    el.click();
                    return true;
                }
            }
            return false;
        }""",
    )
    time.sleep(0.5)
    return bool(ok)


def wait_edit_save_done(page: Page, timeout_s: float = 45.0) -> bool:
    deadline = time.time() + timeout_s
    seen_toast = False
    while time.time() < deadline:
        try:
            st = page.evaluate(
                """() => {
                    const b = document.querySelector('ytcp-button#save');
                    const d = !b || b.hasAttribute('disabled') || b.getAttribute('aria-disabled') === 'true';
                    const p = Array.from(document.querySelectorAll('tp-yt-paper-progress')).some(x => {
                        const s = getComputedStyle(x);
                        return s.display !== 'none' && s.visibility !== 'hidden' && !x.hasAttribute('hidden') && x.hasAttribute('indeterminate');
                    });
                    const toast = Array.from(document.querySelectorAll('tp-yt-paper-toast, ytcp-toast'))
                        .map(e => (e.innerText || '').trim()).join(' ');
                    return { d, p, toast };
                }"""
            )
            if "變更已儲存" in st["toast"] or "Changes saved" in st["toast"]:
                seen_toast = True
            if st["d"] and not st["p"]:
                time.sleep(2.5 if seen_toast else 4.5)
                return True
        except Exception:
            time.sleep(1.0)
        time.sleep(0.6)
    return False


def goto_edit(page: Page, vid: str) -> None:
    url = f"https://studio.youtube.com/video/{vid}/edit"
    for attempt in range(3):
        try:
            page.goto(url, wait_until="commit", timeout=60000)
            page.wait_for_selector("ytcp-social-suggestions-textbox#title-textarea #textbox", timeout=35000)
            time.sleep(2.2)
            return
        except Exception:
            if attempt == 2:
                raise
            time.sleep(3.0)


def goto_translations(page: Page, vid: str) -> None:
    url = f"https://studio.youtube.com/video/{vid}/translations"
    for attempt in range(4):
        try:
            if f"/video/{vid}/edit" in page.url and attempt == 0:
                link = page.locator("a[href*='/translations'], tp-yt-paper-icon-item:has-text('語言')").first
                if link.count() > 0 and link.is_visible():
                    link.click()
                    page.wait_for_selector("ytcp-button#add-translations-button", timeout=20000)
                    time.sleep(2.0)
                    return
            page.goto(url, wait_until="commit", timeout=60000)
            page.wait_for_selector("ytcp-button#add-translations-button", timeout=30000)
            time.sleep(2.0)
            return
        except Exception:
            if attempt == 3:
                raise
            time.sleep(3.0)


def main() -> int:
    cfg = get_config()
    work_dir = pathlib.Path(cfg["work_dir"])

    ap = argparse.ArgumentParser(description="Apply Style B thumbnails + Scheme B localization to uploaded YT videos.")
    ap.add_argument("--payloads", default=str(work_dir / "batch_payloads_new.json"))
    ap.add_argument("--out", default=str(work_dir / "yt_scheme_b_report.json"))
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--skip-lang", action="store_true", help="Only upload thumbnail_path, skip Scheme B language edits")
    args = ap.parse_args()

    payloads = json.loads(pathlib.Path(args.payloads).read_text(encoding="utf-8"))
    uploaded = load_upload_history(work_dir)
    cdp_url = ensure_chrome_cdp()
    results: list[dict[str, Any]] = []
    done = 0

    with sync_playwright() as p:
        browser = p.chromium.connect_over_cdp(cdp_url)
        ctx = browser.contexts[0]
        page = next((pg for pg in ctx.pages if "studio.youtube.com" in pg.url), ctx.pages[0])

        for item in payloads:
            fn = item["filename"]
            if fn not in uploaded:
                continue
            vid = extract_video_id(uploaded[fn].get("video_url", "") or item.get("video_id", ""))
            if not vid:
                print(f"[SKIP] Missing video_id for {fn}")
                continue
            if args.limit and done >= args.limit:
                break

            idx = item["index"]
            thumb_path = item.get("thumbnail_path")
            en_title = item.get("en_title") or item["title"]
            en_desc = item.get("en_description") or item["description"]
            zh_tw = item.get("zh_tw_translation") or {
                "title": item.get("zh_title") or item["title"],
                "description": item.get("zh_description") or item["description"],
            }
            print(f"=== #{idx:02d} ({vid}) ===", flush=True)

            goto_edit(page, vid)
            changed = False
            if thumb_path and pathlib.Path(thumb_path).exists():
                attach_thumbnail(ctx, page, str(thumb_path))
                time.sleep(1.5)
                changed = True

            ok0 = ok1 = True
            if not args.skip_lang:
                live_title = safe_eval(page, "() => document.querySelector('ytcp-social-suggestions-textbox#title-textarea #textbox')?.innerText.trim() || ''")
                if live_title != en_title:
                    set_box(page, "ytcp-social-suggestions-textbox#title-textarea #textbox", en_title)
                    set_box(page, "ytcp-social-suggestions-textbox#description-textarea #textbox", en_desc)
                    changed = True
                more = page.locator("ytcp-button#toggle-button").first
                if more.count() > 0 and more.is_visible() and "顯示更多" in more.inner_text():
                    more.click()
                    time.sleep(1.2)
                lang_inputs = page.locator("ytcp-form-language-input")
                if lang_inputs.count() >= 2:
                    if "英文" not in lang_inputs.nth(0).inner_text() and "English" not in lang_inputs.nth(0).inner_text():
                        ok0 = set_lang_english(page, lang_inputs.nth(0))
                        changed = True
                    if "英文" not in lang_inputs.nth(1).inner_text() and "English" not in lang_inputs.nth(1).inner_text():
                        ok1 = set_lang_english(page, lang_inputs.nth(1))
                        changed = True

            saved = True
            if changed:
                save_btn = page.locator("ytcp-button#save").first
                if not save_btn.evaluate("b => b.hasAttribute('disabled') || b.getAttribute('aria-disabled') === 'true'"):
                    save_btn.click()
                    time.sleep(1.5)
                saved = wait_edit_save_done(page, timeout_s=45.0)

            zh_ok = True
            if not args.skip_lang:
                goto_translations(page, vid)
                cur_txt = safe_eval(page, "() => (document.body?.innerText || '').replace(/\\s+/g, ' ').trim()")
                if ("中文（台灣）" in cur_txt) and ("已發布" in cur_txt):
                    zh_ok = True
                else:
                    page.locator("ytcp-button#add-translations-button").click()
                    time.sleep(1.2)
                    clicked = safe_eval(
                        page,
                        """() => {
                            for (const el of document.querySelectorAll('tp-yt-paper-item, [role="option"]')) {
                                if ((el.innerText || '').trim() === '中文（台灣）' && el.offsetParent) {
                                    if (el.hasAttribute('disabled') || el.getAttribute('aria-disabled') === 'true') return 'DISABLED';
                                    el.click();
                                    return 'CLICKED';
                                }
                            }
                            return 'NOT_FOUND';
                        }""",
                    )
                    if clicked != "CLICKED":
                        raise RuntimeError(f"Could not select 中文（台灣） on #{idx:02d}: {clicked}")
                    time.sleep(2.2)
                    boxes = page.locator('textarea:visible, [contenteditable="true"]:visible')
                    t_box, d_box = boxes.nth(0), boxes.nth(1)
                    t_box.click()
                    page.keyboard.press("Control+a")
                    page.keyboard.press("Backspace")
                    page.keyboard.insert_text(zh_tw["title"])
                    time.sleep(0.25)
                    d_box.click()
                    page.keyboard.press("Control+a")
                    page.keyboard.press("Backspace")
                    page.keyboard.insert_text(zh_tw["description"])
                    time.sleep(0.5)
                    upd = page.locator("ytcp-button:has-text('更新'):visible, button:has-text('更新'):visible").first
                    upd.click()
                    time.sleep(4.5)
                    goto_translations(page, vid)
                    v_txt = safe_eval(page, "() => (document.body?.innerText || '').replace(/\\s+/g, ' ').trim()")
                    zh_ok = ("影片語言：英文" in v_txt) and ("中文（台灣）" in v_txt) and ("已發布" in v_txt)

            results.append({
                "index": idx, "video_id": vid, "filename": fn,
                "edit_saved": saved, "lang_en_ok": (ok0 and ok1), "zh_published": zh_ok,
            })
            print(f"  saved={saved} lang_en={ok0 and ok1} zh_ok={zh_ok}", flush=True)
            done += 1

    pathlib.Path(args.out).write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    ok_all = sum(1 for r in results if r["edit_saved"] and r["lang_en_ok"] and r["zh_published"])
    print(f"DONE: {ok_all}/{len(results)} applied -> {args.out}")
    return 0 if ok_all == len(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
