# B站投稿执行路径、定时规则、风控边界与双平台安全清理

---

## 1. B站硬性投稿规则速查

| 项目 | 平台限制 | 本 Skill 策略 |
| :--- | :--- | :--- |
| **标题** | 硬上限 80 字符；短时内勿重复同标题 | 控制在 20–32 字，前 18 字放钩子；批次与历史内去重 |
| **简介** | 网页端约 2000 字符；开放平台 API 约 250 字符 | 保持 80–150 字精简版；**严禁 Discord 外链**，**不放 `空降坐标` 时间轴**（章节改走原生「章节管理」） |
| **章节管理** | 须 2–10 个章节、单章 `≥ 5s`、标题 `≤ 16` 全角等宽字、视频 `> 1min`；**已发布与定时发布皆可添加** | 通过 `bili_uploader_bot.py chapters` 打开 `chapterSetting?bvid=...` 内 `章节文本编辑器` 批量写入；单车无核弹仅 1 出车自动跳过 |
| **标签** | 最多 10 个，英文逗号分隔，总长 ≤ 200 字符 | 自动组合核心/模式/阵营/权重/载具/事件，硬裁到 10 个 |
| **分区** | 投稿提交后**不可手动修改** | 2026 单级统一分区固定选 **`游戏`**（默认 `vlog`，提交前断言校验；旧 API 备选 `tid=65`） |
| **创作声明** | 2026 网页端必填 `* 创作声明` | 统一选 **`内容无需标注`**（原「自制/转载」已合并进该下拉） |
| **合集** | 需创作中心权益中心 **Lv2** 解锁 | 未达 Lv2 时 `bili_uploader_bot.py` 自动跳过不报错 |
| **定时发布** | 2026 网页端实测：**≥ 5 分钟 至 ≤ 15 天内，5 分钟粒度** | 保留 `queue_15d` 滚动队列，并确保排程分钟为 5 的倍数（`11:45 / 18:30 / 12:00 / 18:00` 皆符合） |
| **单日数量与黄金时段** | 非正式会员单日 ≤ 5 稿；短时连发或反复退回修改易触发限流 | **1:1 同步双更黄金档（UTC+8）**：工作日 **`11:45 / 18:30`**，周末 **`12:00 / 18:00`**（预留 30–60 分钟审核缓冲以赶上 12:00 午休与 19:00–22:00 晚间高峰） |
| **双比例封面** | 16:9（1920×1080）与 4:3（1200×900） | `封面制作` 弹窗先勾 **`双比例同步改动`** 再上传 `cover_16x9.jpg`，点 `div.button.submit`（「完成」）确认 CDN 落地 |

---

## 2. 上传路径（主选 Chrome CDP）

### 主选：Chrome CDP 网页端（`scripts/bili_uploader_bot.py`）
- **环境**：复用已安装的 Playwright + 独立 Chrome Profile `%LOCALAPPDATA%\Google\Chrome\BilibiliAutomation` + CDP 端口 `9334`（不与 YouTube 的 `9333` 冲突）。
- **大文件挂载**：使用 CDP `DOM.setFileInputFiles` 零拷贝注入 800MB–2.5GB MP4，绕开 Playwright 50MB 限制。
- **诚实提示**：B站创作中心（`member.bilibili.com/platform/upload/video/frame`）属于前端持续改版的 SPA，本 Skill 内的选择器采用了多重容错定位，但**首次在真实登录账号下运行前，必须先跑 1 条默认 Dry-Run（不加 `--confirm-submit`）核对截图**，确认所有字段（尤其分区、标签、封面、版权声明、定时发布）均填写正确后再开启正式投稿。

### 备选：`biliup` CLI（本机未安装，按需选用）
- 若日后觉得网页改版导致 CDP 选择器维护成本高，可自行安装 `biliup` 并使用 `build_bili_payloads.py --export-biliup-yaml` 导出的清单。
- 注意：`biliup` 的 `--dtime` 需要 **10 位秒级 Unix 时间戳**（通常要求距提交 ≥ 4 小时、≤ 15 天）。

---

## 3. 登录、验证码与风控边界

1. **独立登录状态**：若检测到跳转至 `passport.bilibili.com` 或出现扫码登录框，`bili_uploader_bot.py` 返回 `STATUS: LOGIN_REQUIRED`（exit code `2`）。请在开启的 Chrome 窗口内**手动扫码登录**后重跑。
2. **极验/人机验证**：若页面出现滑块验证、`geetest`、`请完成安全验证`，`bili_uploader_bot.py` 返回 `STATUS: CAPTCHA_REQUIRED`（exit code `4`）并立即停机。**绝不自动破解或绕过验证码**，由使用者在可见窗口完成后再继续。
3. **修改退回纪律**：若稿件因封面/标题/敏感词被退回，先一次性改妥全部问题再重提，避免连续多次微调提交触发隐性限流。

---

## 4. 双平台安全清理（已接入 `--require-bilibili` 闸门）

`wt-medal-youtube-uploader/scripts/cleanup_uploaded.py` 已新增 **`--require-bilibili`** 参数（默认读取 `<work_dir>/bilibili_history.json`）：

- 开启 `--require-bilibili` 后，只有同时满足以下条件的本地 `.mp4` 才会列入可删除清单：
  1. 已存在于 `upload_history.json` 且经 YouTube Studio 实时核验为非草稿状态。
  2. 已存在于 `bilibili_history.json` 且记录状态为安全已提交/已发布/已定时状态（`SUBMITTED` / `PUBLISHED` / `SCHEDULED` / `APPROVED` / `审核中` / `已定时` / `已发布`），自动拦截 `DRY_RUN_READY`、`HOLD_VALIDATION_ERROR`、`DEFERRED_BEYOND_15D`、`退回`、`草稿` 等未完成记录。
- 若启用 `--require-bilibili` 但找不到 `bilibili_history.json`，脚本会直接报错中止（绝不盲删）。
- **正确执行命令**：
  ```powershell
  python .agent/skills/wt-medal-youtube-uploader/scripts/cleanup_uploaded.py --refresh-studio --require-bilibili
  ```
  确认 `unverified = 0` 后再加 `--execute` 删除。

