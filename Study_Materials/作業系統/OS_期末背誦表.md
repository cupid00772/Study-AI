# OS 期末背誦表 (Operating Systems Final Exam Active Recall Sheet)

> 📚 **課程名稱**：作業系統 (Operating Systems) — 陳以錚 教授 (NCU IM, Silberschatz 恐龍書體系)  
> 🗓️ **考試時間**：**2026-12-24 (四) 09:10**（志希館 I-204）  
> 🎯 **期末考範圍**：**Ch6 (主記憶體管理)、Ch7 (虛擬記憶體管理)、Ch8 (大量儲存與 RAID)**（共 **54 題**）  
> 💡 **互動模式**：建議於 Task Commander 或瀏覽器開啟互動網頁：[OS_期末背誦表.html](./OS_期末背誦表.html)  

---

## 📌 使用方法與考前衝刺策略

1. **核心原則**：只收錄「考場必考公式、申論流程、PPT 原題數值與最易扣分邊界條件」。
2. **優先級刷題法**：**第一優先 (P1) 21 題**為最高頻計算與申論核心，未熟練前勿跳題。
3. **主動回想 (Active Recall)**：所有答案預設摺疊於 `<details>` 中，務必先默寫再展開核對。
4. **勘誤校註**：`Q21` 已註記 `OS-ch08.ppt Slide 21` 原版圖註 208 與實際算式 `53 + 183 = 236` 之差異，並修正了舊教材練習題解答中兩處選項筆誤（Ch6 2-Q2 應為 D、Ch6 4-Q2 應為 B）。

---

## 📑 目錄導覽 (Table of Contents)

### ⚡ 快速跳轉分區

