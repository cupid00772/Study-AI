"""Dynamic, portable path & Bilibili-isolated history resolver for wt-medal-bilibili-uploader."""

from __future__ import annotations

import json
import os
import pathlib
import sys
from typing import Any

SKILL_DIR = pathlib.Path(__file__).resolve().parent.parent
SKILLS_ROOT = SKILL_DIR.parent
REPO_ROOT = SKILLS_ROOT.parent.parent
YT_SCRIPTS_DIR = SKILLS_ROOT / "wt-medal-youtube-uploader" / "scripts"


def _load_base_yt_config() -> dict[str, Any]:
    """Reuse work_dir / edits_dir / chrome_exe discovery from wt-medal-youtube-uploader when present."""
    if YT_SCRIPTS_DIR.exists() and str(YT_SCRIPTS_DIR) not in sys.path:
        sys.path.insert(0, str(YT_SCRIPTS_DIR))
    try:
        import config_loader  # type: ignore

        return dict(config_loader.get_config())
    except Exception:
        legacy_work = pathlib.Path.home() / "Downloads" / "YT_Uploader" / "_temp"
        work_dir = legacy_work if legacy_work.exists() else (REPO_ROOT / "_Temp" / "wt_uploader")
        return {
            "work_dir": str(work_dir),
            "edits_dir": str(pathlib.Path.home() / "Videos" / "Medal" / "Edits"),
            "chrome_exe": "chrome.exe",
        }


def _discover_bili_profile() -> pathlib.Path:
    env_val = os.environ.get("WT_BILI_CHROME_PROFILE")
    if env_val:
        return pathlib.Path(env_val)
    local_app = os.environ.get("LOCALAPPDATA")
    base = pathlib.Path(local_app) if local_app else (pathlib.Path.home() / "AppData" / "Local")
    return base / "Google" / "Chrome" / "BilibiliAutomation"


def get_bili_config() -> dict[str, Any]:
    """Return runtime config isolated from YouTube Studio Chrome profile & history."""
    base = _load_base_yt_config()
    work_dir = pathlib.Path(os.environ.get("WT_BILI_WORK_DIR", base["work_dir"]))
    cfg: dict[str, Any] = {
        "work_dir": str(work_dir),
        "edits_dir": base.get("edits_dir", ""),
        "chrome_exe": os.environ.get("WT_CHROME_EXE", base.get("chrome_exe", "chrome.exe")),
        "bili_chrome_profile": str(_discover_bili_profile()),
        "bili_cdp_port": int(os.environ.get("WT_BILI_CDP_PORT", "9334")),
        "bili_history_file": str(work_dir / "bilibili_history.json"),
        "bili_partition_name": "网络游戏",
        "bili_partition_tid": 65,
        "bili_default_times": ["11:45", "18:30"],
        "bili_weekend_times": ["12:00", "18:00"],
        "bili_include_specs_default": True,
    }
    for cfg_file in (
        work_dir / "wt_bilibili_config.json",
        REPO_ROOT / "_Temp" / "wt_bilibili_config.json",
    ):
        if cfg_file.exists():
            try:
                overrides = json.loads(cfg_file.read_text(encoding="utf-8"))
                if isinstance(overrides, dict):
                    cfg.update({k: v for k, v in overrides.items() if v is not None})
            except Exception:
                pass
    return cfg


def load_bili_history(work_dir: pathlib.Path | None = None) -> dict[str, dict[str, Any]]:
    """Load filename-keyed Bilibili upload history (completely separate from YT upload_history.json)."""
    cfg = get_bili_config()
    hist_p = (work_dir / "bilibili_history.json") if work_dir else pathlib.Path(cfg["bili_history_file"])
    if not hist_p.exists():
        return {}
    try:
        data = json.loads(hist_p.read_text(encoding="utf-8"))
        return dict(data.get("uploaded") or {})
    except Exception:
        return {}


def save_bili_history_entry(
    work_dir: pathlib.Path, filename: str, record: dict[str, Any]
) -> None:
    """Atomically save one Bilibili upload/draft record into bilibili_history.json."""
    work_dir.mkdir(parents=True, exist_ok=True)
    hist_p = work_dir / "bilibili_history.json"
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


def update_bili_stopped_reason(work_dir: pathlib.Path, reason: str | None) -> None:
    work_dir.mkdir(parents=True, exist_ok=True)
    hist_p = work_dir / "bilibili_history.json"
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

