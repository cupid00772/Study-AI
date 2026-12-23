---
name: Mock Exam Generator
description: This skill MUST be triggered when the user asks to "generate a mock exam", "create test paper", "give me some practice questions", "模擬考", "出考題", "幫我出題", "台聯大練習", "清大資工刷題", "英文單字微訓練", or "記憶喚醒卷". Upon triggering, read this SKILL.md first. Supports dual-track generation (General coursework + UST A4 NTHU-CS 90+ Tier) and ALWAYS generates Exam (.md), Answer Key (.md), AND Task Commander interactive JSON (.exam.json) together while updating academic_tracker.json.
version: 2.0.0
---

# Mock Exam Generator (模擬考卷產生器 v2.0 — 雙軌模組化版)

本 Skill 用於產生高擬真、具科學記憶追蹤與錯題閉環的模擬考卷，支援**雙軌運作**：
1. **通用修課模式 (General Coursework Track)**：適用於一般校內科目（如作業系統、資料結構、統計學、經濟學等）。
2. **台聯大 A4 清大資工 90+ 衝刺模式 (UST A4 NTHU-CS Track)**：當考科為台聯大轉學考（微積分、計算機概論、英文）時自動啟用，全面對齊近 6 屆（109、111–115）真題趨勢與記憶衰減抗遺忘機制。

---

## 一、出題前必讀流程 (Pre-Generation Context Loading)

在動筆出題之前，必須依序完成以下查閱（嚴禁盲目憑空出題）：

1. **判斷軌道與載入考情藍圖**：
   - 若為**台聯大轉學考**（微積分 / 計概 / 英文），先讀取 `./.agent/skills/mock-exam-generator/references/ust_a4_nthu_cs_profile.md`，確認目標校系（清大資工 2:2:1 加權、正取 454+ 安全邊際）、最新卷型與陷阱設計規範。
   - 同步讀取 `./Reference/Transfer/台聯大考古題/<科目>/歷屆*_OCR_cache.md` 作為語氣、符號與難度校準依據。
   - 若為**一般校內修課**，優先查閱 `./Reference/` 內對應課程資料夾之講義或考古題。
2. **讀取互動格式規格**：
   - 讀取 `./.agent/skills/mock-exam-generator/references/exam_json_schema.md`，確保產出的 `.exam.json` 與 Task Commander「刷題戰情室」完全相容。
3. **讀取學習狀態與記憶衰減計算 (Spaced Repetition Check)**：
   - 讀取目標科目之 `Learning_Status.md`（台聯大位於 `./Test_Bank/Exam_paper/Transfer/<科目>/Learning_Status.md`）與 `./Test_Bank/Exam_paper/Transfer/Consolidated_Learning_Status.md`。
   - **記憶衰減規則**：計算各章節距「上次複習日」之天數；若已超過該章節之「記憶半衰期（預設：計概 7 天、微積分公式型 10 天、英文高頻字彙 5 天）」，即使過去為 🟢，也視為**待喚醒考點**。
   - **強制回馬槍配比**：每份模擬卷或弱點卷中，**必須混入 20%–30% 的過期/舊錯考點**，並在 `.exam.json` 標記 `"isSpacedRecall": true`，以系統性對抗遺忘。

---

## 二、出題策略模式 (Exam Modes)

若使用者未指定策略，台聯大科目預設採用 **F. 頂標鑑別模式 (90+ NTHU-CS Tier)**；一般校內科目預設採用 **A. 擬真考古題**，**無需反問即可直接生成**。

- **A. 擬真考古題 (`mock`)**：完整仿造歷屆卷型與難度配比。
- **B. 弱點打擊 (`targeted`)**：鎖定狀態為 🔴 與待喚醒 🟡 章節，出 5–10 題高濃度專攻卷（命名 `Targeted_Exam_X`）。
- **C. 難度漸進式 (`progressive`)**：由淺入深測試上限。
- **D. 觀念大混編 (`mashup`)**：跨章節綜合題型。
- **E. 限時速寫 / 微單元快篩 (`micro_drill`)**：15–20 分鐘短時高強度訓練；特別適用於**英文學術單字盲區快刷 (15–20 題)** 與 **計概易混名詞/指標 traps 快篩**。
- **F. 90+ 頂標鑑別壓測 (`diagnostic` / `mock` — UST 預設)**：大幅刪減純送分題，強化 114–115 新常態高鑑別陷阱（微積分 10 填充零容錯邊界與定義域檢查；計概 70% 八大核心＋30% 113–114 深水實務；英文 GRE/TOEFL 學術高頻字彙＋10 大文法句型），並強制混編 20–30% 間隔複習回馬槍。

