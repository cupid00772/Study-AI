---
name: wt-thundershow-submitter
description: End-to-end War Thunder Thunder Show (.wrpl replay) submission workflow using a fixed user profile file, replay lookup and safe copy/rename, version-mismatch & duplicate checks, email draft generation (.txt and ready-to-send .eml with .wrpl attached) to thundershow@gaijin.team, mandatory pre-send Quality Gate review, and submission history logging. Trigger this skill whenever the user asks to "寄給 thundershow", "投稿 thundershow", "投稿 thunder show", "寄精彩片段給 gaijin", "寄重播給 thundershow", "submit to thunder show", "thundershow submission", "wt thundershow", or wants to prepare, review, or track a War Thunder highlight clip submission for Golden Eagles. Do NOT use this for regular scheduled full-match YouTube uploads (use wt-medal-youtube-uploader for that).
version: 1.0.0
---

# WT Thunder Show Submitter（War Thunder Thunder Show 重播投稿工作流）

將 War Thunder 精彩片段整理並安全打包為符合官方規範的 **`.wrpl` 重播檔投稿信**（寄送至 `thundershow@gaijin.team`，爭取 5,000 Golden Eagles）。

> 完整官方規則與信件範本見 `./references/official-rules-and-template.md`。

---

## 核心原則

1. **固定設定檔單一來源**：所有個人固定資訊（遊戲暱稱、註冊信箱、寄信信箱、重播與暫存路徑、寄信偏好）統一讀取 `./submitter_profile.json`。若必填欄位仍為 `FILL_ME_IN`，先停下來請使用者補齊，**絕不猜測使用者的帳號 Email**。
2. **附件必為 `.wrpl` 重播檔**：Gaijin 官方目前要求直接夾帶遊戲內 `.wrpl` 重播檔（非剪輯後 MP4 或單純 YouTube 連結）。本工具只會將原始 `.wrpl` **安全複製＋重新命名**至 `staging_dir`，絕不修改或刪除 `Replays\` 中的原檔。
3. **重播時間戳精確核對**：信件內填寫的 `timestamp` 必須是 **`.wrpl` 重播檔內從頭計算的精確時間（`MM:SS` 或 `MM:SS-MM:SS`）**，不是剪輯片段的相對秒數。若使用者只給了 Medal 剪輯時間，務必先確認該場次對應的 `.wrpl` 內實際時間點。
4. **版本與大小防呆**：若 `win64\aces.exe` 更新日期晚於該 `.wrpl`，須明確提示跨版本可能導致重播失效（請使用者先進遊戲 `Community → Replays` 實測可播）；同時確認附件低於 `max_attachment_mb`（預設 20 MB，低於一般信箱 25 MB 限制）。
5. **強制寄出前確認（Quality Gate）與防重複**：絕不未經確認就寄出 Email。須先向使用者展示完整收件人、主旨、內文、附件路徑／大小與任何版本警告；確認實際寄出後才執行 `mark-sent` 寫入歷史（依檔名與 SHA-256 去重）。

---

## 標準 6 階段工作流程

所有指令皆透過 `./scripts/prepare_submission.py` 執行（純 Python 標準函式庫，無額外套件依賴）。

### Phase 1：檢查固定設定檔

```powershell
python .agent/skills/wt-thundershow-submitter/scripts/prepare_submission.py validate-profile
```
- 若回傳 `[MISS]`（exit code `2`／`1`），告知使用者開啟 [submitter_profile.json](file:///c:/Users/Cupid/Downloads/Study-space/.agent/skills/wt-thundershow-submitter/submitter_profile.json) 補齊缺漏欄位後再繼續。

---

### Phase 2：尋找對應的 `.wrpl` 重播檔

```powershell
python .agent/skills/wt-thundershow-submitter/scripts/prepare_submission.py list --limit 20
# 依日期或地圖關鍵字篩選：
python .agent/skills/wt-thundershow-submitter/scripts/prepare_submission.py list --date 2026.12.20 --filter sinai
```
- 與使用者描述的日期、時間、地圖、載具核對出唯一目標 `.wrpl`（同時檢查清單上的 `[NEW]` / `[SUBMITTED]` 狀態）。
- 若無法確定是哪一場重播，列出最接近的候選清單請使用者確認，不盲猜。

---

### Phase 3：確認精彩片段資訊與精確重播時間戳

向使用者確認或由明確紀錄取得以下資訊（缺一不可）：
- **`.wrpl` 內精確時間點**（`MM:SS` 或 `MM:SS-MM:SS` — 提醒非剪輯 MP4 的時間）
- **出場載具英文名**（如 `T-62M-1`、`F-15EX`）
- **官方英文地圖名**（若 `.wrpl` 標頭已讀出可輔助確認，否則依遊戲內官方名稱）
- **簡短英文標題**（用於 Email Subject）
- **簡短英文描述**（1–3 句說明發生什麼精彩／爆笑／不可思議的事）
- **（選填）輔助預覽連結**：僅當使用者主動要求補充時填入 `--reference-url`，且不取代 `.wrpl` 附件。

---

### Phase 4：安全複製重播並產出投稿信草稿

```powershell
python .agent/skills/wt-thundershow-submitter/scripts/prepare_submission.py prepare `
  --replay "#2026.12.20 08.13.28.wrpl" `
  --timestamp "06:42-07:05" `
  --vehicle "T-62M-1" `
  --map "Sinai" `
  --short-title "Crazy Ricochet Shot" `
  --description "Fired a blind snap shot through smoke and knocked out an enemy MBT across the valley."
```
產出於 `staging_dir`（不修改原始 `Replays\`）：
- `<slug>.wrpl`：已驗證 SHA-256 的簡短英文檔名重播副本
- `<slug>_email.txt`：可直接複製貼上至 Gmail 網頁版的完整信件文字與附件路徑
- `<slug>.eml`：已夾帶 `.wrpl` 附件、`X-Unsent: 1` 的標準郵件草稿檔（雙擊可在 Thunderbird／Outlook 直接開啟檢視與寄出）
- `<slug>_manifest.json`：完整中繼資料與狀態（`READY_TO_SEND`）

---

### Phase 5：寄出前 Quality Gate 確認

在寄出前，向使用者呈報完整預覽表：
- `To`：`thundershow@gaijin.team`
- `Subject`：完整主旨
- `Attachment`：`<slug>.wrpl`（路徑與 MB 大小）
- 完整英文信件內文（逐一確認暱稱、註冊 Email、重播時間戳、載具、地圖、描述）
- 版本相容性警告（若 `aces.exe` 晚於 `.wrpl`）

依 `preferred_send_method` 提供後續動作：
- `eml_draft`：請使用者雙擊開啟 `<slug>.eml` 檢視並手動按「寄送」。
- `manual_gmail_copy`：提供純文字內容與 `<slug>.wrpl` 路徑，請使用者於 Gmail（使用註冊帳號信箱或同寄件人）夾帶 `.wrpl` 並按「寄送」。
- 若使用者明確要求改用瀏覽器協助填 Gmail 草稿，也必須**停在「寄送」按鈕前**交給使用者確認送出。

---

### Phase 6：登記投稿歷史（防重複）

待使用者明確回覆「已寄出」後，執行：
```powershell
python .agent/skills/wt-thundershow-submitter/scripts/prepare_submission.py mark-sent --manifest "<slug>_manifest.json"
```
- 寫入 `thundershow_history.json`（含原始檔名、SHA-256、時間戳與寄出時間），確保同一場精彩片段不會重複寄送。
- 提醒：Gaijin 官方通常不會逐封回信，入選會直接出現在後續 Thunder Show 影片並發放金鷹。
