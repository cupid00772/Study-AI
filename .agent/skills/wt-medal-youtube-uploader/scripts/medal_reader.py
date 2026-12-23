"""Read Medal SQLite database (read-only) and export a chronological War Thunder full-match manifest."""

from __future__ import annotations

import argparse
import json
import os
import pathlib
import re
import sqlite3
from typing import Any

from config_loader import get_config, load_upload_history

NATION_CODES = ("US", "USSR", "GER", "UK", "JP", "CN", "IT", "FR", "SWE", "ISR")
NATION_ALT = "|".join(NATION_CODES)

# Order matters: match specific NATION + VEHICLE patterns before generic VEHICLE patterns!
RE_NATION_NUKE = re.compile(rf"^({NATION_ALT})\s+(\d+)\s+(\d+)\s+[Nn][Uu][Kk][Ee]$")
RE_NATION_VEH_NUKE = re.compile(rf"^({NATION_ALT})\s+(.+?)\s+(\d+)\s+(\d+)\s+[Nn][Uu][Kk][Ee]$")
RE_NATION_STD = re.compile(rf"^({NATION_ALT})\s+(\d+)(?:\s+(.+))?$")
RE_NATION_VEH_STD = re.compile(rf"^({NATION_ALT})\s+(.+?)\s+(\d+)(?:\s+(.+))?$")
RE_VEHICLE_NUKE = re.compile(r"^(.+?)\s+(\d+)\s+(\d+)\s+[Nn][Uu][Kk][Ee]$")
RE_VEHICLE_STD = re.compile(r"^(.+?)\s+(\d+)$")

RE_FILENAME = re.compile(
    r"^War Thunder (\d{4}-\d{2}-\d{2} \d{2}-\d{2}-\d{2})-\d+x?-trim-(\d+)\.mp4$"
)

VEHICLE_TO_NATION = {
    "BMPT": "USSR",
    "BMPT-72": "USSR",
    "T-55AMD": "USSR",
    "T-55AMD-1": "USSR",
    "BTR-82AT": "USSR",
    "Yak-130": "USSR",
    "M10 Booker": "US",
    "HSTV-L": "US",
    "Leclerc MSC": "FR",
    "EBRC Jaguar": "FR",
}

AIRCRAFT_HINTS = (
    "Yak-", "F-15", "F-16", "F/A-18", "F-2000", "MiG-", "Su-", "Mi-28", "AH-64",
    "AH-129", "AW249", "Ka-52", "Mirage", "Rafale", "Tornado", "Tiger", "A-10", "A-4",
)


def is_aircraft_name(veh: str | None) -> bool:
    if not veh:
        return False
    low = veh.lower()
    return any(h.lower() in low for h in AIRCRAFT_HINTS)


def extract_field_str(blob: bytes, key_bytes: bytes) -> str | None:
    """Extract a string field from Medal's msgpackr metadata blob."""
    idx = blob.find(key_bytes)
    if idx == -1:
        return None
    p = idx + len(key_bytes)
    end = blob.find(b"contentType", p)
    if end == -1:
        end = p + 120
    raw = blob[p + 1 : end]
    text = raw.decode("utf-8", "ignore")
    return re.sub(r"[\x00-\x1f\x7f]+", "", text).strip()


