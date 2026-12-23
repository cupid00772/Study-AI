"""Generate Style B (Malzi Impact) pure-English 1280x720 YouTube thumbnails (< 2 MB).

Features:
- Automatic black letterbox removal (for nuke cutscenes) and optional HUD-free --crop x0 y0 x1 y1
- Impact condensed headline + Bahnschrift DIN variable-font tracked subline
- Soft multi-pass Gaussian drop shadow (no thick solid outline) + directional vignette + S-curve grade
- Left-aligned lockup guaranteed clear of YouTube's bottom-right duration badge
- Signal color: 'gold' for nuke / nuke-spawned matches, 'red' for standard high-kill matches
"""

from __future__ import annotations

import argparse
import pathlib
import subprocess
import tempfile

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

W, H = 1280, 720
IMPACT_FONT = r"C:\Windows\Fonts\impact.ttf"
BAHN_FONT = r"C:\Windows\Fonts\bahnschrift.ttf"

ACCENTS = {
    "red": (255, 86, 66, 255),
    "gold": (255, 196, 72, 255),
}


def load_bahn(size: int, weight: int = 600, width: int = 85) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    if not pathlib.Path(BAHN_FONT).exists():
        return ImageFont.truetype(r"C:\Windows\Fonts\arialbd.ttf", size) if pathlib.Path(r"C:\Windows\Fonts\arialbd.ttf").exists() else ImageFont.load_default()
    f = ImageFont.truetype(BAHN_FONT, size)
    try:
        vals = []
        for a in f.get_variation_axes():
            nm = a["name"].decode()
            if nm == "Weight":
                vals.append(max(a["minimum"], min(a["maximum"], weight)))
            elif nm == "Width":
                vals.append(max(a["minimum"], min(a["maximum"], width)))
            else:
                vals.append(a["default"])
        f.set_variation_by_axes(vals)
    except Exception:
        pass
    return f


def load_impact(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    for fp in (IMPACT_FONT, r"C:\Windows\Fonts\ARIALNB.TTF", r"C:\Windows\Fonts\arialbd.ttf"):
        if pathlib.Path(fp).exists():
            return ImageFont.truetype(fp, size)
    return ImageFont.load_default()


def extract_raw_frame(video_path: pathlib.Path, timestamp_sec: float, dest: pathlib.Path) -> None:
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
            str(dest),
        ],
        check=True,
    )


def auto_strip_letterbox(img: Image.Image, threshold: float = 18.0) -> Image.Image:
    arr = np.asarray(img.convert("RGB"))
    row_means = arr.mean(axis=(1, 2))
    if (row_means > threshold).any():
        top = int(np.argmax(row_means > threshold))
        bot = int(len(row_means) - np.argmax(row_means[::-1] > threshold))
        if top >= 16 or (img.height - bot) >= 16:
            return img.crop((0, top + 2, img.width, max(top + 3, bot - 2)))
    return img


def fit_crop_16x9(img: Image.Image, shift_subject_right: bool = False) -> Image.Image:
    sw, sh = img.size
    target = W / H
    ratio = sw / sh
    if ratio > target:
        nw = int(sh * target)
        left = 0 if shift_subject_right else (sw - nw) // 2
        img = img.crop((left, 0, left + nw, sh))
    else:
        nh = int(sw / target)
        top = (sh - nh) // 2
        img = img.crop((0, top, sw, top + nh))
    return img.resize((W, H), Image.Resampling.LANCZOS)


def draw_tracked(
    draw: ImageDraw.ImageDraw,
    xy: tuple[float, float],
    text: str,
    font: ImageFont.FreeTypeFont | ImageFont.ImageFont,
    fill: tuple[int, int, int, int],
    tracking: float = 0.0,
    anchor: str = "lm",
) -> None:
    widths = [draw.textlength(ch, font=font) for ch in text]
    total_w = sum(widths) + tracking * max(0, len(text) - 1)
    bb = draw.textbbox((0, 0), "Ay", font=font)
    th = bb[3] - bb[1]
    x, y = xy
    cx = x - total_w / 2 if anchor.startswith("m") else (x - total_w if anchor.startswith("r") else x)
    by = y - th / 2 - bb[1] if anchor.endswith("m") else (y - bb[3] if anchor.endswith("b") else y - bb[1])
    for i, ch in enumerate(text):
        draw.text((cx, by), ch, font=font, fill=fill)
        cx += widths[i] + tracking


