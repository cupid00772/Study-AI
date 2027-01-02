"""Build and validate Simplified Chinese Bilibili payloads from verified War Thunder clip metadata."""

from __future__ import annotations

import argparse
import datetime
import json
import os
import pathlib
import re
from typing import Any

from bili_config import get_bili_config, load_bili_history

try:
    import opencc  # type: ignore

    _CC_TW2SP = opencc.OpenCC("tw2sp")
except Exception:
    _CC_TW2SP = None

DISALLOWED_GLYPHS = set("☨♛⛨▀▄▆▂☢☪╷◍⋠◄\uf059")
DISALLOWED_LINK_PATTERNS = (
    r"discord\.com",
    r"discord\.gg",
    r"youtu\.be/",
    r"youtube\.com/",
    r"t\.me/",
)
CLICKBAIT_WARN_WORDS = ("震惊", "全网最强", "不看后悔", "史诗级碾压", "画质测试", "音质测试")

NATION_ZH = {
    "US": ("美", "美系", "美国"),
    "USSR": ("苏", "苏系", "苏联"),
    "GER": ("德", "德系", "德国"),
    "UK": ("英", "英系", "英国"),
    "JP": ("日", "日系", "日本"),
    "CN": ("中", "中系", "中国"),
    "IT": ("意", "意系", "意大利"),
    "FR": ("法", "法系", "法国"),
    "SWE": ("瑞", "瑞典系", "瑞典"),
    "ISR": ("以", "以色列系", "以色列"),
}

MAP_ZH = {
    "Abandoned Factory": "废弃工厂",
    "Abandoned Town": "废弃小镇",
    "Alaska": "阿拉斯加",
    "American Desert": "美国沙漠",
    "Aral Sea": "咸海",
    "Arctic": "北极",
    "Ardennes (winter)": "阿登（冬季）",
    "Attica": "阿提卡",
    "Battle of Hurtgen Forest": "许特根森林",
    "Campania": "坎佩尼亚",
    "Cargo Port": "货运港",
    "Carpathians": "喀尔巴阡山脉",
    "Darwin Hill": "达尔文山",
    "Eastern Europe": "东欧",
    "Fields of Normandy": "诺曼底原野",
    "Flanders": "佛兰德斯",
    "Normandy": "诺曼底",
    "Fulda": "富尔达",
    "Golden Quarry": "黄金矿场",
    "Iberian Castle": "伊比利亚城堡",
    "Japan": "日本",
    "Maginot Line": "马奇诺防线",
    "Middle East": "中东",
    "Mozdok": "莫兹多克",
    "North Holland": "北荷兰省",
    "Northern India": "印度北部",
    "Poland": "波兰",
    "Red Desert": "红沙漠",
    "Sands of Sinai": "大西奈",
    "Second Battle of El Alamein": "阿拉曼",
    "Seversk-13": "谢维尔斯克-13",
    "Seversk-13 (winter)": "谢维尔斯克-13（冬季）",
    "Sinai": "西奈",
    "Spaceport": "太空港",
    "Sun City": "太阳城",
    "Surroundings of Volokolamsk": "沃洛科拉姆斯克郊外",
    "Sweden": "瑞典",
    "Test Site-2271": "2271号测试基地",
    "Tunisia": "突尼斯",
    "Vietnam": "越南",
}

AIRCRAFT_HINTS = (
    "Yak-",
    "F-15",
    "F-16",
    "F/A-18",
    "F-2000",
    "F-35",
    "MiG-",
    "Su-",
    "Mi-28",
    "AH-64",
    "AH-129",
    "AW249",
    "Ka-52",
    "Mirage",
    "Rafale",
    "Tornado",
    "Tiger",
    "A-10",
    "A-4",
    "IL-28",
)


def to_simplified(text: str) -> str:
    if not text:
        return ""
    if _CC_TW2SP is not None:
        return _CC_TW2SP.convert(text)
    return text


def is_aircraft_name(veh: str) -> bool:
    low = veh.lower()
    return any(h.lower() in low for h in AIRCRAFT_HINTS)