def parse_medal_title(raw_title: str) -> dict[str, Any]:
    """Parse Medal clip title into structured War Thunder metadata."""
    title = raw_title.strip()

    if m := RE_NATION_NUKE.match(title):
        return {
            "mode": "standard_nuke",
            "nation": m.group(1),
            "vehicle_focus": None,
            "kills": int(m.group(2)),
            "nuke_num": int(m.group(3)),
            "extra_note": None,
            "parsed": True,
        }

    if m := RE_NATION_VEH_NUKE.match(title):
        veh = m.group(2).strip()
        mode = "aircraft_focus_nuke" if is_aircraft_name(veh) else "single_vehicle_nuke"
        return {
            "mode": mode,
            "nation": m.group(1),
            "vehicle_focus": veh,
            "kills": int(m.group(3)),
            "nuke_num": int(m.group(4)),
            "extra_note": None,
            "parsed": True,
        }

    if m := RE_NATION_STD.match(title):
        extra = m.group(3).strip() if m.group(3) else None
        return {
            "mode": "standard_no_nuke",
            "nation": m.group(1),
            "vehicle_focus": None,
            "kills": int(m.group(2)),
            "nuke_num": None,
            "extra_note": extra,
            "parsed": True,
        }

    if m := RE_NATION_VEH_STD.match(title):
        veh = m.group(2).strip()
        extra = m.group(4).strip() if m.group(4) else None
        mode = "aircraft_focus_no_nuke" if is_aircraft_name(veh) else "single_vehicle_no_nuke"
        return {
            "mode": mode,
            "nation": m.group(1),
            "vehicle_focus": veh,
            "kills": int(m.group(3)),
            "nuke_num": None,
            "extra_note": extra,
            "parsed": True,
        }

    if m := RE_VEHICLE_NUKE.match(title):
        veh = m.group(1).strip()
        mode = "aircraft_focus_nuke" if is_aircraft_name(veh) else "single_vehicle_nuke"
        return {
            "mode": mode,
            "nation": VEHICLE_TO_NATION.get(veh),
            "vehicle_focus": veh,
            "kills": int(m.group(2)),
            "nuke_num": int(m.group(3)),
            "extra_note": None,
            "parsed": True,
        }

    if m := RE_VEHICLE_STD.match(title):
        veh = m.group(1).strip()
        mode = "aircraft_focus_no_nuke" if is_aircraft_name(veh) else "single_vehicle_no_nuke"
        return {
            "mode": mode,
            "nation": VEHICLE_TO_NATION.get(veh),
            "vehicle_focus": veh,
            "kills": int(m.group(2)),
            "nuke_num": None,
            "extra_note": None,
            "parsed": True,
        }

    return {
        "mode": "unparsed",
        "nation": None,
        "vehicle_focus": None,
        "kills": None,
        "nuke_num": None,
        "extra_note": None,
        "parsed": False,
    }


