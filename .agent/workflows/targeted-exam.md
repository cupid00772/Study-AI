---
description: 根據學習狀態與記憶衰減排程自動產生弱點打擊／記憶喚醒考卷 (.md + .exam.json)，檢討後自動更新半衰期與閃卡庫
---

# 弱點打擊與記憶喚醒流程 (Targeted Exam Workflow v2.0)

本 Workflow 專門用於將「**讀取記憶衰減狀態 ➡️ 精準弱點/回馬槍出題 ➡️ 無提示實測 ➡️ 客觀診斷與半衰期更新**」串成高頻短打循環，專治記憶流失與特定題型反覆失誤。

## Step 1: 上下文讀取與衰減篩選 (Context & Decay Scan)

- 讀取目標科目（例如 `./Test_Bank/Exam_paper/Transfer/微積分/Learning_Status.md`、`計算機概論/Learning_Status.md`、`UST_Transfer_English/Learning_Status.md`）與 `./Test_Bank/Exam_paper/Transfer/Consolidated_Learning_Status.md`。
- 鎖定優先打擊標的：
  1. 狀態為 🔴 之章節或實戰錯題。
  2. 已超過「記憶半衰期」需喚醒之 🟡 章節。
- 同步檢索 `./Reference/Transfer/台聯大考古題/<科目>/歷屆*_OCR_cache.md`（或對應修課資料夾），確保題目難度、符號與干擾選項完全貼合歷屆真題風格。

## Step 2: 雙軌生成弱點打擊卷 (Generate Targeted Exam)

- 呼叫 `Mock Exam Generator` Skill（模式 B `targeted` 或模式 E `micro_drill`）。
- 題數建議：微積分 4–6 題（含填充陷阱＋計算驗證）；計概 8–12 題單選；英文 15–20 題學術單字／文法微單元。
- 命名規則：`Targeted_Exam_X.md`、`Targeted_Answers_X.md`、`Targeted_Exam_X.exam.json`，並更新 `./academic_tracker.json`。
- **暫停等待**：提示使用者於 Task Commander「刷題戰情室」或紙本無提示作答，並記錄每題信心標籤（`會寫 / 靠猜 / 忘記公式`）。

## Step 3: 根因剖析與觀念釐清

- 依使用者回報的錯題與「靠猜／忘記公式」題目進行精準拆解，點出易混淆邊界條件或記憶錨點。

## Step 4: 狀態表與主動回憶閃卡同步

- 依表現更新目標科目 `Learning_Status.md` 與 `Consolidated_Learning_Status.md`（調整燈號、上次複習日、半衰期與下次抽考日）。
- 將本回弱點轉化為一句話口訣與極簡 Q&A 閃卡，追加至 `./Review_Dashboard/Active_Recall_Flashcards.md` 及對應科目之 `Review_Dashboard/` 筆記。

## Step 5: 客觀進度摘要與下一步建議

- 以客觀數據回報本次弱點修補成果（例如：哪些章節由 🔴 轉 🟡、半衰期由 3 天延長至 7 天、哪些觀念仍需下週回馬槍抽考），不流於表面誇讚，直接給出下一回最高投資報酬率的練習建議。
