"""Validate verified War Thunder clip metadata and build scheduled YouTube upload payloads."""

from __future__ import annotations

import argparse
import datetime
import json
import os
import pathlib
import re
from typing import Any

from config_loader import get_config, load_upload_history

DIVIDER = "-" * 56
DISALLOWED_GLYPHS = set("☨♛⛨▀▄▆▂☢☪╷◍⋠◄\uf059")

PLAYLIST_BY_NATION = {
    "US": "美國",
    "USSR": "蘇聯",
    "GER": "德國",
    "UK": "英國",
    "JP": "日本",
    "CN": "中國",
    "IT": "義大利",
    "FR": "法國",
    "SWE": "瑞典",
    "ISR": "以色列",
}

TS_LINE_RE = re.compile(
    r"^\d+:\d{2} (?:(?:2nd |3rd |[4-9]th )?.+ - (?:0 kill|1 kill|(?:[2-9]|[1-9]\d+) kills)|.+ Nuke carrier)$"
)


def ordinal_prefix(n: int) -> str:
    if n == 1:
        return ""
    if n == 2:
        return "2nd "
    if n == 3:
        return "3rd "
    return f"{n}th "


def ts_to_sec(ts: str) -> int:
    parts = ts.split(":")
    if len(parts) != 2:
        raise ValueError(f"Bad timestamp: {ts!r}")
    return int(parts[0]) * 60 + int(parts[1])


def format_timestamps(spawns: list[list[Any] | tuple[Any, ...]]) -> str:
    counts: dict[str, int] = {}
    lines: list[str] = []
    for item in spawns:
        ts, veh, kills = item[0], item[1], item[2]
        opts = item[3] if len(item) > 3 and isinstance(item[3], dict) else {}
        if kills is None:
            lines.append(f"{ts} {veh} Nuke carrier")
            continue
        if opts.get("no_ordinal"):
            pref = ""
        else:
            counts[veh] = counts.get(veh, 0) + 1
            pref = ordinal_prefix(counts[veh])
        unit = "kill" if int(kills) <= 1 else "kills"
        lines.append(f"{ts} {pref}{veh} - {int(kills)} {unit}")
    return "\n".join(lines)


def build_title(clip: dict[str, Any], total_kills: int) -> str:
    if clip.get("title_override"):
        return str(clip["title_override"]).strip()

    nation = clip["nation"]
    br = clip["br"]
    map_name = clip["map"]
    mode = clip["mode"]
    nuke_num = clip.get("nuke_num")
    extra_note = clip.get("extra_note") or ""
    veh = clip.get("vehicle_focus") or ""

    if mode == "standard_nuke":
        return f"{nation} {br} | {map_name}，{total_kills}殺{extra_note}，第{nuke_num}顆核彈"
    if mode == "standard_no_nuke":
        return f"{nation} {br} | {map_name}，{total_kills}殺{extra_note}"
    if mode == "single_vehicle_no_nuke":
        return f"{nation} {br} | {map_name}，{veh}單車{total_kills}殺{extra_note}"
    if mode == "single_vehicle_nuke":
        return f"{nation} {br} | {map_name}，{veh}單車{total_kills}殺{extra_note}，第{nuke_num}顆核彈"
    if mode == "aircraft_focus_nuke":
        air_kills = clip.get("aircraft_kills")
        if air_kills is not None and int(air_kills) < total_kills:
            return f"{nation} {br} | {map_name}，{veh}一命{int(air_kills)}殺，共{total_kills}殺{extra_note}，第{nuke_num}顆核彈"
        one_life = "一命" if clip.get("one_life") else ""
        return f"{nation} {br} | {map_name}，{veh}{one_life}{total_kills}殺{extra_note}，第{nuke_num}顆核彈"
    if mode == "aircraft_focus_no_nuke":
        air_kills = clip.get("aircraft_kills")
        if air_kills is not None and int(air_kills) < total_kills:
            return f"{nation} {br} | {map_name}，{veh}一命{int(air_kills)}殺，共{total_kills}殺{extra_note}"
        one_life = "一命" if clip.get("one_life") else ""
        return f"{nation} {br} | {map_name}，{veh}{one_life}{total_kills}殺{extra_note}"

    raise ValueError(f"Unknown mode {mode!r} for {clip.get('filename')}")


