"""Dynamic, portable path & history resolver for wt-medal-youtube-uploader (no hardcoded user paths)."""

from __future__ import annotations

import json
import os
import pathlib
from typing import Any

SKILL_DIR = pathlib.Path(__file__).resolve().parent.parent
REPO_ROOT = SKILL_DIR.parent.parent.parent


def _discover_medal_db() -> pathlib.Path:
    env_val = os.environ.get("WT_MEDAL_DB")
    if env_val:
        return pathlib.Path(env_val)
    appdata = os.environ.get("APPDATA")
    if appdata:
        medal_dir = pathlib.Path(appdata) / "Medal"
        candidates = sorted(
            medal_dir.glob("medal-*.db"),
            key=lambda p: p.stat().st_size if p.exists() else 0,
            reverse=True,
        )
        if candidates:
            return candidates[0]
    return pathlib.Path.home() / "AppData" / "Roaming" / "Medal" / "medal.db"


def _discover_edits_dir() -> pathlib.Path:
    env_val = os.environ.get("WT_MEDAL_EDITS")
    if env_val:
        return pathlib.Path(env_val)
    for drive in ("E", "D", "F", "C"):
        cand = pathlib.Path(f"{drive}:/Medal/Edits")
        if cand.exists():
            return cand
    return pathlib.Path.home() / "Videos" / "Medal" / "Edits"


def _discover_kills_log() -> pathlib.Path:
    env_val = os.environ.get("WT_KILLS_LOG")
    if env_val:
        return pathlib.Path(env_val)
    for cand in (
        pathlib.Path.home() / "Downloads" / "ThunderOverlay" / "Counter_obs" / "logs" / "counted_kills.log",
        REPO_ROOT.parent / "ThunderOverlay" / "Counter_obs" / "logs" / "counted_kills.log",
    ):
        if cand.exists():
            return cand
    return pathlib.Path.home() / "Downloads" / "ThunderOverlay" / "Counter_obs" / "logs" / "counted_kills.log"


def _discover_work_dir() -> pathlib.Path:
    env_val = os.environ.get("WT_UPLOADER_WORK_DIR")
    if env_val:
        return pathlib.Path(env_val)
    legacy = pathlib.Path.home() / "Downloads" / "YT_Uploader" / "_temp"
    if legacy.exists():
        return legacy
    return REPO_ROOT / "_Temp" / "wt_uploader"


def _discover_chrome_exe() -> pathlib.Path:
    env_val = os.environ.get("WT_CHROME_EXE")
    if env_val:
        return pathlib.Path(env_val)
    for base in (
        os.environ.get("PROGRAMFILES", ""),
        os.environ.get("PROGRAMFILES(X86)", ""),
        os.environ.get("LOCALAPPDATA", ""),
    ):
        if not base:
            continue
        cand = pathlib.Path(base) / "Google" / "Chrome" / "Application" / "chrome.exe"
        if cand.exists():
            return cand
    return pathlib.Path("chrome.exe")


def _discover_chrome_profile() -> pathlib.Path:
    env_val = os.environ.get("WT_CHROME_PROFILE")
    if env_val:
        return pathlib.Path(env_val)
    local_app = os.environ.get("LOCALAPPDATA")
    base = pathlib.Path(local_app) if local_app else (pathlib.Path.home() / "AppData" / "Local")
    return base / "Google" / "Chrome" / "YTStudioAutomation"


def get_config() -> dict[str, Any]:
    """Load runtime config from optional JSON file, env vars, and auto-discovery."""
    work_dir = _discover_work_dir()
    cfg: dict[str, Any] = {
        "medal_db": str(_discover_medal_db()),
        "edits_dir": str(_discover_edits_dir()),
        "kills_log": str(_discover_kills_log()),
        "work_dir": str(work_dir),
        "chrome_exe": str(_discover_chrome_exe()),
        "chrome_profile": str(_discover_chrome_profile()),
        "cdp_port": int(os.environ.get("WT_CDP_PORT", "9333")),
        "player_name": os.environ.get("WT_PLAYER_NAME", "cupid00772"),
    }
    for cfg_file in (work_dir / "wt_uploader_config.json", REPO_ROOT / "_Temp" / "wt_uploader_config.json"):
        if cfg_file.exists():
            try:
                overrides = json.loads(cfg_file.read_text(encoding="utf-8"))
                if isinstance(overrides, dict):
                    cfg.update({k: v for k, v in overrides.items() if v is not None})
            except Exception:
                pass
    return cfg


