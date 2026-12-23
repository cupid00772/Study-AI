# Task Commander 互動試卷標準格式規格 (`.exam.json` Schema v1.0)

本規格為 `mock-exam-generator`、`question-sweeper` 與 **Task Commander「刷題戰情室 (Exam Arena)」** 共用的資料交換協定。每當 Skill 產出考卷時，除產出人眼閱讀用的 Markdown 考卷與詳解外，**必須同步產出符合本規格的 `.exam.json` 檔案**，讓 Task Commander 能直接載入進行互動計時作答、信心標籤盲檢、自動改題與記憶衰減追蹤。

---

## 1. 檔案存放與命名規範

- **台聯大轉學考模擬卷 / 診斷卷**：
  - 存放於 `./Test_Bank/Exam_paper/Transfer/<科目>/`（科目為 `微積分`、`計算機概論`、`UST_Transfer_English`）
  - 檔名範例：`Mock_Exam_116_01.exam.json`、`Targeted_Exam_116_01.exam.json`
- **掃題考卷 (Question Sweeper)**：
  - 存放於 `./Test_Bank/Exam_paper/Transfer/Sweeps/<科目>/`
  - 檔名範例：`Sweep_Ch8_Series.exam.json`
- **一般校內修課試卷**：
  - 存放於 `./Test_Bank/Exam_paper/<課程資料夾>/`
- **嚴禁絕對路徑**：`sourceMarkdown` 與 `answerMarkdown` 一律使用相對於專案根目錄的 POSIX 相對路徑（如 `Test_Bank/Exam_paper/Transfer/微積分/Mock_Exam_116_01.md`）。

---

## 2. JSON 欄位結構

```json
{
  "schemaVersion": "1.0",
  "id": "ust-116-calc-diag-01",
  "title": "116 台聯大 A4 微積分喚醒診斷卷 #01",
  "subject": "微積分",
  "track": "UST_A4_NTHU_CS",
  "mode": "diagnostic",
  "createdAt": "2026-11-25",
  "timeLimitMinutes": 80,
  "totalPoints": 100,
  "targetScore": 92,
  "examWeight": 2,
  "sourceMarkdown": "Test_Bank/Exam_paper/Transfer/微積分/Mock_Exam_116_Diag_01.md",
  "answerMarkdown": "Test_Bank/Exam_paper/Transfer/微積分/Answers_116_Diag_01.md",
  "instructions": "作答期間禁止查閱公式表；交卷前每題必須標註信心狀態（會寫 / 靠猜 / 忘記公式）。",
  "passages": [
    {
      "id": "p1",
      "title": "Passage 1: Title Here",
      "content": "完整文章內文（支援 Markdown 段落）"
    }
  ],
  "sections": [
    {
      "id": "sec-1",
      "title": "甲、填充題（每題 8 分，零容錯）",
      "description": "請填寫最終精簡答案，並檢查定義域與正負號。"
    }
  ],
  "questions": [
    {
      "id": "q1",
      "number": 1,
      "sectionId": "sec-1",
      "passageId": null,
      "type": "mcq | fill | calculation",
      "points": 5,
      "chapter": "演算法 (P vs NP)",
      "subtopic": "P, NP, NPC 包含關係與定義",
      "difficulty": "Hard",
      "isSpacedRecall": true,
      "prompt": "支援 Markdown、$LaTeX$ 行內/區塊公式與 ```cpp 程式碼區塊",
      "options": [
        { "key": "A", "text": "選項內容（支援 $LaTeX$ 與 `code`）" }
      ],
      "answer": "B",
      "acceptableAnswers": ["B"],
      "solution": "完整逐步解析（支援 Markdown 與 $LaTeX$）",
      "coreFormula": "核心公式、定理或專有名詞定義",
      "pitfall": "易錯陷阱與干擾選項設計說明",
      "mnemonic": "一句話考前速記口訣（可直接轉化為閃卡）"
    }
  ]
}
```

---

## 3. 欄位填寫規則與防錯檢核

1. **`subject` 統一命名**：台聯大三科一律使用 `微積分`、`計算機概論`、`英文`（方便 Task Commander 分科篩選與學習狀態回寫）。
2. **`mode` 列舉值**：
   - `mock`：全真模擬考卷
   - `diagnostic`：喚醒診斷卷
   - `targeted`：弱點打擊卷
   - `sweep`：章節掃題卷
   - `micro_drill`：高頻微單元訓練（如英文學術單字 15 題速刷、計概名詞快篩）
   - `spaced_recall`：間隔複習回馬槍專卷
3. **`type` 列舉值**：
   - `mcq`：單選題（必須填 `options` 陣列，`answer` 為選項大寫代號如 `"A"`～`"E"`）。交卷後 Task Commander **自動批改**。
   - `fill`：填充題（`options` 省略或為 `[]`，`answer` 為標準數學/簡答字串）。交卷後顯示標準詳解，由使用者進行步驟自評（`對 / 部分對 / 錯`）。
   - `calculation`：計算或證明題（同 `fill`，但作答欄放大並支援多行步驟記錄與自評給分）。
4. **`chapter` 必須與 `Learning_Status.md` 章節名稱一致**：這樣 Task Commander 交卷回寫時，才能精準對應並更新該章節的「上次複習日」、「記憶半衰期」與「易錯盲點」。
5. **JSON 跳脫字元檢核（極重要！）**：
   - 在 JSON 字串中撰寫 LaTeX 反斜線時，**必須雙重跳脫**（例如 `"$\\frac{1}{2}$"`、`"\\ln(x)"`），並於寫入檔案後以 `python -m json.tool` 或 `JSON.parse` 驗證語法完全合法，不可留下未跳脫的控制字元。
6. **數學與程式題嚴格驗算**：寫入 `answer` 前，必須先獨立驗算兩遍（建議用 Python/SymPy 或手動驗證邊界條件），確保答案唯一正確且與 `solution` 完全一致。
