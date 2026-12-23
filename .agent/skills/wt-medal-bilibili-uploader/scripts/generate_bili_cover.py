"""Generate 16:9 (1920x1080) and 4:3 (1200x900) center-safe Bilibili cover drafts."""

from __future__ import annotations

import argparse
import pathlib
import subprocess
import tempfile
from PIL import Image, ImageDraw, ImageEnhance, ImageFont


def pick_cjk_font(size: int, lang: str = "zh-cn") -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    if lang == "zh-tw":
        candidates = (
            r"C:\Windows\Fonts\msjhbd.ttc",  # Microsoft JhengHei Bold (Traditional Chinese)
            r"C:\Windows\Fonts\msyhbd.ttc",
            r"C:\Windows\Fonts\msjh.ttc",
            r"C:\Windows\Fonts\arialbd.ttf",
        )
    else:
        candidates = (
            r"C:\Windows\Fonts\msyhbd.ttc",  # Microsoft YaHei Bold (Simplified Chinese)
            r"C:\Windows\Fonts\simhei.ttf",  # SimHei
            r"C:\Windows\Fonts\msyh.ttc",    # Microsoft YaHei
            r"C:\Windows\Fonts\msjhbd.ttc",  # Microsoft JhengHei Bold (fallback)
            r"C:\Windows\Fonts\arialbd.ttf",
        )
    for fp in candidates:
        if pathlib.Path(fp).exists():
            return ImageFont.truetype(fp, size)
    return ImageFont.load_default()


def extract_frame(video_path: pathlib.Path, timestamp_sec: float, dest: pathlib.Path) -> None:
    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-hide_banner",
            "-loglevel",
            "error",
            "-ss",
            str(timestamp_sec),
            "-i",
            str(video_path),
            "-frames:v",
            "1",
            "-q:v",
            "2",
            str(dest),
        ],
        check=True,
    )


def fit_cover_crop(img: Image.Image, target_w: int, target_h: int) -> Image.Image:
    src_w, src_h = img.size
    target_ratio = target_w / target_h
    src_ratio = src_w / src_h
    if src_ratio > target_ratio:
        new_w = int(src_h * target_ratio)
        left = (src_w - new_w) // 2
        cropped = img.crop((left, 0, left + new_w, src_h))
    else:
        new_h = int(src_w / target_ratio)
        top = (src_h - new_h) // 2
        cropped = img.crop((0, top, src_w, top + new_h))
    return cropped.resize((target_w, target_h), Image.Resampling.LANCZOS)


def draw_text_with_stroke(
    draw: ImageDraw.ImageDraw,
    xy: tuple[float, float],
    text: str,
    font: ImageFont.FreeTypeFont | ImageFont.ImageFont,
    fill: tuple[int, int, int],
    stroke_fill: tuple[int, int, int] = (0, 0, 0),
    stroke_width: int = 6,
    anchor: str = "mm",
) -> None:
    draw.text(
        xy,
        text,
        font=font,
        fill=fill,
        stroke_fill=stroke_fill,
        stroke_width=stroke_width,
        anchor=anchor,
    )


def fit_font_to_width(
    draw: ImageDraw.ImageDraw,
    text: str,
    max_width: float,
    start_size: int,
    min_size: int = 28,
    lang: str = "zh-cn",
) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    size = max(min_size, start_size)
    while size > min_size:
        font = pick_cjk_font(size, lang=lang)
        bbox = draw.textbbox((0, 0), text, font=font)
        if (bbox[2] - bbox[0]) <= max_width:
            return font
        size -= 4
    return pick_cjk_font(min_size, lang=lang)