def pad_ts(ts: str) -> str:
    """Convert M:SS -> MM:SS for Bilibili chapter text editor."""
    parts = ts.strip().split(":")
    if len(parts) == 2:
        return f"{int(parts[0]):02d}:{int(parts[1]):02d}"
    if len(parts) == 3:
        return f"{int(parts[0]):02d}:{int(parts[1]):02d}:{int(parts[2]):02d}"
    raise ValueError(f"Bad timestamp: {ts!r}")


def bili_chapter_weighted_len(text: str) -> int:
    """Match Bilibili chapter editor sg(str) length: CJK/non-ASCII=2 units, ASCII=1, ceil(units/2)."""
    units = sum(2 if ord(ch) > 255 else 1 for ch in text)
    return (units + 1) // 2


def has_surrogate_emoji(text: str) -> bool:
    """Match Bilibili chapter editor emoji check (code points >= U+10000 become UTF-16 surrogate pairs)."""
    return any(ord(ch) > 0xFFFF for ch in text)


def ts_to_sec(ts: str) -> int:
    parts = [int(x) for x in ts.strip().split(":")]
    if len(parts) == 2:
        return parts[0] * 60 + parts[1]
    if len(parts) == 3:
        return parts[0] * 3600 + parts[1] * 60 + parts[2]
    raise ValueError(f"Bad timestamp: {ts!r}")


def zh_map_name(en_map: str) -> tuple[str, bool]:
    if en_map in MAP_ZH:
        return MAP_ZH[en_map], True
    return en_map, False


def format_bili_timestamps(spawns: list[list[Any]]) -> str:
    counts: dict[str, int] = {}
    lines: list[str] = []
    for item in spawns:
        ts, veh, kills = pad_ts(str(item[0])), str(item[1]).strip(), item[2]
        opts = item[3] if len(item) > 3 and isinstance(item[3], dict) else {}
        if kills is None:
            lines.append(f"{ts} {veh} 核弹机")
            continue
        if opts.get("no_ordinal"):
            prefix = ""
        else:
            counts[veh] = counts.get(veh, 0) + 1
            n = counts[veh]
            prefix = "" if n == 1 else f"第{n}次出动 "
        lines.append(f"{ts} {prefix}{veh}（{int(kills)}杀）")
    return "\n".join(lines)


def _find_top_aircraft_run(spawns: list[list[Any]]) -> tuple[str, int] | None:
    best: tuple[str, int] | None = None
    for item in spawns:
        veh, kills = str(item[1]).strip(), item[2]
        if kills is None or not is_aircraft_name(veh):
            continue
        k = int(kills)
        if best is None or k > best[1]:
            best = (veh, k)
    return best


