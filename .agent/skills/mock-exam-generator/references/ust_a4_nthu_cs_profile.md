# 116 台聯大 A4（清大資工）考情藍圖與 90+ 頂標命題參考手冊

> 本參考檔濃縮自台灣聯合大學系統 **109、111、112、113、114、115** 近 6 屆實際筆試試題分析（完整報告見 `./Reference/Transfer/台聯大考古題/116_台聯大A4_清大資工_近六年考情評估與個人診斷報告.md`）。每當使用者要求生成台聯大轉學考題目時，AI 必須優先依本手冊校準題型、難度與陷阱設計。

---

## 一、目標校系基準線：清大資工（代碼 `405`）

- **加權計分**：微積分 $\times 2$ ＋ 計算機概論 $\times 2$ ＋ 英文 $\times 1$（滿分 500）
- **歷屆正取最低門檻**：112 年 `454`｜113 年 `380`｜114 年 `338`｜115 年 `442`（備取 `416`）
- **考生基準與 116 目標**：
  - 115 實考：`微積分 84 / 計概 80 / 英文 80`（加權 `408`）
  - 116 穩錄目標：`微積分 92–96 / 計概 90–95 / 英文 90–94`（加權 `454–476`）
- **核心特質與出題對策**：
  - 考生底子已在 80+ 水準，但**記憶力偏弱、半年未練習易遺忘細節**，且高壓下容易出現「符號/上下限抄錯」、「看漏指標欄位」、「名詞正反顛倒」。
  - **禁止浪費題數在純送分基礎題**；每份卷必須兼顧 **高鑑別陷阱（90+ NTHU-CS Tier）** 與 **20%–30% 舊考點間隔複習回馬槍 (`isSpacedRecall: true`)**。

---

## 二、微積分 (A3/A4/A6) 命題規範

### 1. 標準卷型（對齊 114–115 新常態）
- **時間**：80 分鐘｜**滿分**：100 分
- **甲、填充題**：10 題 $\times$ 8 分 ＝ 80 分（**零部分給分，嚴苛檢驗定義域、端點開閉區間、正負號與「所有解」複數要求**）
- **乙、計算／證明題**：2 題 $\times$ 10 分 ＝ 20 分（需完整推導過程）

### 2. 高頻必考章節權重與陷阱設計

| 優先級 | 章節模組 | 建議配比 | 台聯大經典母題與必設陷阱 |
| :---: | :--- | :---: | :--- |
| 🔴 P0 | 多重積分（換序 / 極・球座標 / Jacobian） | 20–25% | 換序畫圖找上下限；線性代換 $u=x+y, v=x-y$（故意設計非對稱邊界防止抄錯）；球座標 $\rho^2 \sin\phi$ 漏乘 |
| 🔴 P0 | 多變數極值（臨界點 / 有界閉區間 / Lagrange） | 20–25% | 閉半圓盤／圓盤求絕對極值（必設內部臨界點為極小值）；Lagrange 多組對稱解漏寫符號 |
| 🔴 P0 | 數列與無窮級數 | 10–15% | 冪級數收斂區間（必考左閉右開或左開右閉端點檢驗）；絕對/條件收斂判定；$\ln(1\pm x)$、$e^x$ 展開 |
| 🔴 P0 | 極限與連續 | 10% | $1^\infty$ 型、二項式近似 $(x^k + a x^{k-1}+\dots)^{1/k} - x$、多變數極限路徑測試 |
| 🔴 P0 | FTC 變上限 / 隱微 / 反函數微 / 連鎖律 | 15% | 雙層變上限積分；限定 $x>0$ 單一解防多寫 $\pm$ 號；隱微分代入點 |
| 🟡 P1 | 積分技巧與瑕積分 | 10% | 拆開雙邊極限防 Cauchy 主值誤用；$\tan^{-1}x$ 分部積分；有理函數代換 |
| 🟡 P1 | 弧長 / 旋轉體積・曲面 / 向量微積分 (Green/Stokes/Div) | 10–15% | **115 未考、116 高機率反彈！** 旋轉曲面 $2\pi y ds$、方向導數單位向量化、Green's Theorem 轉面積分 |

---

## 三、計算機概論 (A4) 命題規範

### 1. 標準卷型（兼顧 115 經典 20 題與 113–114 深水 25 題）
- **時間**：80 分鐘｜**滿分**：100 分｜**單選 5 選 1 (A–E)，答錯不倒扣**
- **標準模擬卷**：20 題 $\times$ 5 分 或 25 題 $\times$ 4 分（建議 70% 核心八大模組 ＋ 30% 113–114 深水實務題）

### 2. 八大核心模組與必殺防遺忘陷阱

