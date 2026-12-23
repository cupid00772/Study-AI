---
name: wt-medal-youtube-uploader
description: End-to-end War Thunder Medal full-match clip analysis, metadata/timestamp generation, strict quality verification, resumable YouTube Studio scheduled upload pipeline, and Studio-verified local clip cleanup. Trigger this skill whenever the user asks to "上傳 medal 影片到 youtube", "把 medal 的 match clip 上傳到 youtube", "上傳 war thunder 核彈影片", "整理 medal 錄影", "排程上傳 youtube", "查看已上傳影片", "把已經上傳的影片刪除", "清理已上傳的 medal 影片", "upload medal clips", "cleanup uploaded clips", "wt youtube uploader", or wants to scan Medal Edits, extract War Thunder BR/map/spawn timestamps/per-vehicle kills, validate payloads against the channel template, schedule uploads in YouTube Studio via Chrome CDP, audit scheduled videos, or verify and delete already-uploaded local MP4 files.
version: 1.2.0
---

# WT Medal → YouTube Uploader (War Thunder 完整對局自動分析與排程上傳工作流)

This skill guarantees repeatable, zero-error quality when turning War Thunder full-match Medal recordings (`<MedalEditsDir>\*.mp4`, auto-discovered via Medal DB or `WT_EDITS_DIR`) into verified, scheduled YouTube Studio uploads matching the channel's exact title, timestamp, playlist, and scheduling template.

---

## 核心原則 (Core Quality Rules)

1. **零猜測驗證 (Visual + Log Dual Verification)**：
   - 絕不憑 Medal 檔名或片段猜測地圖、BR、出生時間或單車擊殺數。
   - 每部影片皆須以 `scripts/batch_extract.py` 產出 1fps 精簡視覺摘要（Scoreboard、Spawn/Lineup BR 列、End-of-Match 結算、20s 時間軸、1s 換車過場條），並與 ThunderOverlay `counted_kills.log` 雙重交叉比對；任何模糊處必須使用 `scripts/wt_analyzer.py --fast-frame` / `--fast-strip` 精確到秒。
2. **嚴格模板合規 (Template & Glyph Hygiene)**：
   - 完整格式規範見 `./references/templates-and-rules.md`。
   - 必須通過 `scripts/validate_payloads.py` 全部程式斷言（檔案存在、無重複排程時段、無 War Thunder 特殊字型符號如 `☨♛⛨☢`、首台載具必從 `0:00` 開始、時間戳嚴格遞增、`kill`/`kills` 單複數正確、總擊殺與核彈編號雙重核對無誤、播放清單齊全）。
3. **核彈編號與時間軸校正**：
   - 當 Medal 標題出現重複核彈編號或剪輯順序與實際遊玩順序相反時，優先以 `counted_kills.log` 中的 `(NUKE +1, Total: N)` 與實際遊戲時間為準，排序亦依真實對局順序（並在 Quality Gate 表格明確標註校正原因）。
4. **強制上傳前閘門 (Quality Gate)**：
   - 除非使用者明確要求跳過，**必須**先向使用者呈報完整的待上傳清單（標題、完整時間軸、播放清單、預計排程日期與時段、核對備註），待確認後才啟動 YouTube Studio 上傳。
5. **去重與斷點續傳 (Idempotent & Resumable)**：
   - 以原始影片 `filename` 為主鍵記錄已上傳歷史（相容讀取既有 `YT_Uploader/_temp/upload_progress.json` 與新 `upload_history.json`），確保絕不重複上傳；遇到 YouTube 每日上傳上限（exit code `3`）立即乾淨停機存檔，隔日直接續傳。
6. **登入與認證邊界**：
   - 透過專屬 Chrome CDP Profile 連線 YouTube Studio（`127.0.0.1:9333`）。若偵測到 `LOGIN_REQUIRED`，立即暫停並請使用者於該 Chrome 視窗手動登入，絕不繞過認證或處理 CAPTCHA。
7. **上傳後安全清理 (Studio-Verified Local Cleanup)**：
   - 刪除任何本地 `<MedalEditsDir>\*.mp4` 前，**必須**通過 `scripts/cleanup_uploaded.py` 的雙重核對：該檔同時存在於本地上傳歷史（`upload_history.json` / 舊版 `upload_progress.json` / `upload_payload.json`）**且**經即時 YouTube Studio 掃描確認為非草稿狀態（`已排定`/`公開`/`不公開`/`私人`）。
   - 預設僅以 `--dry-run` 列出待刪清單、保留清單與可釋放容量；絕不刪除未在歷史紀錄內、未在 Studio 找到或仍為 `草稿` 的影片，且嚴格限制僅操作 `<MedalEditsDir>` 目錄下的 `.mp4`。

---

## 標準 7 階段工作流程 (7-Phase Pipeline)

所有腳本位於本 Skill 的 `./scripts/` 目錄（全程以動態設定解析路徑，無寫死絕對路徑；設定細節見 `scripts/config_loader.py`）。

### Phase 1：盤點 Medal 新片與解析擊殺紀錄

