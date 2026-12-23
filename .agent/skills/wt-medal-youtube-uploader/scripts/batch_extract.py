"""Fast two-stage 1080p visual digest extractor for War Thunder Medal clips (~6s/clip via keyframe seeking)."""

from __future__ import annotations

import argparse
import concurrent.futures
import json
import pathlib
import re
import shutil
import subprocess
import time
from typing import Any

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from config_loader import get_config


def fmt_ts(sec: int) -> str:
    return f"{sec // 60}:{sec % 60:02d}"


def get_font(size: int = 16) -> ImageFont.ImageFont:
    for p in (
        r"C:\Windows\Fonts\consolab.ttf",
        r"C:\Windows\Fonts\arialbd.ttf",
        r"C:\Windows\Fonts\segoeui.ttf",
    ):
        if pathlib.Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def safe_slug(filename: str) -> str:
    return re.sub(r"[^A-Za-z0-9_-]+", "_", pathlib.Path(filename).stem)


def probe_duration(video_path: pathlib.Path) -> int:
    res = subprocess.run(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "default=noprint_wrappers=1:nokey=1",
            str(video_path),
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    return max(1, int(float(res.stdout.strip())))


def fast_seek_samples(video_path: pathlib.Path, out_dir: pathlib.Path, sample_secs: list[int]) -> dict[int, pathlib.Path]:
    """Grab specific timestamps in parallel via fast input-seek (reads only keyframes, ~25x faster than full decode)."""
    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    def _grab(sec: int) -> tuple[int, pathlib.Path | None]:
        dest = out_dir / f"s_{sec:04d}.jpg"
        r = subprocess.run(
            [
                "ffmpeg",
                "-y",
                "-hide_banner",
                "-loglevel",
                "error",
                "-noaccurate_seek",
                "-ss",
                str(sec),
                "-i",
                str(video_path),
                "-frames:v",
                "1",
                "-q:v",
                "4",
                str(dest),
            ],
            capture_output=True,
        )
        return sec, (dest if r.returncode == 0 and dest.exists() else None)

    out: dict[int, pathlib.Path] = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        for sec, fp in ex.map(_grab, sample_secs):
            if fp is not None:
                out[sec] = fp
    return out


def extract_window_1fps(video_path: pathlib.Path, out_dir: pathlib.Path, start_sec: int, end_sec: int) -> dict[int, pathlib.Path]:
    """Extract exact 1-fps frames only inside a narrow transition window [start_sec, end_sec]."""
    win_dir = out_dir / f"win_{start_sec}_{end_sec}"
    win_dir.mkdir(parents=True, exist_ok=True)
    dur = max(1, end_sec - start_sec + 1)
    # Fast seek 2s before start, then accurate trim
    pre = max(0, start_sec - 2)
    post = start_sec - pre
    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-hide_banner",
            "-loglevel",
            "error",
            "-ss",
            str(pre),
            "-i",
            str(video_path),
            "-ss",
            str(post),
            "-t",
            str(dur),
            "-vf",
            "fps=1:round=down",
            "-q:v",
            "4",
            str(win_dir / "f_%04d.jpg"),
        ],
        check=True,
    )
    files = sorted(win_dir.glob("f_*.jpg"))
    return {start_sec + i: fp for i, fp in enumerate(files)}


