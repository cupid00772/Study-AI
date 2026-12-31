---
name: wt-medal-bilibili-uploader
description: End-to-end War Thunder Medal full-match clip adaptation, high-CTR Simplified Chinese title/description/tag/cover generation, Bilibili compliance & 15-day scheduling validation, native 章节管理 progress-bar chapter syncing, and resumable Bilibili Creator Center upload workflow. Trigger this skill whenever the user asks to "上传到 B站", "上传到 bilibili", "發到 B站", "發到 bilibili", "同步到 B站", "B站投稿", "B站标题优化", "改B站标题", "生成B站封面", "导出 biliup 配置", "把战争雷霆录像发到B站", "把 medal 影片傳到 Bilibili", "上傳 B 站", "補 B站章節", "B站章節管理", "wt bilibili uploader", or wants to repurpose verified War Thunder full-match Medal clips for Bilibili with Simplified Chinese metadata, tags, dynamic copy, native 章节管理 chapters, and safe dual-platform history tracking.
version: 1.0.0
---

# WT Medal → Bilibili Uploader (战争雷霆完整对局 B站改编与投稿工作流)

本 Skill 专门用于把已由 `wt-medal-youtube-uploader` 核验过的 War Thunder（战争雷霆）完整对局 Medal 录像（或 `verified_clips_new.json`），改编为**适合哔哩哔哩（B站）生态、全简体中文、高点击率且符合平台规则**的投稿稿件，并通过独立的上传历史与排程机制安全发布。

---

## 与 YouTube 投稿的核心差异 (Key Differences vs. YouTube)

| 维度 | YouTube (`wt-medal-youtube-uploader`) | Bilibili (`wt-medal-bilibili-uploader`) |
| :--- | :--- | :--- |
| **语言与译名** | 繁体中文 + 英文国名/官方英文地图名 | **简体中文** + B站玩家常用阵营/权重/地图中文名（如 `苏9.0`、`伊比利亚城堡`） |
| **标题策略** | 档案式统一格式，方便搜索归档 | **钩子前置**：前 16–20 字必须出现核弹号/击杀/载具/反转，避免 `【战争雷霆】` 占开头 |
| **简介外链与结构** | 固定含 Discord 邀请链接、时间轴与完整 PC 配置 | **严禁放 Discord 链接**，且**严禁在简介内放 `空降坐标` 时间轴**；保持简洁导语 + 战绩 + 互动引导 + 单行配置 |
| **章节与时间戳** | 简介内 `0:00`（分钟不补零）自动生成进度条章节 | **必须通过原生「章节管理」单独添加**（`视频管理 → 更多 → 章节管理 → 章节文本编辑器`），**已发布与定时发布稿件皆可设置**，由 `bili_uploader_bot.py chapters` 自动写入 |
| **标签与分类** | 主要依赖播放清单（Playlists） | **最多 10 个精准标签**（需先清除系统预填标签）+ 分区固定为 **`游戏`**（2026 单级统一分区，投稿后不可改）+ 合集需 Lv2 解锁（未达标自动跳过） |
| **版权与声明** | 无此项 | **`* 创作声明`** 必填 **`内容无需标注`**（2026 新版已整合原「自制/转载」入口） |
| **定时发布窗口** | 可提前数月（如提前 4 个月） | **实机规则：当前时间 +5 分钟 至 +15 天内，5 分钟粒度** |
| **封面重要性** | 实况归档仍可吃搜索流量 | **高度依赖封面 + 标题 CTR**；提供 `generate_bili_cover.py` 生成 16:9 / 4:3 双比例封面草稿 |
| **上传历史隔离** | `upload_history.json` | **`bilibili_history.json` 独立去重**；双平台上传完之前**禁止运行 YT 本地删档清理** |

---

## 核心质量与安全原则