1. 執行 Medal 掃描（唯讀開啟 Medal SQLite 資料庫，過濾 400–5000 MB 完整對局，並自動比對歷史已上傳紀錄標出 `is_uploaded: false` 新片）：
   ```powershell
   python .agent/skills/wt-medal-youtube-uploader/scripts/medal_reader.py
   ```
2. 執行 ThunderOverlay 擊殺與核彈紀錄解析：
   ```powershell
   python .agent/skills/wt-medal-youtube-uploader/scripts/match_kill_logs.py
   ```
3. 檢視輸出結果：確認新片數量、有無未解析標題（`unparsed_count > 0`）、有無重複核彈編號（`duplicate_nukes`）或異常檔案大小略過項。

---

### Phase 2：批次擷取 1fps 視覺摘要 (Digest Extraction)

對所有未上傳新片執行視覺摘要擷取（支援斷點跳過已完成摘要）：
```powershell
python .agent/skills/wt-medal-youtube-uploader/scripts/batch_extract.py --only-new
```
每部新片會產出：
- `digest_<stem>.png`（包含標頭、Scoreboard 1:1 裁切、Spawn/Lineup BR 條、End-of-Match 結算與 20 秒時間軸）
- `digest_<stem>_trans.png`（換車過場前後 ±3 秒 1fps 細條）
- `<stem>_meta.json`（偵測到的記分板秒數、出生畫面秒數、換車秒數與擊殺流秒數）

---

### Phase 3：逐片視覺判讀與雙重核驗 (Visual + Log Verification)

對每部新片逐一確認以下 6 項核心資料（必要時可批次讀取摘要 PNG 並搭配 `wt_analyzer.py` 精細補幀）：

1. **國家（Nation）**：確認實際參戰陣營（留意 Medal 標題偶爾打錯國籍，以畫面載具與陣營為準！）。
2. **陣列最高 BR（Max BR）**：從 Spawn/Lineup 底部載具列讀取該場最高分房（例如 `12.3`、`13.7`、`14.0`、`9.0`、`8.7`）。
3. **地圖名稱（Official WT English Map Name）**：從 Scoreboard / Spawn 左上角讀取官方英文地圖名（注意區分 `Normandy` vs. `Fields of Normandy`、`Sinai` vs. `Sands of Sinai`、`Volokolamsk` vs. `Surroundings of Volokolamsk`、`El Alamein` → `Second Battle of El Alamein`）。
4. **每次出車／出機時間與標準載具名稱**：
   - 首台必為 `0:00`。
   - 後續每次換車以**實際進入載具操作畫面（離開選單／載入完成第一秒）**為準；若過場條未涵蓋精確秒數，執行：
     ```powershell
     python .agent/skills/wt-medal-youtube-uploader/scripts/wt_analyzer.py --video "<path>" --fast-strip <start> <end>
     ```
   - 載具名必須洗淨所有 War Thunder 特殊圖示字元，改用乾淨官方名稱（完整對照見 `./references/templates-and-rules.md`）。
   - 若同一場二次出動同款載具（使用備用載具），依序冠上 `2nd `、`3rd `。
   - 核彈機固定格式為 `<ts> <NukeCarrier> Nuke carrier`（不寫 `- X kills`，即使核彈機有擊殺也不改該行格式，但在 `nuke_carrier_kills` 欄位記錄以利總擊殺核對）。
5. **各載具擊殺數與總擊殺數**：
   - 優先對照 `log_matches_summary.json` 的各載具擊殺數，並與記分板／結算畫面雙重驗證。
   - 確認 `sum(各載具擊殺) + nuke_carrier_kills == 實測總擊殺`；若與 Medal 標題標記有落差，標記異常並核對畫面確認真實數字。
6. **核彈編號與標題模式**：
   - 對照 `counted_kills.log` 的 `(NUKE +1, Total: N)` 確認核彈編號無重複或漏號。
   - 依 `./references/templates-and-rules.md` 決定標題模式（標準場／單車場／飛行器單機／起核未投）。

---

### Phase 4：檢查 YouTube Studio 現況、產出 Payload 與 Quality Gate 確認

1. 啟動／連線專屬 Chrome CDP 並掃描 YouTube Studio 現有全部已排定影片（詳見 `./references/studio-dom-and-recovery.md`）：
   ```powershell
   python .agent/skills/wt-medal-youtube-uploader/scripts/yt_studio_bot.py inspect --all-pages
   ```
   - 若回傳 `STATUS: LOGIN_REQUIRED`，暫停請使用者於開啟的 Chrome 視窗登入 YouTube Studio 後再繼續。
2. 將 Phase 3 核驗完成的 `verified_clips.json` 交由驗證器產出 `batch_payloads.json`（自動避開 Studio 已佔用時段，依規則配置 `12:00` / `18:00` 空檔並執行全套程式斷言）：
   ```powershell
   python .agent/skills/wt-medal-youtube-uploader/scripts/validate_payloads.py --verified "<work_dir>/verified_clips.json" --studio-state "<work_dir>/studio_state.json"
   ```