def build_bili_title(
    clip: dict[str, Any],
    total_kills: int,
    map_zh: str,
    style: str = "auto",
) -> tuple[str, str]:
    """Return (title, style_used)."""
    if clip.get("bili_title"):
        return to_simplified(str(clip["bili_title"]).strip()), "override"

    nation_short = NATION_ZH.get(clip["nation"], (clip["nation"], clip["nation"], clip["nation"]))[0]
    br = str(clip["br"])
    mode = clip.get("mode", "")
    nuke_num = clip.get("nuke_num")
    extra_raw = to_simplified(str(clip.get("extra_note") or "").strip())
    veh = str(clip.get("vehicle_focus") or "").strip()
    spawns = clip.get("spawns") or []

    is_single = mode in ("single_vehicle_nuke", "single_vehicle_no_nuke") and bool(veh)
    has_unlaunched_nuke = nuke_num is None and ("起核" in extra_raw or any(s[2] is None for s in spawns))
    top_air = _find_top_aircraft_run(spawns)
    has_big_air = top_air is not None and top_air[1] >= 6

    chosen = style
    if style == "auto":
        if nuke_num is not None or has_unlaunched_nuke or (not is_single and has_big_air):
            chosen = "hook_nuke"
        else:
            chosen = "data_flex"

    if chosen == "clean_archive":
        if is_single and nuke_num is not None:
            return f"{nation_short}{br}｜{map_zh}，{veh}单车{total_kills}杀，第{nuke_num}颗核弹", chosen
        if is_single and has_unlaunched_nuke:
            return f"{nation_short}{br}｜{map_zh}，{veh}单车{total_kills}杀起核", chosen
        if is_single:
            return f"{nation_short}{br}｜{map_zh}，{veh}单车{total_kills}杀", chosen
        if nuke_num is not None:
            return f"{nation_short}{br}｜{map_zh}，{total_kills}杀，第{nuke_num}颗核弹", chosen
        if has_unlaunched_nuke:
            return f"{nation_short}{br}｜{map_zh}，{total_kills}杀起核", chosen
        return f"{nation_short}{br}｜{map_zh}，{total_kills}杀", chosen

    if chosen == "vehicle_seo":
        if is_single and nuke_num is not None:
            return f"{veh} {br}核弹局！{map_zh}单车{total_kills}杀（第{nuke_num}颗）", chosen
        if is_single:
            return f"{veh}在{br}还能玩吗？{map_zh}单车{total_kills}杀实况", chosen
        if has_big_air and top_air:
            return f"{top_air[0]} {br}实况！{map_zh}砍下{top_air[1]}杀共{total_kills}杀", chosen
        return f"{nation_short}{br} {map_zh}{total_kills}杀｜战争雷霆陆战历史", chosen

    if chosen == "hook_nuke":
        if nuke_num is not None and is_single:
            return f"第{nuke_num}颗核弹！{veh}单车{total_kills}杀｜{map_zh}", chosen
        if nuke_num is not None and mode == "aircraft_focus_nuke" and veh:
            air_k = clip.get("aircraft_kills")
            if air_k is not None and int(air_k) < total_kills:
                return f"第{nuke_num}颗核弹！{veh}一命{int(air_k)}杀共{total_kills}杀｜{map_zh}", chosen
            return f"第{nuke_num}颗核弹！{nation_short}{br} {veh}{total_kills}杀｜{map_zh}", chosen
        if nuke_num is not None:
            return f"第{nuke_num}颗核弹！{nation_short}{br} {map_zh}{total_kills}杀完整局", chosen
        if has_unlaunched_nuke and is_single:
            return f"单车{total_kills}杀已起核，结果没来得及投！{nation_short}{br} {veh}", chosen
        if has_unlaunched_nuke:
            return f"{total_kills}杀起核却没能投下？{nation_short}{br}{map_zh}完整对局", chosen
        if has_big_air and top_air:
            return f"{top_air[0]}一命{top_air[1]}杀！{nation_short}{br}{map_zh}{total_kills}杀空地联动", chosen

    # Default fallback: data_flex (vehicle + kills always front-loaded inside first 18 chars)
    if is_single and total_kills >= 12:
        return f"{veh}单车{total_kills}杀！{nation_short}{br}{map_zh}完整实况", "data_flex"
    if is_single:
        return f"{veh}单车{total_kills}杀｜{nation_short}{br}{map_zh}实况", "data_flex"
    if has_big_air and top_air:
        return f"{top_air[0]}砍下{top_air[1]}杀！{nation_short}{br}{map_zh}共{total_kills}杀", "data_flex"
    return f"{nation_short}{br}{map_zh}{total_kills}杀！陆战历史完整实况", "data_flex"


def build_bili_tags(clip: dict[str, Any], total_kills: int, map_zh: str) -> list[str]:
    if clip.get("bili_tags"):
        raw_tags = [to_simplified(str(t).strip()) for t in clip["bili_tags"] if str(t).strip()]
    else:
        nation_short, nation_full, _ = NATION_ZH.get(
            clip["nation"], (clip["nation"], clip["nation"], clip["nation"])
        )
        br = str(clip["br"])
        spawns = clip.get("spawns") or []
        mode = clip.get("mode", "")
        nuke_num = clip.get("nuke_num")
        has_air = any(s[2] is not None and is_aircraft_name(str(s[1])) for s in spawns)
        has_unlaunched = nuke_num is None and (
            "起核" in str(clip.get("extra_note") or "") or any(s[2] is None for s in spawns)
        )
        is_single = mode in ("single_vehicle_nuke", "single_vehicle_no_nuke")

        raw_tags = ["战争雷霆", "War Thunder", "陆战历史"]
        if has_air:
            raw_tags.append("空地联动")
        raw_tags.extend([nation_full, f"{nation_short}{br}"])

        veh_focus = str(clip.get("vehicle_focus") or "").strip()
        if veh_focus:
            raw_tags.append(veh_focus)
        for s in spawns:
            if s[2] is not None:
                v = str(s[1]).strip()
                if v not in raw_tags and len(v) <= 20:
                    raw_tags.append(v)

        if nuke_num is not None:
            raw_tags.extend(["核弹", "战术核武器"])
        elif has_unlaunched:
            raw_tags.append("核弹")
        elif is_single and total_kills >= 10:
            raw_tags.append("单车无双")
        elif total_kills >= 12:
            raw_tags.append("高杀局")

        if map_zh and map_zh != clip.get("map"):
            raw_tags.append(map_zh)

    dedup: list[str] = []
    seen: set[str] = set()
    for t in raw_tags:
        key = t.lower()
        if key in seen or not t:
            continue
        if len(t) > 20:
            continue
        seen.add(key)
        dedup.append(t)
        if len(dedup) == 10:
            break

    while dedup and len(",".join(dedup)) > 200:
        dedup.pop()
    return dedup