def render_cover(
    base_img: Image.Image,
    out_path: pathlib.Path,
    size: tuple[int, int],
    kicker: str,
    headline: str,
    subline: str,
    lang: str = "zh-cn",
    max_bytes: int | None = None,
) -> None:
    w, h = size
    canvas = fit_cover_crop(base_img.convert("RGB"), w, h)
    canvas = ImageEnhance.Contrast(canvas).enhance(1.12)
    canvas = ImageEnhance.Color(canvas).enhance(1.10)

    # Subtle bottom gradient scrim so overlaid text stays legible without hiding the vehicle
    overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    scrim_top = int(h * 0.48)
    for y in range(scrim_top, h):
        ratio = (y - scrim_top) / max(1, h - scrim_top)
        alpha = int(195 * (ratio ** 1.35))
        od.line((0, y, w, y), fill=(8, 12, 18, alpha))
    canvas = Image.alpha_composite(canvas.convert("RGBA"), overlay)
    draw = ImageDraw.Draw(canvas)

    # Keep text centered inside the overlapping 4:3 safe zone
    cx = w / 2
    scale = h / 1080.0
    max_text_w = w * 0.88
    if kicker:
        f_k = fit_font_to_width(draw, kicker, w * 0.72, int(58 * scale), min_size=24, lang=lang)
        bbox = draw.textbbox((0, 0), kicker, font=f_k)
        tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
        pad_x, pad_y = int(28 * scale), int(12 * scale)
        ky = int(h * 0.61)
        badge_box = (cx - tw / 2 - pad_x, ky - th / 2 - pad_y, cx + tw / 2 + pad_x, ky + th / 2 + pad_y)
        draw.rounded_rectangle(badge_box, radius=int(14 * scale), fill=(216, 48, 36, 235))
        draw.text((cx, ky), kicker, font=f_k, fill=(255, 255, 255), anchor="mm")

    if headline:
        f_h = fit_font_to_width(draw, headline, max_text_w, int(116 * scale), min_size=36, lang=lang)
        hy = int(h * 0.77)
        draw_text_with_stroke(
            draw,
            (cx, hy),
            headline,
            f_h,
            fill=(255, 224, 68),
            stroke_width=max(4, int(10 * scale)),
        )

    if subline:
        f_s = fit_font_to_width(draw, subline, max_text_w, int(48 * scale), min_size=22, lang=lang)
        sy = int(h * 0.90)
        draw_text_with_stroke(
            draw,
            (cx, sy),
            subline,
            f_s,
            fill=(242, 245, 250),
            stroke_width=max(2, int(5 * scale)),
        )

    out_path.parent.mkdir(parents=True, exist_ok=True)
    rgb = canvas.convert("RGB")
    quality = 92
    while quality >= 70:
        rgb.save(out_path, format="JPEG", quality=quality, optimize=True)
        if not max_bytes or out_path.stat().st_size <= max_bytes:
            break
        quality -= 6


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate 16:9 and 4:3 Bilibili cover drafts.")
    src = parser.add_mutually_exclusive_group(required=True)
    src.add_argument("--video", help="Source MP4 path")
    src.add_argument("--image", help="Existing screenshot PNG/JPG path")
    parser.add_argument("--timestamp", type=float, default=0.0, help="Frame timestamp in seconds (with --video)")
    parser.add_argument("--kicker", default="", help="Top red badge text, e.g. '第416颗核弹'")
    parser.add_argument("--headline", required=True, help="Main short punchy line, e.g. 'T-62M-1 单车11杀'")
    parser.add_argument("--subline", default="", help="Subline, e.g. '苏9.0 · 伊比利亚城堡'")
    parser.add_argument("--out-dir", required=True)
    parser.add_argument("--mode", choices=["bili", "yt", "both"], default="bili")
    parser.add_argument("--lang", choices=["zh-cn", "zh-tw"], default=None)
    args = parser.parse_args()

    out_dir = pathlib.Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    lang_bili = args.lang or "zh-cn"
    lang_yt = args.lang or "zh-tw"

    with tempfile.TemporaryDirectory() as tmp:
        if args.video:
            frame_path = pathlib.Path(tmp) / "frame.jpg"
            extract_frame(pathlib.Path(args.video), args.timestamp, frame_path)
            img = Image.open(frame_path)
        else:
            img = Image.open(pathlib.Path(args.image))

        with img:
            if args.mode in ("bili", "both"):
                p169 = out_dir / "cover_16x9.jpg"
                p43 = out_dir / "cover_4x3.jpg"
                render_cover(img, p169, (1920, 1080), args.kicker, args.headline, args.subline, lang=lang_bili)
                render_cover(img, p43, (1200, 900), args.kicker, args.headline, args.subline, lang=lang_bili)
                print(f"Saved Bili 16:9 -> {p169}")
                print(f"Saved Bili 4:3  -> {p43}")
            if args.mode in ("yt", "both"):
                pyt = out_dir / "thumbnail_16x9.jpg"
                render_cover(
                    img,
                    pyt,
                    (1280, 720),
                    args.kicker,
                    args.headline,
                    args.subline,
                    lang=lang_yt,
                    max_bytes=2 * 1024 * 1024,
                )
                print(f"Saved YT 16:9   -> {pyt} ({pyt.stat().st_size // 1024} KB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