3. **Quality Gate（必填確認表）**：向使用者呈現完整的待上傳總表：
   - 編號、排程日期與時段、播放清單、完整標題、完整時間軸摘要、驗證狀態與任何校正說明（如核彈號修正、國籍修正、飛機單機命名）。
   - 等待使用者確認無誤後，才進入 Phase 5。

---

### Phase 5：執行斷點續傳批次上傳

使用者核准後執行：
```powershell
python .agent/skills/wt-medal-youtube-uploader/scripts/batch_upload.py
```
- 逐片完成：CDP `DOM.setFileInputFiles` 掛載大檔 → 標題／說明精確比對驗證 → 播放清單強制精確勾選 → 非兒童觀眾 → 排程日期與中文／英文時段防呆（避免誤設午夜或 AM/PM 反轉）→ 等候上傳 100% → 點擊排程並留存截圖 → 即時寫入 `upload_history.json`。
- **Exit Code 處理**：
  - `0`：全數完成，直接進入 Phase 6。
  - `2`：`LOGIN_REQUIRED`，請使用者登入後重跑即可自動續傳。
  - `3`：觸及 YouTube 每日上傳上限，回報已完成部數與剩餘清單，隔 24 小時直接重跑續傳。

---

### Phase 6：上傳後 Studio 稽核、套用 Style B 封面／方案 B 雙語與回報

1. （新標準）對已上傳影片產出 **Style B (`Malzi Impact`) 純英文 `1280×720` 封面**（裁除黑邊與 HUD，核彈／起核用 `gold`、一般高殺用 `red`）：
   ```powershell
   python .agent/skills/wt-medal-youtube-uploader/scripts/generate_yt_cover_style_b.py --video "<mp4>" --timestamp <sec> --line1 "<L1>" --line2 "<L2>" --subline "<SUB>" --accent <red|gold> --out "<work_dir>/yt_covers/clip_XX/thumbnail_16x9.jpg"
   ```
2. 執行全表稽核，確認每部影片皆已存在於 YouTube Studio 且標題、狀態（`已排定`）與排程日期 100% 吻合，且無殘留異常草稿：
   ```powershell
   python .agent/skills/wt-medal-youtube-uploader/scripts/audit_uploads.py
   ```
3. （Scheme B，若啟用 `--scheme-b` 則在上傳後套用縮圖＋英文預設＋`中文（台灣）` 翻譯）：
   ```powershell
   python .agent/skills/wt-medal-youtube-uploader/scripts/apply_yt_cover_and_lang.py
   ```
最後向使用者回報：
- 成功上傳部數、排程起迄範圍、各片 YouTube 連結與稽核結果（`passed / total`、是否殘留草稿）。
- 若遇每日上傳上限，清楚列出「已完成」與「待明日續傳」之清單。

---

### Phase 7：盤點已上傳影片並安全清理本地已上傳 MP4

當使用者要求「查看已上傳到 YT 的影片」或「刪除已經上傳的本地影片」（或每批上傳並通過 Phase 6 稽核後想釋放硬碟空間）：

1. **即時重新掃描 YouTube Studio 並執行 Dry-Run 雙重核對（不刪檔）**：
   ```powershell
   python .agent/skills/wt-medal-youtube-uploader/scripts/cleanup_uploaded.py --refresh-studio --require-bilibili
   ```
   - 若僅上傳 YouTube（未啟用 B站雙平台同步），可省略 `--require-bilibili`；**若同步投稿 B站，務必保留 `--require-bilibili`**（會額外驗證 `bilibili_history.json` 中的狀態為非草稿／非延期的已提交狀態，若檔案不存在則直接中止防誤刪）。
   - 會自動刷新 `studio_state.json`（若 `studio_state.json` 超過 120 分鐘且未加 `--refresh-studio`，腳本會拒絕執行，避免依過期資料誤刪）。
   - 逐片比對 `upload_history` 與即時 YouTube Studio 狀態（優先以 `video_id` 比對，舊版無 URL 紀錄則須唯一標題／日期精確吻合，且嚴格排除 `草稿`／`Draft`）。
   - 產出 `<work_dir>/cleanup_plan.json`，列出可安全刪除清單（檔名、容量、YT 連結、標題、排程狀態）、未通過核對的略過項，以及不在上傳歷史內的本地保留片段。
2. **確認無異常（`unverified = 0`）後執行刪除**：
   ```powershell
   python .agent/skills/wt-medal-youtube-uploader/scripts/cleanup_uploaded.py --execute --require-bilibili
   ```
   - 如需改送 Windows 資源回收筒（小批次軟刪除），可改加 `--recycle-bin`；大批次釋放數十 GB 空間時建議直接 `--execute`。
   - 刪除完成後會產出 `<work_dir>/cleanup_report.json` 作為完整稽核留存（包含各檔 `deleted_at`、已釋放 GB 與剩餘保留檔案），再向使用者回報：
     - 已上傳並驗證刪除的影片清單（部數、排程範圍、釋放容量 GB）
     - 未上傳而保留的本地檔案清單（確認無誤刪）
     - 歷史上傳紀錄（`upload_history.json`）保持完整，不影響後續去重。

