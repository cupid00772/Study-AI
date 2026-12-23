"""On-demand surgical War Thunder frame & strip inspector (portable, zero hardcoded paths)."""

from __future__ import annotations

import argparse
import pathlib
import re
import shutil
import subprocess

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


def main() -> None:
    cfg = get_config()
    default_temp = pathlib.Path(cfg["work_dir"]) / "inspect_frames"

    parser = argparse.ArgumentParser(description="Fast frame & transition strip extractor")
    parser.add_argument("--video", required=True, help="Path to MP4 video")
    parser.add_argument("--out-dir", default=None, help="Output directory")
    parser.add_argument("--fast-frame", type=int, default=None, help="Extract single 1920x1080 PNG at second T")
    parser.add_argument("--fast-strip", nargs=2, type=int, metavar=("START", "END"), help="Build 1s strip [START, END]")
    args = parser.parse_args()

    vp = pathlib.Path(args.video)
    out_dir = (
        pathlib.Path(args.out_dir)
        if args.out_dir
        else default_temp / re.sub(r"[^A-Za-z0-9_-]+", "_", vp.stem)
    )
    out_dir.mkdir(parents=True, exist_ok=True)

    if args.fast_frame is not None:
        sec = max(0, args.fast_frame)
        dest = out_dir / f"fast_t{sec:04d}.png"
        pre = max(0, sec - 3)
        post = sec - pre
        subprocess.run(
            [
                "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
                "-ss", str(pre), "-i", str(vp), "-ss", str(post),
                "-frames:v", "1", str(dest),
            ],
            check=True,
        )
        print(f"Fast frame saved: {dest}")
        return

    if args.fast_strip:
        start, end = max(0, args.fast_strip[0]), max(0, args.fast_strip[1])
        tmp_dir = out_dir / f"_tmp_strip_{start}_{end}"
        tmp_dir.mkdir(parents=True, exist_ok=True)
        dur = end - start + 1
        subprocess.run(
            [
                "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
                "-ss", str(start), "-i", str(vp), "-t", str(dur),
                "-vf", "fps=1:round=down", "-q:v", "3",
                str(tmp_dir / "s_%04d.jpg"),
            ],
            check=True,
        )
        s_files = sorted(tmp_dir.glob("s_*.jpg"))
        font = get_font(16)
        cols = min(4, max(1, len(s_files)))
        rows = (len(s_files) + cols - 1) // cols
        tile_w, tile_h = 480, 270 + 280
        canvas = Image.new("RGB", (cols * tile_w, rows * tile_h), (18, 18, 22))
        draw = ImageDraw.Draw(canvas)
        for pos, fp in enumerate(s_files):
            sec = start + pos
            r, c = divmod(pos, cols)
            x0, y0 = c * tile_w, r * tile_h
            with Image.open(fp) as im:
                top = im.resize((480, 270), Image.Resampling.BILINEAR)
                hud = im.crop((0, 800, 420, 1080))
            canvas.paste(top, (x0, y0))
            canvas.paste(hud, (x0, y0 + 270))
            draw.rectangle((x0 + 2, y0 + 2, x0 + 160, y0 + 24), fill=(0, 0, 0))
            draw.text((x0 + 6, y0 + 4), f"{fmt_ts(sec)} (t={sec}s)", fill=(255, 230, 80), font=font)
        sp = out_dir / f"fast_strip_{start}_{end}.png"
        canvas.save(sp)
        shutil.rmtree(tmp_dir, ignore_errors=True)
        print(f"Fast strip saved: {sp}")
        return

    parser.print_help()


if __name__ == "__main__":
    main()

