"""Inspect uploaded videos against live YouTube Studio state and safely clean up verified local Medal clips."""

from __future__ import annotations

import argparse
import ctypes
from ctypes import wintypes
import datetime as dt
import json
import os
import pathlib
import re
import subprocess
import sys
import time
from typing import Any

from config_loader import get_config, load_upload_history

SAFE_VISIBILITY_KEYWORDS = (
    "已排定",
    "Scheduled",
    "公開",
    "Public",
    "不公開",
    "Unlisted",
    "私人",
    "Private",
)
DRAFT_KEYWORDS = ("草稿", "Draft")


def extract_video_id(url_or_href: str) -> str:
    m = re.search(r"(?:youtu\.be/|/video/)([A-Za-z0-9_-]{11})", url_or_href or "")
    return m.group(1) if m else ""


def fmt_zh_date(iso_date: str | None) -> str:
    if not iso_date or "-" not in iso_date:
        return ""
    try:
        y, m, d = [int(x) for x in iso_date.split("-")[:3]]
        return f"{y}年{m}月{d}日"
    except Exception:
        return ""


def is_safe_studio_row(row: dict[str, Any] | None) -> bool:
    if not row:
        return False
    combined = f"{row.get('visibility', '')} {row.get('date', '')}"
    if any(k in combined for k in DRAFT_KEYWORDS):
        return False
    return any(k in combined for k in SAFE_VISIBILITY_KEYWORDS)


def refresh_studio_state(studio_state_path: pathlib.Path, max_pages: int = 15) -> int:
    script = pathlib.Path(__file__).resolve().parent / "yt_studio_bot.py"
    cmd = [
        sys.executable,
        str(script),
        "inspect",
        "--all-pages",
        "--max-pages",
        str(max_pages),
        "--out",
        str(studio_state_path),
    ]
    proc = subprocess.run(cmd, check=False)
    return proc.returncode


def send_to_recycle_bin(file_path: pathlib.Path) -> None:
    """Move a file to Windows Recycle Bin via SHFileOperationW."""
    if os.name != "nt":
        raise RuntimeError("--recycle-bin is only supported on Windows")

    class SHFILEOPSTRUCTW(ctypes.Structure):
        _fields_ = [
            ("hwnd", wintypes.HWND),
            ("wFunc", wintypes.UINT),
            ("pFrom", wintypes.LPCWSTR),
            ("pTo", wintypes.LPCWSTR),
            ("fFlags", ctypes.c_ushort),
            ("fAnyOperationsAborted", wintypes.BOOL),
            ("hNameMappings", ctypes.c_void_p),
            ("lpszProgressTitle", wintypes.LPCWSTR),
        ]

    FO_DELETE = 0x0003
    FOF_SILENT = 0x0004
    FOF_NOCONFIRMATION = 0x0010
    FOF_ALLOWUNDO = 0x0040
    FOF_NOERRORUI = 0x0400

    op = SHFILEOPSTRUCTW()
    op.hwnd = None
    op.wFunc = FO_DELETE
    op.pFrom = str(file_path.resolve()) + "\0\0"
    op.pTo = None
    op.fFlags = FOF_ALLOWUNDO | FOF_NOCONFIRMATION | FOF_SILENT | FOF_NOERRORUI
    op.fAnyOperationsAborted = False
    op.hNameMappings = None
    op.lpszProgressTitle = None

    res = ctypes.windll.shell32.SHFileOperationW(ctypes.byref(op))
    if res != 0 or op.fAnyOperationsAborted:
        raise OSError(f"SHFileOperationW recycle failed (code={res}, aborted={op.fAnyOperationsAborted})")


BILI_SAFE_STATUSES = {
    "SUBMITTED",
    "PUBLISHED",
    "SCHEDULED",
    "APPROVED",
    "审核中",
    "已定时",
    "已发布",
    "已通过",
    "审校中",
    "已定時",
    "已發布",
    "已通過",
}
BILI_UNSAFE_STATUS_KEYWORDS = (
    "DRY_RUN",
    "HOLD",
    "DEFERRED",
    "FAILED",
    "LOGIN_REQUIRED",
    "CAPTCHA_REQUIRED",
    "退回",
    "草稿",
    "DRAFT",
    "锁定",
    "驳回",
)