def soft_shadow_text(
    canvas: Image.Image,
    xy: tuple[float, float],
    text: str,
    font: ImageFont.FreeTypeFont | ImageFont.ImageFont,
    fill: tuple[int, int, int, int],
    tracking: float = 0.0,
    anchor: str = "lm",
    shadow_alpha: int = 210,
    blur: int = 18,
    offset: tuple[int, int] = (0, 8),
) -> Image.Image:
    l1 = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    draw_tracked(ImageDraw.Draw(l1), (xy[0] + offset[0], xy[1] + offset[1]), text, font, (0, 0, 0, shadow_alpha), tracking, anchor)
    l1 = l1.filter(ImageFilter.GaussianBlur(blur))

    l2 = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    draw_tracked(ImageDraw.Draw(l2), (xy[0] + offset[0] // 2, xy[1] + offset[1] // 2), text, font, (0, 0, 0, 145), tracking, anchor)
    l2 = l2.filter(ImageFilter.GaussianBlur(max(2, blur // 3)))

    fg = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    draw_tracked(ImageDraw.Draw(fg), xy, text, font, fill, tracking, anchor)

    out = Image.alpha_composite(canvas, l1)
    out = Image.alpha_composite(out, l2)
    return Image.alpha_composite(out, fg)


def grade_canvas(
    img: Image.Image,
    contrast: float = 1.26,
    sat: float = 1.18,
    warm: float = 0.22,
    vignette: float = 0.52,
    left_scrim: float = 0.72,
) -> Image.Image:
    arr = np.asarray(img.convert("RGB"), dtype=np.float32) / 255.0
    arr = np.clip((arr - 0.5) * contrast + 0.5, 0, 1) ** 1.04
    if warm != 0.0:
        arr[..., 0] = np.clip(arr[..., 0] * (1.0 + warm * 0.08), 0, 1)
        arr[..., 2] = np.clip(arr[..., 2] * (1.0 - warm * 0.07), 0, 1)
    res = Image.fromarray((arr * 255).astype(np.uint8), "RGB")
    res = ImageEnhance.Color(res).enhance(sat).filter(ImageFilter.UnsharpMask(radius=1.2, percent=68, threshold=4))

    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    dist = np.sqrt(((xx - W * 0.62) / (W * 0.65)) ** 2 + ((yy - H * 0.48) / (H * 0.72)) ** 2)
    v = np.clip((dist - 0.55) / 0.85, 0, 1) ** 1.7 * vignette
    ls = np.clip(1.0 - xx / (W * 0.62), 0, 1) ** 1.65 * left_scrim
    a = (np.clip(np.maximum(v, ls), 0, 0.88) * 255).astype(np.uint8)
    ov = np.zeros((H, W, 4), dtype=np.uint8)
    ov[..., 0], ov[..., 1], ov[..., 2], ov[..., 3] = 9, 12, 17, a
    return Image.alpha_composite(res.convert("RGBA"), Image.fromarray(ov, "RGBA"))


def render_style_b(
    src_img: Image.Image,
    out_path: pathlib.Path,
    line1: str,
    line2: str,
    subline: str,
    accent: str = "red",
    crop_box: tuple[int, int, int, int] | None = None,
    shift_right: bool = False,
    contrast: float = 1.26,
    sat: float = 1.18,
    warm: float = 0.22,
) -> pathlib.Path:
    if crop_box:
        base = src_img.convert("RGB").crop(crop_box).resize((W, H), Image.Resampling.LANCZOS)
    else:
        base = fit_crop_16x9(auto_strip_letterbox(src_img.convert("RGB")), shift_subject_right=shift_right)

    sig = ACCENTS[accent]
    c = grade_canvas(base, contrast=contrast, sat=sat, warm=warm)
    ImageDraw.Draw(c).polygon([(68, 194), (130, 194), (118, 202), (68, 202)], fill=sig)

    f1 = load_impact(148)
    f2 = load_impact(148)
    fs = load_bahn(23, weight=600, width=85)

    # Shrink subline gracefully if overly wide
    d_tmp = ImageDraw.Draw(c)
    s_size = 23
    while s_size > 16:
        fs = load_bahn(s_size, weight=600, width=85)
        w_est = sum(d_tmp.textlength(ch, font=fs) for ch in subline) + 2.8 * max(0, len(subline) - 1)
        if w_est <= W * 0.72:
            break
        s_size -= 1

    c = soft_shadow_text(c, (68, 290), line1, f1, (255, 255, 255, 255), tracking=2.0, blur=18, offset=(0, 8))
    c = soft_shadow_text(c, (68, 424), line2, f2, sig, tracking=2.0, blur=18, offset=(0, 8))
    c = soft_shadow_text(c, (72, 526), subline, fs, (242, 244, 248, 240), tracking=2.8, blur=10, offset=(0, 3))

    out_path.parent.mkdir(parents=True, exist_ok=True)
    rgb = c.convert("RGB")
    q = 93
    while q >= 72:
        rgb.save(out_path, "JPEG", quality=q, optimize=True)
        if out_path.stat().st_size < 2 * 1024 * 1024:
            break
        q -= 5
    return out_path


def main() -> int:
    ap = argparse.ArgumentParser(description="Generate Style B (Malzi Impact) pure-English YT cover.")
    src = ap.add_mutually_exclusive_group(required=True)
    src.add_argument("--video")
    src.add_argument("--image")
    ap.add_argument("--timestamp", type=float, default=0.0)
    ap.add_argument("--line1", required=True, help="Top white Impact line, e.g. 'NUKE' or '14'")
    ap.add_argument("--line2", required=True, help="Second colored Impact line, e.g. '#416' or 'KILLS'")
    ap.add_argument("--subline", required=True, help="Bottom tracked DIN subline")
    ap.add_argument("--accent", choices=["red", "gold"], default="red")
    ap.add_argument("--crop", nargs=4, type=int, default=None, metavar=("X0", "Y0", "X1", "Y1"))
    ap.add_argument("--shift-right", action="store_true", help="Shift subject right when auto-cropping wide frames")
    ap.add_argument("--contrast", type=float, default=1.26)
    ap.add_argument("--sat", type=float, default=1.18)
    ap.add_argument("--warm", type=float, default=0.22)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    out_path = pathlib.Path(args.out)
    with tempfile.TemporaryDirectory() as td:
        if args.video:
            fp = pathlib.Path(td) / "frame.png"
            extract_raw_frame(pathlib.Path(args.video), args.timestamp, fp)
            img = Image.open(fp)
        else:
            img = Image.open(pathlib.Path(args.image))
        with img:
            render_style_b(
                img,
                out_path,
                args.line1,
                args.line2,
                args.subline,
                accent=args.accent,
                crop_box=tuple(args.crop) if args.crop else None,
                shift_right=args.shift_right,
                contrast=args.contrast,
                sat=args.sat,
                warm=args.warm,
            )
    print(f"Saved Style B cover -> {out_path} ({out_path.stat().st_size // 1024} KB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