def build_bili_description(
    clip: dict[str, Any],
    total_kills: int,
    map_zh: str,
    include_specs: bool = False,
) -> str:
    """Build clean Bilibili description WITHOUT timestamp blocks (chapters are added separately in 章节管理)."""
    _, nation_full, _ = NATION_ZH.get(clip["nation"], (clip["nation"], clip["nation"], clip["nation"]))
    br = str(clip["br"])
    nuke_num = clip.get("nuke_num")
    extra_raw = to_simplified(str(clip.get("extra_note") or "").strip())
    spawns = clip.get("spawns") or []
    has_unlaunched = nuke_num is None and ("起核" in extra_raw or any(s[2] is None for s in spawns))

    if nuke_num is not None:
        outcome = f"{total_kills}杀，第{nuke_num}颗核弹"
    elif has_unlaunched:
        outcome = f"{total_kills}杀（已起核未投）"
    else:
        outcome = f"{total_kills}杀"

    lines = [
        f"{nation_full}{br} 陆战历史完整局（地图：{map_zh}）",
        f"本局战绩：{outcome}",
        "",
        "觉得打得还行求个三连～你们觉得这套权重现版本强度怎么样？",
    ]
    if include_specs:
        lines.append("配置：R7 5700X / 64GB DDR4 / RTX 3060 Ti")
    return "\n".join(lines)


def build_dynamic_copy(clip: dict[str, Any], total_kills: int, map_zh: str) -> str:
    nation_short = NATION_ZH.get(clip["nation"], (clip["nation"], clip["nation"], clip["nation"]))[0]
    br = str(clip["br"])
    nuke_num = clip.get("nuke_num")
    veh = str(clip.get("vehicle_focus") or "").strip()
    if nuke_num is not None:
        lead = f"第{nuke_num}颗核弹到手！"
        mid = f"{nation_short}{br} {veh or map_zh} 打出{total_kills}杀"
        return f"{lead}{mid}，欢迎来看看～ #战争雷霆# #核弹#"
    if "起核" in to_simplified(str(clip.get("extra_note") or "")):
        return f"{nation_short}{br} {map_zh}{total_kills}杀成功起核，可惜时间差了一点… #战争雷霆# #陆战历史#"
    return f"发一把{nation_short}{br} {map_zh}{total_kills}杀完整实况，觉得不错求个三连～ #战争雷霆# #陆战历史#"


def suggest_collection(clip: dict[str, Any]) -> str:
    if clip.get("nuke_num") is not None:
        return "核弹"
    return NATION_ZH.get(clip["nation"], (clip["nation"], clip["nation"], clip["nation"]))[2]


def build_bili_chapters(spawns: list[list[Any]]) -> list[dict[str, Any]]:
    """Build structured chapter items for Bilibili's native '章节管理' (progress-bar chapters)."""
    counts: dict[str, int] = {}
    chapters: list[dict[str, Any]] = []
    for item in spawns:
        raw_ts, veh, kills = str(item[0]), str(item[1]).strip(), item[2]
        ts = pad_ts(raw_ts)
        sec = ts_to_sec(raw_ts)
        opts = item[3] if len(item) > 3 and isinstance(item[3], dict) else {}
        if kills is None:
            label = f"{veh} 核弹机"
        else:
            if opts.get("no_ordinal"):
                prefix = ""
            else:
                counts[veh] = counts.get(veh, 0) + 1
                n = counts[veh]
                prefix = "" if n == 1 else f"第{n}次出动 "
            label = f"{prefix}{veh}（{int(kills)}杀）"
        chapters.append({"start_sec": sec, "time": ts, "title": label})
    return chapters