def is_safe_bili_record(rec: dict[str, Any] | None) -> tuple[bool, str]:
    if not rec:
        return False, "missing_in_bilibili_history"
    status = str(rec.get("status") or "").strip()
    upper = status.upper()
    if not status:
        return False, "empty_bilibili_status"
    if any(k in upper or k in status for k in BILI_UNSAFE_STATUS_KEYWORDS):
        return False, f"unsafe_bilibili_status:{status}"
    if status in BILI_SAFE_STATUSES or upper in BILI_SAFE_STATUSES:
        return True, "ok"
    return False, f"unrecognized_bilibili_status:{status}"


def load_bilibili_history(bili_history_path: pathlib.Path) -> dict[str, dict[str, Any]]:
    data = json.loads(bili_history_path.read_text(encoding="utf-8"))
    return dict(data.get("uploaded") or {})


def build_cleanup_plan(
    edits_dir: pathlib.Path,
    uploaded_map: dict[str, dict[str, Any]],
    studio_rows: list[dict[str, Any]],
    bili_uploaded_map: dict[str, dict[str, Any]] | None = None,
    require_bilibili: bool = False,
) -> dict[str, Any]:
    edits_resolved = edits_dir.resolve()
    by_vid: dict[str, dict[str, Any]] = {}
    by_title: dict[str, list[dict[str, Any]]] = {}

    for r in studio_rows:
        vid = extract_video_id(r.get("href", ""))
        if vid and vid not in by_vid:
            by_vid[vid] = r
        title = (r.get("title") or "").strip()
        if title:
            by_title.setdefault(title, []).append(r)

    local_mp4s = sorted(edits_dir.glob("*.mp4")) if edits_dir.exists() else []
    local_by_name = {p.name: p for p in local_mp4s}

    verified_deletable: list[dict[str, Any]] = []
    skipped_unverified: list[dict[str, Any]] = []
    already_absent: list[dict[str, Any]] = []

    for fn, rec in sorted(uploaded_map.items()):
        p = local_by_name.get(fn)
        hist_vid = extract_video_id(rec.get("video_url", ""))
        title = (rec.get("title") or "").strip()
        sched_date = rec.get("schedule_date")
        sched_time = rec.get("schedule_time")

        if p is None:
            already_absent.append(
                {
                    "filename": fn,
                    "title": title,
                    "video_id": hist_vid,
                    "schedule_date": sched_date,
                    "schedule_time": sched_time,
                }
            )
            continue

        # Path containment guard: never touch anything outside edits_dir
        try:
            p_resolved = p.resolve()
            p_resolved.relative_to(edits_resolved)
        except Exception:
            skipped_unverified.append(
                {"filename": fn, "path": str(p), "reason": "outside_edits_dir"}
            )
            continue

        size_bytes = p.stat().st_size
        size_mb = round(size_bytes / (1024 * 1024), 2)

        row: dict[str, Any] | None = None
        matched_by: str | None = None
        reason: str | None = None

        if hist_vid and hist_vid in by_vid:
            row = by_vid[hist_vid]
            matched_by = "video_id"
        elif not hist_vid and title and title in by_title:
            candidates = by_title[title]
            if len(candidates) == 1:
                row = candidates[0]
                matched_by = "unique_exact_title"
            else:
                zh_date = fmt_zh_date(sched_date)
                narrowed = [c for c in candidates if zh_date and zh_date in (c.get("date", "") + " " + c.get("visibility", ""))]
                if len(narrowed) == 1:
                    row = narrowed[0]
                    matched_by = "exact_title_and_date"
                else:
                    reason = "ambiguous_title_without_video_id"
        elif hist_vid and hist_vid not in by_vid:
            reason = "video_id_not_found_in_studio"
        else:
            reason = "not_found_in_studio"

        if row and not is_safe_studio_row(row):
            reason = f"unsafe_studio_visibility:{row.get('visibility', '')}"
            row = None

        bili_rec = bili_uploaded_map.get(fn) if bili_uploaded_map is not None else None
        bili_ok, bili_reason = is_safe_bili_record(bili_rec) if require_bilibili else (True, "not_required")
        if row and require_bilibili and not bili_ok:
            reason = bili_reason
            row = None

        studio_vid = extract_video_id(row.get("href", "")) if row else ""
        entry = {
            "filename": fn,
            "path": str(p_resolved),
            "size_bytes": size_bytes,
            "size_mb": size_mb,
            "title": title,
            "video_id": studio_vid or hist_vid,
            "video_url": f"https://youtu.be/{studio_vid}" if studio_vid else (rec.get("video_url") or ""),
            "schedule_date": sched_date,
            "schedule_time": sched_time,
            "matched_by": matched_by,
            "studio_title": row.get("title") if row else None,
            "studio_visibility": row.get("visibility") if row else None,
            "studio_date": row.get("date") if row else None,
            "bilibili_status": (bili_rec.get("status") if bili_rec else None) if require_bilibili else None,
            "bilibili_verified": bili_ok if require_bilibili else None,
        }

        if row:
            verified_deletable.append(entry)
        else:
            entry["reason"] = reason or "unverified"
            skipped_unverified.append(entry)

    kept_not_in_history = [
        {
            "filename": p.name,
            "path": str(p.resolve()),
            "size_bytes": p.stat().st_size,
            "size_mb": round(p.stat().st_size / (1024 * 1024), 2),
        }
        for p in local_mp4s
        if p.name not in uploaded_map
    ]

    return {
        "edits_dir": str(edits_resolved),
        "total_local_mp4": len(local_mp4s),
        "total_in_upload_history": len(uploaded_map),
        "verified_deletable_count": len(verified_deletable),
        "verified_deletable_gb": round(sum(x["size_bytes"] for x in verified_deletable) / (1024**3), 2),
        "skipped_unverified_count": len(skipped_unverified),
        "kept_not_in_history_count": len(kept_not_in_history),
        "kept_not_in_history_gb": round(sum(x["size_bytes"] for x in kept_not_in_history) / (1024**3), 2),
        "already_absent_count": len(already_absent),
        "verified_deletable": verified_deletable,
        "skipped_unverified": skipped_unverified,
        "kept_not_in_history": kept_not_in_history,
        "already_absent": already_absent,
    }


