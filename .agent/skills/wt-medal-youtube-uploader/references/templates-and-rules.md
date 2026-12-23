# War Thunder YouTube 標題、說明、播放清單與載具命名規範

本文件為 `wt-medal-youtube-uploader` 的唯一格式基準，確保每批上傳影片與頻道既有數百部影片維持 100% 一致。

---

## 1. 標題模板 (Title Templates)

統一使用全形逗號 `，`、半形直線分隔 ` | `（左右各一空格），絕不混用半形逗號或特殊符號。

| 模式 (`mode`) | 適用情境 | 標題格式 | 實際範例 |
| :--- | :--- | :--- | :--- |
| `standard_nuke` | 多車／常規對局且成功投下核彈 | `{NATION} {BR} \| {Map}，{K}殺{extra}，第{N}顆核彈` | `USSR 13.7 \| Vietnam，19殺，第378顆核彈` |
| `standard_no_nuke` | 多車／常規對局未投核彈（含起核未投） | `{NATION} {BR} \| {Map}，{K}殺{extra}` | `FR 12.3 \| Fulda，12殺`<br>`FR 12.3 \| Mozdok，13殺起核` |
| `single_vehicle_nuke` | 單一地面載具達成（Medal 標注載具名）且投下核彈 | `{NATION} {BR} \| {Map}，{Vehicle}單車{K}殺{extra}，第{N}顆核彈` | `US 13.0 \| Tunisia，M10 Booker單車7殺，第359顆核彈`<br>`USSR 8.7 \| Alaska，T-55AMD單車9殺，第406顆核彈` |
| `single_vehicle_no_nuke` | 單一地面載具達成未投核彈 | `{NATION} {BR} \| {Map}，{Vehicle}單車{K}殺{extra}` | `US 14.0 \| Surroundings of Volokolamsk，M10 Booker單車8殺` |
| `aircraft_focus_nuke` | 以飛機／直升機為焦點（先地面出車再開機刷殺，非純單車）且投核彈 | `{NATION} {BR} \| {Map}，{Aircraft}{Ak}殺，共{K}殺，第{N}顆核彈`<br>（若全場僅該載具或單機則改依實際畫面確認） | `US 14.0 \| Attica，F-15EX一命20殺起核彈，共25殺，第361顆核彈` |

> **關鍵判定原則**：
> - 地面載具「單車」條件：全場僅使用該 1 台地面載具（不含最後核彈機），才稱 `單車`。若 Medal 標題寫了載具名但畫面顯示有先開其他坦克才開飛機（例如 `Yak-130` 必須先地面拿重生點才能出機！），**不可寫成 `單車`**，須依實際載具擊殺改用飛機焦點格式（如 `Yak-130一命X殺，共Y殺，第N顆核彈` 或於 Quality Gate 確認）。
> - `extra_note`（例如 `起核`、`逆轉勝`）緊接於 `{K}殺` 後面（無逗號），與頻道既有風格 `單車8殺上核`、`共20殺起核彈` 一致。

---

## 2. 說明欄模板 (Description Template)

分隔線嚴格為 **56 個半形連字號** (`--------------------------------------------------------`)：

```text
DC : https://discord.com/invite/fh8vqjYkcg
--------------------------------------------------------

0:00 M10 Booker - 2 kills
2:16 AH-64E - 12 kills
7:56 F-16A ADF Nuke carrier

--------------------------------------------------------
PC Specs :
CPU : AMD Ryzen™ 7 5700X
RAM : Kingston Fury Beast 64GB (2x32GB) 3200MT/s DDR4 CL16
GPU : GeForce RTX™ 3060 Ti GAMING X TRIO
```

### 時間軸行文法規則 (Strict Timestamp Grammar)
1. **首行必為 `0:00`**。
2. **時間嚴格遞增**，無重複秒數，格式為 `M:SS`（分鐘不補零，秒數固定 2 位，例如 `0:00`、`2:16`、`13:58`）。
3. **一般載具行**：`<M:SS> [2nd |3rd ]<Vehicle> - <K> <kill|kills>`
   - `K == 0` 或 `K == 1` 使用單數 `kill`（例如 `0 kill`、`1 kill`）
   - `K >= 2` 使用複數 `kills`（例如 `2 kills`、`16 kills`）
   - 同場第二次使用同款載具（備用載具）前綴 `2nd `，第三次 `3rd `，依此類推。
4. **核彈機行**：`<M:SS> <NukeCarrier> Nuke carrier`
   - 不論核彈機是否順手擊落敵機，該行固定維持 `Nuke carrier` 格式（若有擊殺則額外記錄於 metadata 的 `nuke_carrier_kills` 以利總擊殺驗證）。
   - 若場次為「起核但未投彈」（例如 `FR 13 起核`），同樣在核彈機出生秒數列出 `<ts> <NukeCarrier> Nuke carrier`（不加 `Nukes` 播放清單，也不標第 N 顆核彈）。

---

## 3. 播放清單對照表 (Playlist Mapping)

每部影片必須**精確**勾選對應國家清單（取消其他非目標清單）；僅在**成功投下核彈**（`nuke_num != null`）時額外勾選 `Nukes`。

| 國家代碼 | 播放清單名稱 |
| :---: | :--- |
| `US` | `美國` |
| `USSR` | `蘇聯` |
| `GER` | `德國` |
| `UK` | `英國` |
| `JP` | `日本` |
| `CN` | `中國` |
| `IT` | `義大利` |
| `FR` | `法國` |
| `SWE` | `瑞典` |
| `ISR` | `以色列` |

---

## 4. 禁止字元與載具標準化對照 (Glyph Hygiene & Clean Vehicle Names)

