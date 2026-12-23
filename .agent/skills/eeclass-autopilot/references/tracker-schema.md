# academic_tracker.json 與 Task Commander 聯動規範

Task Commander 透過 Electron `fs.watch` 監控根目錄 `academic_tracker.json`，並以 `task-commander/src/data/defaultTracker.json` 作為 Web/靜態回退資料來源。寫入時**兩者須保持同步**，且所有路徑一律為相對於專案根目錄的 POSIX 相對路徑（以 `/` 分隔）。

---

## 1. `assignments[]` 物件更新規範

找到對應作業（依 `id` 或 `course` + `title`）後更新以下欄位：

```json
{
  "id": "hw-41725-exam-13618",
  "course": "經濟學",
  "title": "作業(CH21)",
  "dueDate": "2026-12-13",
  "status": "pending",
  "grade": "",
  "description": "eeclass 測驗專區作業（原始分數期限 12/13 23:30；補交至 12/16 21:00，80% 計分）",
  "link": "https://ncueeclass.ncu.edu.tw/course/exam/13618",
  "promptFile": "Reference/NCU_Classes/經濟學/Homework/作業(CH21).pdf",
  "deliverableFile": "Test_Bank/Exam_paper/NCU_Economics/CH21_test_Solution.md",
  "updatedAt": "2026-12-09T21:00:00+08:00"
}
```

- **`dueDate`**：若公告區分原始分數期限與補交期限，以**原始分數期限**為 `dueDate`，並於 `description` 註明補交期限與扣分比例。
- **`status`**：產出詳解草稿後保持 `pending`（或 `in_progress`），**不應**在未繳交前改為 `completed`；待使用者於 eeclass 實際完成繳交，下次同步爬蟲偵測到已繳交或成績時會自動標為 `completed`。
- **`updatedAt`**：務必寫入最新 ISO-8601 時間戳，確保雲端同步合併 (`mergeAssignmentsBucket`) 時以較新版本勝出。

---

## 2. `deliverables[]` 成果物件規範

每產出一份作業詳解或新教材筆記，皆須於 `deliverables[]` 追加（或依 `path` 去重更新）：

```json
{
  "id": "del-econ-ch21-hw-solution",
  "title": "經濟學 Chapter 21 作業測驗完整詳解 (消費者選擇理論)",
  "course": "經濟學",
  "category": "Test_Bank",
  "type": "exam",
  "path": "Test_Bank/Exam_paper/NCU_Economics/CH21_test_Solution.md",
  "format": "md",
  "certified": true,
  "updatedAt": "2026-12-09",
  "summary": "Mankiw Ch21 線上測驗 10 題完整詳解與快速對照表，涵蓋預算限制線截距與斜率、無異曲線四大性質、正常財／劣等財判斷，以及 Figure A/B 消費者最適切點圖表推導。",
  "tags": ["AI認證", "作業詳解", "經濟學", "CH21", "消費者選擇"]
}
```

- `category` 允許值：`Study_Materials` | `Test_Bank` | `Misc_Custom`
- `type` 允許值：`notes` | `recitation` | `exam` | `report` | `custom`
- `certified` 設為 `true` 以在 Task Commander AI 成果庫顯示 `🛡️ AI 認證` 標記。

---

## 3. `exams[]` 考試物件規範

```json
{
  "id": "exam-41741-final-2026-12-16",
  "course": "統計學",
  "title": "統計學期末考試",
  "date": "2026-12-16",
  "time": "09:00 - 12:00",
  "scope": "Ch5 ~ Ch7；需攜帶工程用計算機；附 I204 座位表",
  "color": "#1BA0E2",
  "status": "upcoming"
}
```

- 檢查 `_deleted_exam_ids` 避免把使用者主動刪除的項目重新寫回。
- 檢查同科目、同類型（期中／期末）且日期相近者避免重複新增。

