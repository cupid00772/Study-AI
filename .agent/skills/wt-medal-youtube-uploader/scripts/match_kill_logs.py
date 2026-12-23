"""Parse ThunderOverlay counted_kills.log into match segments with per-vehicle kill runs and NUKE totals."""

from __future__ import annotations

import argparse
import json
import pathlib
import re
from typing import Any

from config_loader import get_config


def build_regexes(player_name: str) -> tuple[re.Pattern[str], re.Pattern[str]]:
    esc = re.escape(player_name)
    re_kill = re.compile(
        rf"^\[(\d{{2}}:\d{{2}}:\d{{2}})\]\s+id=(\d+)\s+\(\+(\d+)\)\s+\|\s+.*?{esc}\s+\((.+?)\)\s+(destroyed|shot down|has crashed)\s+(.+)$"
    )
    re_nuke = re.compile(
        rf"^\[(\d{{2}}:\d{{2}}:\d{{2}})\]\s+id=(\d+)\s+\(NUKE\s+\+1,\s+Total:\s+(\d+),\s+Today:\s+(\d+)\)\s+\|\s+.*?{esc}\s+\((.+?)\)\s+used nuclear weapons!"
    )
    return re_kill, re_nuke


def _to_sec(ts: str) -> int:
    h, m, s = [int(x) for x in ts.split(":")]
    return h * 3600 + m * 60 + s


def parse_matches(
    log_path: pathlib.Path,
    player_name: str = "cupid00772",
    min_line: int = 1,
    min_kills: int = 4,
) -> list[dict[str, Any]]:
    """Split counted_kills.log into individual match segments with vehicle runs & nuke numbers."""
    re_kill, re_nuke = build_regexes(player_name)
    lines = log_path.read_text(encoding="utf-8", errors="ignore").splitlines()

    matches: list[dict[str, Any]] = []
    cur_kills: list[dict[str, Any]] = []
    cur_nuke: dict[str, Any] | None = None
    prev_id = -1
    prev_sec: int | None = None
    session_idx = 0

    def flush() -> None:
        nonlocal cur_kills, cur_nuke
        if not cur_kills and not cur_nuke:
            return
        total = sum(e["inc"] for e in cur_kills)
        if total >= min_kills or cur_nuke is not None:
            vehs: list[list[Any]] = []
            for e in cur_kills:
                if not vehs or vehs[-1][0] != e["veh"]:
                    vehs.append([e["veh"], e["inc"], e["ts"]])
                else:
                    vehs[-1][1] += e["inc"]
            all_lines = [e["line"] for e in cur_kills] + ([cur_nuke["line"]] if cur_nuke else [])
            all_ts = [e["ts"] for e in cur_kills] + ([cur_nuke["ts"]] if cur_nuke else [])
            matches.append(
                {
                    "session_idx": session_idx,
                    "line_start": min(all_lines),
                    "line_end": max(all_lines),
                    "ts_start": all_ts[0],
                    "ts_end": all_ts[-1],
                    "total_kills": total,
                    "vehicles": vehs,
                    "nuke_num": cur_nuke["nuke_total"] if cur_nuke else None,
                    "nuke_vehicle": cur_nuke["veh"] if cur_nuke else None,
                    "nuke_ts": cur_nuke["ts"] if cur_nuke else None,
                }
            )
        cur_kills = []
        cur_nuke = None

    for ln_no, ln in enumerate(lines, 1):
        if ln_no < min_line:
            continue
        if ln.startswith("=== NEW SESSION"):
            flush()
            session_idx += 1
            prev_id = -1
            prev_sec = None
            continue
        if ln.startswith("=== NEW MATCH"):
            flush()
            prev_id = -1
            prev_sec = None
            continue

        m_nuke = re_nuke.match(ln)
        if m_nuke:
            ts, dmg_id, total_nuke, today_nuke, veh = (
                m_nuke.group(1),
                int(m_nuke.group(2)),
                int(m_nuke.group(3)),
                int(m_nuke.group(4)),
                m_nuke.group(5),
            )
            sec = _to_sec(ts)
            gap = (sec - prev_sec) if prev_sec is not None else 0
            if gap < -12 * 3600:
                gap += 24 * 3600
            if prev_id != -1 and (dmg_id < prev_id or gap > 240):
                flush()
            cur_nuke = {
                "line": ln_no,
                "ts": ts,
                "id": dmg_id,
                "nuke_total": total_nuke,
                "nuke_today": today_nuke,
                "veh": veh,
            }
            # A dropped nuke immediately concludes the match!
            flush()
            prev_id = dmg_id
            prev_sec = sec
            continue

        m_kill = re_kill.match(ln)
        if not m_kill:
            continue

        ts, dmg_id, inc, veh, _, victim = (
            m_kill.group(1),
            int(m_kill.group(2)),
            int(m_kill.group(3)),
            m_kill.group(4),
            m_kill.group(5),
            m_kill.group(6),
        )
        sec = _to_sec(ts)
        gap = (sec - prev_sec) if prev_sec is not None else 0
        if gap < -12 * 3600:
            gap += 24 * 3600
        if prev_id != -1 and (dmg_id < prev_id or gap > 240):
            flush()
        cur_kills.append({"line": ln_no, "ts": ts, "id": dmg_id, "inc": inc, "veh": veh, "victim": victim})
        prev_id = dmg_id
        prev_sec = sec

    flush()
    return matches


def main() -> None:
    cfg = get_config()
    work_dir = pathlib.Path(cfg["work_dir"])

    parser = argparse.ArgumentParser(description="Parse ThunderOverlay counted_kills.log into match blocks.")
    parser.add_argument("--log", default=cfg["kills_log"])
    parser.add_argument("--player", default=cfg["player_name"])
    parser.add_argument("--tail-matches", type=int, default=80, help="Print the last N matches")
    parser.add_argument("--min-line", type=int, default=28000, help="Start scanning from line number (1 for full log)")
    parser.add_argument("--out", default=str(work_dir / "log_matches_summary.json"))
    args = parser.parse_args()

    log_path = pathlib.Path(args.log)
    if not log_path.exists():
        print(f"WARNING: counted_kills.log not found at {log_path}")
        return

    matches = parse_matches(log_path, player_name=args.player, min_line=args.min_line)
    out_path = pathlib.Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps({"matches": matches}, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"Parsed {len(matches)} matches from {log_path} (L{args.min_line}+) -> {out_path}")
    for m in matches[-args.tail_matches :]:
        v_str = ", ".join(f"{v}:{k}" for v, k, _ in m["vehicles"])
        nuke_str = f" | NUKE#{m['nuke_num']} ({m['nuke_vehicle']} @ {m['nuke_ts']})" if m["nuke_num"] else ""
        print(f"  L{m['line_start']:5d} [{m['ts_start']}..{m['ts_end']}] total={m['total_kills']:2d}{nuke_str} | {v_str}")


if __name__ == "__main__":
    main()