War Thunder 遊戲內與 `counted_kills.log` 常帶有私有區／特殊圖示字元，**嚴禁出現在 YouTube 標題或說明欄**：
- 禁止字元集：`☨ ♛ ⛨ ▀ ▄ ▆ ▂ ☢ ☪ ╷ ◍ ⋠ ◄ \uf059`

常見載具名稱清洗對照：

| Log / 遊戲內原始名稱 | YouTube 乾淨標準名稱 |
| :--- | :--- |
| `HSTV(L)` | `HSTV-L` |
| `Panczir'-SM-SV` / `Pantsir' SM-SV` / `72V6` | `Pantsir-S1` |
| `♛ it.psv. m/90` | `ItPsV 90` |
| `♛ strv 104` | `Strv 104` |
| `strf 9040A (rbs 56)` | `Strf 9040 BILL` |
| `strf 9040C` / `lvkv 9040C` | `Strf 9040C` / `Lvkv 9040C` |
| `⛨ F-2000A` | `F-2000A` |
| `⛨ Leopard 2A7` | `Leopard 2A7HU` |
| `VCC-80 (T 60/70A)` | `VCC-80/60` |
| `Jaguar` (法系高階輪車) | `EBRC Jaguar` |
| `☨ F-16A` / `☨☢ F-16A` | `F-16A` |
| `☨ Tigre HAD` | `EC-665 Tiger HAD` |
| `☨ Leopard 2A4` | `Leopard 2A4` |
| `☨ ito. m/90-M` | `ItO 90M` |
| `☨☢ IDS-Tornado` | `IDS-Tornado` |
| `☢ Su-7BKL` | `Su-7BKL` |
| `T-55AMD` / `T-55AMD-1` | `T-55AMD-1`（若標題焦點用 `T-55AMD` 亦可與 Medal 一致） |
| `Ob. 435` | `Object 435` |
| `ZSU-23-4V` / `ZSU-23-4M4` | 依遊戲載具列實際顯示（`ZSU-23-4V` / `ZSU-23-4M4`） |
| `BTR-82AT` | `BTR-82AT` |
| `BMP-2D` | `BMP-2D` |
| `Yak-130` | `Yak-130` |
| `Mi-28NM` / `Mi-28N` | `Mi-28NM` / `Mi-28N` |
| `BMPT` / `BMPT-72` | 依遊戲內載具名（`BMPT` / `BMPT-72`） |
| `F-16A-15` / `F-16A-15 ADF` | `F-16A` / `F-16A ADF` |
| `Tigre HAD/F B1` | `EC-665 Tiger HAD` |
| `IL-28A` | `IL-28` |

---

## 5. 常見 War Thunder 核彈機 (Nuke Carriers by BR/Nation)

- **US (11.3+)**: `F-16A ADF` / `F-111A`
- **USSR (11.3+)**: `MiG-29SMT` / `Su-24M`；**USSR (8.0–10.7)**: `IL-28`（降權／8.0–8.7）、`Su-7BKL`（9.0–9.3）、`Su-17M4`（9.7–10.0 壯丁場，務必以實機計分板或出生畫面確認！）
- **FR / SWE / GER / IT (10.7+)**: `IDS-Tornado` / `Jaguar A` / `F-16A ADF`（依實際出生畫面與計分板確認！）

---

## 6. IFN1 Langmod 地圖名稱轉標準英文地圖名對照

若 War Thunder 安裝了 `IFN1 Langmod`（自訂地名模組），計分板與出生畫面會顯示真實地理名稱；YouTube 標題必須統一還原為**War Thunder 官方標準英文地圖名**（與頻道既有數百部影片一致）：

| 遊戲內顯示 (`IFN1_13_maps.csv`) | WT 官方標準地圖名（用於 YT 標題） |
| :--- | :--- |
| `Ennedi Plateau, Republic of Chad` | `Red Desert` |
| `Nagurskoye, Arkhangyel'skaya Oblast', SSSR` / `Arctic, Polar Base` | `Arctic` |
| `Aral tenizi, Kazakhstan` | `Aral Sea` |
| `Zaandam, Nederland` | `North Holland` |
| `Tkvarcheli, Tkvarcheli District, Republic of Abkhazia` | `Abandoned Town` |
| `Eŋilçek, Ak-Suu, Kyrgyzstan` | `Golden Quarry` |

---

## 7. 頻道封面與雙語標準（Style B + 方案 B，2026-12-23 起啟用）

- **縮圖風格 (`Style B · Malzi Impact`)**：
  - 使用 `scripts/generate_yt_cover_style_b.py` 產生 `1280×720` JPG（`< 2 MB`）、純英文文字。
  - 強制裁掉黑邊與遊戲 HUD（小地圖、雷達、彈藥列、左上飛行數值、右下浮水印）。
  - 字體：`Impact` 主標（純白第一行 + 點綴色第二行）＋ `Bahnschrift` DIN 窄體副標，搭配柔和多層高斯陰影與左側暗角（**禁用紅底膠囊與粗黑實心描邊**）。
  - 點綴色：**`gold` (`#FFC448`)** 用於核彈／起核場；**`red` (`#FF5642`)** 用於一般高殺場。
  - 文字鎖定左側區域，避開 YouTube 右下角時長標籤。
- **多語言配置（方案 B）**：
  - 影片預設 `影片語言` 與 `影片標題和說明的語言` 皆設為 **`英文`**，預設顯示英文標題／英文 1 行導語＋原時間軸／DC／配備說明。
  - 透過 Studio `/translations` 新增 **`中文（台灣）`** 翻譯列並發布原繁中標題與說明（保留頻道既有繁中歸檔習慣）。
  - 上傳完成後執行 `scripts/apply_yt_cover_and_lang.py` 一次套用縮圖與雙語翻譯並重載核驗。


