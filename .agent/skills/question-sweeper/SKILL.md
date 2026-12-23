---
name: question-sweeper
description: Systematically sweeps through specific chapters of a subject, generating exhaustive exams covering all question types based on the user's Learning_Status.md and memory decay schedule. Trigger when the user says "幫我掃題", "排查章節", "sweep questions", "章節掃蕩", or "專題地毯式練習". Generates both Markdown and Task Commander .exam.json (with answers hidden until submission), updates spaced-repetition status, and syncs active recall flashcards.
version: 2.0.0
---

# Question Sweeper (掃題大師 Skill v2.0 — 記憶喚醒與題型地毯式排查)

本 Skill 用於對單一章節或特定弱點題型進行**地毯式全題型掃蕩 (Sweep)**，特別針對「曾經會過但久未練習而遺忘」以及「台聯大 A4 高頻輪動章節」，確保該章節所有變形與陷阱都經過無提示實測後才放行。

---

## 工作流程 (Workflow)

觸發本 Skill 時，嚴格依以下四個步驟執行（所有路徑一律使用相對路徑）：

### Step 1: 目標章節鎖定與考情對齊 (Identify Target & Decay Priority)

1. 讀取 `./Test_Bank/Exam_paper/Transfer/Consolidated_Learning_Status.md` 與目標科目的 `Learning_Status.md`。
2. 若使用者未指定章節，優先推薦以下順序之目標：
   - **第一優先**：狀態為 🔴 或 115 實考曾失分之章節。
   - **第二優先**：超過「記憶半衰期」尚未複習之 🟡 待喚醒章節。
   - **第三優先**：⚪ 未測驗或近屆高機率反彈章節（如微積分 115 未考的弧長、旋轉體、瑕積分、向量微積分；計概 113–114 深水區）。
3. 若為台聯大科目，同時讀取 `./.agent/skills/mock-exam-generator/references/ust_a4_nthu_cs_profile.md` 與 `./Reference/Transfer/台聯大考古題/<科目>/歷屆*_OCR_cache.md`，列出本次掃題將涵蓋的所有經典與進階變形題型。

### Step 2: 產出雙軌掃題卷 (Generate Dual-Format Sweep Exam)

1. 嚴格依照 `./.agent/skills/mock-exam-generator/references/exam_json_schema.md` 與目標大考標準（台聯大 90+ NTHU-CS Tier 或校內考標準），產出涵蓋該章節所有必考題型與高危陷阱的掃題卷：
   - **考卷 Markdown**：儲存於 `./Test_Bank/Exam_paper/Transfer/Sweeps/<科目>/Sweep_<Chapter>_<Date>.md`（一般校內科目存於 `./Test_Bank/Exam_paper/<課程>/Sweeps/`）。
   - **Task Commander 互動試卷 JSON**：同目錄儲存 `Sweep_<Chapter>_<Date>.exam.json`（`"mode": "sweep"`），以便使用者直接在 Task Commander「刷題戰情室」無提示計時作答並標註信心狀態（`會寫 / 靠猜 / 忘記公式`）。
2. **無提示盲寫鐵律**：
   - 在 Markdown 考卷與對話回覆中，**嚴禁提前公布解答或給予公式提示**，必須等待使用者交卷或明確要求看解答後才揭曉（JSON 內可完整寫入 `answer` / `solution`，Task Commander 介面會在交卷前嚴格隱藏解答）。
   - 同步將新生成的掃題卷追加至 `./academic_tracker.json` 的 `deliverables` 中。

### Step 3: 逐題批改與信心落差剖析 (Review & Confidence Audit)

當使用者提交作答結果（含每題信心標籤 `會寫 / 靠猜 / 忘記公式`）後：
1. 客觀逐題批改並提供完整逐步解析、核心公式/定義與常見陷阱。
2. **重點抓出「隱性弱點」**：
   - **高危紅區**：答錯，或自評「忘記公式／定義」。
   - **假性熟悉**：答對但標記「靠猜」，或雖會概念卻因粗心（抄錯上下限、看錯 `->next`、漏寫負號）失分。
3. 針對本輪掃題暴露出的易忘項目，立即輸出精簡 **Q&A 主動回憶閃卡** 並附加至 `./Review_Dashboard/Active_Recall_Flashcards.md`。

### Step 4: 記憶衰減狀態同步與結案建議 (Consolidate & Update Status)

1. 依據掃題結果計算新狀態與記憶半衰期：
   - 🟢 **熟悉**：全對（或正確率 $\ge 90\%$）且全數標記「會寫」→ 半衰期拉長（如 14–21 天）。
   - 🟡 **尚可 / 待喚醒**：理解概念但有粗心失誤或靠猜題目 → 半衰期設為 7 天。
   - 🔴 **弱點**：觀念混淆、公式遺忘或核心題型卡關 → 半衰期設為 3–5 天，列入下次模擬卷回馬槍名單。
2. 同步更新以下兩份追蹤表（維持統一記憶衰減欄位格式）：
   - `./Test_Bank/Exam_paper/Transfer/Consolidated_Learning_Status.md`
   - 目標科目之 `Learning_Status.md`（若為一般校內科目則更新對應目錄之 `Learning_Status.md`）。
3. 客觀回報本次掃題的題型通過率、更新後的半衰期與下次抽考日，並建議下一個優先掃蕩章節。
