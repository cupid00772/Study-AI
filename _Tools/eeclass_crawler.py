#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
國立中央大學 eeclass 智慧爬蟲與每日排程同步管家 (NCU eeclass Crawler & Sync Manager)
支援：
1. 中央大學新 ee-class 數位教學系統 (https://ncueeclass.ncu.edu.tw/)
2. 支援 FMC AJAX 模擬登入 (含 checkMultiLogin keep session 自動續訂)
3. 支援「最近事件」、「最新公告（含 ajaxAuth 內文與附件）」、「各科公告」、「真實作業/測驗狀態與附件」完整爬取
4. 自動解析公告中的「原始分數期限 vs 補交期限」與「期中/期末考試日程」，寫入 academic_tracker.json
5. 跨學期動態課程偵測（免硬編碼，並支援 _Tools/.eeclass_courses.json 自訂覆寫）
6. 自動產出結構化同步報告 _Temp/eeclass_sync_report.json（含未整理講義清單）供 AI Skill 讀取
7. 自動檢查即將到期作業與考前 7 天考試，發送 Windows 原生 Toast 桌面通知
"""

import os
import sys
import json
import re
import html as html_lib
import argparse
import subprocess
from datetime import datetime, date, timedelta
from urllib.parse import urljoin

try:
    import requests
except ImportError:
    print("❌ 缺少 requests 模組，請執行 pip install requests")
    sys.exit(1)

# 系統路徑定義（全程動態相對計算，嚴禁寫死絕對路徑）
TOOLS_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(TOOLS_DIR)
TRACKER_FILE = os.path.join(ROOT_DIR, "academic_tracker.json")
TC_DATA_FILE = os.path.join(ROOT_DIR, "task-commander", "src", "data", "defaultTracker.json")
CONFIG_FILE = os.path.join(TOOLS_DIR, ".eeclass_config.json")
COURSE_OVERRIDES_FILE = os.path.join(TOOLS_DIR, ".eeclass_courses.json")
TOAST_SCRIPT = os.path.join(TOOLS_DIR, "send_toast.ps1")
SYNC_REPORT_FILE = os.path.join(ROOT_DIR, "_Temp", "eeclass_sync_report.json")

BASE_URL = "https://ncueeclass.ncu.edu.tw"

# 非課業雜訊過濾規則（行政填表、護照認證、純成績公告等）
ADMIN_NOISE_KEYWORDS = (
    "出國補助", "補助申請", "國際菁英獎", "英語優等獎", "活動紀錄表",
    "英檢證明", "成績單繳交區", "英檢課堂加分", "多益", "問卷調查",
    "滿意度調查", "基本資料", "訪談紀錄", "不計分;不計次", "護照"
)
GRADE_NOTICE_KEYWORDS = (
    "期中考-成績", "期末考-成績", "小考成績", "成績公告", "成績發布", "成績查詢"
)
NOISE_COURSE_IDS = {"30025", "42869"}
NOISE_COURSE_KEYWORDS = ("護照", "導師班")

FALLBACK_COURSE_PALETTE = [
    "#4285F4", "#9B72CF", "#1BA0E2", "#D96570", "#10B981", "#F59E0B", "#06B6D4", "#8B5CF6"
]

MONTH_NAME_MAP = {
    "january": 1, "jan": 1,
    "february": 2, "feb": 2,
    "march": 3, "mar": 3,
    "april": 4, "apr": 4,
    "may": 5,
    "june": 6, "jun": 6,
    "july": 7, "jul": 7,
    "august": 8, "aug": 8,
    "september": 9, "sep": 9, "sept": 9,
    "october": 10, "oct": 10,
    "november": 11, "nov": 11,
    "december": 12, "dec": 12,
}


def to_posix_rel(abs_path):
    if not abs_path:
        return None
    return os.path.relpath(abs_path, ROOT_DIR).replace("\\", "/")


def infer_academic_year(today=None):
    """依日期推算台灣學年度（8 月以後為新學年度）"""
    d = today or date.today()
    roc_year = d.year - 1911
    return str(roc_year if d.month >= 8 else roc_year - 1)


def is_noise_course(course_id=None, course_name=""):
    cid = str(course_id or "")
    cname = str(course_name or "")
    return cid in NOISE_COURSE_IDS or any(k in cname for k in NOISE_COURSE_KEYWORDS)


def is_noise_assignment(course_name, title, course_id=None):
    """判斷是否為非課堂學術作業的行政/護照/成績公告雜訊"""
    title_str = (title or "").strip()
    course_str = (course_name or "").strip()
    if any(kw in title_str for kw in ADMIN_NOISE_KEYWORDS):
        return True
    if any(kw in title_str for kw in GRADE_NOTICE_KEYWORDS):
        return True
    if is_noise_course(course_id, course_str):
        if not any(k in title_str for k in ("作業", "習題", "心得")):
            return True
    return False


# 既知課程增強對照表（選用；新學期新課程將自動動態建立，亦可於 _Tools/.eeclass_courses.json 覆寫）
CANONICAL_COURSE_MAP = {
    "30025": {
        "code": "MT9999B",
        "name": "管院國際學習護照－資管系*",
        "credits": 0,
        "category": "院推護照",
        "instructor": "許文錦",
        "schedule": "自主認證 / 彈性安排",
        "location": "管理學院",
        "color": "#8B5CF6",
        "icon": "Award",
        "description": "中央大學管理學院國際學習護照：EMI英語優等獎與國際菁英獎自主認證（0 學分）。"
    },
    "42869": {
        "code": "IM001G",
        "name": "資訊管理學系導師班",
        "credits": 0,
        "category": "系訂輔導",
        "instructor": "蘇雅惠",
        "schedule": "定期導聚 / 自主安排",
        "location": "資管系所",
        "color": "#06B6D4",
        "icon": "Users",
        "description": "中央大學資訊管理學系導師輔導、職涯諮詢與班級事務聯絡（0 學分）。"
    },
    "42168": {
        "code": "SC0003W",
        "name": "服務學習課程",
        "credits": 0,
        "category": "校共同必修",
        "instructor": "蔡志豐",
        "schedule": "週四 12:00 - 13:00 (四Z) / 週五 12:00 - 13:00 (五Z)",
        "location": "管二館 I1-105",
        "color": "#34A853",
        "icon": "HeartHandshake",
        "description": "中央大學全校共同必修服務學習課程（畢業門檻 0 學分）。"
    },
    "41079": {
        "code": "GS4110*",
        "name": "通識地球物理",
        "credits": 2,
        "category": "通識課程",
        "instructor": "陳洲生",
        "schedule": "週一 13:00 - 15:00 (一56)",
        "location": "通識大樓 O-122",
        "color": "#10B981",
        "icon": "Globe",
        "description": "地球物理原理與校園實地觀測，包含直流電阻率法與暫態電磁法 (TEM) 實習。"
    },
    "41741": {
        "code": "MT2041E",
        "name": "統計學",
        "credits": 3,
        "category": "院訂必修",
        "instructor": "黃子菱",
        "schedule": "週三 09:00 - 12:00 (三234)",
        "location": "志希館 I-204",
        "color": "#1BA0E2",
        "icon": "BarChart3",
        "description": "敘述統計、機率導論、離散與連續隨機變數分配、抽樣分配與區間估計。"
    },
    "41261": {
        "code": "IM2011*",
        "name": "資料與檔案結構",
        "credits": 3,
        "category": "系訂必修",
        "instructor": "蘇坤良",
        "schedule": "週五 09:00 - 12:00 (五234)",
        "location": "管二館 I1-017",
        "color": "#9B72CF",
        "icon": "Binary",
        "description": "資料組織、陣列、鏈結串列、堆疊、佇列、樹、圖形結構與高階搜尋/排序演算法。"
    },
    "41265": {
        "code": "IM2046*",
        "name": "作業系統",
        "credits": 3,
        "category": "系訂必修",
        "instructor": "陳以錚",
        "schedule": "週四 09:00 - 12:00 (四234)",
        "location": "志希館 I-204",
        "color": "#4285F4",
        "icon": "Cpu",
        "description": "深入探討程序管理、CPU 排程、記憶體管理、虛擬記憶體與檔案系統架構。"
    },
    "41725": {
        "code": "MT1011E",
        "name": "經濟學",
        "credits": 3,
        "category": "院訂必修",
        "instructor": "張李治華",
        "schedule": "週一 09:00 - 12:00 (一234)",
        "location": "志希館 I-204",
        "color": "#D96570",
        "icon": "TrendingUp",
        "description": "Mankiw 經濟學原理，涵蓋市場供需、價格彈性、市場福利、租稅無謂損失與國際貿易。"
    },
    "40254": {
        "code": "CC0141*",
        "name": "邏輯與批判思考",
        "credits": 2,
        "category": "核心通識",
        "instructor": "黃崇修",
        "schedule": "週三 14:00 - 16:00 (三67)",
        "location": "文二館 C2-101",
        "color": "#F59E0B",
        "icon": "Brain",
        "description": "邏輯推論形式、論證分析、日常思維謬誤剖析與批判性思考訓練。"
    }
}


def load_course_overrides():
    """合併內建對照表與可選的 _Tools/.eeclass_courses.json 自訂覆寫"""
    merged = dict(CANONICAL_COURSE_MAP)
    if os.path.exists(COURSE_OVERRIDES_FILE):
        try:
            with open(COURSE_OVERRIDES_FILE, "r", encoding="utf-8") as f:
                custom = json.load(f)
            if isinstance(custom, dict):
                for k, v in custom.items():
                    if isinstance(v, dict):
                        merged[str(k)] = {**merged.get(str(k), {}), **v}
        except Exception as e:
            print(f"⚠️ 讀取 .eeclass_courses.json 失敗：{e}")
    return merged


def normalize_course_name(name, course_overrides=None):
    """將含有英文名稱或代碼的科目名稱統一歸一化"""
    if not name:
        return ""
    clean = re.sub(r"\[[A-Z0-9_-]+\]", "", str(name)).strip()
    overrides = course_overrides or CANONICAL_COURSE_MAP
    for _, meta in overrides.items():
        base_name = meta["name"].replace("*", "")
        if base_name and (base_name in clean or clean in base_name):
            return meta["name"]
    # 移除常見英文副標題（例如 "演算法 Algorithms" -> "演算法"）
    zh_only = re.match(r"^([\u4e00-\u9fff0-9（）()－\-、\s]+?)\s+[A-Za-z]", clean)
    if zh_only and len(zh_only.group(1).strip()) >= 2:
        return zh_only.group(1).strip()
    return clean


# ==========================================
# 1. 設定檔與 Tracker 讀寫
# ==========================================

def load_config():
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return {}
    return {}


def save_config(cfg):
    tmp_path = CONFIG_FILE + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        json.dump(cfg, f, ensure_ascii=False, indent=2)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp_path, CONFIG_FILE)


def load_tracker():
    if not os.path.exists(TRACKER_FILE):
        return {
            "version": "1.2.0",
            "last_updated": datetime.now().isoformat() + "Z",
            "academic_year": infer_academic_year(),
            "courses": [],
            "assignments": [],
            "exams": [],
            "deliverables": [],
            "announcements": [],
            "calendar_events": []
        }
    with open(TRACKER_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_tracker(data):
    data["last_updated"] = datetime.now().astimezone().isoformat()
    for p in [TRACKER_FILE, TC_DATA_FILE]:
        try:
            if os.path.exists(os.path.dirname(p)):
                with open(p, "w", encoding="utf-8") as f:
                    json.dump(data, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"⚠️ 寫入 {p} 失敗：{e}")
    print(f"💾 學業追蹤檔案已儲存：{to_posix_rel(TRACKER_FILE)}")


# ==========================================
# 2. 認證登入邏輯 (FMC AJAX & MultiLogin)
# ==========================================

def create_session(cookie=None, account=None, password=None):
    """建立授權 Session，支援 Cookie 或 Portal 帳密模擬登入"""
    s = requests.Session()
    s.headers.update({
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
        "Referer": BASE_URL + "/",
        "X-Requested-With": "XMLHttpRequest"
    })

    # 1. 優先使用指定的 Cookie
    if cookie:
        s.cookies.set("PHPSESSID", cookie, domain="ncueeclass.ncu.edu.tw")
        if verify_login(s):
            print("🔑 使用指定的 PHPSESSID Cookie 驗證成功！")
            return s
        print("⚠️ 提供的 Cookie 已過期或無效。")

    # 2. 次之使用設定檔中的 Cookie
    cfg = load_config()
    saved_cookie = cfg.get("cookie")
    if saved_cookie and saved_cookie != cookie:
        s.cookies.set("PHPSESSID", saved_cookie, domain="ncueeclass.ncu.edu.tw")
        if verify_login(s):
            print("🔑 使用已儲存的 Cookie 登入成功！")
            return s

    # 3. 嘗試使用帳號密碼 FMC 登入
    acc = account or cfg.get("account")
    pwd = password or cfg.get("password")
    if acc and pwd:
        print(f"🔄 正在透過 NCU Portal 帳號 [{acc}] 模擬登入 eeclass...")
        try:
            r_home = s.get(BASE_URL + "/")
            csrf_match = re.search(r"name=['\"]anticsrf['\"]\s+value=['\"]([^'\"]+)['\"]", r_home.text)
            csrf_token = csrf_match.group(1) if csrf_match else ""

            login_data = {
                "_fmSubmit": "yes",
                "formVer": "3.0",
                "formId": "login_form",
                "next": "/dashboard",
                "act": "keep",
                "account": acc,
                "password": pwd,
                "rememberMe": "1",
                "anticsrf": csrf_token
            }
            r_post = s.post(BASE_URL + "/index/login", data=login_data, timeout=12)

            if "checkMultiLogin" in r_post.text:
                login_data["act"] = "keep"
                s.post(BASE_URL + "/index/login", data=login_data, timeout=12)

            if verify_login(s):
                print(f"✅ 帳號 [{acc}] 登入成功！")
                new_cookie = s.cookies.get("PHPSESSID")
                if new_cookie:
                    cfg["cookie"] = new_cookie
                    cfg["account"] = acc
                    cfg["password"] = pwd
                    save_config(cfg)
                return s
            print("❌ 登入失敗：請確認帳號或密碼是否正確，或中央伺服器暫時維護中。")
        except Exception as e:
            print(f"❌ 登入請求異常：{e}")

    return None


def verify_login(session):
    """檢查目前 Session 是否已登入成功"""
    try:
        r = session.get(BASE_URL + "/dashboard", allow_redirects=False, timeout=8)
        return r.status_code == 200 and "/index/login" not in r.url
    except Exception:
        return False


# ==========================================
# 3. HTML 解析、公告內文與日期萃取工具
# ==========================================

def strip_size_suffix(text):
    cleaned = html_lib.unescape(re.sub(r"<[^>]+>", "", str(text or ""))).strip()
    cleaned = re.sub(r"\s*\(\s*[\d.,]+\s*(?:B|KB|MB|GB)\s*\)\s*$", "", cleaned, flags=re.I)
    return cleaned.strip()


def resolve_month_day(month, day, ref_today=None):
    """將 MM/DD 依目前日期推算最合理之 YYYY-MM-DD（處理跨年學期邊界）"""
    today = ref_today or date.today()
    month, day = int(month), int(day)
    if not (1 <= month <= 12 and 1 <= day <= 31):
        return ""
    candidates = []
    for y in (today.year - 1, today.year, today.year + 1):
        try:
            d = date(y, month, day)
            candidates.append((abs((d - today).days), d))
        except ValueError:
            continue
    if not candidates:
        return ""
    candidates.sort(key=lambda x: x[0])
    return candidates[0][1].strftime("%Y-%m-%d")


def parse_due_date(clean_due, ref_today=None):
    full_date_match = re.search(r"(\d{4}[-/]\d{1,2}[-/]\d{1,2})", str(clean_due or ""))
    if full_date_match:
        parts = re.split(r"[-/]", full_date_match.group(1))
        return f"{int(parts[0]):04d}-{int(parts[1]):02d}-{int(parts[2]):02d}"
    short_date_match = re.search(r"(\d{1,2})[-/](\d{1,2})", str(clean_due or ""))
    if short_date_match:
        return resolve_month_day(short_date_match.group(1), short_date_match.group(2), ref_today)
    return ""


def parse_attachments_from_html(page_html):
    """從公告或作業詳情 HTML 抽取 /filedownload/{id} 附件清單"""
    attachments = []
    seen = set()
    for m in re.finditer(r'href=["\'](/filedownload/(\d+))["\'][^>]*>(.*?)</a>', page_html, re.DOTALL):
        href, fid, inner = m.group(1), m.group(2), m.group(3)
        if fid in seen:
            continue
        raw_text = html_lib.unescape(re.sub(r"<[^>]+>", "", inner)).strip()
        filename = strip_size_suffix(raw_text)
        if not filename:
            continue
        seen.add(fid)
        attachments.append({
            "id": fid,
            "url": href,
            "filename": filename,
            "raw_text": raw_text,
        })
    return attachments


def fetch_bulletin_detail(session, data_url):
    """使用附帶 ajaxAuth 的 data-url 取得 eeclass 公告完整內文與附件"""
    if not data_url:
        return {"content": "", "author": "", "date": "", "attachments": []}
    try:
        r = session.get(urljoin(BASE_URL, data_url), timeout=10)
        if r.status_code != 200 or not r.text.strip():
            return {"content": "", "author": "", "date": "", "attachments": []}

        raw_html = r.text
        attachments = parse_attachments_from_html(raw_html)

        # 清除 script/style 後將區塊換行保留
        cleaned = re.sub(r"<script.*?</script>|<style.*?</style>", "", raw_html, flags=re.DOTALL | re.I)
        cleaned = re.sub(r"<(?:br|p|/p|div|/div|li|/li|tr|/tr)\b[^>]*>", "\n", cleaned, flags=re.I)
        cleaned = html_lib.unescape(re.sub(r"<[^>]+>", " ", cleaned))
        lines = [re.sub(r"\s+", " ", line).strip() for line in cleaned.splitlines()]
        lines = [l for l in lines if l]

        author = ""
        pub_date = ""
        body_lines = []
        skip_prefixes = ("公告 | 國立中央大學", "人氣:", "附件:", "關閉")

        for line in lines:
            if not author:
                m_meta = re.search(r"公告日期[:\s]*(\d{4}-\d{2}-\d{2}|\d{2}-\d{2}).*?by\s+([^\s,，]+)", line)
                if m_meta:
                    pub_date = m_meta.group(1)
                    author = m_meta.group(2).strip()
                    continue
            if line.startswith(skip_prefixes):
                continue
            if any(att["raw_text"] == line or att["filename"] == line for att in attachments):
                continue
            body_lines.append(line)

        content = "\n".join(body_lines).strip()
        if len(content) > 1600:
            content = content[:1600].rstrip() + "..."

        return {
            "content": content,
            "author": author,
            "date": pub_date,
            "attachments": attachments,
        }
    except Exception:
        return {"content": "", "author": "", "date": "", "attachments": []}


def extract_chapter_tokens(text):
    """擷取字串中的章節編號集合（例如 '作業(CH21)'、'Chapter_1_教材.md'、'OS-ch08.ppt' -> {'ch21'}）"""
    tokens = set()
    for m in re.finditer(r"(?:ch(?:apter)?[\s._-]*|第\s*)(\d{1,2})", str(text or ""), re.I):
        tokens.add(f"ch{int(m.group(1))}")
    return tokens


def parse_bulletin_deadline_hints(title, content, ref_today=None):
    """從公告內文解析『原始分數期限』與『補交期限』"""
    text = f"{title or ''}\n{content or ''}"
    orig_date = ""
    orig_time = ""
    makeup_date = ""
    makeup_time = ""

    # 原始期限：例如「繳交期限為 12 /13 的晚上23:30」、「期限：12/13 23:30」、「Due: Oct. 17」
    m_orig = re.search(
        r"(?:繳交期限|截止時間|截止日|原始分數期限|期限)(?:為|是|：|:|\s)*(\d{1,2})\s*[/月-]\s*(\d{1,2})(?:日)?(?:[^\d\n]{0,10}?(\d{1,2}:\d{2}))?",
        text,
    )
    if m_orig:
        orig_date = resolve_month_day(m_orig.group(1), m_orig.group(2), ref_today)
        orig_time = m_orig.group(3) or ""

    # 補交期限：例如「補交從 12/13 ... 開放至 12 /16 的晚上21:00」
    m_makeup = re.search(
        r"補交[^\n。]{0,40}?(?:開放至|至|到|~|～)\s*(\d{1,2})\s*[/月-]\s*(\d{1,2})(?:日)?(?:[^\d\n]{0,10}?(\d{1,2}:\d{2}))?",
        text,
    )
    if m_makeup:
        makeup_date = resolve_month_day(m_makeup.group(1), m_makeup.group(2), ref_today)
        makeup_time = m_makeup.group(3) or ""

    pct_match = re.search(r"補交[^\n。]{0,45}?(\d{2,3})\s*%", text)
    makeup_pct = pct_match.group(1) if pct_match else ""

    return {
        "orig_date": orig_date,
        "orig_time": orig_time,
        "makeup_date": makeup_date,
        "makeup_time": makeup_time,
        "makeup_pct": makeup_pct,
    }


def extract_exam_from_bulletin(ann, course_color="#4285F4", ref_today=None):
    """從公告標題與內文辨識期中/期末考日程（精準對齊關鍵字鄰近日期，避免誤抓彈性週日期）"""
    title = ann.get("title") or ""
    content = ann.get("content") or ""
    course = ann.get("course") or ""
    cid = str(ann.get("courseId") or "")
    combined = f"{title}\n{content}"

    if not course or is_noise_course(cid, course):
        return None

    # 排除純成績公告
    if any(k in title for k in ("成績", "複查", "補交作業")) and not re.search(r"(?:期中|期末)考|Final Exam|Midterm Exam", title, re.I):
        return None

    exam_kind = None
    exam_label = None
    if re.search(r"期末考|期末筆試|Final\s+Exam", combined, re.I):
        exam_kind = "final"
        exam_label = "期末考試"
    elif re.search(r"期中考|期中筆試|Midterm\s+Exam", combined, re.I):
        exam_kind = "midterm"
        exam_label = "期中考試"
    else:
        return None

    # 避免把「考前/考後成績複查」當作新考試
    if re.search(r"成績(?:已|公告|查詢|複查)|座位表僅供", title) and not re.search(r"將在|舉行|on\s+[A-Z]|下週|日期", combined, re.I):
        return None

    exam_date = ""
    exam_time = ""

    # 模式 1：英文日期緊鄰 Final/Midterm Exam（例如 "Final Exam on December 16"）
    m_en = re.search(
        r"(?:Final|Midterm)\s+Exam[^,\n。.]{0,25}?\b(January|Jan|February|Feb|March|Mar|April|Apr|May|June|Jun|July|Jul|August|Aug|September|Sept|Sep|October|Oct|November|Nov|December|Dec)\.?\s+(\d{1,2})\b",
        combined,
        re.I,
    )
    if m_en:
        m_num = MONTH_NAME_MAP.get(m_en.group(1).lower().rstrip("."))
        if m_num:
            exam_date = resolve_month_day(m_num, m_en.group(2), ref_today)

    # 模式 2：「期末考將在 12/21(13:00-14:00)」或「期末考日期：12/21」
    if not exam_date:
        m_zh_after = re.search(
            r"(?:期末考|期中考|期末筆試|期中筆試)[^。\n]{0,24}?(\d{1,2})\s*[/月-]\s*(\d{1,2})(?:日)?",
            combined,
        )
        if m_zh_after:
            exam_date = resolve_month_day(m_zh_after.group(1), m_zh_after.group(2), ref_today)

    # 模式 3：「下週三（12/16）：期末考」
    if not exam_date:
        m_zh_before = re.search(
            r"(\d{1,2})\s*[/月-]\s*(\d{1,2})(?:日)?[^。\n]{0,18}?(?:：|:|\s)*(?:期末考|期中考|期末筆試|期中筆試)",
            combined,
        )
        if m_zh_before:
            exam_date = resolve_month_day(m_zh_before.group(1), m_zh_before.group(2), ref_today)

    if not exam_date:
        return None

    # 萃取考試時段（如 13:00-14:00）
    m_time = re.search(r"(\d{1,2}:\d{2})\s*[-~～至]\s*(\d{1,2}:\d{2})", combined)
    if m_time:
        # 避免誤抓彈性週成績討論時段（若緊鄰彈性週/成績討論則略過）
        ctx_start = max(0, m_time.start() - 25)
        ctx = combined[ctx_start:m_time.end() + 15]
        if not any(w in ctx for w in ("彈性週", "成績", "討論", "志希館 314")):
            exam_time = f"{m_time.group(1)} - {m_time.group(2)}"

    # 萃取重點提醒作為 scope 摘要
    notes = []
    if "計算機" in combined or "calculator" in combined.lower():
        notes.append("需攜帶工程用計算機")
    for att in ann.get("attachments", []):
        if "座位表" in att.get("filename", ""):
            notes.append(f"附座位表（{att['filename']}）")
    scope = "；".join(notes) if notes else f"來自 eeclass 公告：{title[:60]}"

    short_course = course.replace("資料與檔案結構", "資料結構")
    exam_id = f"exam-{cid or 'ncu'}-{exam_kind}-{exam_date}"

    exam_obj = {
        "id": exam_id,
        "course": short_course,
        "title": f"{short_course}{exam_label}",
        "date": exam_date,
        "scope": scope,
        "color": course_color,
        "status": "upcoming",
        "sourceBulletinId": ann.get("bulletinId"),
    }
    if exam_time:
        exam_obj["time"] = exam_time
    return exam_obj


# ==========================================
# 4. 核心爬取邏輯 (Dashboard, Bulletins, HW, Exams)
# ==========================================

def crawl_eeclass(session, deep_bulletins=True, deep_homework=True):
    """主爬取函式：抓取儀表板修課、最近事件、公告全文與附件、各科作業與測驗"""
    print("📡 正在擷取中央大學 eeclass 儀表板課程清單...")
    r = session.get(BASE_URL + "/dashboard", timeout=15)
    if r.status_code != 200:
        print(f"❌ 無法存取儀表板，HTTP 狀態碼：{r.status_code}")
        return None

    html = r.text
    course_overrides = load_course_overrides()
    academic_year = infer_academic_year()
    courses = []
    assignments = []
    bulletin_attachments_by_cid = {}
    homework_attachments_by_cid = {}
    seen_bulletin_ids = set()
    detailed_bulletins = []

    # 1. 抽取儀表板「最近事件」
    recent_events = []
    events_match = re.search(r"<div class='caption underline'>最近事件</div>\s*<ul[^>]*>(.*?)</ul>", html, re.DOTALL)
    if events_match:
        li_items = re.findall(r"<li\b[^>]*>(.*?)</li>", events_match.group(1), re.DOTALL)
        for li in li_items:
            d_match = re.search(r"(\d{2}-\d{2})", li)
            date_str = d_match.group(1) if d_match else ""
            a_tag_match = re.search(r"<a\b([^>]*)>(.*?)</a>", li, re.DOTALL)
            if a_tag_match:
                attrs, inner_html = a_tag_match.group(1), a_tag_match.group(2)
                href_m = re.search(r"\bhref=['\"]([^'\"]+)['\"]", attrs)
                title_m = re.search(r"(?<![-\w])title=['\"]([^'\"]*)['\"]", attrs)
                link = href_m.group(1) if href_m else "/dashboard"
                course_title_attr = title_m.group(1) if title_m else ""
                clean_title = html_lib.unescape(re.sub(r"<[^>]+>", "", inner_html)).strip()

                cname_raw = re.sub(r"^課程:\s*", "", course_title_attr).strip() if course_title_attr else "中央修習科目"
                cname = normalize_course_name(cname_raw, course_overrides)
                if is_noise_assignment(cname, clean_title):
                    continue
                is_quiz = "exam" in link or any(k in clean_title for k in ["測驗", "小考", "模擬考"])

                recent_events.append({
                    "id": f"evt-{len(recent_events)+1}",
                    "date": date_str,
                    "course": cname,
                    "type": "quiz" if is_quiz else "homework",
                    "icon": "CheckSquare" if is_quiz else "Briefcase",
                    "title": clean_title,
                    "link": urljoin(BASE_URL, link) if link and not link.startswith("#") else BASE_URL + "/dashboard"
                })

    # 2. 抽取儀表板「最新公告」（並以 data-url 取得完整內文與附件）
    latest_announcements = []
    bulletin_match = re.search(r"<div class='caption underline'>最新公告</div>\s*<ul[^>]*>(.*?)</ul>", html, re.DOTALL)
    if bulletin_match:
        li_items = re.findall(r"<li\b[^>]*>(.*?)</li>", bulletin_match.group(1), re.DOTALL)
        for li in li_items:
            d_match = re.search(r"(\d{2}-\d{2})", li)
            date_str = d_match.group(1) if d_match else ""
            a_tag_match = re.search(r"<a\b([^>]*)>(.*?)</a>", li, re.DOTALL)
            if a_tag_match:
                attrs, inner_html = a_tag_match.group(1), a_tag_match.group(2)
                href_m = re.search(r"\bhref=['\"]([^'\"]+)['\"]", attrs)
                data_url_m = re.search(r"\bdata-url=['\"]([^'\"]+)['\"]", attrs)
                title_m = re.search(r"(?<![-\w])title=['\"]([^'\"]*)['\"]", attrs)

                raw_href = href_m.group(1) if href_m else ""
                data_url = html_lib.unescape(data_url_m.group(1)) if data_url_m else ""
                course_title_attr = title_m.group(1) if title_m else ""
                clean_title = html_lib.unescape(re.sub(r"<[^>]+>", "", inner_html)).strip()

                bid = None
                cid = None
                resolved_link = BASE_URL + "/dashboard"
                if data_url:
                    bid_m = re.search(r"[?&]id=(\d+)", data_url)
                    cid_m = re.search(r"pageId=course\.(\d+)", data_url)
                    bid = bid_m.group(1) if bid_m else None
                    cid = cid_m.group(1) if cid_m else None
                if raw_href and not raw_href.startswith("#"):
                    resolved_link = urljoin(BASE_URL, raw_href)
                elif bid:
                    resolved_link = f"{BASE_URL}/bulletin/{bid}"
                elif cid:
                    resolved_link = f"{BASE_URL}/course/bulletin/{cid}"

                cname_raw = re.sub(r"^課程:\s*", "", course_title_attr).strip() if course_title_attr else "中央公告"
                cname = normalize_course_name(cname_raw, course_overrides)
                is_hot = "hot.gif" in li or "HOT" in clean_title

                detail = fetch_bulletin_detail(session, data_url) if (deep_bulletins and data_url) else {
                    "content": "", "author": "", "date": "", "attachments": []
                }

                ann_obj = {
                    "id": f"ann-dash-{len(latest_announcements)+1}",
                    "bulletinId": bid,
                    "courseId": cid,
                    "date": date_str,
                    "fullDate": parse_due_date(detail.get("date") or date_str),
                    "course": cname,
                    "title": clean_title,
                    "isHot": is_hot,
                    "link": resolved_link,
                    "author": detail.get("author", ""),
                    "content": detail.get("content", ""),
                    "attachments": detail.get("attachments", []),
                }
                latest_announcements.append(ann_obj)
                if bid:
                    seen_bulletin_ids.add(bid)
                    detailed_bulletins.append(ann_obj)
                if cid and detail.get("attachments"):
                    bulletin_attachments_by_cid.setdefault(cid, []).extend([
                        {**att, "title": clean_title, "bulletinId": bid}
                        for att in detail["attachments"]
                    ])

    print(f"  📌 儀表板雙欄：已爬取最近事件 {len(recent_events)} 項、最新公告 {len(latest_announcements)} 則。")

    # 3. 解析真實修課清單與授課教師
    crawled_teachers = {cid: html_lib.unescape(t).strip() for cid, t in re.findall(r'href=[\'"]/course/(\d+)[\'"].*?老師:\s*([^<]+?)</div>', html, re.DOTALL)}
    crawled_codes = {cid: html_lib.unescape(c).strip() for cid, c in re.findall(r'href=[\'"]/course/(\d+)[\'"].*?代碼:\s*([^<]+?)</div>', html, re.DOTALL)}

    course_links = re.findall(r'href=["\']/course/(\d+)["\'][^>]*>(.*?)</a>', html, re.DOTALL | re.I)
    seen_course_ids = set()

    for cid, text in course_links:
        if cid in seen_course_ids:
            continue
        clean_name = html_lib.unescape(re.sub(r"<[^>]+>", "", text)).strip()
        if not clean_name or clean_name in ["進入課程", "課程資訊", "公告", "作業", "課程活動"]:
            continue

        seen_course_ids.add(cid)

        code_match = re.search(r"\[([A-Z0-9_-]+)\]", clean_name)
        code = crawled_codes.get(str(cid)) or (code_match.group(1) if code_match else f"NCU-{cid}")
        course_name = normalize_course_name(clean_name, course_overrides) or clean_name
        real_teacher = crawled_teachers.get(str(cid))

        canon = course_overrides.get(str(cid))
        if canon:
            course_item = {
                "id": f"course-{cid}",
                "eeclass_id": cid,
                "name": canon["name"],
                "code": crawled_codes.get(str(cid)) or canon["code"],
                "category": canon["category"],
                "instructor": real_teacher or canon["instructor"],
                "credits": canon["credits"],
                "schedule": canon["schedule"],
                "location": canon["location"],
                "color": canon["color"],
                "icon": canon["icon"],
                "description": canon["description"]
            }
        else:
            palette_color = FALLBACK_COURSE_PALETTE[len(courses) % len(FALLBACK_COURSE_PALETTE)]
            course_item = {
                "id": f"course-{cid}",
                "eeclass_id": cid,
                "name": course_name,
                "code": code,
                "category": "中央大學修習科目",
                "instructor": real_teacher or "授課教師",
                "credits": 0 if any(k in course_name for k in ["護照", "導師班", "服務學習"]) else 3,
                "schedule": "依選課結果排定",
                "location": "中央校區",
                "color": palette_color,
                "icon": "BookOpen",
                "description": f"中央大學 {academic_year} 學年度 eeclass 同步課程：{course_name}"
            }
        courses.append(course_item)
        print(f"  📚 找到已選課程：[{course_item['code']}] {course_item['name']} ({course_item['credits']}學分, 教師: {course_item['instructor']}) (ID: {cid})")

    # 4. 深入爬取各門非雜訊課程的「近期課程公告」、「作業專區」與「測驗專區」
    today = date.today()
    cutoff_recent = today - timedelta(days=45)
    course_color_map = {str(c["eeclass_id"]): c.get("color", "#4285F4") for c in courses}

    for c in courses:
        cid = str(c["eeclass_id"])
        cname = c["name"]
        if is_noise_course(cid, cname):
            continue

        # 4a. 近期課程公告 (/course/bulletin/{cid})，補齊未出現在儀表板前 5 則的公告與附件
        if deep_bulletins:
            try:
                r_bul = session.get(f"{BASE_URL}/course/bulletin/{cid}", timeout=10)
                if r_bul.status_code == 200:
                    rows = re.findall(r"<tr\b[^>]*>(.*?)</tr>", r_bul.text, re.DOTALL | re.I)
                    fetched_for_course = 0
                    for row in rows:
                        if fetched_for_course >= 5:
                            break
                        durl_m = re.search(r'data-url=["\']([^"\']+)["\']', row)
                        if not durl_m:
                            continue
                        data_url = html_lib.unescape(durl_m.group(1))
                        bid_m = re.search(r"[?&]id=(\d+)", data_url)
                        bid = bid_m.group(1) if bid_m else None
                        if bid and bid in seen_bulletin_ids:
                            continue

                        date_m = re.search(r"(\d{4}-\d{2}-\d{2})", row)
                        if date_m:
                            try:
                                bdate = datetime.strptime(date_m.group(1), "%Y-%m-%d").date()
                                if bdate < cutoff_recent:
                                    continue
                            except ValueError:
                                pass

                        a_m = re.search(r"<a\b[^>]*data-url=[^>]*>(.*?)</a>", row, re.DOTALL)
                        btitle = html_lib.unescape(re.sub(r"<[^>]+>", "", a_m.group(1))).strip() if a_m else ""
                        if not btitle:
                            continue

                        detail = fetch_bulletin_detail(session, data_url)
                        fetched_for_course += 1
                        full_d = date_m.group(1) if date_m else parse_due_date(detail.get("date"))
                        short_d = full_d[5:] if len(full_d) == 10 else detail.get("date", "")

                        ann_obj = {
                            "id": f"ann-{cid}-{bid or fetched_for_course}",
                            "bulletinId": bid,
                            "courseId": cid,
                            "date": short_d,
                            "fullDate": full_d,
                            "course": cname,
                            "title": btitle,
                            "isHot": "hot.gif" in row,
                            "link": f"{BASE_URL}/bulletin/{bid}" if bid else f"{BASE_URL}/course/bulletin/{cid}",
                            "author": detail.get("author", ""),
                            "content": detail.get("content", ""),
                            "attachments": detail.get("attachments", []),
                        }
                        if bid:
                            seen_bulletin_ids.add(bid)
                        detailed_bulletins.append(ann_obj)
                        if detail.get("attachments"):
                            bulletin_attachments_by_cid.setdefault(cid, []).extend([
                                {**att, "title": btitle, "bulletinId": bid}
                                for att in detail["attachments"]
                            ])
            except Exception as e:
                print(f"    ⚠️ 課程公告抓取異常 [{cname}]: {e}")

        # 4b. 一般作業專區 (/course/homeworkList/{cid})
        try:
            r_hw = session.get(f"{BASE_URL}/course/homeworkList/{cid}", timeout=10)
            if r_hw.status_code == 200:
                ths = re.findall(r"<th\b[^>]*>(.*?)</th>", r_hw.text, re.DOTALL | re.I)
                th_names = [re.sub(r"<[^>]+>", "", th).strip() for th in ths]

                title_idx = next((i for i, h in enumerate(th_names) if "名稱" in h), 1)
                due_idx = next((i for i, h in enumerate(th_names) if "期限" in h or "截止" in h), 5)
                submit_idx = next((i for i, h in enumerate(th_names) if h == "繳交"), 6)
                grade_idx = next((i for i, h in enumerate(th_names) if ("分數" in h or "成績" in h) and "組" not in h), 7)

                rows = re.findall(r"<tr\b[^>]*>(.*?)</tr>", r_hw.text, re.DOTALL | re.I)
                for row in rows:
                    cols = re.findall(r"<td\b[^>]*>(.*?)</td>", row, re.DOTALL | re.I)
                    if len(cols) > title_idx:
                        t_col = cols[title_idx]
                        title_match = re.search(r"<a\b[^>]*href=['\"]([^'\"]+)['\"][^>]*>(.*?)</a>", t_col, re.DOTALL)
                        if not title_match:
                            title_match = re.search(r"<a\b[^>]*>(.*?)</a>", t_col, re.DOTALL)

                        hw_title = html_lib.unescape(re.sub(
                            r"<[^>]+>",
                            "",
                            title_match.group(2) if (title_match and len(title_match.groups()) >= 2)
                            else (title_match.group(1) if title_match else t_col)
                        )).strip()
                        if not hw_title or hw_title == "沒有資料":
                            continue
                        if is_noise_assignment(cname, hw_title, cid):
                            continue

                        hw_rel_link = (
                            title_match.group(1)
                            if (title_match and len(title_match.groups()) >= 2 and title_match.group(1).startswith("/"))
                            else None
                        )
                        hw_link = urljoin(BASE_URL, hw_rel_link) if hw_rel_link else None

                        clean_due = re.sub(r"<[^>]+>", " ", cols[due_idx]).strip() if len(cols) > due_idx else ""
                        due_date = parse_due_date(clean_due)

                        submit_col = cols[submit_idx] if len(cols) > submit_idx else ""
                        has_submitted = "fa-check" in submit_col or "已繳交" in submit_col

                        grade_col = cols[grade_idx] if len(cols) > grade_idx else ""
                        clean_grade = re.sub(r"<[^>]+>", "", grade_col).strip()
                        if clean_grade == "-":
                            clean_grade = ""

                        status = "completed" if (has_submitted or clean_grade) else "pending"
                        hw_id_match = re.search(r"/homework/(\d+)", hw_rel_link or "")
                        hw_unique_id = f"hw-{cid}-{hw_id_match.group(1)}" if hw_id_match else f"hw-{cid}-{len(assignments)+1}"

                        hw_attachments = []
                        # 僅對 pending 或近期作業抓取詳情頁附件，確保效率
                        should_fetch_hw = deep_homework and hw_link and (
                            status == "pending"
                            or (due_date and due_date >= cutoff_recent.strftime("%Y-%m-%d"))
                        )
                        if should_fetch_hw:
                            try:
                                r_detail = session.get(hw_link, timeout=10)
                                if r_detail.status_code == 200:
                                    hw_attachments = parse_attachments_from_html(r_detail.text)
                                    if hw_attachments:
                                        homework_attachments_by_cid.setdefault(cid, []).extend([
                                            {**att, "title": hw_title, "hwId": hw_unique_id}
                                            for att in hw_attachments
                                        ])
                            except Exception:
                                pass

                        assignments.append({
                            "id": hw_unique_id,
                            "course": cname,
                            "courseId": cid,
                            "title": hw_title,
                            "dueDate": due_date,
                            "status": status,
                            "grade": clean_grade,
                            "description": f"來自 eeclass 作業專區：{hw_title}" + (f" (成績：{clean_grade})" if clean_grade else ""),
                            "link": hw_link,
                            "promptFile": None,
                            "deliverableFile": None,
                            "_candidateAttachments": [att["filename"] for att in hw_attachments],
                        })
                        grade_display = f"(得分: {clean_grade})" if clean_grade else ("(已繳交)" if has_submitted else "(待繳交)")
                        print(f"    📝 作業：{hw_title} | 期限：{due_date} | 狀態：{status} {grade_display}")
        except Exception as e:
            print(f"    ⚠️ 作業抓取異常 [{cname}]: {e}")

        # 4c. 測驗專區線上作業 (/course/examList/{cid}，例如經濟學 CH 作業)
        try:
            r_ex = session.get(f"{BASE_URL}/course/examList/{cid}", timeout=10)
            if r_ex.status_code == 200:
                ths = re.findall(r"<th\b[^>]*>(.*?)</th>", r_ex.text, re.DOTALL | re.I)
                th_names = [re.sub(r"<[^>]+>", "", th).strip() for th in ths]

                title_idx = next((i for i, h in enumerate(th_names) if "名稱" in h), 1)
                due_idx = next((i for i, h in enumerate(th_names) if "期限" in h or "截止" in h), 2)
                grade_idx = next((i for i, h in enumerate(th_names) if "分數" in h or "成績" in h), 3)

                rows = re.findall(r"<tr\b[^>]*>(.*?)</tr>", r_ex.text, re.DOTALL | re.I)
                for row in rows:
                    cols = re.findall(r"<td\b[^>]*>(.*?)</td>", row, re.DOTALL | re.I)
                    if len(cols) > title_idx:
                        t_col = cols[title_idx]
                        title_match = re.search(r"<a\b[^>]*href=['\"]([^'\"]+)['\"][^>]*>(.*?)</a>", t_col, re.DOTALL)
                        if not title_match:
                            continue
                        ex_rel_link = title_match.group(1)
                        ex_title = html_lib.unescape(re.sub(r"<[^>]+>", "", title_match.group(2))).strip()
                        if not ex_title or ex_title == "沒有資料" or is_noise_assignment(cname, ex_title, cid):
                            continue
                        if re.fullmatch(r"(?:期中|期末)(?:考|考試|筆試|測驗)", ex_title):
                            continue

                        clean_due = re.sub(r"<[^>]+>", " ", cols[due_idx]).strip() if len(cols) > due_idx else ""
                        due_date = parse_due_date(clean_due)

                        grade_col = cols[grade_idx] if len(cols) > grade_idx else ""
                        clean_grade = re.sub(r"<[^>]+>", "", grade_col).strip()
                        if clean_grade in ("-", "--", "未批改", "不顯示"):
                            clean_grade = ""

                        status = "completed" if clean_grade else "pending"
                        ex_id_match = re.search(r"/exam/(\d+)", ex_rel_link or "")
                        ex_unique_id = f"hw-{cid}-exam-{ex_id_match.group(1)}" if ex_id_match else f"hw-{cid}-exam-{len(assignments)+1}"

                        assignments.append({
                            "id": ex_unique_id,
                            "course": cname,
                            "courseId": cid,
                            "title": ex_title,
                            "dueDate": due_date,
                            "status": status,
                            "grade": clean_grade,
                            "description": f"eeclass 測驗專區作業：{ex_title}" + (f" (成績：{clean_grade})" if clean_grade else ""),
                            "link": urljoin(BASE_URL, ex_rel_link),
                            "promptFile": None,
                            "deliverableFile": None,
                            "_candidateAttachments": [],
                        })
                        print(f"    🧪 測驗作業：{ex_title} | 期限：{due_date} | 狀態：{status}" + (f" (得分: {clean_grade})" if clean_grade else ""))
        except Exception as e:
            print(f"    ⚠️ 測驗作業抓取異常 [{cname}]: {e}")

    # 5. 以公告內文增強作業期限與題本關聯 + 萃取考試公告
    detected_exams = []
    for bul in detailed_bulletins:
        b_cid = str(bul.get("courseId") or "")
        b_course = bul.get("course") or ""
        b_title = bul.get("title") or ""
        b_content = bul.get("content") or ""
        b_chapters = extract_chapter_tokens(b_title) | extract_chapter_tokens(b_content[:160])

        # 5a. 補齊作業原始截止日與附件配對
        hints = parse_bulletin_deadline_hints(b_title, b_content)
        b_att_names = [a["filename"] for a in bul.get("attachments", [])]
        for hw in assignments:
            if hw.get("course") != b_course:
                continue
            hw_chapters = extract_chapter_tokens(hw.get("title"))
            matched = False
            if b_chapters and hw_chapters and (b_chapters & hw_chapters):
                matched = True
            elif any(att_fn and hw.get("title") and hw["title"].lower() in att_fn.lower() for att_fn in b_att_names):
                matched = True
            if not matched:
                continue

            if hints["orig_date"]:
                if not hw.get("dueDate") or hints["orig_date"] < hw["dueDate"]:
                    hw["dueDate"] = hints["orig_date"]
                orig_label = f"{hints['orig_date'][5:].replace('-', '/')} {hints['orig_time']}".strip()
                desc_parts = [f"原始分數期限 {orig_label}"]
                if hints["makeup_date"]:
                    mk_label = f"{hints['makeup_date'][5:].replace('-', '/')} {hints['makeup_time']}".strip()
                    pct_str = f"，{hints['makeup_pct']}% 計分" if hints["makeup_pct"] else ""
                    desc_parts.append(f"補交至 {mk_label}{pct_str}")
                hw["description"] = f"eeclass 測驗專區作業（{'；'.join(desc_parts)}）"

            # 記錄與該作業相符之公告附件檔名
            for att_fn in b_att_names:
                att_ch = extract_chapter_tokens(att_fn)
                if (hw_chapters and att_ch and (hw_chapters & att_ch)) or (not hw_chapters and len(b_att_names) == 1):
                    hw.setdefault("_candidateAttachments", []).append(att_fn)

        # 5b. 偵測期中/期末考公告
        exam_candidate = extract_exam_from_bulletin(bul, course_color=course_color_map.get(b_cid, "#4285F4"))
        if exam_candidate:
            detected_exams.append(exam_candidate)

    # 依日期排序詳細公告（最新在前）
    detailed_bulletins.sort(key=lambda x: x.get("fullDate") or x.get("date") or "", reverse=True)

    return {
        "academic_year": academic_year,
        "recent_events": recent_events,
        "latest_announcements": latest_announcements,
        "courses": courses,
        "assignments": assignments,
        "announcements": detailed_bulletins or latest_announcements,
        "detected_exams": detected_exams,
        "bulletin_attachments_by_cid": bulletin_attachments_by_cid,
        "homework_attachments_by_cid": homework_attachments_by_cid,
    }


# ==========================================
# 5. 合併至 academic_tracker.json 與本地 promptFile 連結
# ==========================================

def _find_local_file_rel(course_name, filename):
    """在 Reference/NCU_Classes/<course>/ 遞迴搜尋檔案並回傳 POSIX 相對路徑"""
    if not filename:
        return None
    try:
        from download_course_materials import resolve_course_target_dir, file_exists_in_dir
        target_dir = resolve_course_target_dir(course_name)
        exists, local_path = file_exists_in_dir(target_dir, filename)
        if exists and local_path:
            return to_posix_rel(local_path)
    except Exception:
        pass
    return None


def _exam_kind(title):
    t = str(title or "").lower()
    if "期末" in t or "final" in t:
        return "final"
    if "期中" in t or "midterm" in t:
        return "midterm"
    return "other"


def merge_and_save_data(crawled_data, download_path_map=None):
    """智慧合併：保留使用者既有設定與成果，整併最新課程、作業、公告與考試日程"""
    tracker = load_tracker()
    course_overrides = load_course_overrides()
    path_map = download_path_map or {}

    prev_ann_keys = {f"{a.get('course')}_{a.get('title')}" for a in tracker.get("announcements", [])}
    if crawled_data.get("academic_year"):
        tracker["academic_year"] = crawled_data["academic_year"]

    # 0. 更新儀表板雙欄（精簡必要欄位供 Task Commander 顯示）
    if "recent_events" in crawled_data or "latest_announcements" in crawled_data:
        dash_anns = []
        for a in crawled_data.get("latest_announcements", []):
            dash_anns.append({
                "id": a.get("id"),
                "date": a.get("date"),
                "course": a.get("course"),
                "title": a.get("title"),
                "isHot": bool(a.get("isHot")),
                "link": a.get("link"),
                "content": (a.get("content") or "")[:300],
                "attachments": [att.get("filename") for att in a.get("attachments", []) if att.get("filename")],
            })
        tracker["eeclass_dashboard"] = {
            "recent_events": crawled_data.get("recent_events", []),
            "latest_announcements": dash_anns
        }

    # 1. 智慧去重合併課程
    merged_courses = []
    seen_keys = set()
    for c in crawled_data.get("courses", []):
        cname = normalize_course_name(c.get("name"), course_overrides)
        cid = str(c.get("eeclass_id", ""))
        key = cid or cname
        if key in seen_keys:
            continue
        seen_keys.add(key)

        match = None
        for old in tracker.get("courses", []):
            if (
                str(old.get("eeclass_id", "")) == cid
                or old.get("code") == c.get("code")
                or normalize_course_name(old.get("name"), course_overrides) == cname
            ):
                match = old
                break
        if match:
            for field in ("name", "code", "credits", "category", "schedule", "location", "instructor", "color", "icon", "description"):
                if c.get(field) is not None:
                    match[field] = c[field]
            match["eeclass_id"] = cid
            merged_courses.append(match)
        else:
            merged_courses.append(c)

    # 保留使用者自訂專題課程（如轉學考科目）
    for old in tracker.get("courses", []):
        old_name = normalize_course_name(old.get("name"), course_overrides)
        old_code = old.get("code")
        if not any(mc.get("code") == old_code or normalize_course_name(mc.get("name"), course_overrides) == old_name for mc in merged_courses):
            merged_courses.append(old)

    tracker["courses"] = merged_courses

    # 2. 合併作業（嚴格套用雜訊過濾、忽略黑名單、自動連結 promptFile 與原始截止日）
    ignored_ids = set(tracker.get("ignored_assignment_ids", []))
    ignored_keys = set(tracker.get("ignored_assignment_keys", []))

    existing_by_id = {}
    existing_by_key = {}
    for old in tracker.get("assignments", []):
        if is_noise_assignment(old.get("course"), old.get("title")):
            continue
        oid = old.get("id")
        okey = f"{normalize_course_name(old.get('course'), course_overrides)}_{old.get('title')}"
        if oid in ignored_ids or okey in ignored_keys:
            continue
        if oid:
            existing_by_id[oid] = old
        existing_by_key[okey] = old

    merged_hw = []
    seen_ids = set()
    seen_keys = set()

    for raw_h in crawled_data.get("assignments", []):
        h = {k: v for k, v in raw_h.items() if not k.startswith("_") and k != "courseId"}
        cand_atts = raw_h.get("_candidateAttachments") or []

        # 嘗試自動對應本地已下載之題本路徑
        if not h.get("promptFile"):
            for fn in cand_atts:
                rel = path_map.get(fn.lower()) or _find_local_file_rel(h.get("course"), fn)
                if rel:
                    h["promptFile"] = rel
                    break

        hkey = f"{normalize_course_name(h.get('course'), course_overrides)}_{h.get('title')}"
        hid = h.get("id")
        if is_noise_assignment(h.get("course"), h.get("title")):
            continue
        if hid in ignored_ids or hkey in ignored_keys:
            continue
        if hid in seen_ids or hkey in seen_keys:
            continue

        old = existing_by_id.get(hid) or existing_by_key.get(hkey)
        if old:
            if not old.get("dueDate") and h.get("dueDate"):
                old["dueDate"] = h["dueDate"]
            elif h.get("dueDate") and old.get("dueDate") and "原始分數期限" in (h.get("description") or "") and "原始分數期限" not in (old.get("description") or ""):
                old["dueDate"] = h["dueDate"]
                old["description"] = h["description"]
            if h.get("status") == "completed":
                old["status"] = "completed"
            if h.get("grade"):
                old["grade"] = h["grade"]
            if h.get("link"):
                old["link"] = h["link"]
            if not old.get("promptFile") and h.get("promptFile"):
                old["promptFile"] = h["promptFile"]
            merged_hw.append(old)
            seen_ids.add(old.get("id"))
            seen_keys.add(hkey)
        else:
            merged_hw.append(h)
            seen_ids.add(hid)
            seen_keys.add(hkey)

    for old in tracker.get("assignments", []):
        if is_noise_assignment(old.get("course"), old.get("title")):
            continue
        oid = old.get("id")
        okey = f"{normalize_course_name(old.get('course'), course_overrides)}_{old.get('title')}"
        if oid in ignored_ids or okey in ignored_keys:
            continue
        if oid not in seen_ids and okey not in seen_keys:
            merged_hw.append(old)
            seen_ids.add(oid)
            seen_keys.add(okey)

    tracker["assignments"] = merged_hw
    tracker["ignored_assignment_ids"] = sorted(ignored_ids)
    tracker["ignored_assignment_keys"] = sorted(ignored_keys)

    # 3. 合併公告（保留最新 50 則，並補上內文與附件檔名）
    normalized_new_anns = []
    new_announcements_diff = []
    for a in crawled_data.get("announcements", []):
        akey = f"{a.get('course')}_{a.get('title')}"
        entry = {
            "id": a.get("id"),
            "bulletinId": a.get("bulletinId"),
            "date": a.get("date"),
            "fullDate": a.get("fullDate") or parse_due_date(a.get("date")),
            "course": a.get("course"),
            "title": a.get("title"),
            "isHot": bool(a.get("isHot")),
            "link": a.get("link"),
            "author": a.get("author", ""),
            "content": a.get("content", ""),
            "attachments": [att.get("filename") if isinstance(att, dict) else att for att in a.get("attachments", [])],
        }
        normalized_new_anns.append(entry)
        if akey not in prev_ann_keys:
            new_announcements_diff.append(entry)

    all_ann = normalized_new_anns + tracker.get("announcements", [])
    seen_ann_keys = set()
    deduped_ann = []
    for a in all_ann:
        akey = f"{a.get('course')}_{a.get('title')}"
        if akey not in seen_ann_keys:
            seen_ann_keys.add(akey)
            deduped_ann.append(a)
    tracker["announcements"] = deduped_ann[:50]

    # 4. 智慧合併公告偵測到的考試日程（不覆蓋已存在或手動刪除的考試，但可補齊空白/舊預設 scope）
    deleted_exam_ids = set(tracker.get("_deleted_exam_ids", []))
    exams = list(tracker.get("exams", []))
    added_exams = []
    for det in crawled_data.get("detected_exams", []):
        if det["id"] in deleted_exam_ids:
            continue
        det_course = normalize_course_name(det.get("course"), course_overrides)
        det_kind = _exam_kind(det.get("title"))
        try:
            det_dt = datetime.strptime(det["date"], "%Y-%m-%d").date()
        except Exception:
            continue

        # 略過已過去超過 7 天的舊公告考試，避免重加已結束的期中考
        if (det_dt - date.today()).days < -7:
            continue

        matched_existing = None
        for ex in exams:
            if ex.get("id") == det["id"]:
                matched_existing = ex
                break
            ex_course = normalize_course_name(ex.get("course"), course_overrides)
            if ex_course == det_course and _exam_kind(ex.get("title")) == det_kind:
                try:
                    ex_dt = datetime.strptime(ex.get("date", ""), "%Y-%m-%d").date()
                    if abs((ex_dt - det_dt).days) <= 45:
                        matched_existing = ex
                        break
                except Exception:
                    pass
        if matched_existing is not None:
            if (not matched_existing.get("scope") or str(matched_existing.get("scope", "")).startswith("來自 eeclass 公告")) and det.get("scope") and not det["scope"].startswith("來自 eeclass 公告"):
                matched_existing["scope"] = det["scope"]
            if not matched_existing.get("time") and det.get("time"):
                matched_existing["time"] = det["time"]
        else:
            exams.append(det)
            added_exams.append(det)
            print(f"    🗓️ 公告自動偵測考試：[{det['course']}] {det['title']} ➔ {det['date']}")

    tracker["exams"] = exams

    save_tracker(tracker)
    print("✅ 已成功整併 eeclass 課程、作業、公告與考試資料！")
    return tracker, new_announcements_diff, added_exams


# ==========================================
# 6. 未整理講義掃描與同步報告輸出 (_Temp/eeclass_sync_report.json)
# ==========================================

NON_LECTURE_KEYWORDS = (
    "題解", "解答", "座位表", "規範", "說明簡報", "規則", "作業",
    "assignment", "homework", "test", "範例", "course introduction",
    "extracted", "solution", "第一天", "midterm", "final"
)


def scan_unorganized_materials():
    """比對 Reference/NCU_Classes 與 Study_Materials，找出尚未生成章節筆記的講義"""
    ref_root = os.path.join(ROOT_DIR, "Reference", "NCU_Classes")
    study_root = os.path.join(ROOT_DIR, "Study_Materials")
    if not os.path.isdir(ref_root):
        return []

    unorganized = []
    for course_folder in sorted(os.listdir(ref_root)):
        c_ref_dir = os.path.join(ref_root, course_folder)
        if not os.path.isdir(c_ref_dir):
            continue
        if any(k in course_folder for k in ("導師班", "服務學習", "護照")):
            continue

        c_study_dir = os.path.join(study_root, course_folder)
        existing_study_files = set()
        existing_study_chapters = set()
        if os.path.isdir(c_study_dir):
            for sf in os.listdir(c_study_dir):
                if sf.endswith(".md"):
                    existing_study_files.add(sf.lower())
                    existing_study_chapters |= extract_chapter_tokens(sf)

        for root, dirs, files in os.walk(c_ref_dir):
            # 略過作業、報告與圖片子目錄
            dirs[:] = [d for d in dirs if d.lower() not in ("homework", "figures", "images", "jpg", "report", "reports") and "photo" not in d.lower()]
            for fn in sorted(files):
                ext = os.path.splitext(fn)[1].lower()
                if ext not in (".pdf", ".ppt", ".pptx"):
                    continue
                low = fn.lower()
                if any(kw in low for kw in NON_LECTURE_KEYWORDS):
                    continue

                ch_tokens = extract_chapter_tokens(fn)
                if ch_tokens and (ch_tokens & existing_study_chapters):
                    continue
                if not ch_tokens and existing_study_files:
                    # 檔名無章節號但同科已有完全同名筆記時略過
                    stem = os.path.splitext(fn)[0].lower()
                    if any(stem in sf for sf in existing_study_files):
                        continue

                unorganized.append({
                    "course": course_folder,
                    "filename": fn,
                    "path": to_posix_rel(os.path.join(root, fn)),
                    "hasStudyDir": os.path.isdir(c_study_dir),
                })

    return unorganized


def write_sync_report(tracker, new_announcements, added_exams, download_results=None):
    """輸出結構化同步報告供 AI Skill 讀取"""
    today = date.today()
    pending_hw = []
    for hw in tracker.get("assignments", []):
        if hw.get("status") == "completed":
            continue
        if is_noise_assignment(hw.get("course"), hw.get("title")):
            continue
        days_left = None
        if hw.get("dueDate"):
            try:
                days_left = (datetime.strptime(hw["dueDate"], "%Y-%m-%d").date() - today).days
            except Exception:
                pass
        pending_hw.append({
            "id": hw.get("id"),
            "course": hw.get("course"),
            "title": hw.get("title"),
            "dueDate": hw.get("dueDate"),
            "daysLeft": days_left,
            "description": hw.get("description"),
            "link": hw.get("link"),
            "promptFile": hw.get("promptFile"),
            "deliverableFile": hw.get("deliverableFile"),
        })
    pending_hw.sort(key=lambda x: x["daysLeft"] if x["daysLeft"] is not None else 999)

    upcoming_exams = []
    for ex in tracker.get("exams", []):
        if ex.get("status") == "completed":
            continue
        days_left = None
        if ex.get("date"):
            try:
                days_left = (datetime.strptime(ex["date"], "%Y-%m-%d").date() - today).days
            except Exception:
                pass
        upcoming_exams.append({
            "id": ex.get("id"),
            "course": ex.get("course"),
            "title": ex.get("title"),
            "date": ex.get("date"),
            "time": ex.get("time", ""),
            "daysLeft": days_left,
            "scope": ex.get("scope", ""),
        })
    upcoming_exams.sort(key=lambda x: x["daysLeft"] if x["daysLeft"] is not None else 999)

    recent_cutoff = (today - timedelta(days=14)).strftime("%Y-%m-%d")
    recent_anns = [
        a for a in tracker.get("announcements", [])
        if (a.get("fullDate") or parse_due_date(a.get("date"))) >= recent_cutoff
    ][:15]

    report = {
        "syncedAt": datetime.now().astimezone().isoformat(),
        "academicYear": tracker.get("academic_year"),
        "coursesCount": len(tracker.get("courses", [])),
        "newAnnouncementsCount": len(new_announcements),
        "newAnnouncements": new_announcements,
        "recentAnnouncements": recent_anns,
        "pendingAssignments": pending_hw,
        "upcomingExams": upcoming_exams,
        "newlyDetectedExams": added_exams,
        "downloads": {
            "newCount": len((download_results or {}).get("downloaded", [])),
            "skippedCount": len((download_results or {}).get("skipped", [])),
            "failedCount": len((download_results or {}).get("failed", [])),
            "newItems": (download_results or {}).get("downloaded_items", []),
            "failed": (download_results or {}).get("failed", []),
        },
        "unorganizedMaterials": scan_unorganized_materials(),
    }

    os.makedirs(os.path.dirname(SYNC_REPORT_FILE), exist_ok=True)
    with open(SYNC_REPORT_FILE, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    print(f"📊 同步摘要報告已輸出：{to_posix_rel(SYNC_REPORT_FILE)}")
    return report


# ==========================================
# 7. 到期日自動檢查與 Windows Toast 通知
# ==========================================

def check_and_notify_deadlines(tracker=None, alert_days=3, exam_alert_days=7):
    """檢查即將到期作業（0~alert_days 天及逾期）與考前 7 天考試，並發送 Windows 桌面通知"""
    if tracker is None:
        tracker = load_tracker()

    today = date.today()
    assignments = tracker.get("assignments", [])
    ignored_ids = set(tracker.get("ignored_assignment_ids", []))

    urgent_list = []
    overdue_list = []

    for hw in assignments:
        if hw.get("status") == "completed" or hw.get("id") in ignored_ids:
            continue
        if is_noise_assignment(hw.get("course"), hw.get("title")):
            continue
        due_str = hw.get("dueDate")
        if not due_str:
            continue

        try:
            due_date = datetime.strptime(due_str, "%Y-%m-%d").date()
            diff_days = (due_date - today).days

            if diff_days < 0:
                overdue_list.append((hw, abs(diff_days)))
            elif 0 <= diff_days <= alert_days:
                urgent_list.append((hw, diff_days))
        except Exception:
            continue

    upcoming_exams = []
    for ex in tracker.get("exams", []):
        if ex.get("status") == "completed":
            continue
        d_str = ex.get("date")
        if not d_str:
            continue
        try:
            ex_date = datetime.strptime(d_str, "%Y-%m-%d").date()
            diff_days = (ex_date - today).days
            if 0 <= diff_days <= exam_alert_days:
                upcoming_exams.append((ex.get("course", ""), ex.get("title", ""), d_str, diff_days))
        except Exception:
            continue

    for ev in tracker.get("calendar_events", []):
        if ev.get("category") != "Official_Exam":
            continue
        s_str = ev.get("startDate")
        if not s_str:
            continue
        try:
            s_date = datetime.strptime(s_str, "%Y-%m-%d").date()
            diff_days = (s_date - today).days
            if 0 <= diff_days <= exam_alert_days:
                upcoming_exams.append(("校曆考試週", ev.get("title", ""), s_str, diff_days))
        except Exception:
            continue

    print("\n========================================")
    print("   📅 eeclass 作業與考前倒數即時監控報告")
    print("========================================")

    if not urgent_list and not overdue_list and not upcoming_exams:
        print(f"🎉 近期 {alert_days} 天內無急迫作業，未來 {exam_alert_days} 天內無考試。")
        return

    if upcoming_exams:
        print(f"🔥 考前 {exam_alert_days} 天倒數警告（共 {len(upcoming_exams)} 項）：")
        for course, title, d_str, days in upcoming_exams:
            day_text = "【今天考試 🚨】" if days == 0 else ("【明天考試 ⚠️】" if days == 1 else f"剩 {days} 天")
            print(f"  • [{course}] {title} ➔ {d_str} ({day_text})")

    if urgent_list:
        print(f"⚠️ 即將到期作業（未來 {alert_days} 天內共 {len(urgent_list)} 項）：")
        for hw, days in urgent_list:
            day_text = "【今天截止 🚨】" if days == 0 else ("【明天截止 ⚠️】" if days == 1 else f"剩 {days} 天")
            print(f"  • [{hw['course']}] {hw['title']} ➔ {hw['dueDate']} ({day_text})")

    if overdue_list:
        print(f"\n⏰ 已逾期未完成作業（共 {len(overdue_list)} 項）：")
        for hw, days in overdue_list:
            print(f"  • [{hw['course']}] {hw['title']} ➔ 逾期 {days} 天！")

    if os.path.exists(TOAST_SCRIPT) and (urgent_list or upcoming_exams):
        parts = []
        if upcoming_exams:
            parts.append(f"{len(upcoming_exams)} 場考前倒數")
        if urgent_list:
            parts.append(f"{len(urgent_list)} 項急迫作業")
        title = f"⚠️ Task Commander 警告：{' / '.join(parts)}"
        body_lines = []
        for course, ex_title, _d, days in upcoming_exams[:2]:
            day_text = "今天考試" if days == 0 else ("明天考試" if days == 1 else f"剩{days}天")
            body_lines.append(f"🔥 [{course}] {ex_title} ({day_text})")
        for hw, days in urgent_list[:2]:
            day_text = "今天截止" if days == 0 else ("明天截止" if days == 1 else f"剩{days}天")
            body_lines.append(f"📝 [{hw['course']}] {hw['title']} ({day_text})")

        message = "\n".join(body_lines)
        try:
            subprocess.run([
                "powershell", "-ExecutionPolicy", "Bypass", "-File", TOAST_SCRIPT,
                "-Title", title,
                "-Message", message
            ], check=False)
        except Exception as e:
            print(f"⚠️ 喚起 Windows Toast 失敗：{e}")


# ==========================================
# 8. Windows 工作排程器 (每日自動執行配置)
# ==========================================

def setup_windows_scheduler(trigger_time="08:30"):
    """使用 PowerShell 自動在 Windows 工作排程器註冊每日更新任務"""
    task_name = "NCU_EEClass_DailySync"
    python_exe = sys.executable
    script_path = os.path.abspath(__file__)

    ps_cmd = f"""
    $Action = New-ScheduledTaskAction -Execute '{python_exe}' -Argument '"{script_path}" --cron' -WorkingDirectory '{ROOT_DIR}'
    $Trigger = New-ScheduledTaskTrigger -Daily -At '{trigger_time}'
    $Settings = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable
    Register-ScheduledTask -TaskName '{task_name}' -Action $Action -Trigger $Trigger -Settings $Settings -Description '中央大學 eeclass 課程作業每日定時同步與到期推播管家' -Force
    """

    print(f"⚙️ 正在註冊 Windows 每日工作排程器 [{task_name}]（排定時間：每天 {trigger_time}）...")
    try:
        subprocess.run(["powershell", "-Command", ps_cmd], capture_output=True, text=True, check=True)
        print("✅ 成功建立 Windows 每日自動排程任務！每天早上將自動執行爬蟲並推播到期通知。")
    except Exception as e:
        print(f"⚠️ 註冊排程器失敗（若無系統管理員權限可手動執行批次檔）：{e}")


# ==========================================
# 主程式入口
# ==========================================

def main():
    parser = argparse.ArgumentParser(description="NCU eeclass 智慧爬蟲與每日排程同步管家")
    parser.add_argument("--cookie", help="手動指定 eeclass PHPSESSID Cookie")
    parser.add_argument("--account", help="NCU Portal 學號/帳號")
    parser.add_argument("--password", help="NCU Portal 密碼")
    parser.add_argument("--check-deadlines", action="store_true", help="僅檢查作業到期日並發送 Windows 桌面通知")
    parser.add_argument("--setup-scheduler", action="store_true", help="在 Windows 排程器建立每日定時同步任務")
    parser.add_argument("--cron", action="store_true", help="每日排程模式：執行同步並主動推播到期日")
    parser.add_argument("--sync-materials", action="store_true", help="同步下載各課程講義、公告附件與作業附件")
    parser.add_argument("--full", action="store_true", help="完整同步模式（等同 --sync-materials 並輸出完整報告）")

    args = parser.parse_args()

    if args.setup_scheduler:
        setup_windows_scheduler()
        return

    if args.check_deadlines:
        check_and_notify_deadlines()
        return

    do_materials = args.cron or args.sync_materials or args.full

    session = create_session(cookie=args.cookie, account=args.account, password=args.password)
    if session:
        crawled = crawl_eeclass(session, deep_bulletins=True, deep_homework=True)
        if crawled:
            download_results = None
            if do_materials:
                try:
                    from download_course_materials import sync_all_materials
                    download_results = sync_all_materials(
                        session=session,
                        courses=crawled.get("courses"),
                        bulletin_attachments_by_cid=crawled.get("bulletin_attachments_by_cid"),
                        homework_attachments_by_cid=crawled.get("homework_attachments_by_cid"),
                    )
                except Exception as e:
                    print(f"⚠️ 課程教材與附件同步過程發生異常：{e}")

            tracker, new_anns, added_exams = merge_and_save_data(
                crawled,
                download_path_map=(download_results or {}).get("path_map"),
            )
            write_sync_report(tracker, new_anns, added_exams, download_results=download_results)
            check_and_notify_deadlines(tracker)
    else:
        print("\n💡 登入未完成，即刻執行現有學業庫的到期日檢查...")
        check_and_notify_deadlines()


if __name__ == "__main__":
    main()