def format_chapters_text(chapters: list[dict[str, Any]]) -> str:
    """Format chapters as newline-delimited 'MM:SS Title' lines for Bilibili's 章节文本编辑器."""
    return "\n".join(f"{c['time']} {c['title']}" for c in chapters)


def allocate_bili_slots(
    count: int,
    times_per_day: tuple[str, ...] | None = None,
    weekend_times_per_day: tuple[str, ...] | None = None,
    start_date: str | None = None,
    min_lead_hours: int = 2,
    max_days: int = 15,
) -> list[tuple[str | None, str | None, str]]:
    """
    Allocate Bilibili schedule slots respecting [now + min_lead_hours, now + max_days].
    Supports distinct weekday vs weekend gaming peak slots (UTC+8).
    Items that cannot fit within 15 days are marked DEFERRED_BEYOND_15D with (None, None).
    """
    now = datetime.datetime.now().astimezone()
    earliest = now + datetime.timedelta(hours=min_lead_hours)
    latest = now + datetime.timedelta(days=max_days) - datetime.timedelta(minutes=10)
    wk_times = times_per_day or ("11:45", "18:30")
    we_times = weekend_times_per_day or wk_times

    cur_date = datetime.date.fromisoformat(start_date) if start_date else earliest.date()
    candidates: list[tuple[str, str]] = []
    while cur_date <= latest.date():
        day_times = we_times if cur_date.weekday() >= 5 else wk_times
        for tm in day_times:
            hh, mm = [int(x) for x in tm.split(":")]
            dt_obj = datetime.datetime(
                cur_date.year, cur_date.month, cur_date.day, hh, mm, tzinfo=now.tzinfo
            )
            if earliest <= dt_obj <= latest:
                candidates.append((cur_date.isoformat(), f"{hh:02d}:{mm:02d}"))
        cur_date += datetime.timedelta(days=1)

    result: list[tuple[str | None, str | None, str]] = []
    for i in range(count):
        if i < len(candidates):
            sd, st = candidates[i]
            result.append((sd, st, "READY_TO_SCHEDULE"))
        else:
            result.append((None, None, "DEFERRED_BEYOND_15D"))
    return result


def validate_bili_schedule(
    sched_date: str, sched_time: str, min_lead_hours: int = 2, max_days: int = 15
) -> str | None:
    now = datetime.datetime.now().astimezone()
    earliest = now + datetime.timedelta(hours=min_lead_hours)
    latest = now + datetime.timedelta(days=max_days) - datetime.timedelta(minutes=10)
    y, m, d = [int(x) for x in sched_date.split("-")]
    hh, mm = [int(x) for x in sched_time.split(":")]
    dt_obj = datetime.datetime(y, m, d, hh, mm, tzinfo=now.tzinfo)
    if dt_obj < earliest:
        return f"Schedule {sched_date} {sched_time} is earlier than now + {min_lead_hours}h"
    if dt_obj > latest:
        return f"Schedule {sched_date} {sched_time} exceeds Bilibili 15-day window (max {latest.strftime('%Y-%m-%d %H:%M')})"
    return None


def _yaml_str(value: str) -> str:
    return json.dumps(value, ensure_ascii=False)


