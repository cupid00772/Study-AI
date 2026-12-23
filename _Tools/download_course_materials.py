#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
國立中央大學 eeclass 課程講義、公告附件與作業題本自動同步管家
(NCU eeclass Material & Attachment Downloader)

功能：
1. 自動從 eeclass 儀表板或 academic_tracker.json 動態解析修課清單（換學期免改程式）
2. 完整支援三大來源下載：
   - 教材專區 (/course/material/{cid}) 與課程主頁 (/course/{cid})：附件型與媒體文檔型
   - 公告專區附件（如作業 PDF、期末考座位表等 /filedownload/{id}）
   - 作業專區附件（/course/homework/{hid} 內附題本、範例程式等）
3. 智慧檔名清理（自動移除 eeclass 檔案大小後綴如 "(130.7 KB)"，修正 UTF-8 / RFC 5987 標頭編碼）
4. 遞迴目錄去重檢查（已下載或已手動分類到子目錄的檔案自動略過並回傳既有相對路徑）
5. 全程使用相對路徑，無硬編碼絕對路徑，可直接跨設備同步執行
"""

import os
import sys
import re
import json
import urllib.parse

# 引入共用模組
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from eeclass_crawler import create_session, BASE_URL, ROOT_DIR, TRACKER_FILE

NCU_CLASSES_DIR = os.path.join(ROOT_DIR, "Reference", "NCU_Classes")

# 既有本地資料夾別名對照（保留歷史目錄名稱相容性；新學期未列課程將自動以課名建資料夾）
COURSE_DIR_ALIASES = {
    "資料與檔案結構": "資料結構",
    "服務學習課程": "服務學習",
    "資訊管理學系導師班": "導師班",
    "管院國際學習護照－資管系": "管院國際學習護照",
    "管院國際學習護照－資管系*": "管院國際學習護照",
    "管院國際學習護照": "管院國際學習護照",
}

HOMEWORK_FILENAME_KEYWORDS = (
    "作業", "homework", "assignment", "hw", "習題", "題本", "lab", "project", "實習"
)


def to_posix_rel(abs_path):
    """將路徑轉為以專案根目錄為基準之 POSIX 相對路徑"""
    if not abs_path:
        return None
    return os.path.relpath(abs_path, ROOT_DIR).replace("\\", "/")


def sanitize_filename(name):
    """去除檔案系統不允許之非法字元"""
    name = re.sub(r'[\\/*?:"<>|]', "_", str(name or ""))
    return name.strip(" ._")


def strip_size_suffix(text):
    """移除 eeclass 附件連結文字末尾的檔案大小標記，例如 '作業(CH21).pdf (130.7 KB)'"""
    cleaned = re.sub(r"<[^>]+>", "", str(text or "")).strip()
    cleaned = re.sub(r"\s*\(\s*[\d.,]+\s*(?:B|KB|MB|GB)\s*\)\s*$", "", cleaned, flags=re.I)
    return cleaned.strip()


def clean_attachment_filename(raw_text, fallback_name=""):
    """清理附件顯示文字並產出安全檔名"""
    stripped = strip_size_suffix(raw_text)
    cleaned = sanitize_filename(stripped)
    if cleaned:
        return cleaned
    return sanitize_filename(fallback_name)


def is_homework_attachment(filename="", title=""):
    """判斷附件是否屬於作業題本/實習檔案"""
    combined = f"{filename or ''} {title or ''}".lower()
    if any(k in combined for k in ("座位表", "成績", "規則", "規範", "簡報", "大綱", "講義")):
        return False
    return any(kw in combined for kw in HOMEWORK_FILENAME_KEYWORDS)


def resolve_course_target_dir(course_name):
    """依課程名稱動態決定本地儲存目錄，優先沿用既有資料夾"""
    clean = re.sub(r"\[[A-Z0-9_-]+\]", "", str(course_name or "")).strip()
    clean_no_star = clean.rstrip("*").strip()

    folder_name = (
        COURSE_DIR_ALIASES.get(clean)
        or COURSE_DIR_ALIASES.get(clean_no_star)
        or sanitize_filename(clean_no_star)
        or "未分類課程"
    )

    # 若別名未命中，檢查 Reference/NCU_Classes 下是否已有高度吻合的子目錄
    if os.path.isdir(NCU_CLASSES_DIR) and not os.path.isdir(os.path.join(NCU_CLASSES_DIR, folder_name)):
        for entry in os.listdir(NCU_CLASSES_DIR):
            entry_path = os.path.join(NCU_CLASSES_DIR, entry)
            if not os.path.isdir(entry_path):
                continue
            if entry == clean_no_star or (len(entry) >= 2 and entry in clean_no_star):
                folder_name = entry
                break

    return os.path.join(NCU_CLASSES_DIR, folder_name)


def build_course_list(courses=None):
    """從傳入課程清單或 academic_tracker.json 動態建立 eeclass 同步清單"""
    source_courses = courses
    if not source_courses and os.path.exists(TRACKER_FILE):
        try:
            with open(TRACKER_FILE, "r", encoding="utf-8") as f:
                tracker = json.load(f)
            source_courses = tracker.get("courses", [])
        except Exception:
            source_courses = []

    course_list = []
    seen_ids = set()
    for c in source_courses or []:
        cid = str(c.get("eeclass_id") or c.get("id", "")).replace("course-", "").strip()
        if not cid or not cid.isdigit() or cid in seen_ids:
            continue
        seen_ids.add(cid)
        cname = c.get("name") or f"Course_{cid}"
        course_list.append({
            "id": cid,
            "name": cname,
            "target_dir": resolve_course_target_dir(cname),
        })
    return course_list


def extract_filename_from_cd(content_disposition):
    """從 Content-Disposition 標頭解析檔名（支援 RFC 5987 UTF-8 與 Latin-1 亂碼修復）"""
    if not content_disposition:
        return None

    m_star = re.search(r"filename\*\s*=\s*(?:UTF-8|utf-8)''([^;\r\n]+)", content_disposition)
    if m_star:
        try:
            return sanitize_filename(urllib.parse.unquote(m_star.group(1).strip().strip('"')))
        except Exception:
            pass

    m_plain = re.search(r'filename\s*=\s*"([^"]+)"|filename\s*=\s*([^;\r\n]+)', content_disposition)
    if m_plain:
        raw_fn = (m_plain.group(1) or m_plain.group(2) or "").strip().strip('"')
        # 嘗試修復 Apache ISO-8859-1 -> UTF-8 中文編碼
        try:
            decoded = raw_fn.encode("latin-1").decode("utf-8")
            if decoded:
                raw_fn = decoded
        except Exception:
            pass
        return sanitize_filename(urllib.parse.unquote(raw_fn))
    return None


def detect_extension(content_disposition, content_type, default=".pdf"):
    """從 HTTP Header 判斷檔案副檔名"""
    if content_disposition:
        cd_fn = extract_filename_from_cd(content_disposition)
        if cd_fn:
            _, ext = os.path.splitext(cd_fn)
            if ext and 2 <= len(ext) <= 6:
                return ext.lower()
        ext_match = re.search(r"\.([a-zA-Z0-9]{2,5})(?:['\";\s]|$)", content_disposition)
        if ext_match:
            return "." + ext_match.group(1).lower()

    if content_type:
        ct = content_type.lower()
        if "pdf" in ct:
            return ".pdf"
        if "powerpoint" in ct or "presentation" in ct:
            return ".pptx" if "openxml" in ct else ".ppt"
        if "word" in ct or "msword" in ct or "wordprocessingml" in ct:
            return ".docx" if "openxml" in ct else ".doc"
        if "excel" in ct or "spreadsheet" in ct:
            return ".xlsx"
        if "zip" in ct or "compressed" in ct:
            return ".zip"
        if "jpeg" in ct or "jpg" in ct:
            return ".jpg"
        if "png" in ct:
            return ".png"
        if "text" in ct:
            return ".txt"

    return default


def _norm_filename_key(filename):
    """忽略大小寫與空白差異，避免 '115-1 簡報.pdf' 與 '115-1簡報.pdf' 重複下載"""
    return re.sub(r"\s+", "", str(filename or "")).lower()


def file_exists_in_dir(target_dir, filename, expected_size=None):
    """
    遞迴檢查目標目錄或任何子目錄中是否已有相同檔名（容錯空白差異）。
    若有 expected_size 則確認本地檔案非空。
    """
    if not os.path.isdir(target_dir):
        return False, None
    clean_target = filename.lower().strip()
    compact_target = _norm_filename_key(filename)
    for root, _, files in os.walk(target_dir):
        for f in files:
            if f.lower().strip() == clean_target or _norm_filename_key(f) == compact_target:
                local_path = os.path.join(root, f)
                local_size = os.path.getsize(local_path)
                if expected_size is not None and expected_size > 0:
                    if abs(local_size - expected_size) <= 2048 or local_size > 0:
                        return True, local_path
                elif local_size > 0:
                    return True, local_path
    return False, None


def choose_save_folder(target_dir, is_hw=False):
    """依據檔案性質與既有資料夾結構決定存放子目錄"""
    os.makedirs(target_dir, exist_ok=True)
    if is_hw:
        hw_dir = os.path.join(target_dir, "Homework")
        if os.path.isdir(hw_dir):
            return hw_dir
        sem_dir = os.path.join(target_dir, "上學期")
        if os.path.isdir(sem_dir):
            return sem_dir
        os.makedirs(hw_dir, exist_ok=True)
        return hw_dir

    sem_dir = os.path.join(target_dir, "上學期")
    if os.path.isdir(sem_dir):
        return sem_dir
    return target_dir


def download_file_if_missing(
    session,
    url,
    target_dir,
    expected_fn=None,
    fallback_title="",
    expected_size=0,
    is_hw=False,
    prefix_label="",
):
    """下載單一檔案（若本地任何子目錄已存在則跳過並回傳既有相對路徑）"""
    os.makedirs(target_dir, exist_ok=True)
    clean_expected = clean_attachment_filename(expected_fn) if expected_fn else None

    # 若已知完整含副檔名之預期檔名，先做本地快速去重，省去多餘 HTTP 請求
    if clean_expected and os.path.splitext(clean_expected)[1]:
        exists, exist_path = file_exists_in_dir(target_dir, clean_expected, expected_size or None)
        if exists:
            rel_path = to_posix_rel(exist_path)
            print(f"  ⏭️ {prefix_label}已存在，跳過：{clean_expected} ({rel_path})")
            return {
                "status": "skipped",
                "filename": clean_expected,
                "rel_path": rel_path,
                "url": url,
            }

    try:
        with session.get(url, stream=True, timeout=30) as r_file:
            if r_file.status_code != 200:
                label = clean_expected or fallback_title or url
                print(f"  ❌ {prefix_label}下載失敗 (HTTP {r_file.status_code}): {label}")
                return {
                    "status": "failed",
                    "filename": label,
                    "rel_path": None,
                    "url": url,
                    "error": f"HTTP {r_file.status_code}",
                }

            content_len = int(r_file.headers.get("Content-Length", 0) or 0) or expected_size
            cd = r_file.headers.get("Content-Disposition", "")
            ct = r_file.headers.get("Content-Type", "")
            cd_fn = extract_filename_from_cd(cd)
            ext = detect_extension(cd, ct, default=".pdf")

            if clean_expected:
                final_fn = clean_expected
                if not os.path.splitext(final_fn)[1]:
                    final_fn += ext
            elif cd_fn:
                final_fn = cd_fn
                if not os.path.splitext(final_fn)[1]:
                    final_fn += ext
            else:
                base = sanitize_filename(fallback_title) or "attachment"
                final_fn = base if base.lower().endswith(ext.lower()) else f"{base}{ext}"

            exists, exist_path = file_exists_in_dir(target_dir, final_fn, content_len or None)
            if exists:
                rel_path = to_posix_rel(exist_path)
                print(f"  ⏭️ {prefix_label}已存在，跳過：{final_fn} ({rel_path})")
                return {
                    "status": "skipped",
                    "filename": final_fn,
                    "rel_path": rel_path,
                    "url": url,
                }

            hw_flag = is_hw or is_homework_attachment(final_fn, fallback_title)
            save_folder = choose_save_folder(target_dir, is_hw=hw_flag)
            save_path = os.path.join(save_folder, final_fn)
            size_mb = content_len / (1024 * 1024) if content_len > 0 else 0
            print(f"  ⬇️ {prefix_label}正在下載：{final_fn} ({size_mb:.2f} MB)...")

            with open(save_path, "wb") as f_out:
                for chunk in r_file.iter_content(chunk_size=65536):
                    if chunk:
                        f_out.write(chunk)

            rel_save = to_posix_rel(save_path)
            print(f"    ✅ 已儲存至：{rel_save}")
            return {
                "status": "downloaded",
                "filename": final_fn,
                "rel_path": rel_save,
                "url": url,
            }
    except Exception as e:
        label = clean_expected or fallback_title or url
        print(f"  ❌ {prefix_label}下載異常 ({label}): {e}")
        return {
            "status": "failed",
            "filename": label,
            "rel_path": None,
            "url": url,
            "error": str(e),
        }


def download_course_materials(session, course):
    cid = str(course["id"])
    cname = course["name"]
    target_dir = course["target_dir"]

    os.makedirs(target_dir, exist_ok=True)

    print("\n=======================================================")
    print(f"📚 正在檢查課程教材：[{cname}] (ID: {cid})")
    print(f"📁 本地目錄：{to_posix_rel(target_dir)}")
    print("=======================================================")

    material_url = f"{BASE_URL}/course/material/{cid}"
    home_url = f"{BASE_URL}/course/{cid}"

    html_pages = []
    try:
        r_mat = session.get(material_url, timeout=15)
        if r_mat.status_code == 200:
            html_pages.append(("教材專區", r_mat.text))
    except Exception as e:
        print(f"  ⚠️ 連線教材專區頁面異常：{e}")

    try:
        r_home = session.get(home_url, timeout=15)
        if r_home.status_code == 200:
            html_pages.append(("課程主頁大綱", r_home.text))
    except Exception as e:
        print(f"  ⚠️ 連線課程主頁大綱異常：{e}")

    empty_res = {"downloaded": [], "skipped": [], "failed": [], "downloaded_items": [], "path_map": {}}
    if not html_pages:
        print(f"  ❌ 無法存取 [{cname}] 任何課程頁面。")
        return empty_res

    # 1. 抽取所有文檔頁連結 (/media/doc/{id})
    seen_doc_ids = set()
    doc_list = []
    for _, page_html in html_pages:
        doc_matches = re.findall(r'href=["\'](/media/doc/(\d+))["\'][^>]*>(.*?)</a>', page_html, re.DOTALL)
        for _, doc_id, doc_title_raw in doc_matches:
            if doc_id in seen_doc_ids:
                continue
            seen_doc_ids.add(doc_id)
            clean_title = re.sub(r"<[^>]+>", "", doc_title_raw).strip()
            if clean_title:
                doc_list.append((doc_id, clean_title))

    # 2. 抽取課程主頁或大綱直接掛載的檔案下載連結 (/filedownload/{id})
    direct_files = []
    seen_file_urls = set()
    for _, page_html in html_pages:
        fd_matches = re.findall(r'href=["\'](/filedownload/(\d+))["\'][^>]*>(.*?)</a>', page_html, re.DOTALL)
        for fd_url, _, ftext in fd_matches:
            full_fd_url = urllib.parse.urljoin(BASE_URL, fd_url)
            if full_fd_url in seen_file_urls:
                continue
            clean_ftext = clean_attachment_filename(ftext)
            if clean_ftext:
                seen_file_urls.add(full_fd_url)
                direct_files.append({
                    "url": full_fd_url,
                    "filename": clean_ftext,
                    "expected_size": 0,
                })

    if not doc_list and not direct_files:
        print(f"  ℹ️ [{cname}] 尚無任何已上傳之上課教材或附件。")
        return empty_res

    print(f"  🔍 發現 {len(doc_list)} 份教材節點與 {len(direct_files)} 份直接附件，開始掃描下載連結...")

    results = {"downloaded": [], "skipped": [], "failed": [], "downloaded_items": [], "path_map": {}}

    # 處理直接附件
    for d_idx, d_item in enumerate(direct_files, 1):
        res = download_file_if_missing(
            session,
            d_item["url"],
            target_dir,
            expected_fn=d_item["filename"],
            expected_size=d_item["expected_size"],
            prefix_label=f"[附件 {d_idx}/{len(direct_files)}] ",
        )
        _record_download_result(results, res, cname, "course_attachment")

    # 處理文檔節點
    for idx, (doc_id, doc_title) in enumerate(doc_list, 1):
        doc_page_url = f"{BASE_URL}/media/doc/{doc_id}"
        try:
            r_doc = session.get(doc_page_url, timeout=15)
            if r_doc.status_code != 200:
                print(f"  ⚠️ [{idx}/{len(doc_list)}] 無法存取文檔頁面 ({doc_id})")
                results["failed"].append(f"{doc_title} (HTTP {r_doc.status_code})")
                continue

            files_to_download = []

            # 類型 1: 內嵌附件清單 original: [{"id":"...", "filename":"...", "size":"..."}]
            orig_match = re.search(r"original:\s*(\[[^\]]+\])", r_doc.text)
            if orig_match:
                try:
                    files_meta = json.loads(orig_match.group(1))
                    for fm in files_meta:
                        fid = fm.get("id")
                        fname = fm.get("filename") or fm.get("name")
                        fsize = int(fm.get("size", 0) or 0)
                        files_to_download.append({
                            "url": f"{BASE_URL}/filedownload/{fid}",
                            "filename": clean_attachment_filename(fname),
                            "expected_size": fsize,
                        })
                except Exception:
                    pass

            # 類型 2: /filedownload/ 連結
            if not files_to_download:
                fd_links = re.findall(r'href=["\'](/filedownload/(\d+))["\'][^>]*>(.*?)</a>', r_doc.text, re.DOTALL)
                for fd_url, _, ftext in fd_links:
                    clean_ftext = clean_attachment_filename(ftext, fallback_name=doc_title)
                    files_to_download.append({
                        "url": urllib.parse.urljoin(BASE_URL, fd_url),
                        "filename": clean_ftext,
                        "expected_size": 0,
                    })

            # 類型 3: /media/docDownload 或 /media/download
            if not files_to_download:
                dl_match = re.search(r'href=["\'](/media/(?:download|docDownload)/\d+/[^"\']*)["\']', r_doc.text)
                if dl_match:
                    files_to_download.append({
                        "url": urllib.parse.urljoin(BASE_URL, dl_match.group(1)),
                        "filename": None,
                        "expected_size": 0,
                    })

            if not files_to_download:
                print(f"  ℹ️ [{idx}/{len(doc_list)}] {doc_title}：無附件檔案（純文字講義或線上資源）")
                continue

            for f_item in files_to_download:
                res = download_file_if_missing(
                    session,
                    f_item["url"],
                    target_dir,
                    expected_fn=f_item["filename"],
                    fallback_title=doc_title,
                    expected_size=f_item["expected_size"],
                    prefix_label=f"[{idx}/{len(doc_list)}] ",
                )
                _record_download_result(results, res, cname, "material")

        except Exception as e:
            print(f"  ❌ [{idx}/{len(doc_list)}] 處理教材失敗 ({doc_title}): {e}")
            results["failed"].append(f"{doc_title} ({e})")

    return results


def download_extra_attachments(session, course, attachments, source_label="bulletin"):
    """下載來自公告專區或作業專區的附件，並回傳已對應之本地相對路徑表"""
    results = {"downloaded": [], "skipped": [], "failed": [], "downloaded_items": [], "path_map": {}}
    if not attachments:
        return results

    cname = course["name"]
    target_dir = course["target_dir"]
    is_hw_source = source_label == "homework"

    print(f"\n  📎 檢查 [{cname}] {source_label} 附件（共 {len(attachments)} 份）...")
    seen_urls = set()
    for idx, att in enumerate(attachments, 1):
        raw_url = att.get("url") or ""
        if not raw_url:
            continue
        full_url = urllib.parse.urljoin(BASE_URL, raw_url)
        if full_url in seen_urls:
            continue
        seen_urls.add(full_url)

        fn = clean_attachment_filename(att.get("filename") or att.get("raw_text") or "")
        title = att.get("title") or ""
        hw_flag = is_hw_source or is_homework_attachment(fn, title)

        res = download_file_if_missing(
            session,
            full_url,
            target_dir,
            expected_fn=fn,
            fallback_title=title,
            is_hw=hw_flag,
            prefix_label=f"[{source_label} {idx}/{len(attachments)}] ",
        )
        _record_download_result(results, res, cname, source_label, extra_meta={"title": title})
    return results


def _record_download_result(results, res, course_name, source, extra_meta=None):
    status = res.get("status")
    fn = res.get("filename")
    rel_path = res.get("rel_path")
    url = res.get("url")

    if rel_path:
        if url:
            results["path_map"][url] = rel_path
        if fn:
            results["path_map"][fn.lower()] = rel_path

    if status == "downloaded":
        results["downloaded"].append(fn)
        item = {
            "course": course_name,
            "filename": fn,
            "path": rel_path,
            "source": source,
        }
        if extra_meta:
            item.update(extra_meta)
        results["downloaded_items"].append(item)
    elif status == "skipped":
        results["skipped"].append(fn)
    else:
        err = res.get("error") or "unknown error"
        results["failed"].append(f"{fn} ({err})")


def sync_all_materials(
    session=None,
    courses=None,
    bulletin_attachments_by_cid=None,
    homework_attachments_by_cid=None,
):
    """對所有修習課程執行教材、公告附件與作業附件全量自動同步"""
    print("\n=======================================================")
    print("   國立中央大學 eeclass 課程教材與附件全量自動同步")
    print("=======================================================")

    if session is None:
        session = create_session()

    if not session:
        print("❌ 無法建立有效的 eeclass 登入 Session。")
        return {
            "downloaded": [],
            "skipped": [],
            "failed": [],
            "downloaded_items": [],
            "path_map": {},
        }

    course_list = build_course_list(courses)
    if not course_list:
        print("⚠️ 找不到任何具備 eeclass_id 的課程，請先執行 eeclass_crawler.py 建立修課清單。")
        return {
            "downloaded": [],
            "skipped": [],
            "failed": [],
            "downloaded_items": [],
            "path_map": {},
        }

    bulletin_map = bulletin_attachments_by_cid or {}
    homework_map = homework_attachments_by_cid or {}

    total_results = {
        "downloaded": [],
        "skipped": [],
        "failed": [],
        "downloaded_items": [],
        "path_map": {},
    }

    for course in course_list:
        cid = str(course["id"])

        # 1. 教材專區與課程主頁
        res = download_course_materials(session, course)
        _merge_results(total_results, res)

        # 2. 公告附件
        if bulletin_map.get(cid):
            b_res = download_extra_attachments(session, course, bulletin_map[cid], source_label="bulletin")
            _merge_results(total_results, b_res)

        # 3. 作業專區附件
        if homework_map.get(cid):
            h_res = download_extra_attachments(session, course, homework_map[cid], source_label="homework")
            _merge_results(total_results, h_res)

    print("\n=======================================================")
    print("   🎉 全校課程教材與附件同步作業完成！")
    print(f"   • 新增下載：{len(total_results['downloaded'])} 份新檔案")
    print(f"   • 本地已有：{len(total_results['skipped'])} 份檔案")
    print(f"   • 失敗/錯誤：{len(total_results['failed'])} 份")
    print("=======================================================")
    return total_results


def _merge_results(total, part):
    total["downloaded"].extend(part.get("downloaded", []))
    total["skipped"].extend(part.get("skipped", []))
    total["failed"].extend(part.get("failed", []))
    total["downloaded_items"].extend(part.get("downloaded_items", []))
    total["path_map"].update(part.get("path_map", {}))


def main():
    sync_all_materials()


if __name__ == "__main__":
    main()