---

## 三、雙軌產出與檔案路徑規範 (Dual Output & Organization)

所有路徑**嚴禁使用絕對路徑**，一律使用專案相對路徑：
- 台聯大微積分：`./Test_Bank/Exam_paper/Transfer/微積分/`
- 台聯大計概：`./Test_Bank/Exam_paper/Transfer/計算機概論/`
- 台聯大英文：`./Test_Bank/Exam_paper/Transfer/UST_Transfer_English/`
- 一般校內科目：`./Test_Bank/Exam_paper/<課程資料夾>/`

每次出題**必須同步產出三個檔案（缺一不可）**：
1. **考卷 Markdown (`Mock_Exam_X.md` 或 `Targeted_Exam_X.md`)**：
   - 開頭包含 `測驗說明區`（測驗時間、總分、目標分數、範圍、**雙階段無提示作答規範**）。
   - **禁止在題幹洩漏解題公式或定理提示**；交卷前提醒使用者標註每題信心狀態（`會寫 / 靠猜 / 忘記公式`）。
2. **解答 Markdown (`Answers_X.md` 或 `Targeted_Answers_X.md`)**：
   - 開頭附 `考點分佈與間隔複習總表`（標示哪些題目屬於回馬槍與對應章節）。
   - 逐題提供：
     - **理工/數學**：逐步推導 (Step-by-step)、核心公式、**零容錯檢查點（定義域/正負號/邊界）**、常見陷阱。
     - **資訊/程式**：記憶體/變數追蹤表、時間與空間複雜度、易混名詞對照、邊界測資。
     - **英文**：高頻學術字彙詞根/反義配對、易混淆字形對比、完整中文翻譯與文法句型結構拆解。
   - 結尾附 `配分標準` 與難度標籤（`[Medium]` / `[Hard]` / `[NTHU-CS Trap]`）。
3. **Task Commander 互動試卷 JSON (`Mock_Exam_X.exam.json`)**：
   - 嚴格遵照 `references/exam_json_schema.md` 撰寫，確保 LaTeX 反斜線正確跳脫，並執行語法檢查驗證 JSON 合法性。
   - **驗算鐵律**：所有數理與程式題答案，在寫入 JSON 與解答卷前必須獨立驗算確認唯一正確。

4. **連動更新 `academic_tracker.json`**：
   - 依照 `./.agent/CONTEXT.md` 規範，於專案根目錄 `./academic_tracker.json` 的 `deliverables` 陣列中追加新生成的考卷與詳解紀錄，確保 Task Commander 即時熱重載顯示。

---

## 四、考後檢討、記憶衰減更新與閃卡連動 (Post-Exam Closed Loop)

當使用者完成作答（透過對話回報或 Task Commander 刷題戰情室匯出結果）後：

1. **區分「真會」與「猜對 / 遺忘」**：
   - 凡是**答錯**、**靠猜答對**、或**忘記公式**的題目，一律視為實質弱點，必須深入拆解根本原因（觀念混淆 / 記憶遺忘 / 粗心看錯符號或欄位）。
2. **更新記憶衰減版 `Learning_Status.md`**：
   - 必須維持以下統一欄位結構，同步更新該科目 `Learning_Status.md` 與 `./Test_Bank/Exam_paper/Transfer/Consolidated_Learning_Status.md`：

   ```markdown
   | 章節 (Chapter) | 狀態 | 上次複習日 | 半衰期(天) | 下次抽考日 | 信心穩定度 | 易錯盲點與實戰紀錄 |
   | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
   | 章節名稱 | 🔴/🟡/🟢 | YYYY-MM-DD | 7 | YYYY-MM-DD | 穩固/波動/脆化 | 具體錯誤根因與陷阱紀錄 |
   ```

   - **半衰期動態調整原則**：
     - 全對且標記「會寫」→ 半衰期延長（例：`7 → 14 → 28` 天），狀態升為 🟢。
     - 答對但標記「靠猜」或小粗心 → 半衰期維持或縮短為 `5–7` 天，狀態標 🟡。
     - 答錯或「忘記公式」→ 半衰期重置為 `3–5` 天，狀態標 🔴。
3. **主動回憶閃卡與速記同步 (`Review_Dashboard/`)**：
   - 將本次錯題與易忘概念同步寫入 `./Review_Dashboard/<Subject>_Review.md`（或 `Weakness_Dashboard.md`）。
   - 同步提煉成極簡 **Q&A 主動回憶閃卡**，追加至 `./Review_Dashboard/Active_Recall_Flashcards.md`（含一句話口訣與比較表），方便考前 5 分鐘高頻快篩。