def _scan_one_frame(args: tuple[int, pathlib.Path, int]) -> dict[str, Any]:
    sec, fp, total_dur = args
    with Image.open(fp) as im:
        arr = np.asarray(im, dtype=np.uint8)

    top_bar = arr[4:36, 910:1010]
    red_top = int(((top_bar[:, :, 0] > 130) & (top_bar[:, :, 1] < 60) & (top_bar[:, :, 2] < 60)).sum())

    left_tbl_mean = float(arr[260:600, 100:850].mean())
    right_tbl_mean = float(arr[260:600, 980:1600].mean())
    right_map_mean = float(arr[160:600, 1000:1800].mean())
    br_mean = float(arr[920:1050, 1300:1600].mean())
    whole_mean = float(arr[100:950:8, 100:1820:8].mean())

    # Spawn / Respawn menu: bottom crew bar + "To Battle"/"Cancel" button or tactical map on right
    to_battle = arr[980:1045, 1650:1895]
    tb_green = int(((to_battle[:, :, 1] > 105) & (to_battle[:, :, 0] < 95)).sum())
    tb_red = int(((to_battle[:, :, 0] > 140) & (to_battle[:, :, 1] < 80) & (to_battle[:, :, 2] < 80)).sum())
    crew_bar_dark = float(arr[950:965, 320:1550].mean()) < 45.0
    is_spawn_menu = (sec < total_dur - 10) and (
        tb_green > 650
        or tb_red > 650
        or (red_top > 100 and right_map_mean >= 58.0 and crew_bar_dark and whole_mean > 15.0)
    )

    # Scoreboard (Tab): both team tables visible & uniformly dark-gray translucent overlay (not black fadeout)
    sb_blue_hdr = arr[170:225, 120:900]
    sb_red_hdr = arr[170:225, 960:1780]
    has_blue_hdr = int(((sb_blue_hdr[:, :, 2].astype(np.int16) - sb_blue_hdr[:, :, 0].astype(np.int16)) > 25).sum()) > 200
    has_red_hdr = int(((sb_red_hdr[:, :, 0].astype(np.int16) - sb_red_hdr[:, :, 2].astype(np.int16)) > 25).sum()) > 200
    is_scoreboard = (
        not is_spawn_menu
        and whole_mean > 18.0
        and left_tbl_mean < 72.0
        and right_tbl_mean < 72.0
        and right_map_mean < 68.0
        and br_mean < 72.0
        and (has_blue_hdr or has_red_hdr or red_top > 100)
    )

    eom_red = 0
    if sec >= max(0, total_dur - 40):
        eom = arr[795:885, 520:1400]
        eom_red = int(
            (
                (eom[:, :, 0].astype(np.int16) - eom[:, :, 1].astype(np.int16) > 45)
                & (eom[:, :, 0] > 105)
                & (eom[:, :, 2] < 70)
            ).sum()
        )

    # Active HUD mode detection
    air_thr = arr[370:500, 440:600]
    air_cyan = int(((air_thr[:, :, 1] > 155) & (air_thr[:, :, 2] > 135) & (air_thr[:, :, 0] < 135)).sum())
    # Top-left aircraft speed/THR block [155:270, 35:210]
    air_tl = arr[155:270, 35:210]
    air_tl_white = int(((air_tl[:, :, 0] > 180) & (air_tl[:, :, 1] > 180) & (air_tl[:, :, 2] > 180)).sum())
    gear_box = arr[990:1055, 15:130]
    gear_bright = int(((gear_box[:, :, 0] > 175) & (gear_box[:, :, 1] > 175) & (gear_box[:, :, 2] > 175)).sum())
    sil = arr[865:975:10, 85:205:10].astype(np.float32)

    if is_spawn_menu:
        mode = "spawn_menu"
    elif is_scoreboard:
        mode = "scoreboard"
    elif (air_cyan > 35 or air_tl_white > 160) and gear_bright < 25:
        mode = "air"
    elif gear_bright >= 25 or float(sil.std()) > 22.0:
        mode = "tank"
    else:
        mode = "sight"

    return {
        "sec": sec,
        "is_scoreboard": is_scoreboard,
        "is_spawn_menu": is_spawn_menu,
        "eom_red": eom_red,
        "mode": mode,
        "whole_mean": whole_mean,
    }


