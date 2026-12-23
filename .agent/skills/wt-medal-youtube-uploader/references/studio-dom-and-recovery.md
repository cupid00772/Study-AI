# YouTube Studio Chrome CDP 操作、排程邏輯與異常復原手冊

---

## 1. 專屬 Chrome CDP 連線設定

- 腳本透過本機 Chrome DevTools Protocol（預設 `http://127.0.0.1:9333`）連線獨立設定檔 `%LOCALAPPDATA%\Google\Chrome\YTStudioAutomation`，與日常瀏覽器完全隔離。
- **為什麼不用 Playwright 內建 `set_input_files`？**
  Playwright 透過 CDP 傳送檔案時有 ~50 MB 限制，而 Medal 完整對局 MP4 通常介於 800 MB–2.5 GB。因此上傳腳本直接透過 CDP `DOM.setFileInputFiles` 傳遞本機檔案路徑，零拷貝、無大小上限。
- 若尚未登入 YouTube Studio，腳本會回傳 `STATUS: LOGIN_REQUIRED`（exit code `2`）。請直接於自動開啟的 Chrome 視窗登入 Google／YouTube Studio，登入後重跑指令即可。

---

## 2. 動態排程演算法 (Auto-Scheduling Rules)

每次執行 `validate_payloads.py` 時，必須先讀取最新 `studio_state.json`（由 `yt_studio_bot.py inspect --all-pages` 抓取所有分頁的已排定影片）：

1. **每日時段**：預設每日 2 槽位——`12:00`（中午12:00）與 `18:00`（下午6:00）。
2. **佔用判別**：
   - 解析 Studio 表格中所有 `已排定` / `Scheduled` 影片之日期（`YYYY年M月D日` 或英文日期）。
   - 同時納入本地 `upload_history.json`（與歷史 `upload_progress.json`）已排定之 `(date, time)`。
3. **空檔分配模式**：
   - `after_last`（從最後一個已排定日期隔天開始連續填 `12:00`、`18:00`）
   - `fill_gaps`（從基準日期起，優先填補尚未滿 2 部的空缺日期，再往後接續）
   - 預設採用 `fill_gaps`（基準日可自動取「最後一批基準日」或最新未滿日期，並於 Quality Gate 明確列出完整排程表由使用者確認；若某日已有 1 部且未知其確切小時，優先改補空日或於 Quality Gate 提醒，避免撞同小時）。
4. **本地化日期／時間防呆**：
   - 日期格式自動偵測輸入框既有格式（`YYYY年M月D日` / `YYYY/M/D` / `Mon D, YYYY`）。
   - 時間下拉選單顯式比對 `中午12:00` / `下午6:00` / `晚上6:00` / `12:00` / `18:00`，並在選取後立即驗證輸入框不可誤留「午夜」或「上午／清晨」。

---

## 3. 常見異常與自動復原 (Error Recovery)

| 狀況 | 腳本行為 | 處理方式 |
| :--- | :--- | :--- |
| **YouTube 每日上傳上限**（`已達每日上傳上限` / `Daily upload limit`） | 關閉對話框、儲存進度並回傳 exit code `3` | 等待額度重置（約 24 小時）後直接重跑 `batch_upload.py`，自動跳過已完成的 `filename` 繼續上傳 |
| **單片 UI 逾時或暫時性卡頓** | 單片自動清理彈窗、返回 Studio 首頁並重試 1 次；連敗 2 次則寫入 `stopped_reason` 並停止（exit code `1`） | 檢視截圖與 Studio 內容頁確認是否有草稿，排除後重跑續傳 |
| **「內容尚未檢查完成 / 仍要發布」彈窗** | 自動點擊確認排程並關閉「知道了」視窗，保留 `scheduled_<id>.png` 截圖佐證 | 無需人工介入 |
| **播放清單載入延遲** | 最多輪詢 20 秒並滾動清單容器確認目標清單全數出現才勾選；若仍缺清單直接報錯中止，絕不漏勾 | 確認 YouTube Studio 該國家播放清單名稱是否更動 |

---

## 4. 上傳後稽核 (`audit_uploads.py`)

每次批次上傳完成（或因每日上限中斷）後，皆須執行 `audit_uploads.py`：
- 翻頁掃描 YouTube Studio 內容表，逐片核對 `video_id`、完整標題、`已排定` 狀態與排程日期。
- 檢查是否有異常殘留的 `草稿`（排除頻道原有的範本草稿 `mapName，X殺`）或重複 `video_id`。
- 產出 `audit_report.json` 作為最終交付證據。

---

## 5. 上傳後本地影片雙重驗證與安全清理 (`cleanup_uploaded.py`)

清理 `<MedalEditsDir>` 中已上傳完成的 `.mp4` 檔案時，必須遵守以下防呆規則：

1. **四重安全閘門（缺一不可）**：
   - 目標路徑嚴格位於 `edits_dir` 內且副檔名為 `.mp4`（防路徑越界）。
   - 檔名存在於 `load_upload_history()`（涵蓋 `upload_history.json`、舊版 `upload_progress.json` 與 `upload_payload.json`）。
   - `studio_state.json` 必須為新鮮資料（預設須在 120 分鐘內，或於指令加上 `--refresh-studio` 即時抓取）。
   - 該片在 YouTube Studio 即時清單中以 `video_id`（或舊版無 URL 時以唯一標題／排程日期）成功對應，且狀態為非草稿（`已排定` / `Scheduled` / `公開` / `Public` / `不公開` / `Unlisted` / `私人` / `Private`）。
2. **執行模式**：
   - 預設（無 `--execute`）：`DRY_RUN`，只盤點並輸出 `cleanup_report.json`，不刪任何檔案。
   - `--execute`：直接 `unlink()` 釋放硬碟空間（適合數十 GB 批次清理）。
   - `--execute --recycle-bin`：透過 Windows `SHFileOperationW` 移至資源回收筒（適合小批次軟刪除）。
3. **保護原則**：
   - 不在 `upload_history` 內的檔案（例如未達 400 MB 的短片或尚未上傳的新片）一律列為 `kept_not_in_history` 完整保留。
   - `medal_reader.py` 已內建自動跳過已刪除檔案的邏輯，且 `upload_history.json` 保留歷史檔名紀錄，清理後完全不影響後續去重與續傳。