def build_english_title(clip: dict[str, Any], total_kills: int) -> str:
    if clip.get("en_title_override"):
        return str(clip["en_title_override"]).strip()

    nation = clip["nation"]
    br = clip["br"]
    map_name = clip["map"]
    mode = clip["mode"]
    nuke_num = clip.get("nuke_num")
    extra_note = clip.get("extra_note") or ""
    veh = clip.get("vehicle_focus") or ""
    has_nuke_spawned = "起核" in extra_note and nuke_num is None

    if mode == "single_vehicle_nuke":
        t = f"Nuke #{nuke_num}! {veh} {total_kills}-Kill Single Life on {map_name} | War Thunder {nation} {br}"
    elif mode == "single_vehicle_no_nuke":
        if has_nuke_spawned:
            t = f"{total_kills}-Kill {veh} Single Life, Nuke Spawned! {map_name} | War Thunder {nation} {br}"
        else:
            t = f"{veh} {total_kills}-Kill Single Life on {map_name} | War Thunder {nation} {br}"
    elif mode == "aircraft_focus_nuke":
        air_k = clip.get("aircraft_kills")
        if air_k is not None and int(air_k) < total_kills:
            t = f"Nuke #{nuke_num}! {veh} {int(air_k)} Kills ({total_kills} Total) on {map_name} | War Thunder {nation} {br}"
        else:
            t = f"Nuke #{nuke_num}! {veh} {total_kills} Kills on {map_name} | War Thunder {nation} {br}"
    elif mode == "aircraft_focus_no_nuke":
        air_k = clip.get("aircraft_kills")
        nuke_tag = ", Nuke Spawned!" if has_nuke_spawned else ""
        if air_k is not None and int(air_k) < total_kills:
            t = f"{veh} {int(air_k)} Kills in a {total_kills}-Kill Match{nuke_tag} on {map_name} | War Thunder {nation} {br}"
        else:
            t = f"{veh} {total_kills} Kills{nuke_tag} on {map_name} | War Thunder {nation} {br}"
    elif mode == "standard_nuke":
        t = f"Nuke #{nuke_num}! {total_kills} Kills on {map_name} | War Thunder {nation} {br}"
    else:
        if has_nuke_spawned:
            t = f"{total_kills} Kills & Nuke Spawned on {map_name}! | War Thunder {nation} {br}"
        elif "逆轉勝" in extra_note:
            t = f"{total_kills}-Kill Comeback Win on {map_name}! | War Thunder {nation} {br}"
        else:
            t = f"{total_kills} Kills on {map_name} | War Thunder {nation} {br}"

    return t[:100].rstrip()


def build_english_intro(clip: dict[str, Any], total_kills: int) -> str:
    if clip.get("en_intro_override"):
        return str(clip["en_intro_override"]).strip()
    nation, br, map_name, mode = clip["nation"], clip["br"], clip["map"], clip["mode"]
    nuke_num = clip.get("nuke_num")
    extra_note = clip.get("extra_note") or ""
    veh = clip.get("vehicle_focus") or ""
    bits = []
    if mode in ("single_vehicle_nuke", "single_vehicle_no_nuke") and veh:
        bits.append(f"{veh} single life, {total_kills} kills")
    else:
        bits.append(f"{total_kills} kills total")
    if nuke_num is not None:
        bits.append(f"tactical nuke #{nuke_num}")
    elif "起核" in extra_note:
        bits.append("nuke carrier spawned before match ended")
    if "逆轉勝" in extra_note:
        bits.append("comeback win")
    return f"War Thunder {nation} {br} Ground RB full match on {map_name} ({', '.join(bits)})."


def build_description(ts_block: str) -> str:
    return (
        "DC : https://discord.com/invite/fh8vqjYkcg\n"
        f"{DIVIDER}\n\n"
        f"{ts_block}\n\n"
        f"{DIVIDER}\n"
        "PC Specs :\n"
        "CPU : AMD Ryzen™ 7 5700X\n"
        "RAM : Kingston Fury Beast 64GB (2x32GB) 3200MT/s DDR4 CL16\n"
        "GPU : GeForce RTX™ 3060 Ti GAMING X TRIO"
    )