def analyze_coarse_samples(
    samples: dict[int, pathlib.Path], total_dur: int
) -> tuple[dict[str, Any], list[tuple[int, int]]]:
    """Analyze coarse samples and identify narrow transition windows needing 1-fps refinement."""
    ordered_secs = sorted(samples.keys())
    tasks = [(s, samples[s], total_dur) for s in ordered_secs]
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
        results = list(ex.map(_scan_one_frame, tasks))

    scoreboard_secs = [r["sec"] for r in results if r["is_scoreboard"]]
    spawn_screen_secs = [r["sec"] for r in results if r["is_spawn_menu"]]
    end_summary_scores = [(r["sec"], r["eom_red"]) for r in results if r["eom_red"] > 3500]

    # Identify transition windows where spawn_menu occurred OR active vehicle mode flipped (tank <-> air)
    raw_windows: list[tuple[int, int]] = []
    last_active_mode: str | None = None
    last_active_sec: int = 0

    for i, r in enumerate(results):
        sec = r["sec"]
        m = r["mode"]
        if m == "spawn_menu":
            next_s = results[i + 1]["sec"] if i + 1 < len(results) else min(total_dur - 1, sec + 10)
            raw_windows.append((max(0, sec), min(total_dur - 1, next_s + 2)))
            continue
        if m in ("tank", "air"):
            if last_active_mode is not None and m != last_active_mode:
                raw_windows.append((max(0, last_active_sec), min(total_dur - 1, sec + 2)))
            last_active_mode = m
            last_active_sec = sec

    # Merge overlapping/nearby windows and cap width to keep strips concise & fast
    merged_windows: list[tuple[int, int]] = []
    for ws, we in sorted(raw_windows):
        if we - ws > 22:
            ws = max(ws, we - 22)
        if merged_windows and ws <= merged_windows[-1][1] + 6:
            merged_windows[-1] = (merged_windows[-1][0], min(merged_windows[-1][0] + 24, max(merged_windows[-1][1], we)))
        else:
            merged_windows.append((ws, we))

    sb_pick = scoreboard_secs[-1] if scoreboard_secs else None
    sp_pick = spawn_screen_secs[0] if spawn_screen_secs else None
    eom_pick = None
    if end_summary_scores:
        end_summary_scores.sort(key=lambda x: x[1], reverse=True)
        eom_pick = end_summary_scores[0][0]

    meta = {
        "duration_sec": total_dur,
        "scoreboard_secs": scoreboard_secs,
        "scoreboard_pick": sb_pick,
        "spawn_screen_secs": spawn_screen_secs,
        "spawn_screen_pick": sp_pick,
        "end_summary_pick": eom_pick,
        "transition_windows": merged_windows[:8],
    }
    return meta, merged_windows[:8]