def build_manifest(
    db_path: pathlib.Path,
    edits_dir: pathlib.Path,
    uploaded_map: dict[str, dict[str, Any]] | None = None,
    min_mb: float = 400.0,
    max_mb: float = 5000.0,
) -> dict[str, Any]:
    """Read Medal DB and build chronological full-match manifest with upload diff & nuke anomaly checks."""
    conn = sqlite3.connect(f"file:{db_path.as_posix()}?mode=ro", uri=True)
    cur = conn.cursor()
    rows = cur.execute("SELECT created_at, video_path, metadata FROM contents").fetchall()
    conn.close()

    uploaded_set = set((uploaded_map or {}).keys())
    edits_norm = os.path.normcase(str(edits_dir))
    entries: list[dict[str, Any]] = []
    skipped: list[dict[str, Any]] = []

    for created_at, video_path, meta_blob in rows:
        if not video_path:
            continue
        norm_vp = os.path.normcase(video_path)
        if not norm_vp.startswith(edits_norm):
            continue
        p = pathlib.Path(video_path)
        if not p.exists() or p.suffix.lower() != ".mp4":
            continue

        size_mb = round(p.stat().st_size / (1024 * 1024), 2)
        raw_title = extract_field_str(meta_blob, b"contentTitle") or ""

        if not (min_mb <= size_mb <= max_mb):
            skipped.append(
                {
                    "filename": p.name,
                    "size_mb": size_mb,
                    "raw_title": raw_title,
                    "reason": "size_out_of_range",
                }
            )
            continue

        fn_match = RE_FILENAME.match(p.name)
        session_dt = fn_match.group(1) if fn_match else ""
        trim_ms = int(fn_match.group(2)) if fn_match else created_at * 1000

        parsed = parse_medal_title(raw_title)
        entries.append(
            {
                "filename": p.name,
                "video_path": str(p),
                "size_mb": size_mb,
                "created_at": created_at,
                "session_dt": session_dt,
                "trim_ms": trim_ms,
                "raw_title": raw_title,
                "is_uploaded": p.name in uploaded_set,
                **parsed,
            }
        )

    entries.sort(key=lambda x: (x["session_dt"], x["trim_ms"]))
    by_session: dict[str, list[dict[str, Any]]] = {}
    for e in entries:
        by_session.setdefault(e["session_dt"], []).append(e)

    sorted_entries: list[dict[str, Any]] = []
    for sess in sorted(by_session.keys()):
        group = by_session[sess]
        nuke_indices = [i for i, it in enumerate(group) if it["nuke_num"] is not None]
        if len(nuke_indices) > 1:
            nuke_items = sorted(
                (group[i] for i in nuke_indices), key=lambda x: (x["nuke_num"], x["trim_ms"])
            )
            for idx, item in zip(nuke_indices, nuke_items):
                group[idx] = item
        sorted_entries.extend(group)

    # Detect duplicate nuke numbers across all entries
    nuke_counts: dict[int, list[str]] = {}
    for idx, item in enumerate(sorted_entries, start=1):
        item["index"] = idx
        if item["nuke_num"] is not None:
            nuke_counts.setdefault(item["nuke_num"], []).append(item["filename"])

    duplicate_nukes = {str(k): v for k, v in nuke_counts.items() if len(v) > 1}
    new_entries = [e for e in sorted_entries if not e["is_uploaded"]]
    for n_idx, item in enumerate(new_entries, start=1):
        item["batch_index"] = n_idx

    unparsed = [e for e in sorted_entries if not e["parsed"]]
    return {
        "total_full_matches": len(sorted_entries),
        "uploaded_count": sum(1 for e in sorted_entries if e["is_uploaded"]),
        "new_count": len(new_entries),
        "unparsed_count": len(unparsed),
        "duplicate_nukes": duplicate_nukes,
        "entries": sorted_entries,
        "new_entries": new_entries,
        "skipped": skipped,
    }


def main() -> None:
    cfg = get_config()
    work_dir = pathlib.Path(cfg["work_dir"])

    parser = argparse.ArgumentParser(description="Export Medal War Thunder clip manifest.")
    parser.add_argument("--db", default=cfg["medal_db"])
    parser.add_argument("--edits-dir", default=cfg["edits_dir"])
    parser.add_argument("--out", default=str(work_dir / "medal_manifest.json"))
    parser.add_argument("--only-new", action="store_true", help="Print only unuploaded clips")
    args = parser.parse_args()

    uploaded_map = load_upload_history(work_dir)
    manifest = build_manifest(pathlib.Path(args.db), pathlib.Path(args.edits_dir), uploaded_map=uploaded_map)
    out_path = pathlib.Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")

    print(
        f"Manifest saved to {out_path} | total={manifest['total_full_matches']} | "
        f"uploaded={manifest['uploaded_count']} | new={manifest['new_count']} | unparsed={manifest['unparsed_count']}"
    )
    if manifest["duplicate_nukes"]:
        print(f"WARNING: Duplicate nuke numbers detected: {manifest['duplicate_nukes']}")

    rows = manifest["new_entries"] if args.only_new else manifest["entries"]
    for e in rows:
        tag = "DONE" if e["is_uploaded"] else f"NEW#{e.get('batch_index', 0):02d}"
        kills_s = f"{e['kills']:2d}" if e["kills"] is not None else "??"
        print(
            f"{e['index']:02d}. [{tag:6s}] [{e['session_dt']}] {e['mode']:22s} | nation={str(e['nation']):4s} | "
            f"veh={str(e['vehicle_focus']):11s} | kills={kills_s} | nuke={str(e['nuke_num']):4s} | "
            f"note={str(e['extra_note']):4s} | {e['filename']}"
        )


if __name__ == "__main__":
    main()

