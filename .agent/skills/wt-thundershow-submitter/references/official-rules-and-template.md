# War Thunder Thunder Show 官方投稿規則與信件範本

本文件彙整官方網站與社群說明中確認的 Thunder Show 投稿要求，供 `wt-thundershow-submitter` 執行時參考。

---

## 1. 官方投稿管道與獎勵

- **收件信箱**：`thundershow@gaijin.team`
- **獎勵**：入選官方 Thunder Show 節目之精彩片段可獲得 **5,000 Golden Eagles（金鷹）**。
- **回覆機制**：官方通常**不會逐封回信**；若入選，片段會直接出現在官方 YouTube 頻道的後續集數中。

---

## 2. 官方要求的附件形式（關鍵）

Gaijin 已改為要求**直接寄送遊戲內本地 `.wrpl` 重播檔作為 Email 附件**，而不是只貼剪輯影片或 YouTube 連結（也不要直接寄超大的 MP4 錄影檔）。

**官方標準操作步驟**：
1. 在遊戲內前往 **Community → Replays**，找到該場對局。
2. 點選 **Rename**，將重播改成簡短好記的英文名稱（本 Skill 的腳本會改用「安全複製＋重新命名至暫存資料夾」完成，不破壞原始 `.wrpl`）。
3. 到 War Thunder 安裝目錄下的 `Replays\` 資料夾取得對應 `.wrpl` 檔案。
4. 將該 `.wrpl` 附件直接夾帶於 Email，寄給 `thundershow@gaijin.team`。

> **為什麼要區分 `.wrpl` 時間戳與 Medal 影片時間戳？**
> - Medal 錄影或剪輯片段常常是從戰鬥中段才開始錄／剪，但 Gaijin 官方看的是從對局開頭算起的 `.wrpl` 重播檔。
> - **信內填寫的 Timestamp 必須是 `.wrpl` 重播檔內的精確時間（`MM:SS`）**，不是剪輯後 MP4 的秒數，建議進遊戲開一次該重播確認畫面右上／左下角倒數或時間軸。

> **重大更新相容性警告**：
> - War Thunder 重大版本更新（例如從 `2.61` 更新至 `2.63 Spectre 35`）後，舊版用戶端產生的 `.wrpl` 重播常會無法正常播放或顯示異常。
> - 若 `win64\aces.exe` 的修改時間明顯晚於該 `.wrpl`，投稿前必須特別標記版本風險，建議優先選用當前主版本錄製的精彩對局，或在遊戲內實際重播確認可開啟。

---

## 3. 官方必備欄位 Checklist

每封寄往 `thundershow@gaijin.team` 的信件都必須包含以下項目：

1. **附件**：對應場次的 `.wrpl` 重播檔（建議檔名使用簡短英數＋底線，且大小控制在 20 MB 內以符合一般信箱 25 MB 限制）。
2. **Exact timestamp**（必備）：精彩瞬間在 `.wrpl` 重播檔內的精確時間點（如 `06:42 - 07:05`，至少寫出起始秒數）。
3. **In-game nickname**（必備）：遊戲內精確暱稱（區分大小寫）。
4. **Registered account email**（必備）：註冊該 War Thunder / Gaijin 帳號的 Email（用於核對帳號與發放金鷹）。
5. **Short description**（建議填寫）：以簡潔英文（1–3 句）說明載具、情境與看點（例如奇蹟跳彈、遠距盲射、一發雙殺、反殺飛機等）。

> **選填補充**：若你另有上傳 YouTube（不公開／公開）方便說明，可在文末補上 `Optional preview link`，但**不可取代 `.wrpl` 附件**。

---

## 4. 標準英文信件範本

```text
To: thundershow@gaijin.team
Subject: Thunder Show Submission - {short_title} ({vehicle} | {in_game_nickname})
Attachment: {staged_wrpl_filename}

Hello Thunder Show team,

I would like to submit a replay moment for Thunder Show.

- In-game nickname: {in_game_nickname}
- Registered account email: {account_registered_email}
- Replay timestamp: {timestamp}
- Vehicle / Map: {vehicle} / {map_name}
- Short description: {description}

The corresponding .wrpl replay file is attached to this email ({staged_wrpl_filename}).

Thank you for watching and considering my submission!

Best regards,
{in_game_nickname}
```