def extract_occupied_dates_from_studio(studio_state_path: pathlib.Path | None, work_dir: pathlib.Path) -> tuple[dict[str, int], set[str]]:
    """Collect scheduled date counts and existing titles from studio_state.json + upload history."""
    date_counts: dict[str, int] = {}
    existing_titles: set[str] = set()

    def ingest_rows(rows: list[dict[str, Any]]) -> None:
        for r in rows:
            t = (r.get("title") or "").strip()
            if t:
                existing_titles.add(t)
            vis = r.get("visibility") or ""
            d_str = r.get("date") or ""
            combined = f"{vis} {d_str}"
            if "已排定" in combined or "Scheduled" in combined:
                m_zh = re.search(r"(\d{4})年(\d{1,2})月(\d{1,2})日", combined)
                if m_zh:
                    iso = f"{int(m_zh.group(1)):04d}-{int(m_zh.group(2)):02d}-{int(m_zh.group(3)):02d}"
                    date_counts[iso] = date_counts.get(iso, 0) + 1
                    continue
                m_en = re.search(r"([A-Z][a-z]{2})\s+(\d{1,2}),\s+(\d{4})", combined)
                if m_en:
                    try:
                        dt = datetime.datetime.strptime(m_en.group(0), "%b %d, %Y").date()
                        iso = dt.isoformat()
                        date_counts[iso] = date_counts.get(iso, 0) + 1
                    except ValueError:
                        pass

    if studio_state_path and studio_state_path.exists():
        raw = json.loads(studio_state_path.read_text(encoding="utf-8"))
        rows = raw.get("rows", []) if isinstance(raw, dict) else raw
        ingest_rows(rows)

    # Also incorporate local upload history (tracks exact scheduled dates even if Studio wasn't refreshed)
    uploaded = load_upload_history(work_dir)
    for rec in uploaded.values():
        t = (rec.get("title") or "").strip()
        if t:
            existing_titles.add(t)
        sd = rec.get("schedule_date")
        if sd and sd not in date_counts:
            date_counts[sd] = 1

    return date_counts, existing_titles


def allocate_schedule_slots(
    count: int,
    occupied_dates: dict[str, int],
    start_date: str | None = None,
    times_per_day: tuple[str, ...] = ("12:00", "18:00"),
    mode: str = "fill_empty_days",
) -> list[tuple[str, str]]:
    """Allocate `count` (YYYY-MM-DD, HH:MM) slots avoiding any occupied dates."""
    if start_date:
        cur = datetime.date.fromisoformat(start_date)
    elif occupied_dates:
        if mode == "after_last":
            cur = datetime.date.fromisoformat(max(occupied_dates.keys())) + datetime.timedelta(days=1)
        else:
            # Start scanning from earliest future scheduled date or tomorrow
            tomorrow = datetime.date.today() + datetime.timedelta(days=1)
            future_occ = [d for d in occupied_dates.keys() if d >= tomorrow.isoformat()]
            cur = datetime.date.fromisoformat(min(future_occ)) if future_occ else tomorrow
    else:
        cur = datetime.date.today() + datetime.timedelta(days=1)

    slots: list[tuple[str, str]] = []
    while len(slots) < count:
        iso = cur.isoformat()
        if occupied_dates.get(iso, 0) == 0:
            for tm in times_per_day:
                slots.append((iso, tm))
                if len(slots) >= count:
                    break
        cur += datetime.timedelta(days=1)
    return slots