def build_digest_images(
    entry: dict[str, Any],
    samples: dict[int, pathlib.Path],
    meta: dict[str, Any],
    window_frames: list[tuple[int, int, dict[int, pathlib.Path]]],
    out_prefix: pathlib.Path,
) -> list[pathlib.Path]:
    font_lg = get_font(20)
    font_sm = get_font(14)
    W = 1800
    saved_paths: list[pathlib.Path] = []
    sections_a: list[Image.Image] = []
    dur = meta["duration_sec"]

    tag = f"NEW#{entry.get('batch_index', entry['index']):02d}"
    hdr = Image.new("RGB", (W, 42), (24, 28, 38))
    d = ImageDraw.Draw(hdr)
    d.text(
        (12, 10),
        f"{tag} (#{entry['index']:02d}) | Medal: {entry['raw_title']} | Mode: {entry['mode']} | Dur: {fmt_ts(dur)} | {entry['filename']}",
        fill=(255, 225, 100),
        font=font_lg,
    )
    sections_a.append(hdr)

    # Scoreboard (full map header + top player rows at 1:1 native res)
    sb_sec = meta["scoreboard_pick"]
    if sb_sec is not None and sb_sec in samples:
        with Image.open(samples[sb_sec]) as im:
            map_hdr = im.crop((0, 0, 820, 105))
            tbl = im.crop((10, 210, 1650, 550))
        sec_img = Image.new("RGB", (W, 455), (16, 18, 22))
        sd = ImageDraw.Draw(sec_img)
        sd.text((10, 4), f"SCOREBOARD @ {fmt_ts(sb_sec)} (t={sb_sec}s)", fill=(120, 240, 255), font=font_sm)
        sec_img.paste(map_hdr, (260, 2))
        sec_img.paste(tbl, (10, 108))
        sections_a.append(sec_img)

    # Spawn / Lineup screen (WT 2.61+ top crew BR bar + legacy bottom bar at 1:1 native res)
    sp_sec = meta["spawn_screen_pick"]
    if sp_sec is not None and sp_sec in samples:
        with Image.open(samples[sp_sec]) as im:
            top_bar = im.crop((0, 0, 1780, 185))
            bottom_bar = im.crop((160, 915, 1740, 1080))
        sec_img = Image.new("RGB", (W, 385), (16, 18, 22))
        sd = ImageDraw.Draw(sec_img)
        sd.text((10, 4), f"SPAWN/LINEUP @ {fmt_ts(sp_sec)} (t={sp_sec}s)", fill=(120, 255, 160), font=font_sm)
        sec_img.paste(top_bar, (10, 22))
        sec_img.paste(bottom_bar, (10, 212))
        sections_a.append(sec_img)

    # End-of-Match Summary or Tail Frames
    eom_sec = meta["end_summary_pick"]
    if eom_sec is not None and eom_sec in samples:
        with Image.open(samples[eom_sec]) as im:
            eom_crop = im.crop((380, 740, 1540, 975))
        sec_img = Image.new("RGB", (W, 250), (16, 18, 22))
        sd = ImageDraw.Draw(sec_img)
        sd.text((10, 4), f"END SUMMARY @ {fmt_ts(eom_sec)} (t={eom_sec}s)", fill=(255, 160, 120), font=font_sm)
        sec_img.paste(eom_crop, (240, 10))
        sections_a.append(sec_img)
    else:
        tail_avail = sorted([s for s in samples.keys() if s >= max(0, dur - 20)])[-4:]
        if tail_avail:
            sec_img = Image.new("RGB", (W, 255), (16, 18, 22))
            sd = ImageDraw.Draw(sec_img)
            sd.text((10, 4), "TAIL FRAMES:", fill=(255, 140, 120), font=font_sm)
            for i, s in enumerate(tail_avail):
                with Image.open(samples[s]) as im:
                    thumb = im.resize((430, 242), Image.Resampling.BILINEAR)
                sec_img.paste(thumb, (25 + i * 442, 10))
                sd.rectangle((27 + i * 442, 12, 115 + i * 442, 30), fill=(0, 0, 0))
                sd.text((30 + i * 442, 13), f"{fmt_ts(s)} ({s}s)", fill=(255, 240, 80), font=font_sm)
            sections_a.append(sec_img)

    # 20s Timeline (pick multiples of 20s + last sample)
    tl_secs = sorted([s for s in samples.keys() if s % 20 == 0])
    last_s = max(samples.keys())
    if last_s not in tl_secs:
        tl_secs.append(last_s)
    cols = 6
    tw, th = 300, 169 + 180
    rows = (len(tl_secs) + cols - 1) // cols
    tl_img = Image.new("RGB", (W, rows * th + 22), (12, 12, 15))
    td = ImageDraw.Draw(tl_img)
    td.text((10, 3), "20s TIMELINE (Screen + Bottom-Left HUD)", fill=(200, 200, 255), font=font_sm)
    for idx_s, s in enumerate(tl_secs):
        r, c = divmod(idx_s, cols)
        x0, y0 = c * tw, 22 + r * th
        with Image.open(samples[s]) as im:
            top = im.resize((300, 169), Image.Resampling.BILINEAR)
            hud = im.crop((10, 825, 270, 1075)).resize((200, 180), Image.Resampling.BILINEAR)
        tl_img.paste(top, (x0, y0))
        tl_img.paste(hud, (x0 + 50, y0 + 169))
        td.rectangle((x0 + 2, y0 + 2, x0 + 96, y0 + 20), fill=(0, 0, 0))
        td.text((x0 + 5, y0 + 3), f"{fmt_ts(s)} ({s}s)", fill=(255, 230, 80), font=font_sm)
    sections_a.append(tl_img)

    p_main = out_prefix.with_name(f"{out_prefix.name}.png")
    total_h_a = sum(im.height for im in sections_a)
    canvas_a = Image.new("RGB", (W, total_h_a), (10, 10, 12))
    y = 0
    for im in sections_a:
        canvas_a.paste(im, (0, y))
        y += im.height
    canvas_a.save(p_main, optimize=True)
    saved_paths.append(p_main)

    # Exact 1-fps transition strip sheet
    if window_frames:
        sections_b: list[Image.Image] = [hdr.copy()]
        for ws, we, wmap in window_frames:
            wsecs = sorted(wmap.keys())
            if not wsecs:
                continue
            cols_b = 7
            sw, sh = 256, 144 + 200
            rows_b = (len(wsecs) + cols_b - 1) // cols_b
            tr_img = Image.new("RGB", (W, rows_b * sh + 22), (20, 16, 22))
            trd = ImageDraw.Draw(tr_img)
            trd.text((10, 3), f"TRANSITION WINDOW {fmt_ts(ws)}..{fmt_ts(we)} [1s/frame]", fill=(255, 190, 255), font=font_sm)
            for pos, s in enumerate(wsecs):
                rb, cb = divmod(pos, cols_b)
                x0, y0 = cb * sw, 22 + rb * sh
                with Image.open(wmap[s]) as im:
                    top = im.resize((256, 144), Image.Resampling.BILINEAR)
                    hud = im.crop((10, 835, 266, 1035))
                tr_img.paste(top, (x0, y0))
                tr_img.paste(hud, (x0, y0 + 144))
                trd.rectangle((x0 + 2, y0 + 2, x0 + 102, y0 + 20), fill=(0, 0, 0))
                trd.text((x0 + 5, y0 + 3), f"{fmt_ts(s)} ({s}s)", fill=(255, 230, 80), font=font_sm)
            sections_b.append(tr_img)

        p_trans = out_prefix.with_name(f"{out_prefix.name}_trans.png")
        total_h_b = sum(im.height for im in sections_b)
        canvas_b = Image.new("RGB", (W, total_h_b), (10, 10, 12))
        y = 0
        for im in sections_b:
            canvas_b.paste(im, (0, y))
            y += im.height
        canvas_b.save(p_trans, optimize=True)
        saved_paths.append(p_trans)

    return saved_paths


