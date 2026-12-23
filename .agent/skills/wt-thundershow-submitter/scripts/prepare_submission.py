"""Prepare, validate, stage, and track War Thunder Thunder Show (.wrpl) email submissions."""

from __future__ import annotations

import argparse
import datetime
import email.message
import hashlib
import json
import os
import pathlib
import re
import shutil
import sys
from typing import Any

SKILL_DIR = pathlib.Path(__file__).resolve().parent.parent
DEFAULT_PROFILE = SKILL_DIR / "submitter_profile.json"
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
TS_RE = re.compile(r"^\d{1,2}:\d{2}(?:\s*-\s*\d{1,2}:\d{2})?$")
SLUG_RE = re.compile(r"[^a-zA-Z0-9_-]+")


def load_json(path: pathlib.Path, default: Any = None) -> Any:
    if not path.exists():
        return default
    return json.loads(path.read_text(encoding="utf-8-sig"))


def save_json_atomic(path: pathlib.Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    os.replace(tmp, path)


def sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def parse_wrpl_header_strings(path: pathlib.Path) -> dict[str, str]:
    """Extract readable map/mission hints from the first 512 bytes of a .wrpl file."""
    data = path.read_bytes()[:512]
    tokens = [s.decode("ascii", "ignore") for s in re.findall(rb"[ -~]{4,}", data)]
    info: dict[str, str] = {"map_bin": "", "mission_blk": "", "mission_name": ""}
    for t in tokens:
        if t.startswith("levels/") and not info["map_bin"]:
            info["map_bin"] = t
        elif t.startswith("gamedata/missions/") and not info["mission_blk"]:
            info["mission_blk"] = t
        elif not info["mission_name"] and t != info["map_bin"] and t != info["mission_blk"]:
            if not t.startswith(("levels/", "gamedata/")):
                info["mission_name"] = t
    return info


def slugify(text: str, max_len: int = 42) -> str:
    s = SLUG_RE.sub("_", text.strip()).strip("_-").lower()
    if not s:
        s = "thundershow_clip"
    return s[:max_len].strip("_-")


def validate_profile(profile: dict[str, Any]) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []

    nick = str(profile.get("in_game_nickname", "")).strip()
    if not nick or nick == "FILL_ME_IN":
        errors.append("in_game_nickname 尚未填寫（請編輯 submitter_profile.json）")

    reg_email = str(profile.get("account_registered_email", "")).strip()
    if not reg_email or reg_email == "FILL_ME_IN":
        errors.append("account_registered_email 尚未填寫（請編輯 submitter_profile.json）")
    elif not EMAIL_RE.match(reg_email):
        errors.append(f"account_registered_email 格式無效：{reg_email!r}")

    sender_email = str(profile.get("sender_email", "")).strip()
    if not sender_email or sender_email == "FILL_ME_IN":
        warnings.append("sender_email 尚未填寫（建議補上實際寄信信箱；若與註冊信箱相同請填一樣）")
    elif not EMAIL_RE.match(sender_email):
        errors.append(f"sender_email 格式無效：{sender_email!r}")

    to_email = str(profile.get("to_email", "")).strip()
    if to_email != "thundershow@gaijin.team":
        warnings.append(f"to_email 目前為 {to_email!r}，與官方信箱 'thundershow@gaijin.team' 不同")

    replays_dir = pathlib.Path(str(profile.get("wt_replays_dir", "")))
    if not replays_dir.exists():
        errors.append(f"wt_replays_dir 不存在：{replays_dir}")

    return errors, warnings


def load_history(history_path: pathlib.Path) -> dict[str, Any]:
    data = load_json(history_path, default={"submissions": []})
    if not isinstance(data, dict):
        return {"submissions": []}
    data.setdefault("submissions", [])
    return data


def is_submitted(history: dict[str, Any], filename: str, digest: str | None = None) -> dict[str, Any] | None:
    for item in history.get("submissions", []):
        if item.get("original_filename") == filename:
            return item
        if digest and item.get("sha256") == digest:
            return item
    return None


def cmd_validate_profile(args: argparse.Namespace) -> int:
    profile_path = pathlib.Path(args.profile)
    profile = load_json(profile_path)
    if not isinstance(profile, dict):
        print(f"ERROR: 無法讀取設定檔：{profile_path}")
        return 1
    errors, warnings = validate_profile(profile)
    print(f"Profile: {profile_path}")
    for w in warnings:
        print(f"  [WARN] {w}")
    for e in errors:
        print(f"  [MISS] {e}")
    if not errors and not warnings:
        print("  [OK] 所有必填與建議欄位皆已完整填寫。")
    elif not errors:
        print("  [OK] 必填欄位皆已填妥（仍有建議欄位待確認）。")
    return 1 if errors else 0


def cmd_list(args: argparse.Namespace) -> int:
    profile = load_json(pathlib.Path(args.profile))
    replays_dir = pathlib.Path(profile["wt_replays_dir"])
    history = load_history(pathlib.Path(profile["history_file"]))
    if not replays_dir.exists():
        print(f"ERROR: Replays 目錄不存在：{replays_dir}")
        return 1

    files = sorted(replays_dir.glob("*.wrpl"), key=lambda p: p.stat().st_mtime, reverse=True)
    if args.date:
        files = [p for p in files if args.date in p.name]
    if args.filter:
        q = args.filter.lower()
        filtered = []
        for p in files:
            hdr = parse_wrpl_header_strings(p)
            hay = f"{p.name} {hdr['map_bin']} {hdr['mission_name']}".lower()
            if q in hay:
                filtered.append(p)
        files = filtered

    shown = files[: args.limit]
    print(f"Replays dir: {replays_dir} | matched={len(files)} | showing={len(shown)}")
    for i, p in enumerate(shown, start=1):
        hdr = parse_wrpl_header_strings(p)
        mtime = datetime.datetime.fromtimestamp(p.stat().st_mtime).strftime("%Y-%m-%d %H:%M")
        mb = p.stat().st_size / (1024 * 1024)
        sub = is_submitted(history, p.name)
        tag = "[SUBMITTED]" if sub else "[NEW]"
        map_label = hdr["mission_name"] or hdr["map_bin"] or "unknown"
        print(f"{i:02d}. {tag:<11} {p.name} | {mb:5.2f} MB | {mtime} | {map_label}")
    return 0


def cmd_prepare(args: argparse.Namespace) -> int:
    profile_path = pathlib.Path(args.profile)
    profile = load_json(profile_path)
    errors, warnings = validate_profile(profile)
    for w in warnings:
        print(f"[WARN] {w}")
    if errors:
        print("Profile 驗證未通過，請先補齊 submitter_profile.json：")
        for e in errors:
            print(f"  - {e}")
        return 2

    replays_dir = pathlib.Path(profile["wt_replays_dir"])
    replay_path = pathlib.Path(args.replay)
    if not replay_path.is_absolute():
        replay_path = replays_dir / args.replay
    if not replay_path.exists():
        print(f"ERROR: 找不到重播檔：{replay_path}")
        return 1
    if replay_path.suffix.lower() != ".wrpl":
        print(f"ERROR: Thunder Show 官方要求附加 .wrpl 重播檔，而非 {replay_path.suffix}")
        return 1

    ts = args.timestamp.strip()
    if not TS_RE.match(ts):
        print(f"ERROR: timestamp 格式須為 MM:SS 或 MM:SS-MM:SS，目前收到：{ts!r}")
        return 1

    digest = sha256_file(replay_path)
    history_path = pathlib.Path(profile["history_file"])
    history = load_history(history_path)
    dup = is_submitted(history, replay_path.name, digest)
    if dup and not args.allow_duplicate:
        print(
            f"ERROR: 此重播已於 {dup.get('submitted_at')} 投稿過（title={dup.get('short_title')}）。"
            "若確定要重寄請加 --allow-duplicate。"
        )
        return 1

    size_mb = replay_path.stat().st_size / (1024 * 1024)
    max_mb = float(profile.get("max_attachment_mb", 20))
    if size_mb > max_mb:
        print(f"ERROR: .wrpl 大小 {size_mb:.2f} MB 超過安全上限 {max_mb:.2f} MB（一般信箱上限約 25 MB）。")
        return 1

    # Warn if War Thunder executable is newer than the replay (potential patch mismatch)
    aces_exe = pathlib.Path(profile.get("wt_install_dir", "")) / "win64" / "aces.exe"
    version_warning = None
    if aces_exe.exists():
        rep_mtime = datetime.datetime.fromtimestamp(replay_path.stat().st_mtime)
        exe_mtime = datetime.datetime.fromtimestamp(aces_exe.stat().st_mtime)
        if exe_mtime > rep_mtime:
            delta_days = (exe_mtime - rep_mtime).days
            if delta_days >= 1:
                version_warning = (
                    f"注意：遊戲主程式更新時間 ({exe_mtime:%Y-%m-%d}) 晚於重播時間 ({rep_mtime:%Y-%m-%d}) "
                    f"約 {delta_days} 天；若跨重大版本更新，請先在遊戲內實測該 .wrpl 可否正常播放！"
                )
                print(f"[WARN] {version_warning}")

    hdr = parse_wrpl_header_strings(replay_path)
    map_label = args.map or hdr["mission_name"] or hdr["map_bin"] or "Unknown Map"
    nick = profile["in_game_nickname"].strip()
    reg_email = profile["account_registered_email"].strip()
    sender_email = str(profile.get("sender_email", "")).strip()
    to_email = profile.get("to_email", "thundershow@gaijin.team").strip()

    slug = slugify(args.rename or f"{args.vehicle}_{args.short_title}")
    staging_dir = pathlib.Path(profile["staging_dir"])
    staging_dir.mkdir(parents=True, exist_ok=True)
    staged_wrpl = staging_dir / f"{slug}.wrpl"

    # Safe copy (never touch original in Replays\)
    shutil.copy2(replay_path, staged_wrpl)
    if sha256_file(staged_wrpl) != digest:
        print("ERROR: 複製後的 .wrpl SHA-256 驗證失敗！")
        return 1

    subject = profile.get(
        "email_subject_template",
        "Thunder Show Submission - {short_title} ({vehicle} | {in_game_nickname})",
    ).format(
        short_title=args.short_title.strip(),
        vehicle=args.vehicle.strip(),
        in_game_nickname=nick,
        map_name=map_label,
        timestamp=ts,
    )

    body_lines = [
        "Hello Thunder Show team,",
        "",
        "I would like to submit a replay moment for Thunder Show.",
        "",
        f"- In-game nickname: {nick}",
        f"- Registered account email: {reg_email}",
        f"- Replay timestamp: {ts}",
        f"- Vehicle / Map: {args.vehicle.strip()} / {map_label}",
        f"- Short description: {args.description.strip()}",
    ]
    if args.reference_url:
        body_lines.append(f"- Optional preview link (supplementary only): {args.reference_url.strip()}")
    extra_notes = str(profile.get("default_notes", "")).strip()
    if extra_notes:
        body_lines.extend(["", extra_notes])
    body_lines.extend(
        [
            "",
            f"The corresponding .wrpl replay file is attached to this email ({staged_wrpl.name}).",
            "",
            "Thank you for watching and considering my submission!",
            "",
            "Best regards,",
            nick,
        ]
    )
    body = "\n".join(body_lines) + "\n"

    # 1. Plain text draft for easy copy-paste
    txt_path = staging_dir / f"{slug}_email.txt"
    txt_content = (
        f"To: {to_email}\n"
        f"Subject: {subject}\n"
        f"Attachment: {staged_wrpl} ({size_mb:.2f} MB)\n"
        f"{'-' * 60}\n"
        f"{body}"
    )
    txt_path.write_text(txt_content, encoding="utf-8")

    # 2. Ready-to-open .eml draft with .wrpl attached (X-Unsent: 1)
    eml_path = staging_dir / f"{slug}.eml"
    msg = email.message.EmailMessage()
    msg["To"] = to_email
    if sender_email and EMAIL_RE.match(sender_email):
        msg["From"] = sender_email
    msg["Subject"] = subject
    msg["X-Unsent"] = "1"
    msg.set_content(body, subtype="plain", charset="utf-8")
    msg.add_attachment(
        staged_wrpl.read_bytes(),
        maintype="application",
        subtype="octet-stream",
        filename=staged_wrpl.name,
    )
    eml_path.write_bytes(bytes(msg))

    # 3. Manifest for Quality Gate & mark-sent
    manifest_path = staging_dir / f"{slug}_manifest.json"
    manifest = {
        "slug": slug,
        "status": "READY_TO_SEND",
        "original_filename": replay_path.name,
        "original_path": str(replay_path),
        "staged_wrpl": str(staged_wrpl),
        "sha256": digest,
        "size_mb": round(size_mb, 3),
        "to_email": to_email,
        "subject": subject,
        "in_game_nickname": nick,
        "account_registered_email": reg_email,
        "timestamp": ts,
        "vehicle": args.vehicle.strip(),
        "map_name": map_label,
        "short_title": args.short_title.strip(),
        "description": args.description.strip(),
        "reference_url": args.reference_url or "",
        "email_txt": str(txt_path),
        "email_eml": str(eml_path),
        "version_warning": version_warning,
        "prepared_at": datetime.datetime.now().astimezone().isoformat(),
    }
    save_json_atomic(manifest_path, manifest)

    print(f"[OK] Prepared Thunder Show submission: {slug}")
    print(f"  Staged .wrpl : {staged_wrpl} ({size_mb:.2f} MB, SHA-256 verified)")
    print(f"  Email TXT    : {txt_path}")
    print(f"  Email EML    : {eml_path}")
    print(f"  Manifest     : {manifest_path}")
    print(f"  To           : {to_email}")
    print(f"  Subject      : {subject}")
    return 0


def cmd_mark_sent(args: argparse.Namespace) -> int:
    profile = load_json(pathlib.Path(args.profile))
    history_path = pathlib.Path(profile["history_file"])
    manifest_path = pathlib.Path(args.manifest)
    manifest = load_json(manifest_path)
    if not isinstance(manifest, dict):
        print(f"ERROR: 無法讀取 manifest：{manifest_path}")
        return 1

    history = load_history(history_path)
    entry = {
        "slug": manifest["slug"],
        "original_filename": manifest["original_filename"],
        "staged_wrpl": manifest["staged_wrpl"],
        "sha256": manifest["sha256"],
        "short_title": manifest["short_title"],
        "vehicle": manifest["vehicle"],
        "map_name": manifest["map_name"],
        "timestamp": manifest["timestamp"],
        "subject": manifest["subject"],
        "submitted_at": datetime.datetime.now().astimezone().isoformat(),
        "note": args.note or "",
    }
    history["submissions"].append(entry)
    save_json_atomic(history_path, history)
    manifest["status"] = "SENT"
    manifest["submitted_at"] = entry["submitted_at"]
    save_json_atomic(manifest_path, manifest)
    print(f"[OK] 已登記至投稿歷史：{history_path}（{manifest['original_filename']}）")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="War Thunder Thunder Show (.wrpl) submission helper")
    parser.add_argument("--profile", default=str(DEFAULT_PROFILE))
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_val = sub.add_parser("validate-profile", help="Validate submitter_profile.json")
    p_val.set_defaults(func=cmd_validate_profile)

    p_list = sub.add_parser("list", help="List local .wrpl replays and submission status")
    p_list.add_argument("--date", default=None, help="Filter filename substring e.g. 2026.12.20")
    p_list.add_argument("--filter", default=None, help="Filter filename/map/mission substring")
    p_list.add_argument("--limit", type=int, default=20)
    p_list.set_defaults(func=cmd_list)

    p_prep = sub.add_parser("prepare", help="Copy/rename .wrpl and generate email drafts (.txt & .eml)")
    p_prep.add_argument("--replay", required=True, help="Replay filename in Replays\\ or full path")
    p_prep.add_argument("--timestamp", required=True, help="EXACT timestamp inside the .wrpl replay (MM:SS or MM:SS-MM:SS)")
    p_prep.add_argument("--vehicle", required=True, help="Vehicle name (clean English)")
    p_prep.add_argument("--short-title", required=True, help="Short catchy English title for Subject line")
    p_prep.add_argument("--description", required=True, help="Concise 1-3 sentence English highlight description")
    p_prep.add_argument("--map", default=None, help="Official English map name (auto-reads header if omitted)")
    p_prep.add_argument("--rename", default=None, help="Custom ASCII short filename stem for staged .wrpl")
    p_prep.add_argument("--reference-url", default=None, help="Optional YouTube preview link (never replaces .wrpl)")
    p_prep.add_argument("--allow-duplicate", action="store_true")
    p_prep.set_defaults(func=cmd_prepare)

    p_sent = sub.add_parser("mark-sent", help="Record confirmed sent submission into history")
    p_sent.add_argument("--manifest", required=True)
    p_sent.add_argument("--note", default="")
    p_sent.set_defaults(func=cmd_mark_sent)

    args = parser.parse_args()
    return int(args.func(args))


if __name__ == "__main__":
    sys.exit(main())
