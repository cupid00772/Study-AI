---
description: 完整模擬考與錯題檢討閉環流程：雙軌出題 (.md + .exam.json) ➡️ 信心盲檢作答 ➡️ 客觀檢討 ➡️ 記憶衰減狀態與 Review Dashboard／閃卡同步
---

# 完整模擬考與檢討總結流程 (Comprehensive Exam & Review Workflow v2.0)

本 Workflow 建立從「**考情對齊出題 ➡️ Task Commander / 本機作答 ➡️ 信心盲檢檢討 ➡️ 記憶衰減狀態與閃卡同步**」的完整閉環，確保每次作答與錯誤都轉化為可追蹤的抗遺忘資產。

## Step 1: 啟動雙軌出題 (Mock Exam Generation)

- **必讀規範**：先讀取 `Mock Exam Generator` Skill (`./.agent/skills/mock-exam-generator/SKILL.md`) 與其 `references/`（台聯大科目必讀 `ust_a4_nthu_cs_profile.md` 與 `exam_json_schema.md`）。
- 檢查目標科目 `Learning_Status.md` 中超過記憶半衰期的章節，自動混入 20%–30% 間隔複習回馬槍題目。
- 同步產出：
  1. 考卷 Markdown (`Mock_Exam_X.md`)
  2. 解答 Markdown (`Answers_X.md`)
  3. Task Commander 互動 JSON (`Mock_Exam_X.exam.json`)
- 更新 `./academic_tracker.json` 讓 Task Commander「刷題戰情室」立即載入。
- **暫停等待**：提醒使用者作答時不翻閱公式表，並標註每題信心狀態（`會寫 / 靠猜 / 忘記公式`），等待交卷或回報檢討。

## Step 2: 錯題與信心盲區檢討 (Objective Review & Root-Cause Diagnosis)

- 檢視使用者回報的錯題、靠猜題與忘記公式題，區分根本原因：
  - **觀念混淆**（例：P vs NP、BST Successor vs Predecessor）
  - **記憶遺忘**（例：公式背錯、冷門網路協定功能、GRE 學術單字）
  - **零容錯粗心**（例：微積分抄錯上下限、多寫 $\pm$ 號、看漏 `->next`）
- 解說原則：保持客觀理性、避免過度誇讚，以結構化表格、逐步推導與比較對照呈現。

## Step 3: 記憶衰減狀態與 Dashboard / 閃卡同步 (Closed-Loop Sync)

1. **更新學習狀態表**：同步覆寫目標科目 `Learning_Status.md` 與 `./Test_Bank/Exam_paper/Transfer/Consolidated_Learning_Status.md`（更新燈號、上次複習日、半衰期、下次抽考日與易錯盲點）。
2. **萃取觀念至 Review Dashboard**：
   - 計算機概論 → `./Review_Dashboard/CS_Review.md`
   - 微積分 → `./Review_Dashboard/Calculus_Review.md`
   - 英文 → `./Review_Dashboard/English_Review.md`
   - 其他科目 → `./Review_Dashboard/[Subject]_Review.md`
   - 格式：`## Mock Exam X 復盤 (YYYY-MM-DD)` 下以 `### 📌 [觀念名稱]` 分條收錄。
3. **主動回憶閃卡連動**：將本回易忘定義、公式、學術單字與陷阱口訣，精煉寫入 `./Review_Dashboard/Active_Recall_Flashcards.md`。

## Step 4: 客觀結案回報

- 列出本次實得/預估分數（若為台聯大則換算清大資工加權貢獻）、已更新的記憶半衰期與下次抽考日，以及同步完成的檔案路徑清單。
