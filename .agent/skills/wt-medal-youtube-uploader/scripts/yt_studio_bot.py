"""YouTube Studio Playwright CDP helper for inspecting all scheduled videos and channel state."""

from __future__ import annotations

import argparse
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

from config_loader import get_config

STUDIO_URL = "https://studio.youtube.com"


def get_cdp_url(port: int | None = None) -> str:
    p = port or int(get_config()["cdp_port"])
    return f"http://127.0.0.1:{p}"


def is_cdp_ready(cdp_url: str, timeout: float = 1.5) -> bool:
    try:
        with urllib.request.urlopen(f"{cdp_url}/json/version", timeout=timeout) as resp:
            return resp.status == 200
    except Exception:
        return False


def ensure_chrome_cdp() -> str:
    """Launch dedicated native Chrome with remote debugging if not already running."""
    cfg = get_config()
    cdp_port = int(cfg["cdp_port"])
    cdp_url = get_cdp_url(cdp_port)
    if is_cdp_ready(cdp_url):
        return cdp_url

    profile_dir = pathlib.Path(cfg["chrome_profile"])
    profile_dir.mkdir(parents=True, exist_ok=True)
    cmd = [
        cfg["chrome_exe"],
        f"--remote-debugging-port={cdp_port}",
        f"--user-data-dir={profile_dir}",
        "--no-first-run",
        "--no-default-browser-check",
        STUDIO_URL,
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
    raise RuntimeError(f"Chrome CDP did not become ready at {cdp_url} within 20s")


def get_studio_page(context) -> Page:
    for p in context.pages:
        if "studio.youtube.com" in p.url or "accounts.google.com" in p.url:
            p.bring_to_front()
            return p
    page = context.pages[0] if context.pages else context.new_page()
    page.goto(STUDIO_URL, wait_until="domcontentloaded")
    page.bring_to_front()
    return page


def check_login_required(page: Page) -> bool:
    deadline = time.time() + 15.0
    while time.time() < deadline:
        url = page.url
        if "accounts.google.com" in url or "signin" in url.lower():
            return True
        if "studio.youtube.com" in url:
            has_shell = page.locator("ytcp-app, ytcp-navigation-drawer, #create-icon, #upload-icon").count() > 0
            if has_shell:
                return False
            sign_in_btn = page.locator(
                "a[href*='accounts.google.com'], tp-yt-paper-button:has-text('Sign in'), button:has-text('登入')"
            ).count()
            if sign_in_btn > 0:
                return True
        time.sleep(0.6)
    return "accounts.google.com" in page.url


def goto_content_videos(page: Page) -> None:
    if "/videos/upload" not in page.url and "/videos" not in page.url:
        try:
            page.wait_for_selector(
                "a[href*='/videos/upload'], tp-yt-paper-icon-item:has-text('內容'), tp-yt-paper-icon-item:has-text('Content'), #menu-paper-icon-item-1",
                timeout=15000,
            )
        except Exception:
            page.goto(STUDIO_URL, wait_until="domcontentloaded", timeout=25000)
            page.wait_for_selector(
                "a[href*='/videos/upload'], tp-yt-paper-icon-item:has-text('內容'), tp-yt-paper-icon-item:has-text('Content'), #menu-paper-icon-item-1",
                timeout=20000,
            )
        m = re.search(r"(https://studio\.youtube\.com/channel/[^/?#]+)", page.url)
        nav = page.locator(
            "a[href*='/videos/upload'], tp-yt-paper-icon-item:has-text('內容'), tp-yt-paper-icon-item:has-text('Content'), #menu-paper-icon-item-1"
        ).first
        if nav.count() > 0:
            nav.click()
            time.sleep(2.0)
        if "/videos" not in page.url and m:
            page.goto(f"{m.group(1)}/videos/upload", wait_until="domcontentloaded", timeout=25000)
    page.wait_for_selector("ytcp-video-row", timeout=25000)
    time.sleep(1.5)


def set_page_size_50(page: Page) -> None:
    try:
        pager_trigger = page.locator("ytcp-table-footer ytcp-select, #page-size ytcp-select").first
        if pager_trigger.count() > 0:
            cur_text = pager_trigger.inner_text().strip()
            if "50" not in cur_text:
                pager_trigger.click()
                opt50 = page.locator("tp-yt-paper-item:has-text('50')").first
                if opt50.count() > 0:
                    opt50.click()
                    time.sleep(2.0)
    except Exception:
        pass


def scrape_video_rows(page: Page, limit: int = 50) -> list[dict[str, Any]]:
    return page.evaluate(
        """(limit) => {
            const out = [];
            const rowEls = document.querySelectorAll('ytcp-video-row');
            for (let i = 0; i < Math.min(rowEls.length, limit); i++) {
                const row = rowEls[i];
                const titleEl = row.querySelector('#video-title');
                const title = titleEl ? titleEl.textContent.trim() : '';
                const href = titleEl ? (titleEl.getAttribute('href') || '') : '';
                const visCell = row.querySelector('.tablecell-visibility, ytcp-video-visibility-select, .visibility-cell');
                const visText = visCell ? visCell.innerText.replace(/\\s+/g, ' ').trim() : '';
                const dateCell = row.querySelector('.tablecell-date');
                const dateText = dateCell ? dateCell.innerText.replace(/\\s+/g, ' ').trim() : '';
                out.push({ index: i, title, href, visibility: visText, date: dateText });
            }
            return out;
        }""",
        limit,
    )


def scrape_all_pages(page: Page, max_pages: int = 8) -> list[dict[str, Any]]:
    all_rows: list[dict[str, Any]] = []
    seen_keys: set[str] = set()
    for pg in range(1, max_pages + 1):
        rows = scrape_video_rows(page, limit=50)
        first_sig = rows[0]["href"] if rows else ""
        print(f"  Page {pg}: {len(rows)} rows (first={rows[0]['title'][:45] if rows else ''})")
        has_scheduled = False
        for r in rows:
            key = r.get("href") or f"p{pg}_{r.get('index')}_{r.get('title')}"
            if key not in seen_keys:
                seen_keys.add(key)
                all_rows.append(r)
            if "已排定" in (r.get("visibility", "") + " " + r.get("date", "")) or "Scheduled" in (r.get("visibility", "") + " " + r.get("date", "")):
                has_scheduled = True

        # Stop early once we passed all scheduled rows onto published rows (after page 1)
        if pg >= 2 and not has_scheduled:
            break

        clicked = page.evaluate(
            """() => {
                const btn = document.querySelector('ytcp-icon-button#navigate-after');
                if (!btn) return false;
                const dis = btn.hasAttribute('disabled') || btn.getAttribute('aria-disabled') === 'true';
                if (dis) return false;
                btn.click();
                return true;
            }"""
        )
        if not clicked:
            break
        for _ in range(20):
            time.sleep(0.5)
            cur = scrape_video_rows(page, limit=1)
            if cur and cur[0].get("href") != first_sig:
                break
        time.sleep(0.8)
    return all_rows


def cmd_inspect(args: argparse.Namespace) -> int:
    cdp_url = ensure_chrome_cdp()
    with sync_playwright() as p:
        browser = p.chromium.connect_over_cdp(cdp_url)
        context = browser.contexts[0]
        page = get_studio_page(context)
        if check_login_required(page):
            print("STATUS: LOGIN_REQUIRED")
            print(f"Please sign into YouTube Studio in the Chrome window (profile: {get_config()['chrome_profile']}).")
            return 2

        goto_content_videos(page)
        set_page_size_50(page)
        rows = scrape_all_pages(page, max_pages=args.max_pages) if args.all_pages else scrape_video_rows(page, limit=50)

        state = {
            "status": "OK",
            "studio_url": page.url,
            "row_count": len(rows),
            "rows": rows,
        }
        out_path = pathlib.Path(args.out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"STATUS: OK | rows={len(rows)} | saved={out_path}")
        for r in rows[:12]:
            print(f"  [{r['index']:02d}] {r['visibility']} | {r['date']} | {r['title']}")
        return 0


def main() -> None:
    cfg = get_config()
    work_dir = pathlib.Path(cfg["work_dir"])

    parser = argparse.ArgumentParser(description="YouTube Studio Playwright CDP Bot")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_ins = sub.add_parser("inspect")
    p_ins.add_argument("--out", default=str(work_dir / "studio_state.json"))
    p_ins.add_argument("--all-pages", action="store_true", help="Paginate through all scheduled rows")
    p_ins.add_argument("--max-pages", type=int, default=8)

    args = parser.parse_args()
    if args.cmd == "inspect":
        sys.exit(cmd_inspect(args))


if __name__ == "__main__":
    main()