1. **零重复分析（复用核验数据）**：
   - 本 Skill 直接复用 `wt-medal-youtube-uploader` Phase 1–3 的核验产物（`verified_clips_new.json`）。若尚未对新片做画面与 `counted_kills.log` 双重核验，请先按 YT Skill 的 Phase 1–3 完成提取与核对，严禁凭 Medal 文件名猜测击杀数、地图、BR 或核弹编号。
2. **克制真实的高点击标题**：
   - 完整标题公式、模式与真实改写范例见 [bilibili-titles-and-seo.md](references/bilibili-titles-and-seo.md)。
   - 战争雷霆核心观众（雷友）反感虚假震惊体，所有标题卖点必须 100% 源自已核验战绩（核弹编号、击杀数、单车无阵亡、击落飞机、起核未投等）。
3. **强制合规检查**：
   - 必须通过 `scripts/build_bili_payloads.py` 程序校验：无 `☨♛⛨☢` 等游戏私有字型符号、无 Discord/外站导流链接、标题 ≤ 80 字符（超过 30 字告警截断风险）、标签 ≤ 10 个且总长 ≤ 200 字符、定时时间处于 `+5min ~ +15d`（5 分钟粒度）区间。
   - **2026 实机表单必查项**：
     - **`* 创作声明`**：`input[placeholder*="创作声明"]` → **`内容无需标注`**（2026 新版必填）。
     - **`* 分区`**：统一单级选择器 → **`游戏`**（默认 `vlog`，务必改选 `游戏`）。
     - **双比例封面**：`封面制作` 弹窗内先勾选 **`双比例同步改动`** 再上传 `cover_16x9.jpg`，确保 `4:3` 与 `16:9` 个人空间封面同时更新。
     - **标签清理**：B站上传后会自动预填默认标签，必须先清空多余预设标签再填入精选标签，避免撞 10 个上限漏掉尾部关键词。
   - 避开 B站敏感词与政治谐音，统一使用 `中系`、`苏系`、`美系`、`德系` 等规范阵营称呼。
4. **强制投稿前确认闸门（Quality Gate）**：
   - 未经使用者明确确认，**严禁**直接点击“立即投稿”或自动发布。必须先呈报完整待投稿清单（原 YT 标题 → 建议 B站标题、封面草稿、标签、分区、简介预览、排程时间/队列、动态文案），待确认后再执行投稿。
5. **登录、风控与双平台删档边界**：
   - 浏览器自动化使用独立 Chrome CDP 端口 `9334`（与 YT 的 `9333` 完全隔离）。遇到扫码登录（`LOGIN_REQUIRED`）或极验滑块（`CAPTCHA_REQUIRED`）立即暂停交由使用者人工完成，绝不尝试绕过。
   - **重要警示**：在影片尚未同时完成 YouTube **与** Bilibili 投稿并核验前，**不要**执行 YT Skill 的 `cleanup_uploaded.py --execute` 删除本地 MP4（详见 [bilibili-upload-and-recovery.md](references/bilibili-upload-and-recovery.md)）。

---

## 标准 7 阶段工作流程

所有脚本位于 `.agent/skills/wt-medal-bilibili-uploader/scripts/`，路径均动态解析（见 `bili_config.py`）。

### Phase 1：确认已核验影片素材

确认 `<work_dir>/verified_clips_new.json`（默认与 YT 工作目录共享，如 `~/Downloads/YT_Uploader/_temp/verified_clips_new.json`）已包含本次要发的战争雷霆对局核验记录（**1:1 全量同步**，不剔除常规局）。若尚有未核验新片，先调用 `wt-medal-youtube-uploader` 的 `medal_reader.py`、`match_kill_logs.py`、`batch_extract.py` 完成 Phase 1–3。

---

### Phase 2：拟定高点击 B站标题并构建投稿 Payload