def main() -> None:
    cfg = get_config()
    work_dir = pathlib.Path(cfg["work_dir"])

    parser = argparse.ArgumentParser(description="Fast two-stage visual digest extractor.")
    parser.add_argument("--manifest", default=str(work_dir / "medal_manifest.json"))
    parser.add_argument("--out-dir", default=str(work_dir / "batch_digests_new"))
    parser.add_argument("--only-new", action="store_true")
    parser.add_argument("--batch-indices", nargs="*", type=int, default=None)
    parser.add_argument("--indices", nargs="*", type=int, default=None)
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()

    digest_dir = pathlib.Path(args.out_dir)
    digest_dir.mkdir(parents=True, exist_ok=True)
    work_frames_dir = work_dir / "work_frames_tmp"

    manifest = json.loads(pathlib.Path(args.manifest).read_text(encoding="utf-8"))
    entries = manifest.get("new_entries", []) if args.only_new else manifest.get("entries", [])
    if args.batch_indices:
        wanted = set(args.batch_indices)
        entries = [e for e in entries if e.get("batch_index") in wanted]
    if args.indices:
        wanted = set(args.indices)
        entries = [e for e in entries if e.get("index") in wanted]

    t0_all = time.time()
    for entry in entries:
        bidx = entry.get("batch_index", entry["index"])
        slug = f"new_{bidx:02d}_{safe_slug(entry['filename'])[-13:]}"
        out_prefix = digest_dir / f"digest_{slug}"
        out_png = digest_dir / f"digest_{slug}.png"
        out_meta = digest_dir / f"{slug}_meta.json"
        if not args.force and out_png.exists() and out_meta.exists():
            print(f"[SKIP] {slug} already extracted.")
            continue

        t0 = time.time()
        vp = pathlib.Path(entry["video_path"])
        dur = probe_duration(vp)

        # Stage 1: Coarse keyframe seek every 10s + dense tail frames
        sample_secs = sorted(
            set(
                list(range(0, dur, 10))
                + [max(0, dur - d) for d in (18, 12, 8, 5, 3, 1)]
            )
        )
        samples = fast_seek_samples(vp, work_frames_dir / "coarse", sample_secs)
        meta, windows = analyze_coarse_samples(samples, dur)

        # Stage 2: Exact 1-fps refinement only inside detected transition windows
        window_frames: list[tuple[int, int, dict[int, pathlib.Path]]] = []
        for ws, we in windows:
            wmap = extract_window_1fps(vp, work_frames_dir / "wins", ws, we)
            window_frames.append((ws, we, wmap))

        meta["batch_index"] = bidx
        meta["index"] = entry["index"]
        meta["raw_title"] = entry["raw_title"]
        meta["filename"] = entry["filename"]
        meta["video_path"] = entry["video_path"]

        saved = build_digest_images(entry, samples, meta, window_frames, out_prefix)
        meta["digest_files"] = [str(p) for p in saved]
        out_meta.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")

        shutil.rmtree(work_frames_dir, ignore_errors=True)
        elapsed = time.time() - t0
        print(
            f"[OK] {slug} ({entry['raw_title']}) | dur={fmt_ts(dur)} | "
            f"sb={meta['scoreboard_pick']} sp={meta['spawn_screen_pick']} eom={meta['end_summary_pick']} "
            f"wins={len(windows)} | {elapsed:.1f}s",
            flush=True,
        )

    print(f"Batch extraction finished ({len(entries)} clips) in {time.time() - t0_all:.1f}s.")


if __name__ == "__main__":
    main()
