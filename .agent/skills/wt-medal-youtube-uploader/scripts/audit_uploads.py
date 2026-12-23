"""Audit uploaded batch videos in YouTube Studio against batch_payloads_new.json & upload_history.json."""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import time
from typing import Any

from playwright.sync_api import sync_playwright

from batch_upload import dismiss_modals
from config_loader import get_config, load_upload_history
from yt_studio_bot import ensure_chrome_cdp, get_studio_page, goto_content_videos, scrape_all_pages, set_page_size_50


def extract_video_id(url_or_href: str) -> str:
    m = re.search(r"(?:youtu\.be/|/video/)([A-Za-z0-9_-]{11})", url_or_href or "")
    return m.group(1) if m else ""


def fmt_zh_date(iso_date: str) -> str:
    y, m, d = [int(x) for x in iso_date.split("-")]
    return f"{y}年{m}月{d}日"


def main() -> int:
    cfg = get_config()
    work_dir = pathlib.Path(cfg["work_dir"])

    parser = argparse.ArgumentParser(description="Audit scheduled YouTube Studio uploads.")
    parser.add_argument("--payloads", default=str(work_dir / "batch_payloads_new.json"))
    parser.add_argument("--out", default=str(work_dir / "audit_report_new.json"))
    args = parser.parse_args()

    payloads = json.loads(pathlib.Path(args.payloads).read_text(encoding="utf-8"))
    uploaded_map = load_upload_history(work_dir)
    batch_items = [p for p in payloads if p["filename"] in uploaded_map]

    cdp_url = ensure_chrome_cdp()
    with sync_playwright() as p:
        browser = p.chromium.connect_over_cdp(cdp_url)
        page = get_studio_page(browser.contexts[0])
        page.on("dialog", lambda d: d.accept())
        dismiss_modals(page)
        goto_content_videos(page)
        set_page_size_50(page)
        time.sleep(1.5)
        all_rows = scrape_all_pages(page, max_pages=10)

    by_vid: dict[str, dict[str, Any]] = {}
    by_title: dict[str, dict[str, Any]] = {}
    dup_vids: list[str] = []
    batch_drafts: list[dict[str, Any]] = []

    for r in all_rows:
        vid = extract_video_id(r.get("href", ""))
        if vid:
            if vid in by_vid:
                dup_vids.append(vid)
            by_vid[vid] = r
        t = (r.get("title") or "").strip()
        if t:
            by_title[t] = r
        vis = r.get("visibility", "")
        if ("草稿" in vis or "Draft" in vis) and "mapName，X殺" not in t:
            batch_drafts.append(r)

    results: list[dict[str, Any]] = []
    failures: list[dict[str, Any]] = []

    for p_item in batch_items:
        rec = uploaded_map[p_item["filename"]]
        vid = extract_video_id(rec.get("video_url", ""))
        row = by_vid.get(vid) or by_title.get(p_item["title"])
        exp_title = p_item["title"]
        exp_date = fmt_zh_date(p_item["schedule_date"])
        combined_row_info = f"{row.get('visibility', '')} {row.get('date', '')}" if row else ""
        ok = bool(
            row
            and row.get("title") == exp_title
            and ("已排定" in combined_row_info or "Scheduled" in combined_row_info)
            and exp_date in combined_row_info
        )
        entry = {
            "index": p_item["index"],
            "filename": p_item["filename"],
            "video_id": vid,
            "video_url": rec.get("video_url"),
            "expected_title": exp_title,
            "expected_date": exp_date,
            "expected_time": p_item["schedule_time"],
            "playlists": p_item["playlists"],
            "studio_title": row.get("title") if row else None,
            "studio_visibility": row.get("visibility") if row else None,
            "studio_date": row.get("date") if row else None,
            "ok": ok,
        }
        results.append(entry)
        if not ok:
            failures.append(entry)

    report = {
        "total_in_batch": len(payloads),
        "total_uploaded_in_batch": len(batch_items),
        "passed_count": sum(1 for x in results if x["ok"]),
        "failed_count": len(failures),
        "duplicate_video_ids": dup_vids,
        "batch_stray_drafts": batch_drafts,
        "failures": failures,
        "results": results,
    }
    out_path = pathlib.Path(args.out)
    out_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(
        f"Audit complete: {report['passed_count']}/{report['total_uploaded_in_batch']} passed, "
        f"failures={len(failures)}, batch_stray_drafts={len(batch_drafts)} -> {out_path}"
    )
    return 0 if (not failures and not batch_drafts) else 1


if __name__ == "__main__":
    raise SystemExit(main())