1. **优先为重点局量身撰写 `bili_title`**（如核弹局、起核未投局、反杀飞机局、14+ 高杀局），写入对应记录的 `bili_title` 字段；未手动覆盖的场次由脚本按 `auto` 模板自动生成。
2. 执行 B站 Payload 构建与合规校验脚本（默认启用流量高峰排程 preset：**工作日 `11:45 / 18:30`**、**周末 `12:00 / 18:00`**，UTC+8，并默认保留简洁单行 PC 配置与导出 `chapters` 章节数据）：

   ```powershell
   python .agent/skills/wt-medal-bilibili-uploader/scripts/build_bili_payloads.py `
     --verified "<work_dir>/verified_clips_new.json" `
     --title-style auto `
     --schedule-mode queue_15d
   ```

   - `--title-style`：`auto`（默认，核弹/起核/高空杀优先反差钩子，常规局走战绩直给）、`data_flex`、`hook_nuke`、`vehicle_seo`、`clean_archive`。
   - `--schedule-mode`：
     - `queue_15d`（默认）：仅把能落在未来 **+2h ~ +15 天** 内的稿件设为 `READY_TO_SCHEDULE`；超出 15 天的自动标为 `DEFERRED_BEYOND_15D` 留待滚动队列，绝不硬塞超期日期。
     - `immediate`：不设 `dtime`，审核通过后立即发布（适合单发/测试）。
     - `explicit`：严格使用每条记录中的 `bili_schedule_date` / `bili_schedule_time` 并校验是否越界。
   - 若未来改用 `biliup` CLI，可附加 `--export-biliup-yaml`。
   - 产物：`<work_dir>/bili_payloads_new.json`（含标题、不含时间轴的精简简介、**`chapters` / `chapters_text` 原生章节管理数据**、标签、分区、动态文案、合集建议、排程/延期状态与告警）。

---

### Phase 3：生成双比例封面与 YT 缩略图（核弹蘑菇云优先规则）

选帧硬性规则：**成功投核（`nuke_num != null`）优先取最后核弹爆炸蘑菇云帧；未投核弹（含起核未投）取本局击杀最多载具的高光帧**。

```powershell
# B站双比例封面（简体中文 1920x1080 + 1200x900）
python .agent/skills/wt-medal-bilibili-uploader/scripts/generate_bili_cover.py `
  --video "<video_path>" --timestamp 585 --mode bili `
  --kicker "第416颗核弹" --headline "T-62M-1 单车11杀" --subline "苏9.0 · 伊比利亚城堡" `
  --out-dir "<work_dir>/bili_covers/clip_02"

# YouTube 缩略图（繁体中文 1280x720 < 2MB，同帧同步产出）
python .agent/skills/wt-medal-bilibili-uploader/scripts/generate_bili_cover.py `
  --video "<video_path>" --timestamp 585 --mode yt `
  --kicker "第416顆核彈" --headline "T-62M-1 單車11殺" --subline "蘇9.0 · 伊比利亞城堡" `
  --out-dir "<work_dir>/yt_covers/clip_02"