def main() -> None:
    cfg = get_config()
    work_dir = pathlib.Path(cfg["work_dir"])

    parser = argparse.ArgumentParser(description="Validate verified War Thunder clips & build batch upload payloads.")
    parser.add_argument("--verified", default=str(work_dir / "verified_clips_new.json"))
    parser.add_argument("--studio-state", default=str(work_dir / "studio_state.json"))
    parser.add_argument("--out", default=str(work_dir / "batch_payloads_new.json"))
    parser.add_argument("--start-date", default=None, help="Explicit YYYY-MM-DD start date for empty-day slot scan")
    parser.add_argument("--schedule-mode", choices=["fill_empty_days", "after_last"], default="fill_empty_days")
    parser.add_argument("--times", nargs="+", default=["12:00", "18:00"])
    parser.add_argument("--scheme-b", action="store_true", help="Emit English default title/description + ZH-TW translation payload")
    args = parser.parse_args()

    clips: list[dict[str, Any]] = json.loads(pathlib.Path(args.verified).read_text(encoding="utf-8"))
    studio_path = pathlib.Path(args.studio_state) if args.studio_state else None
    occupied_dates, existing_titles = extract_occupied_dates_from_studio(studio_path, work_dir)
    uploaded_map = load_upload_history(work_dir)

    need_auto_slots = sum(1 for c in clips if not (c.get("schedule_date") and c.get("schedule_time")))
    auto_slots = allocate_schedule_slots(
        need_auto_slots,
        occupied_dates=occupied_dates,
        start_date=args.start_date,
        times_per_day=tuple(args.times),
        mode=args.schedule_mode,
    )
    auto_iter = iter(auto_slots)

    payloads: list[dict[str, Any]] = []
    seen_slots: set[tuple[str, str]] = set()
    seen_nukes: set[int] = set()
    errors: list[str] = []

    for i, clip in enumerate(clips, start=1):
        idx = int(clip.get("index", i))
        fn = clip["filename"]
        vp = clip["video_path"]
        spawns = clip["spawns"]
        nuke_carrier_kills = int(clip.get("nuke_carrier_kills", 0))
        spawn_kill_sum = sum(int(item[2]) for item in spawns if item[2] is not None)
        verified_kills = spawn_kill_sum + nuke_carrier_kills
        expected_kills = clip.get("expected_kills", clip.get("medal_kills"))

        ts_block = format_timestamps(spawns)
        zh_title = build_title(clip, verified_kills)
        zh_description = build_description(ts_block)
        en_title = build_english_title(clip, verified_kills)
        en_intro = build_english_intro(clip, verified_kills)
        en_description = f"{en_intro}\n{zh_description}"
        title = en_title if args.scheme_b else zh_title
        description = en_description if args.scheme_b else zh_description

        if clip.get("schedule_date") and clip.get("schedule_time"):
            sched_date, sched_time = clip["schedule_date"], clip["schedule_time"]
        else:
            sched_date, sched_time = next(auto_iter)

        nation = clip["nation"]
        if nation not in PLAYLIST_BY_NATION:
            errors.append(f"#{idx:02d} unknown nation {nation!r}")
            playlists = []
        else:
            playlists = [PLAYLIST_BY_NATION[nation]]
            if clip.get("nuke_num") is not None:
                playlists.append("Nukes")

        # Strict validations
        clip_errs: list[str] = []
        if not os.path.exists(vp):
            clip_errs.append(f"Missing video file: {vp}")
        if fn in uploaded_map:
            clip_errs.append(f"Already uploaded in history: {fn}")
        if title in existing_titles and not clip.get("allow_duplicate_title_different_match"):
            clip_errs.append(f"Title already exists on YouTube Studio: {title!r}")
        slot = (sched_date, sched_time)
        if slot in seen_slots:
            clip_errs.append(f"Duplicate schedule slot {slot}")
        seen_slots.add(slot)
        if clip.get("nuke_num") is not None:
            nn = int(clip["nuke_num"])
            if nn in seen_nukes:
                clip_errs.append(f"Duplicate nuke number in batch: #{nn}")
            seen_nukes.add(nn)
        if any(g in title or g in description for g in DISALLOWED_GLYPHS):
            clip_errs.append("Disallowed War Thunder glyph in title/description")
        if not ts_block.startswith("0:00 "):
            clip_errs.append("First timestamp does not start with '0:00 '")
        ts_secs = [ts_to_sec(s[0]) for s in spawns]
        if ts_secs != sorted(ts_secs) or len(set(ts_secs)) != len(ts_secs):
            clip_errs.append(f"Non-monotonic or duplicate timestamps: {spawns}")
        for line in ts_block.splitlines():
            if not TS_LINE_RE.match(line):
                clip_errs.append(f"Invalid timestamp line: {line!r}")
        if expected_kills is not None and verified_kills != int(expected_kills) and not clip.get("kill_override_reason"):
            clip_errs.append(f"Kill mismatch: verified={verified_kills} != expected={expected_kills} (provide kill_override_reason if Medal typo)")

        if clip_errs:
            errors.extend(f"#{idx:02d} ({fn}): {e}" for e in clip_errs)

        payload: dict[str, Any] = {
            "index": idx,
            "filename": fn,
            "video_path": vp,
            "title": title,
            "description": description,
            "playlists": playlists,
            "schedule_date": sched_date,
            "schedule_time": sched_time,
            "nation": nation,
            "max_br": clip["br"],
            "map": clip["map"],
            "medal_raw_title": clip.get("medal_raw_title", ""),
            "medal_kills": clip.get("medal_kills"),
            "verified_kills": verified_kills,
            "nuke_num": clip.get("nuke_num"),
            "nuke_carrier_kills": nuke_carrier_kills,
            "status": "READY_TO_UPLOAD" if not clip_errs else "HOLD_VALIDATION_ERROR",
        }
        if args.scheme_b:
            payload["video_language"] = "en"
            payload["en_title"] = en_title
            payload["en_description"] = en_description
            payload["zh_title"] = zh_title
            payload["zh_description"] = zh_description
            payload["zh_tw_translation"] = {"title": zh_title, "description": zh_description}
        if clip.get("thumbnail_path"):
            payload["thumbnail_path"] = clip["thumbnail_path"]
        if clip.get("note"):
            payload["note"] = clip["note"]
        if clip.get("kill_override_reason"):
            payload["kill_override_reason"] = clip["kill_override_reason"]
        payloads.append(payload)

    out_path = pathlib.Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(payloads, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"Wrote {len(payloads)} payloads -> {out_path} (errors={len(errors)})")
    for p in payloads:
        flag = "OK" if p["status"] == "READY_TO_UPLOAD" else "HOLD"
        print(f"  #{p['index']:02d} [{flag}] [{p['schedule_date']} {p['schedule_time']}] {p['playlists']} | {p['title']}")

    if errors:
        print("\nVALIDATION ERRORS:")
        for err in errors:
            print("  -", err)
        raise SystemExit(1)


if __name__ == "__main__":
    main()

