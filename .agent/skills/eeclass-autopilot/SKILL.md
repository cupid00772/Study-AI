---
name: eeclass-autopilot
description: End-to-end NCU eeclass sync, organization, triage, and verified homework drafting workflow integrated with academic_tracker.json and Task Commander. Trigger this skill whenever the user asks to "更新 eeclass", "同步 eeclass", "整理 eeclass", "整理 eeclass 教材與公告", "寫 eeclass 作業", "幫我寫作業", "檢查 eeclass 最新公告與作業", "抓取 eeclass 講義", "eeclass autopilot", or wants to pull latest NCU course updates, download bulletin/homework attachments, triage missing study materials, or draft verified homework solutions linked into Task Commander.
version: 1.0.0
---

# eeclass Autopilot (NCU eeclass 同步整理與作業實作工作流)

This skill connects live NCU eeclass synchronization (`_Tools/eeclass_crawler.py` & `_Tools/download_course_materials.py`), material/announcement organization, verified homework drafting, and Task Commander hot-reload (`academic_tracker.json`) into a single reliable workflow.

---

## 核心原則與安全邊界 (Core Principles & Boundaries)

1. **嚴格使用相對路徑**：所有輸出文件、圖片連結、`academic_tracker.json` 的 `promptFile` / `deliverableFile` / `path` 欄位，以及腳本參數一律使用相對於專案根目錄的 POSIX 相對路徑（如 `Reference/NCU_Classes/經濟學/Homework/作業(CH21).pdf`），確保跨裝置同步不失效。
2. **先查參考資料，再行驗證**：撰寫作業前必須先讀取 `./Reference/NCU_Classes/<科目>/` 的題本、課堂投影片、範例報告與 `./Study_Materials/<科目>/` 既有章節筆記。遇到圖表題（`Refer to Figure ...`）務必以視覺方式檢視 PDF 頁面；遇到數學、統計、經濟計算題一律用 Python 驗算；程式作業一律實際編譯並執行測試案例。
3. **只草擬與驗算，絕不代為線上送出**：本 Skill 的「寫作業」終點是產出經完整驗算的詳解／草稿／程式碼並掛載到 Task Commander 供使用者審核。**絕不**透過爬蟲或瀏覽器自動化代按 eeclass「開始測驗／交卷／上傳檔案」，避免誤觸單次測驗機會或違反平台與學術規範。作業未經使用者實際繳交前，也不可將 `academic_tracker.json` 內的 `status` 誤標為 `completed`。
4. **先回報清單，再批次動工（除非使用者已點名項目）**：同步後先以結構化摘要呈現最新公告、未整理講義與待寫作業，讓使用者決定要將哪些講義交給 **Study Material Generator**、以及要開寫哪幾份作業。若使用者在當次指令中已明確指定作業（例如「更新 eeclass 並幫我寫經濟學 CH21 作業」），則同步後直接執行該指定作業，其餘項目於結尾列出供選。

---

## 工作流程 (4-Phase Workflow)

### Phase 1：全量同步與深度萃取

1. 執行統一同步指令（包含儀表板、各科近期公告 `ajaxAuth` 全文與附件、作業專區與測驗專區、以及全課程講義/附件下載）：
   ```powershell
   python _Tools/eeclass_crawler.py --full
   ```
   - 若僅需快速檢查公告與作業清單而不掃描大型講義，可改用 `python _Tools/eeclass_crawler.py`。
   - 若出現登入失敗或 Cookie 失效，立即停止並回報使用者更新 `_Tools/.eeclass_config.json` 的帳號或 `PHPSESSID` Cookie，勿嘗試繞過認證。
2. 讀取產出的結構化報告 `./_Temp/eeclass_sync_report.json`，並必要時對照 `./academic_tracker.json` 確認細節。
   - 報告已自動整理：`newAnnouncements`、`recentAnnouncements`（含完整內文與附件檔名）、`pendingAssignments`（含原始期限校正與本地 `promptFile`）、`upcomingExams`、`newlyDetectedExams`、`downloads` 與 `unorganizedMaterials`。
3. 確認公告內文是否有「未自動建檔但具時效性」的行動項目（例如必填外部問卷 Google Forms 連結、助教補交規定、彈性週／考場注意事項），一併納入 Phase 2 彙報。

---

### Phase 2：結構化整理與互動確認 (Triage Briefing)

向使用者輸出條理清楚的同步簡報，至少涵蓋四個區塊：

1. **待辦作業與期限清單**：表格列出科目、作業名稱、**原始分數期限 vs. 補交期限**（若有）、剩餘天數、題本是否已就位 (`promptFile`)、詳解是否已產出 (`deliverableFile`)。
2. **近期重要公告與行動提醒**：條列最近 14 天內含實質行動的公告（問卷截止日、補交規則、成績複查表單、考場座位表等），附可點擊檔案連結或外部連結。
3. **考試日程與考前倒數**：列出 `upcomingExams` 與本次從公告自動偵測新增的 `newlyDetectedExams`（請使用者確認日期／時段／範圍是否需微調）。
4. **教材歸檔與待整理筆記清單**：
   - 回報本次新下載的檔案與儲存位置。
   - 列出 `unorganizedMaterials`（已下載於 `Reference/NCU_Classes/` 但尚未在 `Study_Materials/` 建立對應章節筆記的講義）。