def load_upload_history(work_dir: pathlib.Path) -> dict[str, dict[str, Any]]:
    """
    Build unified filename-keyed map of all previously uploaded clips,
    automatically importing legacy YT_Uploader progress files (#01-#40) + upload_history.json.
    """
    uploaded: dict[str, dict[str, Any]] = {}

    # 1. Legacy #01 single payload
    p1 = work_dir / "upload_payload.json"
    if p1.exists():
        try:
            d1 = json.loads(p1.read_text(encoding="utf-8"))
            fn1 = pathlib.Path(d1.get("video_path", "")).name
            if fn1:
                uploaded[fn1] = {
                    "filename": fn1,
                    "title": d1.get("title"),
                    "schedule_date": d1.get("schedule_date"),
                    "schedule_time": d1.get("schedule_time"),
                    "playlists": d1.get("playlists", []),
                    "source": "legacy_upload_payload",
                }
        except Exception:
            pass

    # 2. Legacy upload_progress.json + batch_payloads.json
    prog_p = work_dir / "upload_progress.json"
    pay_p = work_dir / "batch_payloads.json"
    if prog_p.exists():
        try:
            prog = json.loads(prog_p.read_text(encoding="utf-8"))
            completed = prog.get("completed", {})
            by_idx: dict[int, dict[str, Any]] = {}
            by_title: dict[str, dict[str, Any]] = {}
            if pay_p.exists():
                for item in json.loads(pay_p.read_text(encoding="utf-8")):
                    if "index" in item:
                        by_idx[int(item["index"])] = item
                    if item.get("title"):
                        by_title[item["title"]] = item
            for k, rec in completed.items():
                fn = rec.get("filename")
                if not fn:
                    meta = (by_idx.get(int(k)) if str(k).isdigit() else None) or by_title.get(rec.get("title", ""))
                    if meta:
                        fn = meta.get("filename") or pathlib.Path(meta.get("video_path", "")).name
                if fn:
                    uploaded[fn] = {
                        **rec,
                        "filename": fn,
                        "source": "legacy_upload_progress",
                    }
        except Exception:
            pass

    # 3. New unified upload_history.json (takes precedence)
    hist_p = work_dir / "upload_history.json"
    if hist_p.exists():
        try:
            hist = json.loads(hist_p.read_text(encoding="utf-8"))
            for fn, rec in (hist.get("uploaded") or {}).items():
                uploaded[fn] = {**rec, "filename": fn}
        except Exception:
            pass

    return uploaded


def save_upload_history_entry(work_dir: pathlib.Path, filename: str, record: dict[str, Any]) -> None:
    """Persist one completed upload record into upload_history.json (atomic write)."""
    work_dir.mkdir(parents=True, exist_ok=True)
    hist_p = work_dir / "upload_history.json"
    data: dict[str, Any] = {"uploaded": {}, "stopped_reason": None}
    if hist_p.exists():
        try:
            data = json.loads(hist_p.read_text(encoding="utf-8"))
        except Exception:
            pass
    data.setdefault("uploaded", {})[filename] = {**record, "filename": filename}
    tmp_p = hist_p.with_suffix(".json.tmp")
    tmp_p.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    os.replace(tmp_p, hist_p)


def update_history_stopped_reason(work_dir: pathlib.Path, reason: str | None) -> None:
    work_dir.mkdir(parents=True, exist_ok=True)
    hist_p = work_dir / "upload_history.json"
    data: dict[str, Any] = {"uploaded": {}, "stopped_reason": None}
    if hist_p.exists():
        try:
            data = json.loads(hist_p.read_text(encoding="utf-8"))
        except Exception:
            pass
    data["stopped_reason"] = reason
    tmp_p = hist_p.with_suffix(".json.tmp")
    tmp_p.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    os.replace(tmp_p, hist_p)
