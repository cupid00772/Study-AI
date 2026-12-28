#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
中央大學官方校曆與選課日程同步工具 (NCU Academic Calendar & Course Selection Sync)
依據國立中央大學 115 學年度官方公告文件彙整並同步至 academic_tracker.json 與 defaultTracker.json：
  1. 115 學年度校曆 (第 822 次行政會議通過, calendar115_09.pdf)
  2. 115(二) 課務相關日程表 & 選課相關資訊 (2026/11/30 更新, COUR_S.pdf / crs_info.pdf)
  3. 115 學年度第 2 學期舊生註冊通知 (2026/11/20 修訂)
  4. 115 學年度寒假補休日期公告 (2026/11/13 公告)
"""

from datetime import datetime
import json
import os

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TRACKER_FILE = os.path.join(REPO_ROOT, "academic_tracker.json")
DEFAULT_TRACKER_FILE = os.path.join(REPO_ROOT, "task-commander", "src", "data", "defaultTracker.json")

NCU_COURSE_SYSTEM_URL = "https://cis.ncu.edu.tw/Course/"
NCU_CURRICULUM_NOTICE_URL = "https://pdc.adm.ncu.edu.tw/p/406-1019-14756,r498.php?Lang=zh-tw"
NCU_REGISTRATION_NOTICE_URL = "https://pdc.adm.ncu.edu.tw/p/406-1019-14795,r497.php?Lang=zh-tw"
NCU_CALENDAR_PAGE_URL = "https://pdc.adm.ncu.edu.tw/p/412-1019-1725.php?Lang=zh-tw"
NCU_FIRSTBANK_TUITION_URL = "https://eschool.firstbank.com.tw"

# 中央大學官方校曆與 115-2 選課／註冊重要日程 (115 學年度 2026 ~ 2027)
NCU_CALENDAR_EVENTS = [
    # ===== 115-1 已結束之主要里程碑 =====
    {
        "id": "ncu-115-1-start",
        "title": "115-1 註冊與開始上課日",
        "category": "Milestone",
        "startDate": "2026-09-07",
        "endDate": "2026-09-07",
        "scope": "全校",
        "description": "國立中央大學 115 學年度第 1 學期全校學生註冊與開始上課",
        "isMajor": True,
        "link": NCU_CALENDAR_PAGE_URL,
    },
    {
        "id": "ncu-115-1-midterm",
        "title": "115-1 期中成績評量週",
        "category": "Official_Exam",
        "startDate": "2026-10-27",
        "endDate": "2026-11-02",
        "scope": "全校課程",
        "description": "115 學年度第 1 學期期中評量週（10/27–30、11/02，由各授課教師自行排定）",
        "isMajor": True,
        "link": NCU_CALENDAR_PAGE_URL,
    },
    {
        "id": "ncu-115-sports-day",
        "title": "全校運動大會（全校停課）",
        "category": "Holiday",
        "startDate": "2026-11-11",
        "endDate": "2026-11-11",
        "scope": "全校",
        "description": "國立中央大學全校運動會，全校停課 1 日",
        "isMajor": True,
        "link": NCU_CALENDAR_PAGE_URL,
    },
    {
        "id": "ncu-115-2-mentor-counseling",
        "title": "115-2 導師輔導學生選課",
        "category": "Course_Selection",
        "startDate": "2026-11-30",
        "endDate": "2026-12-18",
        "scope": "大學部學生",
        "description": "導師密碼卡線上化，大學部學生選課前須完成導師輔導選課程序（Portal → 服務櫃台 → 學務專區 → 導師輔導）",
        "isMajor": True,
        "link": NCU_CURRICULUM_NOTICE_URL,
    },
    {
        "id": "ncu-115-1-eval",
        "title": "115-1 線上教學評量",
        "category": "Milestone",
        "startDate": "2026-11-30",
        "endDate": "2026-12-19",
        "timeNote": "09:00 ~ 23:59",
        "scope": "全校學生",
        "description": "115-1 學期線上教學評量填寫期間",
        "isMajor": False,
        "link": NCU_CURRICULUM_NOTICE_URL,
    },
    {
        "id": "ncu-115-2-course-selection",
        "title": "115-2 課程初選（網路初選）",
        "category": "Course_Selection",
        "startDate": "2026-12-11",
        "endDate": "2026-12-18",
        "timeNote": "09:00 ~ 23:59",
        "scope": "全校學生",
        "description": "115 學年度第 2 學期網路選課初選階段（選課系統 > 課程加退選 > 選課）；截止後批次分發一次",
        "isMajor": True,
        "link": NCU_COURSE_SYSTEM_URL,
    },
    {
        "id": "ncu-115-1-final",
        "title": "115-1 期末成績評量週",
        "category": "Official_Exam",
        "startDate": "2026-12-21",
        "endDate": "2026-12-24",
        "scope": "全校課程",
        "description": "115 學年度第 1 學期期末成績評量週（由各授課教師自行排定日程）",
        "isMajor": True,
        "link": NCU_CALENDAR_PAGE_URL,
    },
    {
        "id": "ncu-115-winter-break",
        "title": "115 學年度寒假（含行憲紀念日）",
        "category": "Holiday",
        "startDate": "2026-12-25",
        "endDate": "2027-02-14",
        "scope": "全校",
        "description": "115 學年度寒假開始（12/25 行憲紀念日放假 1 日），至 2027/02/14 止，02/15 正式開學上課",
        "isMajor": True,
        "link": NCU_CALENDAR_PAGE_URL,
    },
    # ===== 寒假至 115-2 開學前關鍵選課與註冊繳費 =====
    {
        "id": "ncu-115-2-tuition-waiver",
        "title": "115-2 舊生學雜費減免申請",
        "category": "Milestone",
        "startDate": "2026-12-14",
        "endDate": "2027-01-15",
        "timeNote": "01/15 截止",
        "scope": "舊生（符合資格者）",
        "description": "Portal → 服務櫃台 → 學務專區 → 就學補助 → 學雜費減免申請並繳件至生輔組（已繳費或辦貸款者無法補辦）",
        "isMajor": False,
        "link": NCU_REGISTRATION_NOTICE_URL,
    },
    {
        "id": "ncu-115-1-grades-due",
        "title": "115-1 教師繳交學期成績截止",
        "category": "Milestone",
        "startDate": "2027-01-15",
        "endDate": "2027-01-15",
        "scope": "全校課程",
        "description": "115-1 學期教師繳交成績最終截止日；另個人通訊地址異動須於 01/09 前至學籍系統修訂",
        "isMajor": False,
        "link": NCU_CALENDAR_PAGE_URL,
    },
    {
        "id": "ncu-115-2-student-loan",
        "title": "115-2 就學貸款受理與繳件",
        "category": "Milestone",
        "startDate": "2027-01-18",
        "endDate": "2027-02-17",
        "timeNote": "02/17 截止",
        "scope": "申貸學生",
        "description": "02/17 前下載繳費單至臺銀申貸，並將撥款通知書第二聯繳至生輔組；延修生／研究生預估學分至 01/29 中午止",
        "isMajor": False,
        "link": NCU_REGISTRATION_NOTICE_URL,
    },
    {
        "id": "ncu-115-2-tuition-payment",
        "title": "115-2 學雜費繳費單下載與繳費",
        "category": "Milestone",
        "startDate": "2027-01-26",
        "endDate": "2027-02-14",
        "timeNote": "臨櫃至 02/12；ATM／刷卡／超商至 02/14",
        "scope": "全校舊生",
        "description": "01/26 起於 Portal 或第一銀行第 e 學雜費入口網下載繳費單；逾期未繳且未辦延緩註冊或休學者即令退學。每學期須同步至學籍系統確認學籍資料",
        "isMajor": True,
        "link": NCU_FIRSTBANK_TUITION_URL,
    },
    {
        "id": "ncu-115-2-dorm-abandon",
        "title": "放棄 115-2 住宿／退宿截止日",
        "category": "Milestone",
        "startDate": "2027-01-31",
        "endDate": "2027-01-31",
        "timeNote": "退宿至 12:00 前",
        "scope": "住宿生",
        "description": "不續住 115-2 宿舍者須於 01/31 前線上填寫放棄住宿切結書並於中午 12:00 前完成退宿，逾期將扣 1/7 學期住宿費",
        "isMajor": False,
        "link": NCU_REGISTRATION_NOTICE_URL,
    },
    {
        "id": "ncu-115-2-minor-credit-transfer",
        "title": "115-2 輔系／雙主修／學分學程／抵免申請",
        "category": "Milestone",
        "startDate": "2027-02-01",
        "endDate": "2027-02-26",
        "scope": "全校學生",
        "description": "115-2 學期 02/01 開始；受理輔系、雙主修、第二專長、學分學程、學分抵免與抵修免修申請（實際受理時間依各系所公告為準）",
        "isMajor": False,
        "link": NCU_CALENDAR_PAGE_URL,
    },
    {
        "id": "ncu-115-2-preselect-result",
        "title": "115-2 初選分發結果公告",
        "category": "Course_Selection",
        "startDate": "2027-02-02",
        "endDate": "2027-02-02",
        "timeNote": "16:00 前公告",
        "scope": "全校學生",
        "description": "至「選課系統 > 個人功能表 > 選課結果」查詢初選中選結果（課程密碼卡於 01/26 送交各系所辦公室）",
        "isMajor": True,
        "link": NCU_COURSE_SYSTEM_URL,
    },
    {
        "id": "ncu-115-cny-holiday",
        "title": "農曆春節連假（含小年夜、除夕及補假）",
        "category": "Holiday",
        "startDate": "2027-02-04",
        "endDate": "2027-02-10",
        "scope": "全校",
        "description": "02/04 小年夜、02/05 除夕、02/06–08 春節、02/09–10 春節補假；另 01/08、01/25、02/03 為本校寒假補休日，教務處全面暫停服務",
        "isMajor": True,
        "link": NCU_CALENDAR_PAGE_URL,
    },
    {
        "id": "ncu-115-2-add-drop",
        "title": "115-2 網路加退選（含校際選課）",
        "category": "Course_Selection",
        "startDate": "2027-02-10",
        "endDate": "2027-02-24",
        "timeNote": "09:00 ~ 23:59（02/12 起每日 07:00~09:00 分發）",
        "scope": "全校學生",
        "description": "02/10–11 開放選課尚未分發；02/12(五)–02/25(四) 每日 07:00~09:00 系統暫停進行分發（落選須重新加選）。大一～大三至少修 16 學分，減修須於加退選截止前申請；最後一日請勿加選可能衝堂／同課號課程",
        "isMajor": True,
        "link": NCU_COURSE_SYSTEM_URL,
    },
    {
        "id": "ncu-115-2-start",
        "title": "115-2 註冊與開始上課日",
        "category": "Milestone",
        "startDate": "2027-02-15",
        "endDate": "2027-02-15",
        "timeNote": "週一正式開學",
        "scope": "全校",
        "description": "國立中央大學 115 學年度第 2 學期全校學生註冊、正式開始上課；同日為休退學退還全額學雜費截止日（友善校園週 02/15–19）",
        "isMajor": True,
        "link": NCU_REGISTRATION_NOTICE_URL,
    },
    {
        "id": "ncu-115-2-last-dispatch",
        "title": "115-2 加退選最後一次課程分發（不開放選課）",
        "category": "Course_Selection",
        "startDate": "2027-02-25",
        "endDate": "2027-02-25",
        "timeNote": "07:00 ~ 09:00 分發",
        "scope": "全校學生",
        "description": "當日僅執行最後一次分發、不開放網路加退選；若仍有衝堂或同課號課程將由系統全部強制退選",
        "isMajor": True,
        "link": NCU_COURSE_SYSTEM_URL,
    },
    {
        "id": "ncu-115-2-manual-add-drop",
        "title": "115-2 人工加退選申請",
        "category": "Course_Selection",
        "startDate": "2027-02-26",
        "endDate": "2027-03-03",
        "timeNote": "02/26 09:00 ~ 03/03 17:00",
        "scope": "全校學生",
        "description": "至選課系統印製申請表、任課教師簽章、繳交每次 100 元手續費（出納組現金或課務組悠遊卡）後送課務組；02/26 亦為台聯大校際選課收件、延緩註冊及兵役異動截止日",
        "isMajor": True,
        "link": NCU_CURRICULUM_NOTICE_URL,
    },
    {
        "id": "ncu-115-2-confirm-selection",
        "title": "115-2 線上確認選課結果",
        "category": "Course_Selection",
        "startDate": "2027-02-26",
        "endDate": "2027-03-04",
        "timeNote": "必辦線上確認",
        "scope": "全校學生",
        "description": "至「選課系統 > 個人功能表 > 選課結果」完成確認；未於規定期限內確認者，以電腦系統為依據，不得有異議",
        "isMajor": True,
        "link": NCU_COURSE_SYSTEM_URL,
    },
    {
        "id": "ncu-115-228-holiday",
        "title": "和平紀念日暨補假",
        "category": "Holiday",
        "startDate": "2027-02-28",
        "endDate": "2027-03-01",
        "scope": "全校",
        "description": "02/28 和平紀念日放假 1 日，03/01(一) 補假 1 日",
        "isMajor": False,
        "link": NCU_CALENDAR_PAGE_URL,
    },
    # ===== 115-2 學期中與期末重要日程 =====
    {
        "id": "ncu-115-2-credit-fee",
        "title": "115-2 繳交學分費",
        "category": "Milestone",
        "startDate": "2027-03-10",
        "endDate": "2027-03-23",
        "scope": "研究生／延修生／師培等",
        "description": "須繳交學分費者（研究生、選讀學分生、師培課程、修習 9 學分以內延修生）至出納組網頁印製繳費單繳費",
        "isMajor": False,
        "link": NCU_CURRICULUM_NOTICE_URL,
    },
    {
        "id": "ncu-116-dorm-apply",
        "title": "116 學年度大學部宿舍線上申請",
        "category": "Milestone",
        "startDate": "2027-03-22",
        "endDate": "2027-03-29",
        "scope": "大學部學生",
        "description": "116 學年度大學部宿舍線上申請期間；另 03/26 為休退學退還 2/3 學雜費截止日",
        "isMajor": True,
        "link": NCU_CALENDAR_PAGE_URL,
    },
    {
        "id": "ncu-115-2-withdraw",
        "title": "115-2 課程停修申請",
        "category": "Course_Selection",
        "startDate": "2027-03-29",
        "endDate": "2027-05-07",
        "timeNote": "03/29 09:00 ~ 05/07 17:00",
        "scope": "全校學生",
        "description": "至選課系統印製申請表，經任課教師與系主管簽章後送課務組；每學期限 1 科且不得低於最低應修學分，已減修者不得停修，成績單登錄 W",
        "isMajor": True,
        "link": NCU_CURRICULUM_NOTICE_URL,
    },
    {
        "id": "ncu-115-2-spring-break",
        "title": "兒童節／清明連假暨校際活動週停課",
        "category": "Holiday",
        "startDate": "2027-04-04",
        "endDate": "2027-04-07",
        "scope": "全校",
        "description": "04/04 兒童節、04/05 清明節、04/06 兒童節補假、04/07(三) 校際活動週停課 1 日（不停班）",
        "isMajor": True,
        "link": NCU_CALENDAR_PAGE_URL,
    },
    {
        "id": "ncu-115-2-midterm",
        "title": "115-2 期中成績評量週",
        "category": "Official_Exam",
        "startDate": "2027-04-08",
        "endDate": "2027-04-14",
        "scope": "全校課程",
        "description": "115 學年度第 2 學期期中評量週（04/08–09、04/12–14，評量時間由各授課教師自行安排）",
        "isMajor": True,
        "link": NCU_CALENDAR_PAGE_URL,
    },
    {
        "id": "ncu-115-2-summer-dorm",
        "title": "大學部暑宿線上申請",
        "category": "Milestone",
        "startDate": "2027-04-26",
        "endDate": "2027-05-03",
        "scope": "大學部學生",
        "description": "115 學年度大學部暑期住宿線上申請；另 04/30(五) 勞動節補假、05/01(六) 勞動節放假",
        "isMajor": False,
        "link": NCU_CALENDAR_PAGE_URL,
    },
    {
        "id": "ncu-115-2-transfer-dept",
        "title": "轉系所／校學士計畫申請",
        "category": "Milestone",
        "startDate": "2027-05-01",
        "endDate": "2027-05-14",
        "scope": "全校學生",
        "description": "受理 116 學年度轉系所及校學士計畫（含異動）申請；另 05/07 為休退學退還 1/3 學雜費截止日",
        "isMajor": False,
        "link": NCU_CALENDAR_PAGE_URL,
    },
    {
        "id": "ncu-116-1-counseling-eval",
        "title": "116-1 導師輔導選課／教學評量／暑修第 1 期登記",
        "category": "Course_Selection",
        "startDate": "2027-05-10",
        "endDate": "2027-05-29",
        "scope": "全校學生",
        "description": "導師輔導選課 05/10–05/28、115-2 線上教學評量 05/10–05/29、暑修第 1 期登記 05/10–05/20；05/14 校慶活動日",
        "isMajor": True,
        "link": NCU_CALENDAR_PAGE_URL,
    },
    {
        "id": "ncu-116-1-preselect",
        "title": "116-1 次學期課程初選",
        "category": "Course_Selection",
        "startDate": "2027-05-21",
        "endDate": "2027-05-28",
        "scope": "全校學生",
        "description": "116 學年度第 1 學期網路課程初選；05/21 大學部提前畢業申請截止、05/22 全校畢業典禮、05/28 第 2 學期休學申請截止",
        "isMajor": True,
        "link": NCU_COURSE_SYSTEM_URL,
    },
    {
        "id": "ncu-115-2-final",
        "title": "115-2 期末成績評量週",
        "category": "Official_Exam",
        "startDate": "2027-05-31",
        "endDate": "2027-06-04",
        "scope": "全校課程",
        "description": "115 學年度第 2 學期期末成績評量週（評量時間由各授課教師自行安排）",
        "isMajor": True,
        "link": NCU_CALENDAR_PAGE_URL,
    },
    {
        "id": "ncu-115-summer-break",
        "title": "暑假開始（含暑修第 1 期開課）",
        "category": "Holiday",
        "startDate": "2027-06-07",
        "endDate": "2027-08-31",
        "scope": "全校",
        "description": "115 學年度暑假開始，同日暑修第 1 期上課（06/07–07/09）；06/09 校慶紀念日暨端午節放假 1 日；暑修第 2 期登記 06/14–06/24、上課 07/12–08/13",
        "isMajor": True,
        "link": NCU_CALENDAR_PAGE_URL,
    },
    {
        "id": "ncu-115-2-grades-due",
        "title": "115-2 教師繳交學期成績截止",
        "category": "Milestone",
        "startDate": "2027-06-25",
        "endDate": "2027-06-25",
        "scope": "全校課程",
        "description": "115 學年度第 2 學期教師繳交成績最終截止日；115-2 學期於 07/31 終了",
        "isMajor": False,
        "link": NCU_CALENDAR_PAGE_URL,
    },
]


def _update_json_file(file_path, now_iso):
    if not os.path.exists(file_path):
        print(f"Warning: {file_path} not found, skipped.")
        return False

    with open(file_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    data["academic_year"] = "115"
    data["calendar_events"] = NCU_CALENDAR_EVENTS
    data["last_updated"] = now_iso

    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")

    print(f"Updated {len(NCU_CALENDAR_EVENTS)} calendar events -> {os.path.relpath(file_path, REPO_ROOT)}")
    return True


def sync_calendar():
    now_iso = datetime.now().astimezone().isoformat()
    ok_main = _update_json_file(TRACKER_FILE, now_iso)
    _update_json_file(DEFAULT_TRACKER_FILE, now_iso)
    return ok_main


if __name__ == "__main__":
    raise SystemExit(0 if sync_calendar() else 1)