def main() -> int:
    cfg = get_config()
    work_dir = pathlib.Path(cfg["work_dir"])

    parser = argparse.ArgumentParser(
        description="Verify uploaded clips against live YouTube Studio state and safely delete local MP4 copies."
    )
    parser.add_argument("--edits-dir", default=cfg["edits_dir"])
    parser.add_argument("--studio-state", default=str(work_dir / "studio_state.json"))
    parser.add_argument(
        "--out",
        default=None,
        help="Output JSON path (defaults to cleanup_report.json for --execute, cleanup_plan.json for dry-run)",
    )
    parser.add_argument(
        "--refresh-studio",
        action="store_true",
        help="Run yt_studio_bot.py inspect --all-pages before cross-checking",
    )
    parser.add_argument("--max-pages", type=int, default=15, help="Max Studio pages when --refresh-studio is set")
    parser.add_argument(
        "--max-studio-age-min",
        type=float,
        default=120.0,
        help="Refuse deletion if studio_state.json is older than this many minutes (unless --allow-stale-studio)",
    )
    parser.add_argument("--allow-stale-studio", action="store_true", help="Allow stale studio_state.json")
    parser.add_argument(
        "--require-bilibili",
        action="store_true",
        help="Require each clip to also have a verified non-draft status in bilibili_history.json before deletion.",
    )
    parser.add_argument(
        "--bilibili-history",
        default=str(work_dir / "bilibili_history.json"),
        help="Path to bilibili_history.json (used with --require-bilibili).",
    )
    parser.add_argument(
        "--execute",
        action="store_true",
        help="Actually delete verified local MP4 files (default without --execute is dry-run)",
    )
    parser.add_argument(
        "--recycle-bin",
        action="store_true",
        help="With --execute on Windows, send files to Recycle Bin instead of permanent unlink",
    )
    args = parser.parse_args()

    edits_dir = pathlib.Path(args.edits_dir)
    studio_state_path = pathlib.Path(args.studio_state)
    bili_history_path = pathlib.Path(args.bilibili_history)
    bili_uploaded_map: dict[str, dict[str, Any]] | None = None

    if args.require_bilibili:
        if not bili_history_path.exists():
            print(
                f"ERROR: --require-bilibili set but {bili_history_path} not found. "
                "Aborting cleanup to prevent deleting clips not yet uploaded to Bilibili."
            )
            return 1
        try:
            bili_uploaded_map = load_bilibili_history(bili_history_path)
        except Exception as exc:
            print(f"ERROR: Failed to read {bili_history_path}: {exc}. Aborting cleanup.")
            return 1
    elif bili_history_path.exists():
        print(
            f"WARNING: {bili_history_path.name} exists, but --require-bilibili was NOT specified! "
            "Pass --require-bilibili when dual-uploading to protect unuploaded Bilibili clips."
        )

    if args.refresh_studio:
        rc = refresh_studio_state(studio_state_path, max_pages=args.max_pages)
        if rc != 0:
            print(f"ERROR: Failed to refresh YouTube Studio state (exit code {rc}). Aborting cleanup.")
            return rc

    if not studio_state_path.exists():
        print(f"ERROR: studio_state.json not found at {studio_state_path}. Run with --refresh-studio first.")
        return 1

    age_min = (time.time() - studio_state_path.stat().st_mtime) / 60.0
    if age_min > args.max_studio_age_min and not args.allow_stale_studio:
        print(
            f"ERROR: studio_state.json is {age_min:.1f} min old (limit {args.max_studio_age_min:.0f} min). "
            "Re-run with --refresh-studio (or --allow-stale-studio)."
        )
        return 1

    studio_data = json.loads(studio_state_path.read_text(encoding="utf-8"))
    if studio_data.get("status") != "OK" or not studio_data.get("rows"):
        print("ERROR: studio_state.json does not contain valid OK rows. Aborting.")
        return 1

    uploaded_map = load_upload_history(work_dir)
    plan = build_cleanup_plan(
        edits_dir,
        uploaded_map,
        studio_data["rows"],
        bili_uploaded_map=bili_uploaded_map,
        require_bilibili=args.require_bilibili,
    )

    mode = "execute_recycle_bin" if (args.execute and args.recycle_bin) else ("execute_unlink" if args.execute else "dry_run")
    deleted: list[dict[str, Any]] = []
    delete_errors: list[dict[str, Any]] = []

    if args.execute:
        for item in plan["verified_deletable"]:
            target = pathlib.Path(item["path"])
            try:
                if args.recycle_bin:
                    send_to_recycle_bin(target)
                else:
                    target.unlink()
                deleted.append(
                    {
                        **item,
                        "deleted_at": dt.datetime.now().isoformat(timespec="seconds"),
                        "method": "recycle_bin" if args.recycle_bin else "unlink",
                    }
                )
            except Exception as exc:
                delete_errors.append({"filename": item["filename"], "path": item["path"], "error": str(exc)})

    report = {
        "generated_at": dt.datetime.now().isoformat(timespec="seconds"),
        "mode": mode,
        "studio_state_path": str(studio_state_path),
        "studio_state_age_min": round(age_min, 2),
        "studio_row_count": len(studio_data.get("rows", [])),
        "require_bilibili": args.require_bilibili,
        "bilibili_history_path": str(bili_history_path) if args.require_bilibili else None,
        **plan,
        "deleted_count": len(deleted),
        "deleted_gb": round(sum(x["size_bytes"] for x in deleted) / (1024**3), 2),
        "delete_error_count": len(delete_errors),
        "deleted": deleted,
        "delete_errors": delete_errors,
    }

    default_out = work_dir / ("cleanup_report.json" if args.execute else "cleanup_plan.json")
    out_path = pathlib.Path(args.out) if args.out else default_out
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

    print(
        f"[{mode.upper()}] local_mp4={plan['total_local_mp4']} | "
        f"verified_uploaded={plan['verified_deletable_count']} ({plan['verified_deletable_gb']:.2f} GB) | "
        f"unverified={plan['skipped_unverified_count']} | "
        f"kept_non_history={plan['kept_not_in_history_count']} ({plan['kept_not_in_history_gb']:.2f} GB) | "
        f"already_absent={plan['already_absent_count']}"
    )
    if args.execute:
        print(
            f"Deleted {len(deleted)}/{plan['verified_deletable_count']} files "
            f"({report['deleted_gb']:.2f} GB freed), errors={len(delete_errors)} -> {out_path}"
        )
    else:
        print(f"Dry-run report saved to {out_path} (no files were deleted; pass --execute to delete).")

    if plan["skipped_unverified"]:
        print("WARNING: Skipped unverified files (NOT deleted):")
        for u in plan["skipped_unverified"]:
            print(f"  - {u['filename']} | reason={u.get('reason')} | title={u.get('title')}")
    if delete_errors:
        print("ERROR: Some files failed to delete:")
        for err in delete_errors:
            print(f"  - {err['filename']}: {err['error']}")

    return 0 if not delete_errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