接著確認下一步（若使用者本輪尚未指定）：
- 哪些未整理講義要呼叫 **Study Material Generator**（`.agent/skills/study-material-generator/SKILL.md`）產出章節筆記？
- 哪些待辦作業要立即進入 Phase 3 開寫？

---

### Phase 3：分類寫作業與嚴謹驗算

在動筆前，依作業型態讀取 `./.agent/skills/eeclass-autopilot/references/homework-templates.md` 取得對應模板與驗算規範：

| 作業型態 | 典型例子 | 必做查核與驗證 | 標準產出路徑 |
| :--- | :--- | :--- | :--- |
| **選擇／線上測驗題本 PDF** | 經濟學 CH 作業 PDF | 視覺讀取 PDF 含圖表頁；對照課堂講義與教材；數值與圖形座標以 Python 驗算；必要時擷取圖表至 `figures/` | `Test_Bank/Exam_paper/NCU_<Course>/<Slug>_Solution.md` |
| **計算／手寫申論作業** | 統計學、微積分、作業系統作業 | Python / SymPy 逐題精確驗算（常態查表題同時附 Z 表 4 位小數與精確值）；提供可直接謄寫的 Submission-Ready 解答＋中文觀念與易錯提醒 | `Test_Bank/Exam_paper/NCU_<Course>/<Slug>_Solution.md` |
| **實習／實驗心得報告** | 通識地球物理實習報告 | 先讀取同資料夾內老師範例 `.docx`/`.pdf` 與實測照片；對齊評分重點產出結構化草稿（若使用者要求 `.docx` 再另行轉檔） | `Reference/NCU_Classes/<科目>/<報告名>_草稿.md`（或指定路徑） |
| **程式設計作業** | 資料結構程式作業 | 詳讀規格書 PDF 與範例程式碼；實作於指定專案／`coding_files/`；實際編譯並跑邊界測資驗證通過 | `coding_files/<課程>_<作業名>/`（附說明文件） |

**防錯檢查（寫完必檢）**：
- 檢查 LaTeX 語法與字面金錢符號：prose 中的字面美元金額寫 `\$50`（避免兩個未跳脫 `$` 誤觸 KaTeX 數學模式）；公式使用 `$...$` 或獨立行 `$$...$$`。
- 檢查所有題號、選項字母、圖表點位（例如 Figure A/B 的截距與切點座標）與原始 PDF 100% 一致，無漏題或錯位。
- 檢查所有檔案連結皆為相對路徑，點選可正確開啟。

---

### Phase 4：寫入 Tracker 與 Task Commander 即時聯動

詳細 JSON Schema 請參閱 `./.agent/skills/eeclass-autopilot/references/tracker-schema.md`。每次完成作業詳解或教材更新後，**必須同步更新以下兩個檔案**：

1. `./academic_tracker.json`
2. `./task-commander/src/data/defaultTracker.json`

更新要點：
- 在 `assignments[]` 對應作業物件填入 `promptFile`、`deliverableFile`、`updatedAt`，並確保 `dueDate` 為原始分數期限（若有補交期限則於 `description` 註明）。**維持原 `status`（`pending` 或 `in_progress`），留待使用者實際繳交後再標記 `completed`**。
- 在 `deliverables[]` 追加或更新對應成果物件（`certified: true`、相對 `path`、`updatedAt: "YYYY-MM-DD"`、精準 `summary` 與 `tags`），讓 Task Commander 桌面端 300ms 內熱重載並顯示於 AI 成果庫。
- 若 Phase 2 中有呼叫 **Study Material Generator** 生成新章節筆記，同樣確認新筆記已登記進 `deliverables[]` 與該科 `_INDEX.md`。

完成後簡潔回報：
- 產出的詳解／筆記檔案連結與關鍵答案摘要（如快速對照表或驗算結果）
- 已同步更新的 `academic_tracker.json` 欄位摘要
- 提醒使用者審核後再至 eeclass 頁面完成繳交／作答（附 eeclass 作業連結）。

---

## 跨學期維護指引

- 新學期換課時，`eeclass_crawler.py` 與 `download_course_materials.py` 會自動從儀表板抓取新課程 ID 並於 `Reference/NCU_Classes/<課名>/` 建立目錄，無需修改程式碼。
- 若想為新學期課程補充精確教室、上課時間、學分數或自訂主題色，只需建立或編輯 `_Tools/.eeclass_courses.json`（以 `eeclass_id` 為 key 覆寫對應欄位）即可。