- [🔥 第一優先：必考計算公式、申論流程與高危陷阱 (Q1 ~ Q21)](#第一優先必考計算公式申論流程與高危陷阱)
- [⭐ 第二優先：簡答定義、硬體機制與核心架構對比 (Q22 ~ Q40)](#第二優先簡答定義硬體機制與核心架構對比)
- [💡 第三優先：講義補充細節、實務權衡與是非題常客 (Q41 ~ Q54)](#第三優先講義補充細節實務權衡與是非題常客)

### 📋 全 54 題總覽索引表

| 題號 | 優先級 | 章節 | 核心問題 / 考點摘要 | 講義出處 (Slide) |
|:---:|:---:|:---:|:---|:---|
| [Q1](#q1) | P1 | Ch6 | 位址綁定 (Address Binding) 三階段與生成代碼差異？MMU 動態重定... | OS-ch06.ppt Slide 5~11 |
| [Q2](#q2) | P1 | Ch6 | 內部碎裂 vs. 外部碎裂的定義、發生場合與解決方法？什麼是 First-fit 的... | OS-ch06.ppt Slide 21~23, 37 |
| [Q3](#q3) | P1 | Ch6 | 分段機制 (Segmentation) 的二維位址結構、分段表轉換步驟與硬體暫存器 ... | OS-ch06.ppt Slide 24~30 |
| [Q4](#q4) | P1 | Ch6 | 分頁機制 (Paging) 位址切割公式、十六進位快速拆解與「內部碎裂」必考計算？ | OS-ch06.ppt Slide 31~37 |
| [Q5](#q5) | P1 | Ch6 | TLB 有效存取時間 (EAT) 公式？單層 vs. k 層多級分頁表在 TLB H... | OS-ch06.ppt Slide 39~43 |
| [Q6](#q6) | P1 | Ch6 | 分頁表三大進階結構比較：階層式分頁 (Hierarchical)、雜湊分頁 (Has... | OS-ch06.ppt Slide 48~58 |
| [Q7](#q7) | P1 | Ch7 | 需求分頁 (Demand Paging) 中「Page Fault 處理 6 大步驟... | OS-ch07.ppt Slide 11~15 |
| [Q8](#q8) | P1 | Ch7 | Demand Paging 有效存取時間 (EAT) 公式？計算時必防的「單位換算陷... | OS-ch07.ppt Slide 16~18 |
| [Q9](#q9) | P1 | Ch7 | 寫入時複製 (Copy-on-Write, COW) 如何優化 fork()？與傳統... | OS-ch07.ppt Slide 20~22 |
| [Q10](#q10) | P1 | Ch7 | 什麼是 Belady 異常 (Belady's Anomaly)？哪種演算法會發生？... | OS-ch07.ppt Slide 29~37 |
| [Q11](#q11) | P1 | Ch7 | 二次機會時鐘演算法 (Clock / Second-Chance) 如何逼近 LRU... | OS-ch07.ppt Slide 38~40 |
| [Q12](#q12) | P1 | Ch7 | 系統抖動 (Thrashing) 的定義、惡性循環連鎖機制與 OS 正確緊急處置方式？ | OS-ch07.ppt Slide 47~50 |
| [Q13](#q13) | P1 | Ch7 | 工作集模型 (Working-Set Model) 參數 Δ、需求總量 D 與防抖動... | OS-ch07.ppt Slide 51~55 |
| [Q14](#q14) | P1 | Ch7 | 核心記憶體配置：Buddy System vs. Slab Allocator 差異... | OS-ch07.ppt Slide 56~60 |
| [Q15](#q15) | P1 | Ch8 | 磁碟存取時間組成公式與「平均旋轉延遲 (Average Rotational Lat... | OS-ch08.ppt Slide 3~6 |
| [Q16](#q16) | P1 | Ch8 | 六大磁碟排程演算法總整理：FCFS、SSTF、SCAN、C-SCAN、LOOK、C-... | OS-ch08.ppt Slide 16~27 |
| [Q17](#q17) | P1 | Ch8 | RAID 0、1、4、5、6 全比較表：最小硬碟數、空間利用率、容錯顆數與 RAID... | OS-ch08.ppt Slide 28~30 |
| [Q18](#q18) | P1 | Ch8 | 【必考機率證明】RAID 0+1 (RAID 01) vs. RAID 1+0 (R... | OS-ch08.ppt Slide 29, 31 |
| [Q19](#q19) | P1 | Ch8 | 鏡像磁碟 (RAID 1) 的「平均資料遺失時間 (MTTDL)」公式與 Slide... | OS-ch08.ppt Slide 28 |
| [Q20](#q20) | P1 | Ch7 | 【程式結構大陷阱】二維陣列 Int[128,128] data 每列占 1 頁時，先... | OS-ch07.ppt Slide 64 |
| [Q21](#q21) | P1 | Ch8 | 磁碟排程手算演練：0~199 磁柱，磁頭在 53，佇列 {98, 183, 37, ... | OS-ch08.ppt Slide 17~26 |
| [Q22](#q22) | P2 | Ch6 | 動態載入 (Dynamic Loading) vs. 動態連結 (Dynamic L... | OS-ch06.ppt Slide 12 |
| [Q23](#q23) | P2 | Ch6 | Swapping 與 Context Switch 效能開銷 (Slide 16 數... | OS-ch06.ppt Slide 13~16 |
| [Q24](#q24) | P2 | Ch6 | First-fit、Best-fit、Worst-fit 三種動態分割配置策略的規則... | OS-ch06.ppt Slide 21 |
| [Q25](#q25) | P2 | Ch6 | TLB 中的 ASID (Address-Space Identifier) 有什麼... | OS-ch06.ppt Slide 41 |
| [Q26](#q26) | P2 | Ch6 | 分頁系統中的「共享頁面 (Shared Pages)」成立條件？什麼是 Reentr... | OS-ch06.ppt Slide 46~47 |
| [Q27](#q27) | P2 | Ch6 | 64 位元架構為什麼極少單純使用階層式分頁？分頁大小 (Page Size) 增大與... | OS-ch06.ppt Slide 37, 53~54 & OS-ch07.ppt Slide 62 |
| [Q28](#q28) | P2 | Ch7 | 虛擬記憶體 (Virtual Memory) 相較傳統全載入模式的三大核心優勢？純需... | OS-ch07.ppt Slide 3~5, 14 |
| [Q29](#q29) | P2 | Ch7 | Page Replacement (頁面替換) 的 Modify / Dirty B... | OS-ch07.ppt Slide 26~27 |
| [Q30](#q30) | P2 | Ch7 | 分框配置策略：Equal vs. Proportional vs. Priority... | OS-ch07.ppt Slide 43~46 |
| [Q31](#q31) | P2 | Ch7 | TLB Reach 的公式是什麼？如何增大 TLB Reach（兩種方法與副作用）？ | OS-ch07.ppt Slide 63 |
| [Q32](#q32) | P2 | Ch7 | 什麼是 Prepaging (預先分頁)？划算的成本條件公式？什麼是 I/O Int... | OS-ch07.ppt Slide 61, 65 |
| [Q33](#q33) | P2 | Ch7 | 計數型替換演算法 LFU vs. MFU 定義？Page-Buffering Alg... | OS-ch07.ppt Slide 41~42 |
| [Q34](#q34) | P2 | Ch8 | 磁碟幾何四大名詞 (Platter, Track, Sector, Cylinder... | OS-ch08.ppt Slide 4~5, 10 |
| [Q35](#q35) | P2 | Ch8 | 固態硬碟 (SSD) 與傳統機械硬碟 (HDD) 在物理機制、抹寫單位與排程需求上的... | OS-ch08.ppt Slide 8 |
| [Q36](#q36) | P2 | Ch8 | 三大儲存連接架構比較：Host-Attached (DAS / SCSI / FC)... | OS-ch08.ppt Slide 11~15 |
| [Q37](#q37) | P2 | Ch8 | 磁碟初始化三階段（Low-level Format / Partition / Lo... | OS-ch08.ppt Slide 10 |
| [Q38](#q38) | P2 | Ch8 | 壞軌處理兩大技術（Sector Sparing vs. Sector Slippin... | OS-ch08.ppt Slide 10 |
| [Q39](#q39) | P2 | Ch8 | Stable-Storage (穩定儲存體) 實作原理：磁碟寫入的 3 種可能結果與... | OS-ch08.ppt Slide 36~37 |
| [Q40](#q40) | P2 | Ch6 | 什麼是 Logical Address vs. Physical Address？何... | OS-ch06.ppt Slide 9 |
| [Q41](#q41) | P3 | Ch6 | MS-DOS 在 Intel 80x86 上用幾個重定位暫存器？Solaris 支援... | OS-ch06.ppt Slide 10, 37 |
| [Q42](#q42) | P3 | Ch6 | 一般 TLB 的大小範圍通常多大？為何某些 TLB 項目會被設為「Wired Dow... | OS-ch06.ppt Slide 41 |
| [Q43](#q43) | P3 | Ch6 | 分頁表存放在哪裡？PTBR 與 PTLR 各記錄什麼？Valid-Invalid B... | OS-ch06.ppt Slide 39, 44~45 |
| [Q44](#q44) | P3 | Ch6 | 為什麼「64-bit 分頁表」若用 3 層或 4 層仍不夠理想？Clustered ... | OS-ch06.ppt Slide 53~55 |
| [Q45](#q45) | P3 | Ch6 | Pure Segmentation vs. Pure Paging 的 4 維度速查... | OS-ch06.ppt Slide 24~38 |
| [Q46](#q46) | P3 | Ch7 | 指令重啟難題 (Instruction Restart) 為何會發生於 Block ... | OS-ch07.ppt Slide 15~16 |
| [Q47](#q47) | P3 | Ch7 | Working Set 近似追蹤法 (Slide 53)：間隔計時器 + Refer... | OS-ch07.ppt Slide 53 |
| [Q48](#q48) | P3 | Ch7 | Slab Allocator 中 Slab 的三種狀態為何？配置新物件時優先從哪個狀... | OS-ch07.ppt Slide 59~60 |
| [Q49](#q49) | P3 | Ch7 | Zero-Fill-on-Demand (ZFOD) 與 Demand Paging... | OS-ch07.ppt Slide 19 |
| [Q50](#q50) | P3 | Ch8 | 磁帶 (Magnetic Tape) 的隨機存取速度與現代主要用途？ | OS-ch08.ppt Slide 9 |
| [Q51](#q51) | P3 | Ch8 | 什麼是「磁碟頻寬 (Disk Bandwidth)」？為何排程演算法通常寫成 OS ... | OS-ch08.ppt Slide 16, 27 |
| [Q52](#q52) | P3 | Ch8 | RAID 三大附加企業功能：Snapshot (快照)、Replication (異... | OS-ch08.ppt Slide 32 |
| [Q53](#q53) | P3 | Ch8 | RAID 本身「無法」偵測或防止什麼問題？Solaris ZFS 的兩大突破性設計？ | OS-ch08.ppt Slide 33~35 |
| [Q54](#q54) | P3 | Ch8 | Head Crash (磁頭撞擊) 定義？為何磁碟的 OS 排程未必完全主宰實際讀寫... | OS-ch08.ppt Slide 3, 27 |

---

## 第一優先：必考計算公式、申論流程與高危陷阱
> 配分最高、手寫流程題、必背公式與常見計算失分陷阱

<a id="q1"></a>
### Q1. [Ch6] 位址綁定 (Address Binding) 三階段與生成代碼差異？MMU 動態重定位公式與 Limit 暫存器越界邊界陷阱？
> 📍 **講義出處**：OS-ch06.ppt Slide 5~11 [Hardware Address Protection, Address Binding & MMU]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

**【位址綁定三階段 (Slide 6~8)】**

- **Compile Time (編譯時期)**：已知確切位置 → 產生**絕對代碼 (Absolute Code)**；位置變動必須**重新編譯**。

- **Load Time (載入時期)**：編譯時未知位置 → 產生**可重定位代碼 (Relocatable Code)**；位置變動只需**重新載入**（執行中不可搬移）。

- **Execution / Run Time (執行時期)**：允許執行中動態搬移（Swapping / Paging）→ **必須仰賴硬體 MMU 支援！**

**【MMU 位址轉換與硬體保護 (Slide 5, 10~11)】**

- 轉換公式：**`Physical Address = Logical Address + Relocation (Base) Register`**

- ⚠️ **Limit Register 邊界陷阱**：合法邏輯位址必須嚴格滿足 **`0 ≤ addr < Limit`**！若 `addr == Limit`（例如 Limit = `0x4000` 卻存取 `0x4000`），硬體立即觸發 **Addressing Error Trap**！

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q2"></a>
### Q2. [Ch6] 內部碎裂 vs. 外部碎裂的定義、發生場合與解決方法？什麼是 First-fit 的 50% 規則？
> 📍 **講義出處**：OS-ch06.ppt Slide 21~23, 37 [Contiguous Allocation, Fragmentation & Paging]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

- **外部碎裂 (External Fragmentation)**：總剩餘空閒記憶體足夠，但**分散不連續**無法配置。

*發生場合*：連續記憶體配置、純分段 (Segmentation)。

*解決方法*：**壓實 (Compaction)**（需 Execution-time dynamic binding，I/O 搬移成本極高）、或改採**分頁 (Paging)** 徹底消除。

- **內部碎裂 (Internal Fragmentation)**：配置單位大於實際需求，多出來的區塊在**配置內部閒置浪費**。

*發生場合*：固定分割、**分頁最後一頁**（最差 `1 frame − 1 B`，平均 **`½ frame`**）、Buddy System。

- **50% 規則 (Fifty-Percent Rule)**：First-fit 配置 `N` 個區塊時，統計上約有 `0.5N` 個區塊因外部碎裂損失 → **約 1/3 記憶體無法利用**！

**【實戰比較】**：模擬顯示 **First-fit** 與 **Best-fit** 在速度與利用率上皆優於 **Worst-fit**；Best-fit 會留下極多難以再利用的微小孔洞。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q3"></a>
### Q3. [Ch6] 分段機制 (Segmentation) 的二維位址結構、分段表轉換步驟與硬體暫存器 (STBR / STLR)？
> 📍 **講義出處**：OS-ch06.ppt Slide 24~30 [Segmentation Architecture & Hardware]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

- **核心概念**：符合**程式設計師視角 (User's View)**，依邏輯模組（main、函式、stack、heap、symbol table）劃分可變長度區段。

- **邏輯位址格式**：二維 **`<s, d>`**（Segment Number `s` + Offset `d`）。

- **分段表欄位**：每項含 `Base`（實體起始位址）與 `Limit`（該段長度），可附 Valid bit 與 R/W/X 保護位元。

- **硬體檢查與轉換步驟**：

  - 先檢查 `s < STLR`（Segment-Table Length Register），否則越界 Trap。

  - 由 `STBR + s` 查得該段 `(Base, Limit)`。

  - 檢查 **`0 ≤ d < Limit`**（⚠️ 不可寫 `≤`！）。

  - 合法則輸出 **`Physical Address = Base + d`**；非法則觸發 **Trap: Addressing Error**。

- **碎裂特性**：**無內部碎裂**，但因區段長度可變 → **存在外部碎裂**！

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q4"></a>
### Q4. [Ch6] 分頁機制 (Paging) 位址切割公式、十六進位快速拆解與「內部碎裂」必考計算？
> 📍 **講義出處**：OS-ch06.ppt Slide 31~37 [Paging Address Translation & Internal Fragmentation]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

**【位址切割公式】**

設邏輯位址空間為 `2^m` bytes，分頁大小（= 分框 Frame 大小）為 `2^n` bytes：

- **頁內偏移量 `d`**：佔低位 **`n bits`**（原封不動接在實體位址低位）。

- **頁號 `p`**：佔高位 **`m − n bits`** → 查分頁表換得框號 `f` → `Physical = (f × 2^n) + d`。

- **16 進位速解法**：1 個 hex 字元 = 4 bits。例：4 KB = `2¹²` → `d` 佔末 **3 碼**！`0x00021A3C` → **`p = 0x00021`, `d = 0xA3C`**。

**【Slide 37 內部碎裂必考計算】**

若 Page size = `2,048 B`，Process size = `72,766 B`：

`72,766 ÷ 2,048 = 35` 頁餘 `1,086 B` → 需配置 36 頁 → 內部碎裂 = **`2,048 − 1,086 = 962 B`**！

*碎裂特性*：**徹底消除外部碎裂**，僅最後一頁存在內部碎裂（平均 `½ page size`）。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q5"></a>
### Q5. [Ch6] TLB 有效存取時間 (EAT) 公式？單層 vs. k 層多級分頁表在 TLB Hit / Miss 時各存取主記憶體幾次？
> 📍 **講義出處**：OS-ch06.ppt Slide 39~43 [TLB & Effective Access Time]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

設 TLB 搜尋時間為 `ε`，主記憶體存取時間為 `t_m`，TLB 命中率為 `α`：

> **單層分頁表：EAT = α (ε + t_m) + (1 − α) (ε + 2·t_m)**

**【Slide 43 經典數值驗算（`ε = 20 ns, t_m = 100 ns`）】**

- 命中 `α = 80%` → `0.80×120 + 0.20×220 = 96 + 44 = 140 ns`。

- 命中 `α = 99%` → `0.99×120 + 0.01×220 = 118.8 + 2.2 = 121 ns`。

**【推廣至 `k` 級多層分頁表（高頻陷阱）】**

- **TLB Hit**：只需存取主記憶體 **1 次**（直接讀資料）→ `ε + t_m`。

- **TLB Miss**：需查 `k` 級分頁表 ＋ 讀實際資料 = **`k + 1` 次**記憶體存取！→ `ε + (k + 1)·t_m`。

*例*：3 級分頁、`t_m = 80 ns, ε = 0, α = 95%` → `0.95×80 + 0.05×(4×80) = 76 + 16 = 92 ns`！

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q6"></a>
### Q6. [Ch6] 分頁表三大進階結構比較：階層式分頁 (Hierarchical)、雜湊分頁 (Hashed) 與倒置分頁表 (Inverted Page Table)？
> 📍 **講義出處**：OS-ch06.ppt Slide 48~58 [Structure of the Page Table]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

- **階層式分頁 (Hierarchical / Multi-level Paging)**：

  - 將分頁表本身再分頁（`[p₁ | p₂ | d]`），未使用的虛擬空間無須配置內層表。

  - *經典計算（32-bit, 4 KB page, 4 B PTE）*：每 Frame 可存 `4KB/4B = 2¹⁰` 項 → `p₁(10) | p₂(10) | d(12)`。

  - *Slide 51（32-bit, 1 KB page, 4 B PTE）*：`p₁(12) | p₂(10) | d(10)`（Forward-mapped）。

  - *缺點*：64-bit 系統層數太多（5~7 層），TLB Miss 記憶體存取次數過高。

- **雜湊分頁表 (Hashed Page Table)**：適用 `>32-bit` 稀疏空間；節點含 `(虛擬頁號 p, 框號 f, next 指標)`；變體為**叢集分頁表 (Clustered)**。

- **倒置分頁表 (Inverted Page Table, IPT)**：

  - **全系統全域只有 1 張表**，以**「實體 Frame 編號」為索引**，項目存 `(PID, p)`。

  - *優點*：極致省 RAM（表大小僅正比於實體記憶體，不隨虛擬空間膨脹）。

  - *缺點*：查表慢（須靠 Hash + TLB 加速），且**極難實作 Shared Memory（共享記憶體）**！

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q7"></a>
### Q7. [Ch7] 需求分頁 (Demand Paging) 中「Page Fault 處理 6 大步驟」必考申論流程？Valid-Invalid Bit 在此章的兩種涵義？
> 📍 **講義出處**：OS-ch07.ppt Slide 11~15 [Valid-Invalid Bit & Steps in Handling a Page Fault]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

**【Valid-Invalid Bit 涵義 (Slide 11~12)】**

- `v (valid)`：合法頁面，且**目前已載入實體記憶體 (RAM) 中**。

- `i (invalid)`：兩種可能——(1) 非法位址（越界），**或** (2) 合法頁面但**目前仍在磁碟 Swap Space 尚未載入**。

**【Page Fault Service Routine 六大步驟 (Slide 15 必背！)】**

- CPU 存取標記為 `i` 的頁面 → MMU 觸發 **Page Fault Trap** 中斷給 OS。

- OS 查詢 PCB 內部表格，判定是否為合法存取：**非法 → 終止行程 (Segmentation Fault)**；合法但不在 RAM → 繼續處理。

- 尋找一個空閒實體分框（**Free Frame**）；若無空框則啟動**頁面替換 (Page Replacement)**。

- 發出磁碟 I/O 請求，將目標頁面從磁碟 **Swap Space 讀入該 Free Frame**（等待期間行程進入 Waiting 狀態）。

- 磁碟 I/O 完成中斷後，更新 PCB 與分頁表（填入新 Frame 編號，並將旗標改為 **`v`**）。

- **重新啟動 (Restart)** 剛才被中斷的那條 CPU 指令，繼續執行。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q8"></a>
### Q8. [Ch7] Demand Paging 有效存取時間 (EAT) 公式？計算時必防的「單位換算陷阱」與 Clean/Dirty 比例加權？
> 📍 **講義出處**：OS-ch07.ppt Slide 16~18 [Performance of Demand Paging]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

設主記憶體存取時間為 `t_m`，Page Fault 機率為 `p`（`0 ≤ p ≤ 1`），平均 Page Fault 處理時間為 `t_pf`：

> **EAT = (1 − p) × t_m + p × t_pf**

⚠️ **兩大高危計算陷阱**：

- **單位統一陷阱**：`t_m` 單位是**奈秒 (ns = 10⁻⁹ s)**，`t_pf` 單位是**毫秒 (ms = 10⁻³ s)**，兩者差了 **`10⁶` 倍**！務必全部統一換成 `ns` 再計算！

*例*：`t_m = 200 ns, t_pf = 8 ms = 8,000,000 ns`，要求效能降幅 ≤ 10%（`EAT ≤ 220 ns`）：

`200 + 7,999,800 p ≤ 220 → p ≤ 20 / 7,999,800 ≈ 2.5 × 10⁻⁶ (0.00025%)`。

- **Dirty / Clean 加權平均**：若被替換頁有 70% 未修改 (Clean, 5 ms)、30% 已修改 (Dirty, 10 ms) → `t_pf = 0.7×5 + 0.3×10 = 6.5 ms = 6,500,000 ns`（**未修改頁不必寫回磁碟**！）。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q9"></a>
### Q9. [Ch7] 寫入時複製 (Copy-on-Write, COW) 如何優化 fork()？與傳統 fork() 及 vfork() 的三大差異？
> 📍 **講義出處**：OS-ch07.ppt Slide 20~22 [Copy-on-Write]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

**【COW 運作機制 (Slide 20~22)】**

- 呼叫 `fork()` 時**不立即複製任何實體頁面**，只複製分頁表，讓父子行程共享相同 Frame 並全數標記為 **唯讀 + COW**。

- 只要雙方僅讀取 → 零複製開銷！

- 一旦任一方試圖**寫入 (Write)** 共享頁（主要是可寫的 **Data/Stack 段**）→ 觸發 Protection Trap → OS 配置新 Free Frame、複製該單一頁面、更新修改者的分頁表並改回 R/W，再繼續執行。

**【三者對比】**

- **傳統 `fork()`**：立即完整複製所有頁面（子行程緊接 `exec()` 時完全浪費）。

- **COW `fork()`**：延遲複製、父子可並行、安全且高效（現代 OS 標準）。

- **`vfork()`**：連分頁表都不複製，**父行程強制暫停 (Suspended)**，子行程直接共用父行程位址空間；若修改資料會毀損父行程（僅限立刻呼叫 `exec()` 或 `_exit()`）。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q10"></a>
### Q10. [Ch7] 什麼是 Belady 異常 (Belady's Anomaly)？哪種演算法會發生？為何 OPT 與 LRU (堆疊演算法) 絕不會發生？
> 📍 **講義出處**：OS-ch07.ppt Slide 29~37 [FIFO, Belady's Anomaly, OPT & LRU]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

- **Belady's Anomaly 定義**：給予行程**更多實體分框 (Frames)**，Page Fault 次數**反而增加**的反直覺異常現象！

- **會發生的演算法**：**FIFO**（經典序列 `1,2,3,4,1,2,5,1,2,3,4,5`：3 個框 → **9 次** fault；4 個框 → **10 次** fault！）。

- **絕不發生的演算法 — 堆疊演算法 (Stack Algorithms)**：**OPT** 與 **LRU**。

*數學保證*：配置 `n` 個 Frames 時留在記憶體內的頁面集合，**永遠是**配置 `n + 1` 個 Frames 頁面集合的**子集**（Inclusion Property），故增加 Frame 保證 Page Fault **不會增加（≤）**！

**【三者核心替換準則】**

- **FIFO**：淘汰最早進入記憶體者（簡單但差，有 Belady 異常）。

- **OPT**：淘汰**未來最久不被使用**者（理論最佳標竿，但無法預知未來）。

- **LRU**：淘汰**過去最久未被使用**者（效能極佳，但硬體計數器/堆疊開銷高）。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q11"></a>
### Q11. [Ch7] 二次機會時鐘演算法 (Clock / Second-Chance) 如何逼近 LRU？增強型二次機會 (r, m) 四大淘汰優先順序？
> 📍 **講義出處**：OS-ch07.ppt Slide 38~40 [Second-Chance & Enhanced Second-Chance Algorithm]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

**【Second-Chance / Clock 演算法 (Slide 38~39)】**

- 頁面排成環狀佇列，每頁維護 1 個 **Reference Bit (r)**，時鐘指針循環掃描：

  - 若 `r = 1`：給予二次機會 → **將 `r` 清為 `0`**，指針前進。

  - 若 `r = 0`：即為犧牲者（Victim）！替換新頁並設新頁 `r = 1`，指針前進一格。

- *若繞一整圈全為 1*：全部清成 0 後，退化淘汰起點頁（類似 FIFO）。

**【增強型二次機會 (Enhanced Second-Chance, Slide 40)】**

依序考量 **`(Reference Bit, Modify/Dirty Bit)`**，淘汰優先順序由**最佳（先淘汰）→ 最差**：

- **`(0, 0)`**：最近未用、未修改 → **最佳犧牲者**（不必寫回磁碟！）。

- **`(0, 1)`**：最近未用、已修改 → 需寫回磁碟。

- **`(1, 0)`**：最近剛用、未修改 → 很可能再被使用。

- **`(1, 1)`**：最近剛用、已修改 → 最差犧牲者（最晚淘汰）。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q12"></a>
### Q12. [Ch7] 系統抖動 (Thrashing) 的定義、惡性循環連鎖機制與 OS 正確緊急處置方式？
> 📍 **講義出處**：OS-ch07.ppt Slide 47~50 [Thrashing & Locality Model]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

**【定義】**：行程耗費在**換頁 I/O（Swapping pages in and out）**的時間遠多於真正執行指令的時間，系統吞吐量呈斷崖式暴跌。

**【惡性循環連鎖流程 (Slide 47)】**

- 行程分配到的 Frame 數 **＜ 當前 Working Set** → Page Fault 暴增。

- 大量行程阻塞排隊等待磁碟 I/O → **CPU 利用率急遽下滑**。

- CPU 排程器**誤判「系統負載太輕」** → **拉高多元程式規劃度**（放更多新行程進 RAM）。

- 實體 RAM 更擁擠，每個行程分到的 Frame 更少 → 全面陷入全面 Thrashing！

**【正確處置方式】**

**降低多元程式規劃度 (Decrease degree of multiprogramming)**——主動將部分行程 **Suspend / Swap out**，回收其 Frames 分配給剩餘行程；並搭配 **Local / Priority replacement** 防止抖動擴散！

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q13"></a>
### Q13. [Ch7] 工作集模型 (Working-Set Model) 參數 Δ、需求總量 D 與防抖動不等式？PFF (Page-Fault Frequency) 控制邏輯？
> 📍 **講義出處**：OS-ch07.ppt Slide 51~55 [Working-Set Model & PFF]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

**【工作集模型 (Working-Set Model, Slide 51~53)】**

- **`Δ` (Working-Set Window)**：最近 `Δ` 次記憶體參考次數的滑動視窗。

  - `Δ` 太小 → 無法涵蓋整個 locality；`Δ` 太大 → 混雜多個 localities；`Δ = ∞` → 整支程式。

- **`WSS_i`**：行程 `P_i` 在最近 `Δ` 次參考中的相異分頁個數。

- **總需求框數 `D = Σ WSS_i`**：若 **`D > m`（實體總框數）→ 必定發生 Thrashing！**OS 必須暫停或換出部分行程。

**【分頁錯誤頻率法 (PFF, Slide 54~55)】**

設定可接受的 Page Fault 率上界 (Upper bound) 與下界 (Lower bound)，搭配 Local replacement：

- Fault 率 **> 上界** → 行程缺 Frame → **增加分配 Frame**。

- Fault 率 **< 下界** → 行程 Frame 過剩 → **收回部分 Frame**。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q14"></a>
### Q14. [Ch7] 核心記憶體配置：Buddy System vs. Slab Allocator 差異？為何核心不能直接用一般使用者分頁配置？
> 📍 **講義出處**：OS-ch07.ppt Slide 56~60 [Allocating Kernel Memory: Buddy System & Slab]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

**【為何核心記憶體須獨立管理 (Slide 56)】**

- 硬體裝置進行 **DMA** 時常要求核心緩衝區**實體記憶體連續**。

- 核心頻繁配置極小資料結構（PCB、inode 等數十~數百 bytes），一般 4 KB 分頁會造成驚人內部碎裂。

**【Buddy System 夥伴系統 (Slide 57~58)】**

- **Power-of-2 配置器**：將請求**向上對齊 2 的次方**（例：請求 35 KB 配 64 KB、130 KB 配 256 KB，總內部碎裂 = 29 + 126 = **155 KB**！）。

- 優點：釋放時可快速與空閒夥伴**合併 (Coalesce)**；缺點：**內部碎裂大（最高近 50%）**。

**【Slab Allocator 平板配置器 (Slide 59~60)】**

- 每種核心資料結構建立專屬 **Cache** → 內含 1 或多個實體連續分頁構成的 **Slab** → 精確切出與該結構等大的 **Objects**（三狀態：Full / Partial / Empty）。

- 優點：**零（極小）內部碎裂**、預先初始化物件免重複配置開銷、分配極速。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q15"></a>
### Q15. [Ch8] 磁碟存取時間組成公式與「平均旋轉延遲 (Average Rotational Latency)」計算公式（含單位換算）？
> 📍 **講義出處**：OS-ch08.ppt Slide 3~6 [Magnetic Disk Performance]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

**【完整 I/O 存取時間四要素 (Slide 6)】**

> **Total I/O Time = Seek Time + Rotational Latency + Transfer Time + Controller Overhead**

- **Seek Time (尋道時間)**：磁臂移至目標磁柱（HDD 最主要延遲來源，約 3~12 ms）。

- **Rotational Latency (旋轉延遲)**：等待目標磁區轉到磁頭下方。轉速為 `R` RPM 時：

  - 轉一圈時間 `T_rev = 60 / R` 秒。

  - **平均旋轉延遲（轉半圈）= `30 / R` 秒 = `30,000 / R` ms**！

  - *速記常用值*：`7,200 RPM → 4.17 ms`；`10,000 RPM → 3.0 ms`；`15,000 RPM → 2.0 ms`。

- **Transfer Time (傳輸時間)**：`Data Size / Transfer Rate`（實務常遠小於尋道與旋轉延遲）。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q16"></a>
### Q16. [Ch8] 六大磁碟排程演算法總整理：FCFS、SSTF、SCAN、C-SCAN、LOOK、C-LOOK 折返點與飢餓差異？
> 📍 **講義出處**：OS-ch08.ppt Slide 16~27 [Disk Scheduling Algorithms]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

- **FCFS**：先到先服務 → 無飢餓，但磁臂亂甩、總距離極大（Slide 18 例：**640 磁柱**）。

- **SSTF**：挑距當前磁頭最近的請求 → 類似 SJF，平均距離短（Slide 19 例：**236 磁柱**），但**⚠️ 易引發遠端飢餓 (Starvation)**！

- **SCAN (電梯演算法)**：單向掃描服務至**實體端點（0 或 Max）**才掉頭折返 → 無飢餓，但剛掉頭區與遠端區等待不均。

- **C-SCAN (環形掃描)**：單向服務至端點後，**空車不服務直接拉回另一端起點（0）**再掃描 → 提供**最均勻的等待時間**。

- **LOOK / C-LOOK**：改良 SCAN / C-SCAN，**只需走到該方向「最後一個請求」即立刻折返**（不觸碰實體邊界 0 與 Max）→ 現代 OS 實務最優選擇！

⚠️ **考場計算提醒**：永遠看清題目給的「**目前磁頭方向**」與「**是否要求計算回程空跑距離**（教科書標準題 C-SCAN/C-LOOK **有計入**拉回距離！）」。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q17"></a>
### Q17. [Ch8] RAID 0、1、4、5、6 全比較表：最小硬碟數、空間利用率、容錯顆數與 RAID 4 的致命瓶頸？
> 📍 **講義出處**：OS-ch08.ppt Slide 28~30 [RAID Levels]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

- **RAID 0 (條帶化 Striping)**：最少 2 顆 ｜ 利用率 **100%** ｜ 容錯 **0 顆**（任壞 1 顆全毀，可靠度比單碟還差）。

- **RAID 1 (鏡像 Mirroring)**：最少 2 顆 ｜ 利用率 **50%** ｜ 容錯 1 顆（每對 2 顆中）｜ 成本最高但可靠度高。

- **RAID 4 (專用同位元碟)**：最少 3 顆 ｜ 利用率 `(N−1)/N` ｜ 容錯 1 顆 ｜ ⚠️ **致命弱點：單一 Parity 碟寫入瓶頸！**每次小寫入都得更新同一顆專用碟。

- **RAID 5 (分散式同位元檢查)**：最少 3 顆 ｜ 利用率 **`(N−1)/N`** ｜ 容錯 **1 顆** ｜ Parity 輪流分散於所有磁碟，徹底消除 RAID 4 瓶頸！

- **RAID 6 (P+Q 雙重同位元檢查)**：最少 4 顆 ｜ 利用率 **`(N−2)/N`** ｜ 容錯 **任意 2 顆同時損壞**！

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q18"></a>
### Q18. [Ch8] 【必考機率證明】RAID 0+1 (RAID 01) vs. RAID 1+0 (RAID 10) 的結構讀法與「隨機壞 2 顆存活率」對比？
> 📍 **講義出處**：OS-ch08.ppt Slide 29, 31 [RAID (0+1) and (1+0)]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

**【口訣：從左唸到右＝先做左邊、再做右邊】**

- **RAID 0+1 (Striped then Mirrored)**：先兩組做 RAID 0 條帶，再互為 RAID 1 鏡像。

- **RAID 1+0 / RAID 10 (Mirrored then Striped)**：先兩兩做 RAID 1 鏡像對，再做 RAID 0 條帶。

**【4 顆硬碟隨機壞 2 顆（共 C(4,2) = 6 種組合）存活機率計算】**

- **RAID 0+1**：設 G₁=(0,1), G₂=(2,3)。只要各壞 1 顆（4 種）兩組全殘毀 → 僅壞同一組（2 種）存活 → 存活率 = **`2/6 = 33.3%`**！

- **RAID 1+0**：設 M₁=(0,1), M₂=(2,3)。只有壞同一鏡像對（2 種）才毀滅 → 各壞 1 顆（4 種）完全存活 → 存活率 = **`4/6 = 66.7%`**！（可靠度是 RAID 01 的 **2 倍**！）。

*空間利用率*：兩者皆為 **50%**。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q19"></a>
### Q19. [Ch8] 鏡像磁碟 (RAID 1) 的「平均資料遺失時間 (MTTDL)」公式與 Slide 28 經典數值計算？
> 📍 **講義出處**：OS-ch08.ppt Slide 28 [RAID Structure: MTTF, MTTR & MTTDL]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

若兩顆獨立失效的鏡像磁碟，單碟平均失效時間為 `MTTF`，平均修復時間為 `MTTR`：

> **MTTDL = MTTF² / (2 × MTTR)**

**【Slide 28 講義原題驗算】**

單碟 `MTTF = 100,000` 小時，`MTTR = 10` 小時：

`MTTDL = (100,000)² / (2 × 10) = 10¹⁰ / 20 = 500 × 10⁶ 小時 ≈ 57,000 年！`

*關鍵洞察*：加入 **Hot Spare（熱備援碟）**可立即啟動重建、大幅縮短 `MTTR`，讓整體 `MTTDL` 成反比飆升！

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q20"></a>
### Q20. [Ch7] 【程式結構大陷阱】二維陣列 Int[128,128] data 每列占 1 頁時，先走 j 再走 i vs. 先走 i 再走 j 各觸發幾次 Page Fault？
> 📍 **講義出處**：OS-ch07.ppt Slide 64 [Other Issues – Program Structure]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

假設語言採**列優先 (Row-major)** 儲存（每一列剛好 1 頁，共 128 頁），且分配給行程的 Frame 遠少於 128：

- **Program 1（外層 `j`、內層 `i` → 跨列跳躍存取）**：

`data[0,0], data[1,0], data[2,0]...` 每次存取都跳換新的一頁 → 產生 **`128 × 128 = 16,384 次` Page Fault**！

- **Program 2（外層 `i`、內層 `j` → 循序同列存取）**：

`data[0,0], data[0,1], data[0,2]...` 整列寫完才換下一頁 → 僅產生 **`128 次` Page Fault**！（差距 **128 倍**！）。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q21"></a>
### Q21. [Ch8] 磁碟排程手算演練：0~199 磁柱，磁頭在 53，佇列 {98, 183, 37, 122, 14, 124, 65, 67}，SSTF / SCAN / C-LOOK 總移動距離？
> 📍 **講義出處**：OS-ch08.ppt Slide 17~26 [Disk Scheduling Worked Example]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

- **FCFS**：`53→98→183→37→122→14→124→65→67` = **640**。

- **SSTF**：`53→65→67→37→14→98→122→124→183` = 12+2+30+23+84+24+2+59 = **236**。

- **SCAN**：

  - 若**向左 (往 0)**：`53→37→14→0→65→67→98→122→124→183` = `(53−0) + (183−0) = 236`。

  - 若**向右 (往 199)**：`53→65→67→98→122→124→183→199→37→14` = `(199−53) + (199−14) = 331`。

- **C-LOOK（向右）**：`53→65→67→98→122→124→183 → (飛回14) → 37` = `(183−53) + (183−14) + (37−14) = 130+169+23 = 322`。

⚠️ *註*：OS-ch08 Slide 21 原版圖註誤印 208（Silberschatz 舊版筆誤，實際 53+183 = 236）；考場寫出完整路徑與分段減法最保險！

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

## 第二優先：簡答定義、硬體機制與核心架構對比
> 名詞定義、管理策略與 NAS/SAN/Stable-Storage 等架構重點

<a id="q22"></a>
### Q22. [Ch6] 動態載入 (Dynamic Loading) vs. 動態連結 (Dynamic Linking / Shared Libraries) 差異與優點？
> 📍 **講義出處**：OS-ch06.ppt Slide 12 [Dynamic Linking & Shared Libraries]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

- **動態載入 (Dynamic Loading)**：副程式只有在**被呼叫時 (when called)** 才載入記憶體；未使用的錯誤處理常式永不佔用 RAM，且**不需要 OS 特別支援**（由程式設計師設計）。

- **動態連結 (Dynamic Linking / DLL / .so)**：連結延遲至**執行時期**完成；透過一小段 **Stub** 定位系統函式庫，**多個行程可共用同一份函式庫實體**，大幅省記憶體與磁碟空間（需要 OS 協助共享保護）。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q23"></a>
### Q23. [Ch6] Swapping 與 Context Switch 效能開銷 (Slide 16 數值範例)？為何現代系統通常關閉完整 Swapping？
> 📍 **講義出處**：OS-ch06.ppt Slide 13~16 [Swapping & Context Switch Time]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

- **Swapping 概念**：暫時將整個行程移出記憶體至 Backing Store (Swap Space)，之後再移回。

- **Slide 16 計算範例**：行程大小 `100 MB`、磁碟傳輸率 `50 MB/s`：

  - Swap out = `100 / 50 = 2 秒 = 2,000 ms`；Swap in = `2,000 ms` → 總切換延遲高達 **`4,000 ms` (4 秒)**！

- **為何平時關閉**：整支搬移太慢；現代 OS 平時只在 RAM 快耗盡時啟動，且改採較輕量的**分頁層級置換 (Paging)**。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q24"></a>
### Q24. [Ch6] First-fit、Best-fit、Worst-fit 三種動態分割配置策略的規則與效能結論？
> 📍 **講義出處**：OS-ch06.ppt Slide 21 [Dynamic Storage-Allocation Problem]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

- **First-fit (首次符合)**：從頭掃描，配置**第一個夠大**的孔洞（速度最快）。

- **Best-fit (最佳符合)**：掃描全表（除非已排序），配置**夠大且剩餘空間最小**的孔洞（產生最碎小無用的孔洞）。

- **Worst-fit (最差符合)**：掃描全表，配置**最大**的孔洞（希望切完剩餘塊仍夠大，但實務最差）。

- **效能結論**：**First-fit** 與 **Best-fit** 在時間與空間利用率皆優於 Worst-fit；First-fit 通常最快且不輸 Best-fit。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q25"></a>
### Q25. [Ch6] TLB 中的 ASID (Address-Space Identifier) 有什麼作用？沒有 ASID 會產生什麼切換懲罰？
> 📍 **講義出處**：OS-ch06.ppt Slide 41 [TLB & ASIDs]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

- **作用**：`ASID` 儲存於每個 TLB 項目中，用來**唯一識別該筆虛擬頁→框號對映屬於哪一個行程**，並提供位址空間保護。

- **沒有 ASID 的懲罰**：每次發生 **Context Switch** 時，OS 必須**清空整個 TLB (Flush TLB)**，防止新行程誤讀舊行程的快取映射，造成切換後大量 TLB Miss（冷啟動懲罰）！

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q26"></a>
### Q26. [Ch6] 分頁系統中的「共享頁面 (Shared Pages)」成立條件？什麼是 Reentrant Code (可重入程式碼)？
> 📍 **講義出處**：OS-ch06.ppt Slide 46~47 [Shared Pages]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

- **共享程式碼必備條件**：必須是**唯讀 (Read-only) 且不可自我修改的可重入程式碼 (Reentrant Code / Pure Code)**（例：文字編輯器、編譯器、視窗系統）。

- **實作方式**：多個行程的分頁表直接指向同一組實體 Frames 存放唯一一份程式碼，但各自維護私有的 Data/Stack Frames（邏輯編號甚至可不同）。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q27"></a>
### Q27. [Ch6] 64 位元架構為什麼極少單純使用階層式分頁？分頁大小 (Page Size) 增大與縮小的兩難權衡？
> 📍 **講義出處**：OS-ch06.ppt Slide 37, 53~54 & OS-ch07.ppt Slide 62

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

- **64-bit 階層式分頁問題 (Slide 53)**：若 page = 4 KB (12 bits)，剩下 52 bits 頁號，若每層 10 bits 需高達 **5~6 層**，外層表仍龐大且 TLB Miss 須存取 RAM 5~6 次，延遲過大！→ 實務改採 **Hashed / Clustered / Inverted Page Table**。

- **Page Size 權衡**：

  - **Page 越小**：內部碎裂越小、局部性較精準；但**分頁表變巨大**、Page Fault 次數增、磁碟 I/O 效率差。

  - **Page 越大**：分頁表縮小、TLB Reach 變大、I/O 傳輸效率高；但**內部碎裂變大**（實務趨勢：逐代變大，如 Solaris 支援 8 KB 與 4 MB 雙尺寸）。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q28"></a>
### Q28. [Ch7] 虛擬記憶體 (Virtual Memory) 相較傳統全載入模式的三大核心優勢？純需求分頁 (Pure Demand Paging) 定義？
> 📍 **講義出處**：OS-ch07.ppt Slide 3~5, 14 [Virtual Memory & Pure Demand Paging]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

**【虛擬記憶體三大優勢】**

- 行程邏輯位址空間**可遠大於實體 RAM 容量**（允許部分載入 Partially-loaded）。

- 單一行程耗費較少實體 Frame → 可提高**多元程式規劃度**與 CPU 利用率。

- 減少載入與 Swapping 的磁碟 I/O 搬移量 → 程式啟動與切換更快。

**【純需求分頁 (Pure Demand Paging, Slide 14)】**

行程啟動時 **0 個分頁在記憶體中**；第一條指令一執行就立刻引發 Page Fault，此後絕不預載任何未被參考的頁面（啟動初期 Fault 率高，隨局部性建立後趨緩）。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q29"></a>
### Q29. [Ch7] Page Replacement (頁面替換) 的 Modify / Dirty Bit 有什麼效能作用？
> 📍 **講義出處**：OS-ch07.ppt Slide 26~27 [Basic Page Replacement & Modify Bit]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

- 每個分頁表項目維護 1 個 **Modify Bit (Dirty Bit)**：當該頁自從載入 RAM 後被任何寫入指令修改過，硬體自動設為 `1`。

- **效能效益**：淘汰犧牲者頁面時，若 **`Dirty Bit == 0`（未修改）**，因磁碟上仍有完全一致的副本，**可直接覆寫釋放，免除昂貴的磁碟寫回 I/O！**（寫入成本減半）。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q30"></a>
### Q30. [Ch7] 分框配置策略：Equal vs. Proportional vs. Priority Allocation？Global vs. Local Replacement 優缺點對比？
> 📍 **講義出處**：OS-ch07.ppt Slide 43~46 [Allocation of Frames & Global vs. Local]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

**【配置策略】**

- **Equal (平均配置)**：`m` 個框均分給 `n` 個行程（每人 `m/n`）。

- **Proportional (比例配置)**：依行程虛擬大小比例分配 **`a_i = (s_i / Σs_j) × m`**。

- **Priority (優先權配置)**：依優先權取代大小比例分配，Fault 時可搶奪低優先權行程的框。

**【Global vs. Local 替換】**

- **Global (全域)**：可從**全系統所有 Frames** 搶犧牲者 → **整體吞吐量較高（較常用）**，但單一行程執行時間不可預測、恐被惡劣行程拖累連鎖 Thrashing。

- **Local (區域)**：只能從**自己配到的 Frames** 選犧牲者 → 效能穩定且可隔離 Thrashing，但可能造成部分閒置 RAM 利用率低落。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q31"></a>
### Q31. [Ch7] TLB Reach 的公式是什麼？如何增大 TLB Reach（兩種方法與副作用）？
> 📍 **講義出處**：OS-ch07.ppt Slide 63 [Other Issues – TLB Reach]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

- **定義**：透過 TLB 一次可直接映射存取的記憶體總容量範圍：

**`TLB Reach = (TLB Size) × (Page Size)`**（理想上須涵蓋行程的 Working Set）。

- **兩種擴增方法**：

  - **加大 Page Size**（如 4 KB → 4 MB）→ 缺點：**內部碎裂上升**。

  - **支援多種頁面尺寸 (Multiple Page Sizes)** → 僅讓需要大連續資料的行程選用大頁（兼顧效能與低碎裂，如 Solaris / Linux HugePages）。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q32"></a>
### Q32. [Ch7] 什麼是 Prepaging (預先分頁)？划算的成本條件公式？什麼是 I/O Interlock (Locking Pages)？
> 📍 **講義出處**：OS-ch07.ppt Slide 61, 65 [Prepaging & I/O Interlock]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

- **Prepaging (Slide 61)**：行程啟動或被喚醒時預先一次載入多個頁面以降低啟動期 Fault。設預載 `s` 頁且實際會用到比例為 `α`：

須比較「省下 `s·α` 次 Fault 成本」與「白載 `s·(1−α)` 頁的浪費」→ `α` 接近 **1 划算**、接近 **0 虧損**。

- **I/O Interlock (Slide 65)**：當某頁面正進行硬體 **DMA 裝置讀寫**時，必須將該頁**鎖定 (Lock / Pin)** 在實體記憶體中，**禁止被頁面替換演算法選為犧牲者淘汰**（否則 I/O 會覆寫到其他行程的資料！）。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q33"></a>
### Q33. [Ch7] 計數型替換演算法 LFU vs. MFU 定義？Page-Buffering Algorithms 的三大優化手法？
> 📍 **講義出處**：OS-ch07.ppt Slide 41~42 [Counting & Page-Buffering Algorithms]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

- **LFU (Least Frequently Used)**：淘汰**存取計數最小**的頁面（假設常用頁計數高）。

- **MFU (Most Frequently Used)**：淘汰**存取計數最大**的頁面（論點：計數最小者可能才剛被載入、尚未來得及使用）。

- **Page-Buffering 三大手法 (Slide 42)**：

  - 永遠維護一個 **Free Frame 緩衝池**，Fault 時立即讀入，再擇機汰出 victim。

  - 維護 Modified 頁面清單，磁碟閒置時批次寫回並清為 clean。

  - 保留 Free Frame 裡原本的舊內容並記錄標籤，若在重用前再次被參考即可零 I/O 直接撿回！

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q34"></a>
### Q34. [Ch8] 磁碟幾何四大名詞 (Platter, Track, Sector, Cylinder)？為何「Cylinder」對減少尋道極重要？
> 📍 **講義出處**：OS-ch08.ppt Slide 4~5, 10 [Magnetic Disks & Disk Structure]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

- **Platter (磁盤)**：高速旋轉的圓形塗磁盤片。

- **Track (磁軌)**：單一盤面上的同心圓資料軌道。

- **Sector (磁區)**：磁軌切分出的最小讀寫單元（傳統 512 B，現代多 4 KB）。

- **Cylinder (磁柱)**：**所有盤面上半徑相同的磁軌集合** → 因所有磁頭固定在同一條磁頭臂上同步移動，故**無須移動磁臂（零 Seek Time）**即可存取同一磁柱的所有資料！

*1D 映射順序 (Slide 10)*：`Sector 0` = 最外圈磁柱、第一軌的第一個磁區 → 填滿同磁柱各軌後再往內圈磁柱推進。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q35"></a>
### Q35. [Ch8] 固態硬碟 (SSD) 與傳統機械硬碟 (HDD) 在物理機制、抹寫單位與排程需求上的三大差異？
> 📍 **講義出處**：OS-ch08.ppt Slide 8 [Solid-State Disks]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

- **無機械部件**：SSD 的 **Seek Time 與 Rotational Latency 皆為 0**，隨機讀寫極快、抗震省電（介面常直連 PCIe 免受舊匯流排瓶頸）。

- **無法直接覆寫 (No In-place Overwrite)**：NAND Flash 以 **Page** 為讀寫單位、但必須以較大的 **Block** 為單位**先抹除 (Erase) 才能重寫** → 需仰賴 **FTL** 與 **Wear Leveling** 均勻分散寫入以延長壽命。

- **不需磁碟排程演算法**：因無磁頭尋道延遲，SSTF / SCAN / C-LOOK 對 SSD 幾乎無效益。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q36"></a>
### Q36. [Ch8] 三大儲存連接架構比較：Host-Attached (DAS / SCSI / FC)、NAS 與 SAN 的本質與通訊協定差異？
> 📍 **講義出處**：OS-ch08.ppt Slide 11~15 [Disk Attachment, NAS & SAN]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

- **Host-Attached Storage (DAS)**：直接透過本地 I/O 匯流排連接（SATA/SAS/SCSI；SCSI 可接 16 裝置，每 Target 含 8 LUN）。

- **NAS (Network-Attached Storage)**：透過區域網路（TCP/UDP/IP）遠端掛載**「檔案系統 (File-level)」**，常用協定為 **NFS、CIFS**（透過 RPC）。（註：**iSCSI** 則是用 IP 網路承載 **Block-level** SCSI 指令）。

- **SAN (Storage Area Network)**：由低延遲 **Fibre Channel (FC) 交換器**（24-bit 位址空間）連接**多台主機 ↔ 多座儲存陣列**，提供高彈性擴充之 **Block-level** 儲存網路。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q37"></a>
### Q37. [Ch8] 磁碟初始化三階段（Low-level Format / Partition / Logical Format）與 ECC 的作用？
> 📍 **講義出處**：OS-ch08.ppt Slide 10 [Low-Level Formatting] & Ch12 Concepts

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

- **低階／實體格式化 (Low-level / Physical Format)**：通常於工廠端完成，劃分每個 Sector（含 `Header + Data + ECC 錯誤更正碼`）。ECC 可自動偵測並修復微小位元錯誤。

- **磁碟分割 (Partitioning)**：將磁柱群劃分成獨立的邏輯分割區 (Volumes)。

- **邏輯格式化 (Logical Format / Make Filesystem)**：寫入檔案系統資料結構（Inode / FAT / 目錄 / Free-space map）。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q38"></a>
### Q38. [Ch8] 壞軌處理兩大技術（Sector Sparing vs. Sector Slipping）與 Swap Space 兩種存放形式比較？
> 📍 **講義出處**：OS-ch08.ppt Slide 10 [Bad Sectors] & Ch12 Disk/Swap Management

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

**【壞軌管理】**

- **Sector Sparing / Forwarding (磁區備用/轉發)**：磁碟控制器於每軌預留備用磁區，遇壞軌直接在硬體層將邏輯編號**重新映射 (Remap)** 至備用磁區（OS 無感）。

- **Sector Slipping (磁區滑動)**：將壞軌之後的所有磁區依序向後滑移一格，**維持邏輯連續性與循序讀取效能**。

**【Swap Space 存放形式】**

- **一般檔案系統內的大檔案**：彈性易調整，但每次存取皆須走訪目錄/Inode，較慢。

- **獨立原始分割區 (Raw Partition)**：**現代主流**，完全跳過檔案系統開銷，連續高速讀寫。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q39"></a>
### Q39. [Ch8] Stable-Storage (穩定儲存體) 實作原理：磁碟寫入的 3 種可能結果與「雙實體區塊寫入復原流程」？
> 📍 **講義出處**：OS-ch08.ppt Slide 36~37 [Stable-Storage Implementation]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

**【磁碟寫入的 3 種可能結果 (Slide 36)】**

- **Successful completion**：資料完整正確寫入。

- **Partial failure**：傳輸中途當機，部分磁區是新資料、正在寫的那格可能損毀。

- **Total failure**：寫入尚未開始即當機，磁碟保留完整舊資料。

**【雙實體區塊安全更新流程 (Slide 37)】**

每個邏輯區塊對應 **2 個獨立實體區塊**（常用 NVRAM 加速其中一塊）：

- 先寫入第 1 個實體區塊。

- 確認第 1 塊成功後，再寫入第 2 個實體區塊。

- **兩塊都寫成功才宣告完成！**（當機復原時，若一塊損毀就用另一塊覆蓋；若兩塊皆完好但內容不同，代表寫第 2 塊前中斷，用第 1 塊覆蓋第 2 塊）。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q40"></a>
### Q40. [Ch6] 什麼是 Logical Address vs. Physical Address？何時兩者相同、何時兩者不同？
> 📍 **講義出處**：OS-ch06.ppt Slide 9 [Logical vs. Physical Address Space]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

- **Logical Address (邏輯／虛擬位址)**：由 **CPU 產生**的位址。

- **Physical Address (實體位址)**：實際送往記憶體匯流排、由**記憶體單元 (MAR)** 看到的位址。

- **何時相同？** → **Compile-time** 與 **Load-time** 位址綁定方案中，兩者完全相同。

- **何時不同？** → **Execution-time** 綁定方案中（需 MMU），兩者截然不同！

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

## 第三優先：講義補充細節、實務權衡與是非題常客
> 投影片延伸數字、ZFS、工作集近似追蹤與易忽略邊角考點

<a id="q41"></a>
### Q41. [Ch6] MS-DOS 在 Intel 80x86 上用幾個重定位暫存器？Solaris 支援哪兩種 Page Size？
> 📍 **講義出處**：OS-ch06.ppt Slide 10, 37

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

- MS-DOS on Intel 80x86 使用 **4 個重定位暫存器**（CS, DS, SS, ES）。

- Solaris 支援雙分頁大小：**8 KB 與 4 MB**（減輕大型應用的分頁表與 TLB 負擔）。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q42"></a>
### Q42. [Ch6] 一般 TLB 的大小範圍通常多大？為何某些 TLB 項目會被設為「Wired Down」？
> 📍 **講義出處**：OS-ch06.ppt Slide 41 [TLB Size & Wired Down]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

- TLB 屬於昂貴的硬體關聯式快取（Associative Memory），典型大小僅 **64 ~ 1,024 個項目**。

- **Wired Down (永久鎖定)**：針對作業系統核心關鍵頁面，鎖定於 TLB 中禁止被替換，確保核心常式享有永久高速位址轉換。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q43"></a>
### Q43. [Ch6] 分頁表存放在哪裡？PTBR 與 PTLR 各記錄什麼？Valid-Invalid Bit 無法完全取代 PTLR 嗎？
> 📍 **講義出處**：OS-ch06.ppt Slide 39, 44~45 [PTBR, PTLR & Valid-Invalid Bit]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

- 分頁表通常存放在**主記憶體 (Main Memory)** 中。

- **PTBR (Page-Table Base Register)**：指向目前行程分頁表的起始位址（Context Switch 僅需切換 PTBR 值）。

- **PTLR (Page-Table Length Register)**：記錄分頁表的長度／項目數，可節省不滿最大虛擬空間行程的表格記憶體浪費。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q44"></a>
### Q44. [Ch6] 為什麼「64-bit 分頁表」若用 3 層或 4 層仍不夠理想？Clustered Page Table 的特色？
> 📍 **講義出處**：OS-ch06.ppt Slide 53~55 [64-bit & Clustered Page Tables]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

- 即使 3 層分頁，第 2 層外層表仍高達 `2³⁴ bytes`（16 GB），且未命中 TLB 需多次記憶體查表。

- **Clustered Page Table (叢集分頁表)**：為 Hashed Page Table 的 64-bit 變體，差別在於**每個雜湊項目同時對應多個連續頁面（如 16 頁）**，極適合稀疏位址空間（Sparse Address Spaces）。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q45"></a>
### Q45. [Ch6] Pure Segmentation vs. Pure Paging 的 4 維度速查對比（定址維度、大小決定者、碎裂、共享保護）？
> 📍 **講義出處**：OS-ch06.ppt Slide 24~38

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

- **定址維度**：Segmentation 為**二維** `<s, d>`；Paging 對程式設計師為**一維**（硬體切 `<p, d>`）。

- **區塊大小**：Segmentation 可變長（程式/編譯器決定）；Paging **固定 2 的次方**（硬體決定）。

- **碎裂**：Segmentation **外部碎裂**；Paging **內部碎裂**（最後一頁平均半頁）。

- **保護與共享**：Segmentation 依語意模組劃分，保護/共享極直覺自然。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q46"></a>
### Q46. [Ch7] 指令重啟難題 (Instruction Restart) 為何會發生於 Block Move 指令？如何解決？
> 📍 **講義出處**：OS-ch07.ppt Slide 15~16 [Restarting Instructions]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

若一條 `block move`（複製記憶體區塊）指令橫跨頁面邊界，在寫入目的地頁面的半途中觸發 Page Fault，且來源與目的地區塊**彼此重疊**，直接重啟指令可能讀到已被改寫的資料！

*解法*：硬體在修改任何位置之前先試存取兩端頁面確認不會 Fault，或透過臨時暫存器保存被修改位置的原始狀態以便復原。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q47"></a>
### Q47. [Ch7] Working Set 近似追蹤法 (Slide 53)：間隔計時器 + Reference Bit 的運作與為何「不完全精準」？
> 📍 **講義出處**：OS-ch07.ppt Slide 53 [Keeping Track of the Working Set]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

- **例（`Δ = 10,000`）**：每 `5,000` 時間單位觸發計時中斷，將所有頁的 Reference Bit 複製進記憶體的 **2 bits 歷史欄**並清零。只要任一位元 = 1 → 判定在 Working Set 內。

- **為何不精準**：無法區分某頁是在該 5,000 單位區間的「第 1 次」還是「第 4,999 次」被存取（誤差最高達 5,000）。

- **改良**：提高取樣頻率（如用 10 bits、每 1,000 時間單位中斷一次）。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q48"></a>
### Q48. [Ch7] Slab Allocator 中 Slab 的三種狀態為何？配置新物件時優先從哪個狀態取用？
> 📍 **講義出處**：OS-ch07.ppt Slide 59~60 [Slab Allocation]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

- **三種狀態**：**`Full`**（全滿）、**`Partial`**（部分已用、部分空閒）、**`Empty`**（全空）。

- **配置順序**：優先從 **`Partial`** 取用 → 若無則從 **`Empty`** 取用 → 若連 Empty 都沒有，才向系統申請配置新的 Slab。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q49"></a>
### Q49. [Ch7] Zero-Fill-on-Demand (ZFOD) 與 Demand Paging 在行程堆疊／堆積 (Stack / Heap) 擴張時的角色？
> 📍 **講義出處**：OS-ch07.ppt Slide 19 [Demand Paging Optimizations]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

配置新的空白頁面給行程時，為避免洩漏前一個行程殘留在 Frame 中的敏感資料，OS 會在頁面首次被存取時才將其內容全部清零（Zero-fill-on-demand），同時兼顧安全性與延遲分配效率。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q50"></a>
### Q50. [Ch8] 磁帶 (Magnetic Tape) 的隨機存取速度與現代主要用途？
> 📍 **講義出處**：OS-ch08.ppt Slide 9 [Magnetic Tape]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

- 隨機存取速度比硬碟慢約 **1,000 倍**；但循序傳輸速率高（≥ 140 MB/s）。

- 主要用途：**長期備份 (Backup)**、冷資料封存與跨系統巨量資料搬運（LTO、T10000）。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q51"></a>
### Q51. [Ch8] 什麼是「磁碟頻寬 (Disk Bandwidth)」？為何排程演算法通常寫成 OS 獨立模組？
> 📍 **講義出處**：OS-ch08.ppt Slide 16, 27 [Disk Bandwidth & Selecting Algorithm]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

- **Disk Bandwidth** ＝ `總傳輸位元組數 ÷ (第一個請求發出至最後一個傳輸完成之總時間)`。

- 因最佳排程會隨請求負載型態與檔案配置方式改變，寫成**獨立模組**可方便系統管理員或 OS 動態替換（預設通常選 **SSTF 或 LOOK**）。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q52"></a>
### Q52. [Ch8] RAID 三大附加企業功能：Snapshot (快照)、Replication (異地抄寫) 與 Hot Spare (熱備援碟)？
> 📍 **講義出處**：OS-ch08.ppt Slide 32 [Other RAID Features]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

- **Snapshot (快照)**：記錄檔案系統在某一時間點改變前的檢視狀態（利於快速還原）。

- **Replication (異地抄寫)**：跨獨立站點自動複製寫入（分同步/非同步，用於災難復原 Disaster Recovery）。

- **Hot Spare (熱備援碟)**：平時閒置待命，一旦陣列有硬碟故障立刻自動頂替並重建資料，顯著**縮短 MTTR**。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q53"></a>
### Q53. [Ch8] RAID 本身「無法」偵測或防止什麼問題？Solaris ZFS 的兩大突破性設計？
> 📍 **講義出處**：OS-ch08.ppt Slide 33~35 [ZFS Extensions]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

- **RAID 的盲點**：只能防範「整顆硬碟故障」，**無法偵測靜默資料損毀 (Silent Data Corruption) 或其他邏輯錯誤**。

- **Solaris ZFS 兩大突破**：

  - **全路徑 Checksums**：將所有 Data 與 Metadata 的校驗碼存放在父指標中，能偵測並自動修正損毀。

  - **Pooled Storage (儲存池)**：移除傳統 Volume 與 Partition，像 `malloc/free` 一樣讓多個檔案系統彈性共享同一磁碟池。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q54"></a>
### Q54. [Ch8] Head Crash (磁頭撞擊) 定義？為何磁碟的 OS 排程未必完全主宰實際讀寫順序？
> 📍 **講義出處**：OS-ch08.ppt Slide 3, 27 [Head Crash & Drive Controller Queuing]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

- **Head Crash**：讀寫磁頭直接接觸高速旋轉的磁盤表面，造成物理刮傷與永久資料毀損。

- **OS 排程限制 (Slide 27)**：現代硬碟控制器本身內建小型緩衝區與內部佇列，會自行重排請求順序；且 OS 難以精確得知磁盤目前的旋轉角度（Rotational Latency）。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---