def export_biliup_yaml(payloads: list[dict[str, Any]], out_yaml: pathlib.Path) -> None:
    """Export READY items in a safe biliup-compatible YAML config (no external PyYAML dep)."""
    now = datetime.datetime.now().astimezone()
    lines = [
        "# Generated by wt-medal-bilibili-uploader/scripts/build_bili_payloads.py",
        "# Note: biliup dtime requires Unix timestamp (seconds) >= now + 4h and <= now + 15d.",
        "lines: []",
        "streamers:",
    ]
    exported = 0
    for p in payloads:
        if p["status"] not in ("READY_TO_SCHEDULE", "READY_IMMEDIATE"):
            continue
        dtime_str = "~"
        if p.get("schedule_date") and p.get("schedule_time"):
            y, m, d = [int(x) for x in p["schedule_date"].split("-")]
            hh, mm = [int(x) for x in p["schedule_time"].split(":")]
            dt_obj = datetime.datetime(y, m, d, hh, mm, tzinfo=now.tzinfo)
            if (dt_obj - now).total_seconds() >= 4 * 3600:
                dtime_str = str(int(dt_obj.timestamp()))
        lines.append(f"  {_yaml_str(p['video_path'])}:")
        lines.append(f"    copyright: {p['copyright']}")
        lines.append(f"    tid: {p['tid']}")
        lines.append(f"    title: {_yaml_str(p['title'])}")
        lines.append(f"    tag: {_yaml_str(','.join(p['tags']))}")
        lines.append(f"    dtime: {dtime_str}")
        lines.append(f"    dynamic: {_yaml_str(p['dynamic'])}")
        lines.append("    desc: |-")
        for dl in p["description"].splitlines():
            lines.append(f"      {dl}")
        exported += 1
    if exported == 0:
        lines.append("  # No READY items to export.")
    out_yaml.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    cfg = get_bili_config()
    work_dir = pathlib.Path(cfg["work_dir"])

    parser = argparse.ArgumentParser(
        description="Build & validate Simplified Chinese Bilibili payloads from verified War Thunder clips."
    )
    parser.add_argument("--verified", default=str(work_dir / "verified_clips_new.json"))
    parser.add_argument("--out", default=str(work_dir / "bili_payloads_new.json"))
    parser.add_argument(
        "--title-style",
        choices=["auto", "hook_nuke", "data_flex", "vehicle_seo", "clean_archive"],
        default="auto",
    )
    parser.add_argument(
        "--schedule-mode",
        choices=["queue_15d", "immediate", "explicit"],
        default="queue_15d",
    )
    parser.add_argument("--start-date", default=None, help="Optional YYYY-MM-DD start date")
    parser.add_argument(
        "--times",
        nargs="+",
        default=None,
        help="Override weekday/all-day schedule times (HH:MM). Defaults to peak preset: weekday 11:45/18:30, weekend 12:00/18:00.",
    )
    parser.add_argument(
        "--weekend-times",
        nargs="+",
        default=None,
        help="Override Sat/Sun schedule times (HH:MM).",
    )
    parser.add_argument(
        "--no-specs",
        action="store_true",
        help="Omit concise PC specs line from description (included by default for YT parity).",
    )
    parser.add_argument("--export-biliup-yaml", action="store_true")
    parser.add_argument("--biliup-out", default=str(work_dir / "biliup_batch.yaml"))
    args = parser.parse_args()

    include_specs = bool(cfg.get("bili_include_specs_default", True)) and not args.no_specs
    wk_times = tuple(args.times) if args.times else tuple(cfg["bili_default_times"])
    if args.weekend_times:
        we_times = tuple(args.weekend_times)
    elif args.times:
        we_times = wk_times
    else:
        we_times = tuple(cfg.get("bili_weekend_times", cfg["bili_default_times"]))

    clips: list[dict[str, Any]] = json.loads(pathlib.Path(args.verified).read_text(encoding="utf-8"))
    bili_history = load_bili_history(work_dir)

    auto_slots: list[tuple[str | None, str | None, str]] = []
    if args.schedule_mode == "queue_15d":
        auto_slots = allocate_bili_slots(
            len(clips),
            times_per_day=wk_times,
            weekend_times_per_day=we_times,
            start_date=args.start_date,
        )

    payloads: list[dict[str, Any]] = []
    seen_titles: set[str] = set()
    errors: list[str] = []

    for pos, clip in enumerate(clips):
        idx = int(clip.get("index", pos + 1))
        fn = clip["filename"]
        vp = clip["video_path"]
        spawns = clip["spawns"]
        nuke_carrier_kills = int(clip.get("nuke_carrier_kills", 0))
        total_kills = sum(int(s[2]) for s in spawns if s[2] is not None) + nuke_carrier_kills
        expected_kills = clip.get("expected_kills", clip.get("medal_kills"))

        map_zh, map_mapped = zh_map_name(str(clip["map"]))
        title, style_used = build_bili_title(clip, total_kills, map_zh, style=args.title_style)
        chapters = build_bili_chapters(spawns)
        chapters_eligible = 2 <= len(chapters) <= 10
        chapters_text = format_chapters_text(chapters) if chapters_eligible else ""
        description = build_bili_description(
            clip, total_kills, map_zh, include_specs=include_specs
        )
        tags = build_bili_tags(clip, total_kills, map_zh)
        dynamic = to_simplified(str(clip.get("bili_dynamic") or build_dynamic_copy(clip, total_kills, map_zh)))
        collection = to_simplified(str(clip.get("bili_collection") or suggest_collection(clip)))

        clip_errs: list[str] = []
        clip_warns: list[str] = []

        if args.schedule_mode == "immediate":
            sched_date, sched_time, status = None, None, "READY_IMMEDIATE"
        elif args.schedule_mode == "explicit":
            sched_date = clip.get("bili_schedule_date")
            sched_time = clip.get("bili_schedule_time")
            if not (sched_date and sched_time):
                clip_errs.append("Missing bili_schedule_date / bili_schedule_time for explicit mode")
                status = "HOLD_VALIDATION_ERROR"
            else:
                sched_err = validate_bili_schedule(sched_date, sched_time)
                if sched_err:
                    clip_errs.append(sched_err)
                    status = "HOLD_VALIDATION_ERROR"
                else:
                    status = "READY_TO_SCHEDULE"
        else:
            sched_date, sched_time, status = auto_slots[pos]

        # Validations
        if not os.path.exists(vp):
            clip_errs.append(f"Missing video file: {vp}")
        if fn in bili_history:
            clip_errs.append(f"Already in bilibili_history.json: {fn}")
        if len(title) > 80:
            clip_errs.append(f"Title exceeds 80 chars ({len(title)}): {title!r}")
        elif len(title) > 30:
            clip_warns.append(f"Title length {len(title)} > 30 chars (mobile card may truncate tail)")
        if title in seen_titles:
            clip_errs.append(f"Duplicate title in batch: {title!r}")
        seen_titles.add(title)

        if any(g in title or g in description for g in DISALLOWED_GLYPHS):
            clip_errs.append("Disallowed War Thunder glyph in title/description")
        if any(re.search(pat, title + "\n" + description, re.I) for pat in DISALLOWED_LINK_PATTERNS):
            clip_errs.append("External link (Discord/YouTube/Telegram) disallowed in Bilibili copy")
        if len(tags) == 0 or len(tags) > 10:
            clip_errs.append(f"Tag count must be 1..10 (got {len(tags)})")
        if len(",".join(tags)) > 200:
            clip_errs.append(f"Tags total length > 200 chars ({len(','.join(tags))})")
        if len(description) > 2000:
            clip_errs.append(f"Description exceeds 2000 chars ({len(description)})")
        elif len(description) > 250:
            clip_warns.append(
                f"Description length {len(description)} > 250 chars (OK on web UI, may exceed OpenAPI limit)"
            )
        if not chapters or chapters[0]["time"] != "00:00":
            clip_errs.append("First spawn timestamp must start with '00:00'")
        ts_secs = [ts_to_sec(str(s[0])) for s in spawns]
        if ts_secs != sorted(ts_secs) or len(set(ts_secs)) != len(ts_secs):
            clip_errs.append(f"Non-monotonic or duplicate timestamps: {spawns}")
        if len(chapters) > 10:
            clip_errs.append(f"Chapter count {len(chapters)} exceeds Bilibili 章节管理 limit (max 10)")
        elif len(chapters) < 2:
            clip_warns.append("Only 1 spawn (single-vehicle non-nuke); Bilibili 章节管理 requires 2-10 chapters (will skip)")
        else:
            for ci, ch in enumerate(chapters):
                wlen = bili_chapter_weighted_len(ch["title"])
                if wlen > 16:
                    clip_errs.append(
                        f"Chapter #{ci+1} title exceeds Bilibili 16-char weighted limit ({wlen}): {ch['title']!r}"
                    )
                if has_surrogate_emoji(ch["title"]):
                    clip_errs.append(f"Chapter #{ci+1} contains disallowed emoji/special char: {ch['title']!r}")
                if ci + 1 < len(chapters) and (chapters[ci + 1]["start_sec"] - ch["start_sec"]) < 5:
                    clip_errs.append(
                        f"Chapter #{ci+1}->{ci+2} interval < 5s ({ch['time']} -> {chapters[ci+1]['time']})"
                    )
        if expected_kills is not None and total_kills != int(expected_kills) and not clip.get("kill_override_reason"):
            clip_errs.append(f"Kill mismatch: verified={total_kills} != expected={expected_kills}")

        if not map_mapped:
            clip_warns.append(f"Unmapped map name kept as English: {clip['map']!r} (add to MAP_ZH)")
        if any(w in title for w in CLICKBAIT_WARN_WORDS):
            clip_warns.append("Title contains clickbait/restricted word")
        if _CC_TW2SP is None:
            clip_warns.append("opencc not installed; custom Traditional Chinese notes won't auto-convert")
        if status == "DEFERRED_BEYOND_15D":
            clip_warns.append("Exceeds Bilibili 15-day schedule window; kept in rolling queue")

        if clip_errs:
            status = "HOLD_VALIDATION_ERROR"
            errors.extend(f"#{idx:02d} ({fn}): {e}" for e in clip_errs)

        payloads.append(
            {
                "index": idx,
                "filename": fn,
                "video_path": vp,
                "title": title,
                "title_len": len(title),
                "title_front18": title[:18],
                "title_style": style_used,
                "description": description,
                "description_len": len(description),
                "chapters": chapters,
                "chapters_eligible": chapters_eligible,
                "chapters_text": chapters_text,
                "chapters_note": (
                    "Sync via bili_uploader_bot.py chapters (创作中心->视频管理->更多->章节管理->章节文本编辑器; "
                    "works for both 已发布 and 定时发布; requires 2-10 chapters, <=16 weighted chars, >=5s gap)"
                ),
                "tags": tags,
                "dynamic": dynamic,
                "collection": collection,
                "copyright": 1,  # 1 = 自制 (Original)
                "no_reprint": 1,
                "partition_name": cfg["bili_partition_name"],
                "tid": int(cfg["bili_partition_tid"]),
                "schedule_date": sched_date,
                "schedule_time": sched_time,
                "nation": clip["nation"],
                "nation_zh": NATION_ZH.get(clip["nation"], (clip["nation"], clip["nation"], clip["nation"]))[2],
                "max_br": clip["br"],
                "map_en": clip["map"],
                "map_zh": map_zh,
                "verified_kills": total_kills,
                "nuke_num": clip.get("nuke_num"),
                "cover_16x9": clip.get("bili_cover_16x9"),
                "cover_4x3": clip.get("bili_cover_4x3"),
                "warnings": clip_warns,
                "status": status,
            }
        )

    out_path = pathlib.Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(payloads, ensure_ascii=False, indent=2), encoding="utf-8")

    if args.export_biliup_yaml:
        yaml_out = pathlib.Path(args.biliup_out)
        export_biliup_yaml(payloads, yaml_out)
        print(f"Exported biliup YAML -> {yaml_out}")

    print(
        f"Wrote {len(payloads)} Bilibili payloads -> {out_path} "
        f"(errors={len(errors)}, opencc={'ON' if _CC_TW2SP else 'OFF'})"
    )
    for p in payloads:
        sched = f"{p['schedule_date']} {p['schedule_time']}" if p["schedule_date"] else p["status"]
        warn_s = f" | WARN={len(p['warnings'])}" if p["warnings"] else ""
        print(
            f"  #{p['index']:02d} [{p['status']}] [{sched}] ({p['title_len']:2d}c/{p['title_style']}) "
            f"{p['title']}{warn_s}"
        )
        print(f"       前18字: {p['title_front18']} | 标签({len(p['tags'])}): {','.join(p['tags'])}")
        for w in p["warnings"]:
            print(f"       ! {w}")

    if errors:
        print("\nVALIDATION ERRORS:")
        for err in errors:
            print("  -", err)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