| 模組 | 配比 | 必考核心與「專治遺忘」高危陷阱 |
| :--- | :---: | :--- |
| 1. 資料表示與邏輯 | 10–15% | IEEE 754 單精度（含隱藏 1、Exponent 全 1 的 Inf vs NaN）；2's complement 溢位（同號相加異號）；布林化簡；RCL 位元旋轉 |
| 2. 計組與記憶體階層 | 15% | Byte-addressable Address bits；Cache Hit/Miss（含 2D Array Row/Column-major）；Tag/Index/Offset 計算；Single-level Page Table Size；MMIO |
| 3. 作業系統 (OS) | 15% | Process 狀態轉移（I/O 完成 → Ready，Timer interrupt → Ready）；Deadlock 四必要條件對應破壞法；Banker's Algorithm Safe Sequence；`fork()` 進程總數；RMS CPU 利用率 |
| 4. C / C++ 程式追蹤 | 15–20% | 指標算術與陣列傳參；`static` 遞迴累加；`volatile`；C++ 建構/複製/解構順序；**無 `virtual` 靜態綁定 vs 有 `virtual` 動態綁定**；`const T&` 重載；`std::move` 破壞 RVO |
| 5. 資料結構 (DS) | 15% | **Linked List 插入語法陷阱 (`newNode->next = p->next` vs `newNode = p->next`)**；**BST 刪除 Inorder Successor（右子樹最小）vs Predecessor（左子樹最大）**；Hash Linear Probing；Heap 陣列父子索引與 $O(n)$ BuildHeap；Tree Traversal 還原 |
| 6. 演算法與複雜度 | 10% | **P vs NP（反覆抽考！NP = Nondeterministic Polynomial，非 Non-polynomial；$P \subseteq NP$）**；Master Theorem 含 $T(n)=2T(n/2)+n\log n \implies \Theta(n\log^2 n)$；Almost-sorted 選 Insertion Sort；圖論演算法（Prim/Kruskal/Dijkstra/Bellman-Ford/Floyd-Warshall）用途與複雜度 |
| 7. 網路與資訊安全 | 15% | **NAT 內外網 Source/Dest IP:Port 轉換**；**Ethernet Preamble 時鐘同步**；802.11 CSMA/CA（無 CD）；CIDR/Subnetting 可用主機數與 IPv6 淘汰 NAT/ARP；TCP 3-way Handshake Flags (`SYN+ACK`) 與 UDP 場景；**Hybrid Encryption（對稱加密資料 + 收件者公鑰加密 Session Key）**、Digital Signature（不提供機密性）、MAC |
| 8. 資料庫與軟工 | 5–10% | SQL `GROUP BY` + `HAVING` + `ORDER BY` 追蹤；B-Tree Index 範圍查詢最佳化；Interpreter/Compiler 階段；Design Pattern (Factory Method) |

---

## 四、英文 (A1–A4) 命題規範與盲區打擊手冊

### 1. 標準卷型（對齊 114–115 雙模式）
- **時間**：70–80 分鐘｜**滿分**：100 分｜**50 題單選 $\times$ 2 分，答錯不倒扣**
- **115 主流學術型**：Part I 學術字彙 (18–20 題) + 核心文法 (10–12 題) + Part II 學術閱讀 3 篇 (20 題)
- **114 多元防禦型**：混入 Cloze (10 題)、篇章結構 Logical Flow (5 題)、句意替換 (5 題)
- **微單元專攻卷 (`micro_drill`)**：針對考生最痛的「學術單字失分（佔總失分 70%）」，可獨立出 **15–20 題純學術字彙＋易混文法高強度快刷卷**（15 分鐘）。

### 2. 考生專屬提分打擊點（80 → 92+）
1. **GRE / TOEFL 高頻學術核心字彙（第一優先）**：
   - 正負態度反義配對：`mitigate / alleviate` vs `exacerbate / aggravate`、`impervious` vs `susceptible / vulnerable`、`ambiguous / obscure` vs `lucid / unequivocal / coherent`、`bolster / stimulate` vs `erode / impede / stifle`、`prudent` vs `reckless / arbitrary`。
   - 學術研究必考詞：`empirical`、`representative`、`negligible`、`methodological`、`conflate`、`dissemination`、`anomaly`、`paradigm`、`mutually exclusive`。
   - 形近/音近易混字：`compelling` vs `competing`、`impose / expose / dispose / compose`、`perpetuate` vs `preserve`、`contend` vs `content`。
2. **10 大必考核心文法句型（零失誤檢核）**：
   - 意志/必要子句假設語氣（**必考！**）：`require / suggest / insist / recommend / demand that + S + (should) V原` 與 **`It is essential / imperative / vital / crucial that + S + (should) V原`**（115 剛在此失分！）。
   - 假設語氣倒裝：`Had + S + p.p., S + would have p.p.` / `Were + S + to V` / `Should + S + V`。
   - 否定副詞置首倒裝：`Only after ... was the manuscript accepted`、`Not only ...`、`Seldom / Rarely ...`。
   - 主詞動詞一致：`A, together with / along with / as well as B, + V(依 A)`；學術名詞單複數（`data were`, `phenomena are`, `criteria are`）與**前後過去時態一致**（`before conclusions were drawn`）。
   - 分詞構句與非限定關係子句（`, making it difficult to...`）。