```

---

### Phase 4：Quality Gate 投稿前确认表

向使用者呈报精简清晰的确认表（核准前不进入投稿）：

- 编号、排程时间（标明 15 天内可排程 vs. 延期队列）、分区（`游戏 → 网络游戏`）、建议合集
- **YT 原标题 vs. B站新标题**（含字符数与前 18 字预览）
- 标签清单（≤ 10 个）
- 简介预览（确认无 Discord 外链、**不含 `空降坐标` 时间轴**）与待写入的「章节管理」预览（标明 ≥2 章节可同步 vs. 单车无核弹仅 1 出车自动跳过）
- 动态文案预览与封面草稿路径
- 所有告警项（如超 30 字截断提示、地图名待确认、OpenCC 转换后需人工过目的载具/地图译名）

---

### Phase 5：执行投稿（主路线：Chrome CDP 网页端半自动投稿）

1. 首次使用或检查账号状态：

   ```powershell
   python .agent/skills/wt-medal-bilibili-uploader/scripts/bili_uploader_bot.py inspect
   ```

   - 若返回 `STATUS: LOGIN_REQUIRED`，请使用者在自动打开的独立 Chrome 窗口（`BilibiliAutomation`）扫码登录 B站后重跑。
2. **默认 Dry-Run 演练**（填写表单、截图留证，停在提交按钮前不发布）：

   ```powershell
   python .agent/skills/wt-medal-bilibili-uploader/scripts/bili_uploader_bot.py upload --payloads "<work_dir>/bili_payloads_new.json"
   ```

   > 首次在真实 B站创作中心运行前，必须先跑 1 条 Dry-Run 并核对截图确认标题、分区、标签、封面、版权、定时时间都已准确填入，再进一步补齐/确认定时发布选择器。
3. 正式提交（支持 `--limit N` 分批防风控，建议每日控制在 2 条黄金时段内）：

   ```powershell
   python .agent/skills/wt-medal-bilibili-uploader/scripts/bili_uploader_bot.py upload --payloads "<work_dir>/bili_payloads_new.json" --limit 2 --confirm-submit
   ```

   *(可选备选：若未来改用 `biliup` CLI，可在 Phase 2 附带 `--export-biliup-yaml`，详见 [bilibili-upload-and-recovery.md](references/bilibili-upload-and-recovery.md)。)*

---

### Phase 6：投稿后核验与双平台历史追踪

1. 重新运行 `bili_uploader_bot.py inspect` 核对 `稿件管理` 页面状态（`审核中` / `已定时` / `已发布` / `退回`），确认无错选分区（投稿后不可改）、无缺标签、无残余未提交草稿。
2. 若发现某条被退回或提示敏感词，立即记录原因到 `bilibili_history.json` 并调整标题/封面/简介后重试（避免短时间内连续修改超过 5 次触发限流）。
3. 确认 B站已成功投稿且进入正常状态后，汇总回报表给使用者（成功条数、BV 号/稿件标题、排程日期、仍处于 15 天队列待发条数）。
4. **本地 MP4 清理必须开启双平台闸门**：执行 YT Skill 的清理脚本时务必加上 **`--require-bilibili`**（会同时校验 `upload_history.json` 与 `bilibili_history.json`）：

   ```powershell
   python .agent/skills/wt-medal-youtube-uploader/scripts/cleanup_uploaded.py --refresh-studio --require-bilibili
   ```

---

### Phase 7：自动写入原生「章节管理」（进度条分段章节）

B站**不在简介里写空降时间戳**，进度条分段章节必须通过创作中心 **`视频管理 → 更多（...） → 章节管理`**（`https://member.bilibili.com/platform/upload-manager/article/chapterSetting?bvid=<BVID>`）内的 **`章节文本编辑器`** 单独写入。

- **实机验证规则（2026）**：
  - **已发布（`开放浏览`）与定时发布（`进行中 / 等待发布`）稿件皆可设置**，无需等到公开后才补（上传提交并转码完成后即可同步）。
  - **章节数要求**：**2–10 个章节**（单车无核弹局仅 `00:00` 1 个时间点，B站不允许单章节，脚本自动跳过）。
  - **标题长度**：不超过 **16 个全角等宽字符**（中文/全角=2 单位，ASCII=1 单位，`ceil(单位数/2) ≤ 16`），不可含 Emoji 特殊字符。
  - **时长间隔**：视频总长须 `> 1 分钟`，每章节时长 `≥ 5 秒`（若末段核弹机距片尾不足 5 秒，脚本会自动安全前移至 `duration - 5` 并记录提示）。
- **执行命令**：

  ```powershell
  # 先 Dry-Run 验证（转换章节列表并截图，不点击保存）
  python .agent/skills/wt-medal-bilibili-uploader/scripts/bili_uploader_bot.py chapters `
    --payloads "<work_dir>/bili_payloads_new.json"

  # 核对无误后正式写入保存（可传多个 payload 文件，自动跳过已有章节与单章节稿件）
  python .agent/skills/wt-medal-bilibili-uploader/scripts/bili_uploader_bot.py chapters `
    --payloads "<work_dir>/bili_payloads_new.json" "<work_dir>/bili_payloads_next38.json" `
    --confirm-submit
  ```
