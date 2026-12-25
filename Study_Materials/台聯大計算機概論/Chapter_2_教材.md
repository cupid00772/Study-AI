# Chapter 2: 計算機組織與記憶體階層 (Computer Organization, Cache & I/O)

> 📅 生成日期：2026-12-24
> 🎯 目標考試：116 台聯大 A4 清大資工（權重 ×2，目標 90–95+ 頂標）
> 📄 來源檔案：
> - [Notability_CS_Question_Bank.md](./../../Reference/Transfer/Notability_PDF_計概/Notability_CS_Question_Bank.md)（`NB-CS-CON-023` ~ `045`、`097` ~ `098`；`NB-CS-063` ~ `084`；勘誤 `NB-CS-ERR-003, 022, 023, 024, 037, 038, 039, 156–163`）
> - [歷屆計算機概論_OCR_cache.md](./../../Reference/Transfer/台聯大考古題/計算機概論/歷屆計算機概論_OCR_cache.md)（UST A4：105 Q7｜107 Q7, 8, 11, 20, 22｜108 Q2｜109 Q1, 2｜111 Q3, 4, 6, 12, 16, 20, 21｜112 Q2｜113 Q17｜114 Q10, 15, 18｜115 Q3, 4）
> - [Learning_Status.md](./../../Test_Bank/Exam_paper/Transfer/計算機概論/Learning_Status.md)
>
> 🔗 **本章定位**：115 實考 Q3（Cache Hit/Miss）、Q4（Address Bits）、Q12（Page Table Size，見 Ch3）全對；本章須維持高穩固度並強化 **114 級深水題型**：`2D Array Column-Major Cache Miss`（114 Q18）、`Tag/Index/Offset` 干擾項識別（114 Q10）、`MMIO` 計算（112 Q2）、`嵌入式 MCU / Thumb-2 即時最佳化`（114 Q15）以及 `Disk Scheduling / Access Time / RAID`。

---

## 🗺️ 知識架構總覽 (Tree Diagram)

```mermaid
flowchart LR
    Root(["Chapter 2: 計算機組織與記憶體階層"])

    Root --> Sec1["1. 電腦演進與 Von Neumann 架構"]
    Sec1 --> S1a["五代電腦與 Turing Award"]
    Sec1 --> S1b["Turing Test vs Turing Machine"]
    Sec1 --> S1c["Stored Program 與五大單元 / PC / IR"]

    Root --> Sec2["2. 系統匯流排、定址與指令格式"]
    Sec2 --> S2a["Address / Data / Control Bus 方向"]
    Sec2 --> S2b["K/M/G/T 與 Bit/Nibble/Byte/Word"]
    Sec2 --> S2c["Byte vs Word-Addressable 與指令位元"]

    Root --> Sec3["3. CPU 效能、RISC/CISC 與管線"]
    Sec3 --> S3a["Clock / 內外頻 / CPI / MIPS"]
    Sec3 --> S3b["RISC vs CISC 與 Superscalar"]
    Sec3 --> S3c["指令週期、Pipeline 與三大 Hazards"]

    Root --> Sec4["4. 記憶體階層、RAM/ROM 與 SSD"]
    Sec4 --> S4a["金字塔階層與 USB 傳輸速率"]
    Sec4 --> S4b["SRAM vs DRAM 與 PROM/EPROM/EEPROM"]
    Sec4 --> S4c["HDD vs SSD (SLC/MLC/TLC)"]

    Root --> Sec5["5. 快取映射與命中率分析"]
    Sec5 --> S5a["Direct / k-way / Fully Associative"]
    Sec5 --> S5b["Tag / Index / Offset 與 Write-back"]
    Sec5 --> S5c["AMAT 與 2D Array Cache Miss"]

    Root --> Sec6["6. I/O 定址：Isolated vs MMIO"]
    Sec6 --> S6a["定址空間與專用指令比較"]
    Sec6 --> S6b["MMIO 控制器與暫存器數量計算"]

    Root --> Sec7["7. I/O 處理、中斷、雙重模式與開機"]
    Sec7 --> S7a["Polling / Interrupt / DMA / Cycle Stealing"]
    Sec7 --> S7b["Dual Mode / 特權指令 / Bootstrap / BIOS"]
    Sec7 --> S7c["並列 vs 序列介面與顯示介面"]

    Root --> Sec8["8. 磁碟管理、檔案配置與 RAID"]
    Sec8 --> S8a["物理結構與 Disk Access Time"]
    Sec8 --> S8b["檔案配置與 RAID 0–6"]
    Sec8 --> S8c["六大 Disk Scheduling 演算法"]

    Root --> Sec9["9. 嵌入式系統與 MCU 即時最佳化"]
    Sec9 --> S9a["PWM 即時預算與 ISR 瓶頸"]
    Sec9 --> S9b["Thumb-2 混合編碼與 Code Density"]
    Sec9 --> S9c["最佳化選項批判性比較"]

    click Sec1 href "#sec-1" "👉 點擊前往 1. 電腦演進與 Von Neumann 架構"
    click Sec2 href "#sec-2" "👉 點擊前往 2. 系統匯流排、定址與指令格式"
    click Sec3 href "#sec-3" "👉 點擊前往 3. CPU 效能、RISC/CISC 與管線"
    click Sec4 href "#sec-4" "👉 點擊前往 4. 記憶體階層、RAM/ROM 與 SSD"
    click Sec5 href "#sec-5" "👉 點擊前往 5. 快取映射與命中率分析"
    click Sec6 href "#sec-6" "👉 點擊前往 6. I/O 定址：Isolated vs MMIO"
    click Sec7 href "#sec-7" "👉 點擊前往 7. I/O 處理、中斷、雙重模式與開機"
    click Sec8 href "#sec-8" "👉 點擊前往 8. 磁碟管理、檔案配置與 RAID"
    click Sec9 href "#sec-9" "👉 點擊前往 9. 嵌入式系統與 MCU 即時最佳化"
```

<a id="tree-diagram"></a>

### 🎯 本章學習進度檢核 (完成後打勾，建立成就反饋)

- [ ] [1. 電腦演進與 Von Neumann 架構](#sec-1)
- [ ] [2. 系統匯流排、定址空間與機器指令格式](#sec-2)
- [ ] [3. CPU 效能、RISC vs CISC 與管線技術](#sec-3)
- [ ] [4. 記憶體階層、RAM/ROM 與 SSD](#sec-4)
- [ ] [5. 快取記憶體映射與命中率分析](#sec-5)
- [ ] [6. I/O 定址方式：Isolated I/O vs Memory-Mapped I/O (MMIO)](#sec-6)
- [ ] [7. I/O 處理、中斷、雙重模式與開機流程](#sec-7)
- [ ] [8. 磁碟管理、檔案配置與 RAID](#sec-8)
- [ ] [9. 嵌入式系統與微控制器即時最佳化](#sec-9)

---

## 📖 知識點教材

<a id="sec-1"></a>
### 1. 電腦演進與 Von Neumann 架構 (Generations, Von Neumann & Turing Award)

> 📌 對應考點：`NB-CS-CON-023`、`NB-CS-CON-024`｜UST A4：`109 Q1, Q2`、`111 Q12, Q20, Q21`、`107 Q25`

#### 📌 核心概念
> 1. **電腦發展五代（Five Generations of Computers）**：核心劃分依據是「底層關鍵硬體元件與系統範式」的演進。
>    - 第一代（1940s–1950s）：**真空管（Vacuum Tube）**（例：ENIAC）
>    - 第二代（1950s–1960s）：**電晶體（Transistor）**
>    - 第三代（1960s–1970s）：**積體電路（Integrated Circuit, IC）**
>    - 第四代（1970s–迄今）：**超大型積體電路（Very Large Scale Integration, VLSI）**（微處理器普及）
>    - 第五代：以**人工智慧（Artificial Intelligence, AI）**、大規模平行處理與知識處理為目標（常列入概念分類，實務上與第四代半導體技術並行演進）。
> 2. **圖靈獎（ACM A.M. Turing Award）**：被譽為「**電腦科學界的諾貝爾獎（Nobel Prize in Computer Science）**」（`109 Q2`），以紀念現代計算理論奠基者 Alan Turing。
> 3. **圖靈測試（Turing Test）vs 圖靈機（Turing Machine）**：
>    - **圖靈測試（Turing Test）**：透過隔絕（如純文字對話介面），由人類測試者判斷對話對象究竟是人類或電腦。檢測目標是機器能否展現**難以與人類區分的智慧行為（indistinguishable intelligent behavior）**，並非專指「學習能力」（見 `NB-CS-ERR-022`）。
>    - **圖靈機（Turing Machine）**：理論計算模型（`107 Q25`），由三個核心元件組成——無限長**磁帶（Tape，類比 Memory）**、可讀寫並左右移動的**讀寫頭（Read/Write Head，類比 I/O）**，以及有限狀態的**控制器（Controller，類比 CPU）**。不包含鍵盤（Keyboard）或計算機（Calculator）。
> 4. **Von Neumann 架構（馮紐曼架構，1946 提出概念）**：
>    - 兩大核心特色：(1) **內儲程式（Stored Program）**（`111 Q12`）——程式指令與資料一起儲存於同一個主記憶體中，可像資料一樣被載入與修改；(2) **循序執行（Sequential Execution）**——預設依位址由上而下逐條執行，遇分支或跳躍指令才改變流程。
>    - **五大單元（Five Functional Units）**：**輸入（Input）**、**輸出（Output）**、**記憶體（Memory）**、**控制單元（Control Unit, CU）**（負責解碼 Decode 與協調控制訊號）、**算術邏輯單元（Arithmetic Logic Unit, ALU）**（負責算術與邏輯運算）。其中 **$\text{CPU} = \text{CU} + \text{ALU}$**（實作上還包含暫存器與快取）。注意 `109 Q1`：散熱裝置（Heat Dissipation）**不屬於** Von Neumann 邏輯模型。
>    - **關鍵暫存器（Registers）**：暫存器是**位於 CPU 內部的小容量高速儲存空間**（`111 Q20`）。
>      - **程式計數器（Program Counter, PC）**：存放**下一條欲執行指令的記憶體位址（Address）**。
>      - **指令暫存器（Instruction Register, IR）**：存放**當前正在解碼／執行中的指令本體（Instruction）**（`111 Q21`），**不是**指令位址，也不是已執行指令數量。

#### 📐 關鍵公式 / 定理
> - **Von Neumann 系統組成**：
>   $$\text{CPU} = \text{CU} + \text{ALU} + \text{Registers}\,(+\text{On-chip Cache})$$
> - **Stored Program 下的取指與更新（無分支時）**：
>   $$\text{IR} \leftarrow \text{Memory}[\text{PC}], \qquad \text{PC} \leftarrow \text{PC} + \Delta_{\text{inst}}$$
>   - $\Delta_{\text{inst}}$：當前指令長度（以最小定址單位計，例如 32-bit 定長指令在 Byte-addressable 系統中為 `4`）。
> - **Turing Machine（形式定義參考，詳見 Ch6）**：$M = (Q, \Sigma, \Gamma, \delta, q_0, q_{\text{acc}}, q_{\text{rej}})$，硬體直覺對應為「Controller + Head + Tape」。

#### 💡 重要觀念提醒
> | 易混淆概念 | 正確區分 | 常見錯誤／考試陷阱 |
> | :--- | :--- | :--- |
> | **PC vs IR** | **PC** 存「下一條指令的**位址**」；**IR** 存「當前指令的**內容本身**」 | `111 Q21` 誘答選項 `(A) The memory location of an instruction`（那是 PC，非 IR） |
> | **Turing Test vs Turing Machine** | 前者是**智慧行為評估實驗**；後者是**抽象計算能力模型**（Tape + Head + Controller） | 原筆記 `NB-CS-ERR-022` 誤寫 Turing Test「檢測學習能力」，且誤拼 `VLIC` / `Van Newmann` |
> | **Von Neumann vs Harvard 架構** | Von Neumann 指令與資料**共用同一記憶體空間與匯流排**（易生 Von Neumann Bottleneck）；Harvard 指令與資料**分離** | 現代 CPU 常在外部主記憶體採 Von Neumann、在 **L1 Cache 採 Split I-Cache / D-Cache**（改良型哈佛架構） |
> | **Turing Award vs 其他獎項** | **Turing Award** = 資工界諾貝爾獎（`109 Q2`） | Eckert-Mauchly Award（計算機架構領域獎項）、Computer Pioneer Award 皆非「諾貝爾獎」稱號 |
>
> - **原筆記勘誤（`NB-CS-ERR-022`）**：原筆記將 `VLSI` 誤拼為 `VLIC`、`Von Neumann` 誤拼為 `Van Newmann`、`FO`（Fetch Operand，擷取運算元）誤寫為 `Fetch Operation`、`E-Cycle` 誤寫為 `II-Cycle`；修正後之指令週期詳見 [第 3 節](#sec-3)。
> - **記憶口訣**：「**真電積超 AI**」（五代電腦）、「**PC 指門牌（位址），IR 裝指令（本文）**」。
>
> 🔗 **關聯**：Chapter 6 — [計算理論與 Turing Machine / 可判定性 (Computability)]（探討圖靈機計算極限與停機問題）；本章 [第 3 節](#sec-3)（機器指令週期 IF/DE/FO/EX/WM）。

#### 📊 範例
> **題目**：某 Byte-addressable 的 Von Neumann 機器採用固定 4-Byte 指令長度。若 `PC` 目前指向 `0x00401000`，且記憶體 `0x00401000` 開始的 4 Bytes 存放指令 `ADD R1, R2, R3`（機械碼 `0x00430820`），而 `0x00401004` 存放指令 `JMP 0x00402000`。請問：
> (1) 剛完成第一條指令的擷取（IF）後，尚未執行跳躍前，`PC` 與 `IR` 分別存放什麼？
> (2) 執行完第二條 `JMP` 指令後，下一輪擷取指令時 `PC` 的值為何？
> (3) 此機器「可將 `0x00401000` 的指令當作資料讀出來修改」的特性源自哪一概念？
>
> **逐步解析**：
> 1. **第一條 IF 完成後**：`IR` 載入指令**本體** `0x00430820`（`ADD R1, R2, R3`）；`PC` 自動遞增指令長度 `4` Bytes，更新為 `0x00401004`（指向下一條待執行指令位址）。
> 2. **執行完 `JMP 0x00402000` 後**：跳躍指令會直接覆寫 `PC` 為目標位址 `0x00402000`，打破預設的循序執行。
> 3. **特性來源**：**Stored Program（內儲程式）** 概念——指令與資料以相同二進位形式存於同一主記憶體，沒有硬體層級的本質隔離（也因此若無適當記憶體保護，可能引發程式碼被意外覆寫或惡意注入風險）。
>
> **最終答案**：(1) `PC = 0x00401004`、`IR = 0x00430820`；(2) `PC = 0x00402000`；(3) Stored Program。

<a id="q-sec-1"></a>
#### ✏️ 練習題

**Q1.** 下列關於 Von Neumann 架構、暫存器與 Turing 模型的敘述，何者**正確**？ `[Medium]`
(A) 在 Stored Program 架構中，指令暫存器（IR）用來儲存下一條待執行指令的記憶體位址，而程式計數器（PC）用來儲存當前指令的運算元
(B) Von Neumann 模型的五大邏輯單元為 CPU、快取、主記憶體、散熱模組與 I/O 單元
(C) 若某機器透過純文字對話與人類測試者互動，Turing Test 檢驗的核心標準是「它是否能從零開始自主學習新語言」，而非行為表現是否難以與人類區分
(D) 理論上的 Turing Machine 由無限長磁帶（Tape）、讀寫頭（Read/Write Head）與控制器（Controller）組成，而 Stored Program 允許指令與資料共存於同一主記憶體中
(E) 暫存器（Register）屬於輔助儲存體（Auxiliary Storage），用來長期保存大型資料檔案

**Q2.** 某系統設計師比較「純 Von Neumann 架構」與「現代改良型哈佛架構（Modified Harvard Architecture，外部共用主記憶體、L1 分離 I-Cache / D-Cache）」；同時檢視電腦發展史。下列敘述何者**錯誤**？ `[Medium]`
(A) Von Neumann 架構下，CPU 無法在同一時脈週期透過單一記憶體匯流排同時擷取指令與讀寫資料，此限制稱為 Von Neumann Bottleneck
(B) 第四代電腦的標誌性硬體技術為 VLSI（超大型積體電路），而非第三代的 IC（積體電路）
(C) ACM 頒發的 Turing Award 被視為電腦科學界的諾貝爾獎，其名稱源於提出 Turing Test 與 Turing Machine 的 Alan Turing
(D) 改良型哈佛架構將 L1 Cache 拆成 I-Cache 與 D-Cache，目的是在維持 Stored Program 彈性的同時，緩解指令擷取與資料存取的匯流排爭用
(E) 因為 Turing Machine 必須包含鍵盤（Keyboard）與算術運算器（Calculator）作為標準元件，所以現代 PC 才會延續 Input / ALU 設計

👉 [查看本節練習題答案與詳細解析](#ans-sec-1)

---

<a id="sec-2"></a>
### 2. 系統匯流排、定址空間與機器指令格式 (Buses, Addressing & Instruction Format)

> 📌 對應考點：`NB-CS-CON-026`、`NB-CS-063`、`NB-CS-071`｜UST A4：`107 Q7`、`111 Q4, Q16`、`115 Q4`

#### 📌 核心概念
> 1. **三大系統匯流排（System Buses）**：
>    - **位址匯流排（Address Bus）**：**單向（Unidirectional）**，由 CPU 指向記憶體或 I/O 裝置，用來指定欲存取的位址。若有 $n$ 條位址線，最多可定址 $2^n$ 個**最小定址單位（addressable cells）**。
>    - **資料匯流排（Data Bus）**：**雙向（Bidirectional）**，在 CPU 與記憶體／I/O 間傳送實際資料。寬度為 $w$ bits 表示單次匯流排交易最多可傳輸 $w$ bits（即 $w/8$ Bytes）。
>    - **控制匯流排（Control Bus）**：**雙向（Bidirectional）**（`NB-CS-ERR-023` 關鍵勘誤！）。雖然單一控制線可能單向（如 `Read` 由 CPU 送出、`Interrupt` 由裝置送入 CPU），但**整個控制匯流排群組同時包含輸出與輸入訊號**（`Read` / `Write` / `Clock` / `ACK` / `IRQ` / `Ready`），故計概考試標準分類必為**雙向**。
> 2. **資料儲存單位階層（Units of Binary Storage）**：
>    - `1 Bit` = 0 或 1（最小資訊單位）。
>    - `1 Nibble` = `4 Bits`（對應 1 個十六進位數字）。
>    - `1 Byte` = `8 Bits`。
>    - **`1 Word`（字組）**：**大小取決於處理器架構（Processor-dependent）**（`111 Q16`）！例如 32-bit CPU 通常 1 Word = 4 Bytes；64-bit CPU 通常 1 Word = 8 Bytes（但 x86 歷史相容術語上 `WORD` 常指 16-bit、`DWORD` 指 32-bit，考題一般會明確給定 `1 word = 4 bytes` 等條件）。
>    - **容量單位（2 的冪次，二進位語境）**：
>      $K = 2^{10}$（Ki）、$M = 2^{20}$（Mi）、$G = 2^{30}$（Gi）、$T = 2^{40}$（Ti）、$P = 2^{50}$（Pi）、$E = 2^{60}$（Ei）、$Z = 2^{70}$（Zi）、$Y = 2^{80}$（Yi）。
>      （註：硬碟標示容量與網路／時脈頻率則採十進位 $10^3, 10^6, 10^9, 10^{12}$，見 [第 3 節](#sec-3) 與 [第 8 節](#sec-8)。）
> 3. **定址空間計算（Byte-addressable vs Word-addressable）**：
>    - 必須先看清「**每個位址對應幾個 Byte**」！
>      - **Byte-addressable**：每個位址對應 `1 Byte`（`115 Q4`：16 GB → $16 \times 2^{30} = 2^{34}$ Bytes → **34 bits**）。
>      - **Word-addressable**：每個位址對應 `1 Word = k Bytes`（`NB-CS-071`：2048 MB、每 word 4 Bytes → $2^{31} / 2^2 = 2^{29}$ words → **29 bits**；`NB-CS-063`：30 條位址線、32-bit word 定址 → $2^{30} \times 4\text{ B} = 4\text{ GiB}$）。
>    - 若系統有 $2^N$ 個記憶體格（cells），每個位址欄位需 **$N$ bits**（`111 Q4`）。
> 4. **機器指令格式位元計算（Instruction Format）**：
>    - 指令通常由 **Opcode（運算碼）** 與 **Operand fields（暫存器編號／記憶體位址／立即值）** 組成。
>    - 有 $I$ 種不同指令 → Opcode 至少需 $\lceil \log_2 I \rceil$ bits。
>    - 有 $R$ 個暫存器 → 每個暫存器欄位需 $\lceil \log_2 R \rceil$ bits。
>    - 有 $M$ 個可定址記憶體格 → 每個記憶體位址欄位需 $\lceil \log_2 M \rceil$ bits。
>    - **審題關鍵（`107 Q7`）**：題目給「32 data registers, 2000 words in memory, 16 instructions」，但問的是 `add R0 R2`——**這是 Register-to-Register 指令，完全不需記憶體位址欄位**！故只需 $\lceil \log_2 16 \rceil + \lceil \log_2 32 \rceil + \lceil \log_2 32 \rceil = 4 + 5 + 5 = \mathbf{14\text{ bits}}$（若誤把 `2000 words` 的 11 bits 加進來就會中誘答）。

#### 📐 關鍵公式 / 定理
> - **最大可定址空間**：
>   $$\text{Max Capacity} = 2^{n} \times (\text{Size per Addressable Unit})$$
>   - $n$：Address Bus 位元數。
>   - Byte-addressable 時單位大小 $= 1\text{ B}$；Word-addressable 時單位大小 $= w_{\text{word}}$ Bytes。
> - **所需最少位址線數**：
>   $$n_{\min} = \left\lceil \log_2 \left( \frac{\text{Total Memory Size}}{\text{Size per Addressable Unit}} \right) \right\rceil$$
> - **最小指令長度（依實際欄位相加）**：
>   - Register-Register 雙暫存器指令（如 `add R0 R2`）：$\lceil \log_2 I \rceil + 2\lceil \log_2 R \rceil$
>   - Register-Memory 指令（如 `load R0 addr`）：$\lceil \log_2 I \rceil + \lceil \log_2 R \rceil + \lceil \log_2 M \rceil$

#### 💡 重要觀念提醒
> | 匯流排名稱 | 傳輸方向 | 決定系統什麼特性 | 常見誤解 |
> | :--- | :---: | :--- | :--- |
> | **Address Bus** | **單向**（CPU → MEM/I/O） | 最大可定址記憶體**格數** ($2^n$) | 誤以為 Address Bus 寬度直接等於「每次可讀資料 Byte 數」 |
> | **Data Bus** | **雙向** | CPU 單次傳輸的資料寬度 | 在 Byte-addressable 系統誤拿 Data Bus 寬度去乘總定址容量 |
> | **Control Bus** | **雙向**（整體而言） | 讀/寫控制、中斷請求、時脈與應答 | **勘誤 `NB-CS-ERR-023`**：原筆記把印刷表的「雙向」誤劃掉改為「單向」 |
>
> - **常見陷阱**：`2000 words` 不是 2 的冪次！$2^{10}=1024 < 2000 \le 2048 = 2^{11}$，故須**無條件進位**取 **11 bits**，不可取 `10` bits。
> - **記憶口訣**：「**位址單向管幾格，資料控制雙向走；Word 看 CPU，定址先問一格幾 Byte**」。
>
> 🔗 **關聯**：本章 [第 5 節](#sec-5)（Cache Tag/Index/Offset 同樣依賴 Byte-addressable 位址位元數）；[第 6 節](#sec-6)（MMIO 共用 Address Bus 定址空間）；Chapter 3 — 虛擬記憶體 Page Table 大小計算（`115 Q12`）。

#### 📊 範例
> **題目**：某電腦系統擁有 36 條位址線（Address Bus）與 64 條資料線（Data Bus），採用 **Word-addressable**，且每個 Word 等於資料匯流排寬度（64 bits = 8 Bytes）。請求：
> (1) 此系統最大可定址的實體記憶體容量為多少 GiB？
> (2) 若相同 36 條位址線改為 **Byte-addressable**，最大定址空間變為多少 GiB？
> (3) 若該系統採用 32-bit 定址空間的程式，CPU 的位址匯流排是否全部都會使用？
>
> **逐步解析**：
> 1. **Word-addressable（1 格 = 8 B）**：可定址格數 $= 2^{36}$；總容量 $= 2^{36} \times 8\text{ B} = 2^{36} \times 2^3\text{ B} = 2^{39}\text{ B} = \frac{2^{39}}{2^{30}}\text{ GiB} = 2^9\text{ GiB} = \mathbf{512\text{ GiB}}$。
> 2. **Byte-addressable（1 格 = 1 B）**：可定址格數 $= 2^{36}$；總容量 $= 2^{36} \times 1\text{ B} = 2^6\text{ GiB} = \mathbf{64\text{ GiB}}$。
> 3. **32-bit 程式定址**：單一行程的 32-bit 虛擬位址空間上限為 $2^{32}\text{ B} = 4\text{ GiB}$；但在支援 PAE／多行程作業系統中，OS 仍可透過分頁機制將多個行程映射到超過 4 GiB 的實體記憶體上，故系統層級仍可運用其餘高位位址線。
>
> **最終答案**：(1) 512 GiB；(2) 64 GiB；(3) 單一 32-bit 位址僅能直接涵蓋 4 GiB，但 OS 可透過分頁映射多行程使用全部 36 條位址線。

<a id="q-sec-2"></a>
#### ✏️ 練習題

**Q3.** 某電腦具有 `4 GiB`（$1\text{ GiB}=2^{30}\text{ B}$）主記憶體，且硬體規定最小定址單位為 `8 Bytes`（Word-addressable）。另外，系統工程師檢視匯流排規格書。下列敘述何者**正確**？ `[Medium]`
(A) 至少需要 32 bits 位址線，且 Control Bus 只能由 CPU 單向輸出
(B) 至少需要 29 bits 位址線，且整體 Control Bus 與 Data Bus 皆為雙向傳輸
(C) 至少需要 29 bits 位址線，且 Address Bus 為雙向傳輸以支援 DMA 回傳位址
(D) 至少需要 35 bits 位址線，因為 Word 大小為 8 Bytes 須再加 3 bits
(E) 至少需要 30 bits 位址線，且 1 Word 永遠固定等於 8 Bytes

**Q4.** 某處理器有 64 個通用暫存器（`R0`–`R63`）、4096 個可定址 Word 的記憶體，以及 32 種不同的指令。現考慮兩種指令格式：
- 類型 I（R-type）：`add R1 R2 R3`（Opcode + 3 個暫存器編號）
- 類型 II（Memory-type）：`lw R1 addr`（Opcode + 1 個暫存器編號 + 1 個記憶體位址）
請問兩者**最小**所需位元數分別為何？ `[Hard]`
(A) 類型 I 為 23 bits；類型 II 為 23 bits
(B) 類型 I 為 17 bits；類型 II 為 23 bits
(C) 類型 I 為 23 bits；類型 II 為 18 bits
(D) 類型 I 為 35 bits；類型 II 為 23 bits
(E) 類型 I 為 22 bits；類型 II 為 22 bits

**Q5.** 某系統配備 **32-bit Address Bus** 與 **64-bit Data Bus**。若規格書分別在「(i) Byte-addressable」與「(ii) 64-bit Word-addressable」兩種模式下設計記憶體控制器，則其最大可定址記憶體容量分別為何？ `[Medium]`
(A) (i) 32 GiB、(ii) 32 GiB
(B) (i) 4 GiB、(ii) 4 GiB
(C) (i) 4 GiB、(ii) 32 GiB
(D) (i) 4 GiB、(ii) 64 GiB
(E) (i) 256 GiB、(ii) 32 GiB

👉 [查看本節練習題答案與詳細解析](#ans-sec-2)

---

<a id="sec-3"></a>
### 3. CPU 效能、RISC vs CISC 與管線技術 (Performance, RISC/CISC & Pipelining)

> 📌 對應考點：`NB-CS-CON-025, 027, 028, 042, 044`、`NB-CS-064, 065, 073, 074, 082`｜UST A4：`107 Q22`、`108 Q2`、`111 Q3`、`113 Q17`

#### 📌 核心概念
> 1. **時脈名詞與單位換算（十進位！）**：
>    - **Clock（時脈／計數器）**：提供同步節拍訊號的硬體振盪計數機制。
>    - **Clock Cycle（時脈週期，$T$）**：完成一個節拍所需的時間（秒）。
>    - **Clock Rate（時脈頻率，$f$）**：每秒產生的節拍數（Hz），採**十進位 SI 詞頭**（$\text{K}=10^3, \text{M}=10^6, \text{G}=10^9, \text{T}=10^{12}$）；時間單位 $\text{m}=10^{-3}, \mu=10^{-6}, \text{n}=10^{-9}, \text{p}=10^{-12}$。
>    - **內頻與外頻**：$\text{內頻（CPU 主頻）} = \text{外頻（系統匯流排基頻）} \times \text{倍頻}$。例如 `NB-CS-074`：960 MHz、6 倍頻 → 外頻 $= 960 / 6 = \mathbf{160\text{ MHz}}$（勘誤 `NB-CS-ERR-161`：原手寫誤算為 130 MHz）。
> 2. **CPU 效能指標**：
>    - **CPI（Clock Cycles Per Instruction）**：平均每條指令消耗的時脈週期數。
>    - **MIPS（Million Instructions Per Second）**：每秒執行百萬條指令數。**致命限制**：跨不同指令集架構（如 RISC vs CISC）比較 MIPS **會誤導判斷**，因為 RISC 可能 MIPS 很高卻需要更多指令完成同一項工作！真正衡量效能應看**總執行時間（Execution Time）**。
> 3. **RISC vs CISC 與 Superscalar（超純量）**：
>    - **CISC（Complex Instruction Set Computer）**：指令數量多且功能強大（如單一指令直接完成複雜運算或記憶區操作）、指令長度不固定、程式碼較精簡（`111 Q3`：*smaller program*），硬體解碼複雜、較不利於高頻管線化。代表：傳統 x86。
>    - **RISC（Reduced Instruction Set Computer）**：精簡常用指令、指令長度固定、Load/Store 架構、暫存器數量多、控制單元簡單且較省電（`107 Q22 (A)`），極利於 Pipeline / Superscalar。代表：ARM、RISC-V、MIPS。
>    - **陷阱釐清（`107 Q22`）**：RISC **不是**第一個實作 pipelining 的架構（早期 CDC 6600、IBM 7030 Stretch 已使用）；RISC 目標是**縮短**指令執行時間（非增加）；傳統 PC（x86）屬 CISC，非 RISC（現代 x86 內部會將 CISC 指令解碼為類 RISC 的 micro-ops 執行）。
>    - **Superscalar（超純量）**：$\text{Pipeline（時間重疊）} + \text{多條執行管線（空間平行）}$，能在**單一時脈週期內發射並完成多條指令**（理想 $\text{CPI} < 1$，即 $\text{IPC} > 1$）。
> 4. **機器指令週期（Machine Instruction Cycle）與管線（Pipelining）**：
>    - 經典 5 階段：分為 **I-Cycle（擷取週期）**：`IF`（Instruction Fetch）、`DE`（Decode）；**E-Cycle（執行週期）**：`FO`（**Fetch Operand**，勘誤 `NB-CS-ERR-022`：非 Fetch Operation）、`EX`（Execution）、`WM`（Write to Memory / WB）。部分教材合併為 4 階段（IF, DE, EX, WM）。
>    - **同時進行多活動的區別（`108 Q2`）**：`Pipelining`（指令級重疊）、`Multiprogramming`（行程級並發）、`Multiple Processors`（多核心平行）皆屬同時處理多活動；**`Virtual Memory`（虛擬記憶體）不是**，它解決的是空間不足與保護隔離問題。
> 5. **三大管線冒險（Pipeline Hazards）**：
>    - **結構冒險（Structural Hazard）**：兩條指令同時爭用同一個硬體資源（例：單埠記憶體同時做 IF 與 MEM 讀寫）。解法：資源複製（Split I/D-Cache）、暫停（Stall）。
>    - **資料冒險（Data Hazard）**：以 **RAW（Read After Write，真相關）** 最常見，特別是 **Load-Use Hazard**（`lw` 後緊接使用該暫存器的指令）。解法：**Forwarding / Bypassing（旁路前遞）**、**Compiler Scheduling**；Load-Use 即使有 Forwarding 仍至少需 **1 個 bubble（stall cycle）**。
>    - **控制冒險（Control Hazard）**：分支指令（Branch/Jump）結果尚未算出，導致後方已擷取的指令可能走錯路徑。解法：**Branch Prediction（分支預測）**、Delayed Branch、Flush（清空錯誤指令並產生 stall cycles）。
> 6. **記憶體系統瓶頸突破（`113 Q17`）**：
>    - 常見記憶體瓶頸（頻寬/延遲）緩解手段：**Prefetching（預取）**、**Caching（快取）**、**Data Locality Optimization（資料局部性最佳化）**、**Out-of-Order Execution（亂序執行，隱藏記憶體延遲）**。
>    - **批判性視角**：`113 Q17` 標準解答多選 **`Pipelining`（管線化）**——因為 CPU pipelining 的主要目的是提高「指令吞吐量」，反而會增加對 IF/MEM 階段的記憶體頻寬需求，無法單獨解決記憶體傳輸瓶頸。但嚴格而言，Out-of-Order Execution 也**不會增加**實體記憶體頻寬，它僅是靠並行發射獨立指令來**隱藏（hide）延遲**；考試時需依「誰最直接與記憶體瓶頸無關」選 `Pipelining`。

#### 📐 關鍵公式 / 定理
> - **時脈週期與頻率**：
>   $$T = \frac{1}{f} \qquad \left(1\text{ GHz} = 10^9\text{ Hz} \implies T = 1\text{ ns}\right)$$
> - **內外頻關係**：
>   $$f_{\text{internal}} = f_{\text{external}} \times \text{Multiplier}$$
> - **CPU 執行時間（鐵律公式）**：
>   $$\text{CPU Time} = \text{IC} \times \text{CPI} \times T = \frac{\text{IC} \times \text{CPI}}{f}$$
>   - $\text{IC}$：Instruction Count（動態指令總數）；加權平均 $\text{CPI} = \sum_i (p_i \times \text{CPI}_i)$。
> - **MIPS**：
>   $$\text{MIPS} = \frac{\text{IC}}{\text{CPU Time} \times 10^6} = \frac{f}{\text{CPI} \times 10^6}$$
>   - 單指令平均時間 $= \frac{1}{\text{MIPS} \times 10^6}\text{ s} = \frac{\text{CPI}}{f}\text{ s}$。
> - **無冒險管線執行時間**（$k$ 階段、$n$ 條獨立指令）：
>   $$T_{\text{pipeline}} = (k + n - 1) \times \tau_{\max}$$
>   - $\tau_{\max}$：最慢單一階段的時間（或每階段所需 cycle 數；若每個 stage 皆需 $c$ 個 cycles，則總 cycle 數 $= (k + n - 1) \times c$，見 `NB-CS-073`）。
>   - **含冒險總週期數**（每 stage 1 cycle 基準）：$\text{Cycles} = (k + n - 1) + \text{Stall Cycles}$。
>   - **加速比（Speedup）**：$S = \frac{T_{\text{non-pipeline}}}{T_{\text{pipeline}}}$，當 $n \to \infty$ 且各階段均衡時，$S \to k$。

#### 💡 重要觀念提醒
> | 比較項目 | RISC | CISC |
> | :--- | :--- | :--- |
> | **指令數與長度** | 少、固定長度（Fixed-length） | 多、變動長度（Variable-length） |
> | **編譯後程式大小** | 較大（指令數較多，如連續加法） | **較小**（`111 Q3` 考點：*smaller program*） |
> | **記憶體存取** | Load/Store 架構 | 多數運算指令可直接存取記憶體 |
> | **硬體與功耗** | 簡潔、暫存器多、**較省電**（`107 Q22`） | 解碼複雜、電晶體多、微碼（Microcode） |
> | **管線友善度** | 極適合 Pipeline / Superscalar | 較難直接管線化 |
>
> - **原筆記勘誤（`NB-CS-ERR-161`）**：`960 MHz / 6` 誤算為 `130 MHz`，正解為 **`160 MHz`**。
> - **單位陷阱**：算記憶體容量用 $2^{10}, 2^{20}, 2^{30}$；算 **CPU 頻率（GHz）與時間（ns/ps）** 一律用十進位 $10^9, 10^{-9}, 10^{-12}$！（`NB-CS-082`：2.5 GHz → $T = 0.4\text{ ns} = 400\text{ ps}$，非 4 ns）。
> - **管線陷阱**：若各階段延遲不均，管線時脈**必須遷就最慢階段** $\tau_{\max}$（不含管線暫存器延遲假設下），而非取平均值！

#### 📊 範例
> **題目**：某無管線（Non-pipelined）處理器執行一條指令分為 5 個階段，耗時分別為 `IF=1.2 ns`、`DE=0.8 ns`、`FO=1.5 ns`、`EX=1.0 ns`、`WM=0.9 ns`。現將其改造成 5 階段管線（忽略 latch overhead），用來執行 20 條**彼此獨立**的指令。請求：
> (1) 管線時脈週期（$\tau_{\max}$）與等效最高時脈頻率為何？
> (2) 總執行時間與相較無管線的加速比（Speedup）為何？
>
> **逐步解析**：
> 1. **最慢階段決定時脈週期**：
>    $\tau_{\max} = \max(1.2, 0.8, 1.5, 1.0, 0.9) = \mathbf{1.5\text{ ns}}$。
>    等效頻率 $f = \frac{1}{1.5 \times 10^{-9}\text{ s}} \approx \mathbf{666.7\text{ MHz}}$。
> 2. **總執行時間**：
>    - 管線：$T_{\text{pipe}} = (k + n - 1) \times \tau_{\max} = (5 + 20 - 1) \times 1.5 = 24 \times 1.5 = \mathbf{36.0\text{ ns}}$。
>    - 無管線：單指令耗時 $= 1.2 + 0.8 + 1.5 + 1.0 + 0.9 = 5.4\text{ ns}$；20 條共 $T_{\text{non}} = 20 \times 5.4 = \mathbf{108.0\text{ ns}}$。
> 3. **加速比**：
>    $S = \frac{108.0}{36.0} = \mathbf{3.0\times}$（因階段不均衡且 $n=20$ 有限，遠低於理論極限 $5\times$）。
>
> **最終答案**：(1) $\tau_{\max}=1.5\text{ ns}$（約 666.7 MHz）；(2) 36.0 ns，Speedup = 3.0×。

<a id="q-sec-3"></a>
#### ✏️ 練習題

**Q6.** 某 CPU 內頻為 `2.4 GHz`、採 `4` 倍頻運作。執行某程式時，指令比例與對應 CPI 為：ALU 佔 `50%`（CPI=1）、Load 佔 `20%`（CPI=4）、Store 佔 `10%`（CPI=2）、Branch 佔 `20%`（CPI=3）。請求該 CPU 的**外頻**、**平均 CPI**、**MIPS** 以及執行 $10^8$ 條指令所需的**時間**，何組正確？ `[Medium]`
(A) 外頻 600 MHz；CPI = 2.1；MIPS ≈ 1142.86；時間 = 87.5 ms
(B) 外頻 600 MHz；CPI = 2.5；MIPS = 960；時間 = 104.2 ms
(C) 外頻 960 MHz；CPI = 2.1；MIPS ≈ 1142.86；時間 = 87.5 ms
(D) 外頻 600 MHz；CPI = 2.1；MIPS = 1200；時間 = 83.3 ms
(E) 外頻 600 MHz；CPI = 2.0；MIPS = 1200；時間 = 87.5 ms

**Q7.** 檢視以下兩個管線情境：
- 情境甲：6 階段管線，**每個階段皆需 2 clock cycles**，執行 15 條獨立指令（無 hazard）。
- 情境乙：經典 5 階段管線（每階段 1 clock cycle），執行 12 條指令，過程中發生 `2` 次 Load-Use Data Hazard（各有 Forwarding 但仍各停頓 1 cycle）以及 `1` 次預測錯誤的 Branch（須清空 2 條錯誤指令、產生 2 stall cycles）。
請問情境甲與情境乙各自需要的總 clock cycles 為何？ `[Hard]`
(A) 甲：20 cycles；乙：16 cycles
(B) 甲：40 cycles；乙：20 cycles
(C) 甲：40 cycles；乙：18 cycles
(D) 甲：180 cycles；乙：20 cycles
(E) 甲：30 cycles；乙：19 cycles

**Q8.** 兩台機器 A（RISC 架構：`3 GHz`, `CPI = 1.6`）與 B（CISC 架構：`4 GHz`, `CPI = 2.5`）執行**同一項工作負載**。已知因為 RISC 指令較精簡，機器 A 需執行的動態指令數是機器 B 的 `1.25` 倍。下列判斷何者**正確**？ `[Hard]`
(A) A 的 MIPS 較高（1875 > 1600），所以 A 的執行時間一定比 B 短
(B) B 的時脈頻率較高且指令數較少，經計算 B 執行此工作負載的速度比 A 快約 `6.67%`（耗時比較：$0.625$ vs $0.667$）
(C) 兩者速度完全相同，因為 `3 × 1.25 ≈ 4`
(D) 只有比較 CPI 才能跨架構判斷快慢，故 A 優於 B
(E) 傳統桌上型 x86 處理器最初採用純 RISC 設計，且 RISC 是歷史上第一個實作 pipelining 的架構

👉 [查看本節練習題答案與詳細解析](#ans-sec-3)

---

<a id="sec-4"></a>
### 4. 記憶體階層、RAM/ROM 與 SSD (Memory Hierarchy, SRAM/DRAM & Storage)

> 📌 對應考點：`NB-CS-CON-029` ~ `032`, `042`, `043`, `045`, `NB-CS-072, 075–078`｜UST A4：`107 Q20`

#### 📌 核心概念
> 1. **記憶體階層金字塔（Memory Hierarchy）**：利用程式執行的**區域性（Locality）**——「常用的放快而貴的小空間，不常用的放慢而便宜的大空間」。
>    - 由塔頂至塔底（**速度由快至慢、每位元成本由高至低、容量由小至大**）：
>      $$\text{CPU Register} > \text{L1/L2/L3 Cache} > \text{Main Memory (RAM)} > \text{SSD / Flash} > \text{HDD (Magnetic Disk)} > \text{Magnetic Tape / Optical}$$
>    - 注意 `107 Q20`：若選項僅列 Tape、Cache、Optical、Flash（無 Register），則 **Cache** 是最快、最貴且容量相對最小者！另 `NB-CS-075`：RAM（ns）> Flash Disk（$\mu$s）> HDD（ms），勿被「**快閃**」名稱誤導。
>    - 註記（`NB-CS-CON-045`）：原筆記 p.8 末尾附帶的 Banker's Algorithm 索引屬於 **Chapter 3 作業系統（Deadlock Avoidance）**，本章不混雜。
> 2. **RAM（揮發性 Volatile，可讀寫）vs ROM（非揮發性 Non-Volatile，一般操作唯讀）**：
>    - **SRAM（Static RAM）**：使用**正反器（Flip-Flop，通常 6 個電晶體 6T）**儲存位元；**不需定期更新（Refresh）**、**速度極快**、電路密度低（容量小）、成本高、耗電相對低（靜態漏電外無刷新功耗）。主要用於 **CPU Cache**。**關鍵注意**：SRAM **是可讀寫記憶體，不是唯讀記憶體**（`NB-CS-072`）！
>    - **DRAM（Dynamic RAM）**：使用**電容（Capacitor + 1T）**儲存電荷；電荷會漏失故**必須定期充電更新（Refresh）**、速度遠慢於 SRAM、電路密度高（容量大）、價格便宜。主要用於 **Main Memory（主記憶體）**。
>    - **ROM 家族**（存放**韌體 Firmware**，如 BIOS，見 `NB-CS-078`）：
>      - **Mask ROM**：出廠時寫死，無法修改。
>      - **PROM（Programmable ROM）**：使用者可自行燒錄 **1 次**（OTP）。
>      - **EPROM（Erasable PROM）**：以**紫外線（UV）**照射抹除後可**多次**重寫。
>      - **EEPROM（Electrically EPROM）**：以**電流／電訊號**抹除後可**多次**重寫（Flash Memory 為其區塊抹除衍生技術）。
> 3. **HDD（傳統硬碟）vs SSD（固態硬碟）**：
>    - **HDD**：機械式結構（旋轉磁盤＋移動磁頭）、抗震差、速度慢（ms）、單位成本低、**故障時常較有機會資料救援**（物理損壞外）。
>    - **SSD**：電子式 NAND Flash 結構、抗震佳、無尋道延遲（$\mu$s）、單位成本較高、**故障時資料救援難度極高**；此外具有限寫入抹除壽命（P/E cycles），且**「SSD 不用做磁碟重組（Defragmentation）」**（`NB-CS-CON-097` 紅筆重點！因為無機械尋道延遲，重組只會白白消耗寫入壽命）。
>    - **NAND Flash 類型比較（SLC / MLC / TLC）**（`NB-CS-076`）：每 Cell 分別儲存 `1 / 2 / 3 bits`。
>      - **速度、壽命、成本、可靠性**：$\text{SLC} > \text{MLC} > \text{TLC}$（壽命約 10 萬 / 1 萬 / 1 千次）。
>      - **儲存密度（容量）與錯誤率**：$\text{SLC} < \text{MLC} < \text{TLC}$。

#### 📐 關鍵公式 / 定理
> - **每位元壓縮／階層成本權衡**：
>   - 單一 Flash Cell 可區分電壓狀態數 $= 2^b$（$b$ 為每 cell 儲存 bit 數）：SLC $= 2^1 = 2$ 態、MLC $= 2^2 = 4$ 態、TLC $= 2^3 = 8$ 態（狀態越密，電壓雜訊邊界越窄，故錯誤率越高、壽命越短）。
> - **有效存取時間（概念）**：透過將高頻存取資料置於上層快速記憶體，使平均存取速度逼近上層、單位成本逼近下層。量化公式見 [第 5 節 AMAT](#sec-5)。

#### 💡 重要觀念提醒
> | 比較項目 | SRAM | DRAM | ROM / EEPROM |
> | :--- | :--- | :--- | :--- |
> | **揮發性（斷電後資料）** | 揮發（消失） | 揮發（消失） | **非揮發（保留）** |
> | **可讀寫性** | 可讀寫 | 可讀寫 | 一般唯讀（EEPROM 可電抹重寫） |
> | **儲存元件** | Flip-Flop（正反器） | Capacitor（電容） | 熔絲／浮閘電晶體 |
> | **需否 Refresh** | **否** | **是（定期更新）** | 否 |
> | **存取速度** | **極快**（ns 以下至數 ns） | 較慢（數十 ns） | 讀慢、寫極慢 |
> | **主要用途** | Cache（快取） | Main Memory | Firmware / BIOS / Bootstrap |
>
> - **原筆記勘誤（`NB-CS-ERR-024`）**：原筆記 SRAM vs DRAM 比較表將「存取速度」完全寫反（誤標 DRAM 快、SRAM 慢）！**正解：SRAM 遠快於 DRAM**。
> - **原筆記勘誤（`NB-CS-ERR-162`）**：原題庫選項將 `MLC` 誤印為 `MCL`，正確縮寫為 **MLC（Multi-Level Cell）**。
> - **常見誤解**：`CD-RW` 可重複寫入（非唯讀）；`Magnetic Tape`（磁帶）為循序存取（Sequential Access），**沒有**對各區塊隨機定址的機制（`NB-CS-072`）。

#### 📊 範例
> **題目**：某嵌入式主機板設計者需要在 4 種記憶體／儲存元件中分配用途：(i) 128 KB L1 指令快取、(ii) 4 GB 系統執行期主記憶體、(iii) 2 MB 需支援線上韌體更新（OTA）的開機程式區、(iv) 1 TB 高頻寫入的工業黑盒子日誌碟（要求最高寫入壽命與最低錯誤率）。請依序選出最適合的元件並簡述關鍵理由。
>
> **逐步解析**：
> 1. **(i) L1 快取** → **SRAM**：速度極快、免 Refresh，適合追求極低延遲且容量較小的快取區。
> 2. **(ii) 4 GB 主記憶體** → **DRAM**：高密度、每 GB 成本低，雖需定期 Refresh 且較 SRAM 慢，但最適合大容量揮發性主記憶體。
> 3. **(iii) 可 OTA 更新開機韌體區** → **EEPROM / NOR Flash**：非揮發性（斷電保留開機碼）且可用電訊號多次抹除重寫，毋須如 EPROM 般拆機照紫外線，也不像 PROM 只能燒一次。
> 4. **(iv) 高壽命工業日誌碟** → **SLC SSD**：每 Cell 僅 1 bit（2 種電壓態），擁有最高的寫入耐久度（~10 萬次）、最低錯誤率與最佳寫入速度（雖成本高，但符合工業可靠度需求）。
>
> **最終答案**：(i) SRAM、(ii) DRAM、(iii) EEPROM/Flash、(iv) SLC SSD。

<a id="q-sec-4"></a>
#### ✏️ 練習題

**Q9.** 下列關於半導體記憶體與儲存裝置的敘述，何者**正確**？ `[Medium]`
(A) DRAM 使用 Flip-Flop 儲存資料故存取速度比 SRAM 快，主要用來實作 L1 Cache
(B) SRAM 屬於非揮發性唯讀記憶體（Read-Only Memory），斷電後資料不會消失
(C) 若要將 BIOS 韌體儲存於可透過**電訊號**多次抹除更新的非揮發性記憶體中，應選用 EEPROM 而非 PROM 或 UV-EPROM
(D) 磁帶（Magnetic Tape）支援硬體級隨機區塊定址，因此速度介於 RAM 與 Flash Disk 之間
(E) 依記憶體階層由快至慢排列為：Flash Disk > Main Memory (RAM) > Cache > Register

**Q10.** 某採購團隊評估 SSD 與 HDD，並檢視 SLC、MLC、TLC 三種 NAND Flash 規格。下列敘述何者**有誤**？ `[Medium]`
(A) SLC、MLC、TLC 的每 Cell 電壓狀態數分別為 2、4、8 種，因此錯誤率關係為 SLC < MLC < TLC
(B) SLC 在寫入壽命、存取速度與每 GB 成本上皆優於（大於／高於）MLC 與 TLC
(C) 由於 SSD 沒有機械式尋道延遲，作業系統應**避免**對 SSD 執行傳統磁碟重組（Defragmentation），以免無謂消耗寫入壽命
(D) 「將軟體程式燒錄或存入 ROM/EPROM/EEPROM」的產物稱為韌體（Firmware），常見代表為 BIOS
(E) SSD 相較 HDD 具有更好的抗震性與更快的隨機存取，且若 NAND 控制器或快閃顆粒發生故障，SSD 通常比 HDD 更容易進行資料救援

👉 [查看本節練習題答案與詳細解析](#ans-sec-4)

---

<a id="sec-5"></a>
### 5. 快取記憶體映射與命中率分析 (Cache Mapping, Tag/Index/Offset & 2D Array)

> 📌 對應考點：`NB-CS-CON-050`、`NB-CS-068` ~ `070`｜UST A4：`114 Q10, Q18`、`115 Q3`

#### 📌 核心概念
> 1. **快取映射三種架構（Cache Mapping）**：將主記憶體的某個 Block（Cache Line）對應到 Cache 的哪個位置。
>    - **直接映射（Direct-Mapped, 1-way）**：每個主記憶體 Block 只能放進**唯一指定**的 1 個 Line（$\text{Index} = \text{Block\#} \bmod \#\text{Lines}$）。硬體簡單、Hit Time 快，但易發生 **Conflict Miss**。
>    - **$k$-way 集合關聯（$k$-way Set-Associative）**：將 Cache 分成 $S$ 個 Set，每個 Set 包含 $k$ 個 Lines（Ways）。Block 固定映至 $\text{Set} = \text{Block\#} \bmod S$，但可放在該 Set 的任意一個 Way（需配合替換策略如 LRU/FIFO）。
>    - **全關聯（Fully Associative）**：視為 $S = 1$（單一 Set 包含全部 Lines），Block 可放任意位置。**無 Index 欄位**，但每次查找須平行比對所有 Tags，成本與耗電最高。
> 2. **位址欄位切分（Tag / Index / Offset）**：
>    - **Byte Offset（區塊內偏移）**：決定存取 Line 中的哪一個 Byte → $\log_2(\text{Block Size in Bytes})$ bits。
>    - **Index（組索引）**：決定屬於哪一個 Set → $\log_2(\text{Number of Sets})$ bits。
>    - **Tag（標籤）**：驗證該 Line 確實對應目前要求的記憶體區塊 → $\text{Total Address Bits} - \text{Index} - \text{Offset}$。
>    - **高頻陷阱（`114 Q10`）**：題目給「64-MiB 主記憶體、4-way、32 KiB Cache、64-B line，求 **32-bit 位址**中的 Tag 位元數」。`64 MiB`（26 bits）是**干擾項**！題目明確指定 `32-bit address`，故 $\text{Offset}=6$、$\text{Sets}=\frac{32\text{ KiB}}{64\text{ B}\times 4}=128=2^7 \implies \text{Index}=7$、$\text{Tag}=32-7-6=\mathbf{19\text{ bits}}$（而非 $26-7-6=13$）。
> 3. **Cache Hit / Miss 追蹤與空間局部性（Spatial Locality）**：
>    - 首次存取某 Cache Line 會觸發 **Cold / Compulsory Miss**，硬體會將**整個 Cache Line** 從主記憶體搬入 Cache，使同一 Line 上的相鄰元素後續存取皆為 **Hit**！
>    - 例如 `115 Q3`：4-B `int` 陣列、`16-B` Cache Line（每條 Line 容納 $16/4 = 4$ 個 `int`），且 `A[0]` 對齊 Line 開頭。依序存取 `A[0], A[1], A[2], A[3], A[4]` → `A[0]` 載入 `{A[0]..A[3]}` (**M**)，`A[1..3]` 全中 (**H, H, H**)，`A[4]` 落入下一條 Line (**M**) → **`M, H, H, H, M`**。
> 4. **二維陣列 Row-Major vs Column-Major Cache Miss（`114 Q18` 高頻深水區！）**：
>    - C/C++ 預設採 **Row-Major（列優先）** 連續儲存：`A[r][c]` 位址為 `base + (r * N_col + c) * sizeof(T)`。
>    - **橫讀（Row-major traversal）**：步距 Stride = `sizeof(T)`（連續），每條 64-B Line 裝進 16 個 `int`，Miss Rate 僅 $1/16 = 6.25\%$！
>    - **直讀（Column-major traversal）**：步距 Stride = $N_{\text{col}} \times \text{sizeof}(T)$。在 `114 Q18`（`1024×1024` `int`、64-B line、32 KB L1）中，每列寬度 $= 1024 \times 4 = 4096\text{ B} = 64\text{ lines} \gg 64\text{ B}$！因此讀取第一行 `A[0][0], A[1][0], ..., A[1023][0]` 時，**每一次存取都跳到全新的一條 Cache Line** → **1024 次全 Miss**（即使 L1 足夠容納 512 條 lines，整個矩陣直讀也因 `1024 > 512` 發生 LRU/Conflict thrashing，產生 `1,048,576` 次 100% Miss！）。
>    - **審慎批判**：若語言改採 Fortran/MATLAB 的 **Column-Major 儲存**，直讀第一行反而會連續存取（僅 64 Miss）；但 `114 Q18` 選項最低為 `1024`，證實考題預設 **Row-Major 儲存**（C/C++ 慣例）。
> 5. **寫入策略（Write Policies）**：
>    - **Write-Through**：寫入 Cache 時**同時立即寫回**主記憶體（一致性簡單，但匯流排寫入頻寬壓力大，常配 Write Buffer）。
>    - **Write-Back**：寫入時**僅更新 Cache** 並將該 Line 的 **Dirty Bit（髒位元）設為 1**；等到該 Line **被置換（Evict）時**才寫回主記憶體（勘誤 `NB-CS-ERR-003`：原筆記簡寫為「批次／週期回寫」不夠精確，實務上是以 **evict** 為回寫時機，且需多 1 bit dirty bit）。
> 6. **替換與平均存取時間**：Set-Associative Miss 時常見替換策略為 **LRU（Least Recently Used）**、FIFO、Random；效能指標為 **AMAT（Average Memory Access Time）**。

#### 📐 關鍵公式 / 定理
> - **Set 數量與欄位公式**（設位址寬度 $A$ bits、Cache 資料容量 $C$ B、Line 大小 $B$ B、關聯度 $k$-way）：
>   $$\text{Offset} = \log_2 B, \qquad S = \frac{C}{B \times k}, \qquad \text{Index} = \log_2 S, \qquad \text{Tag} = A - \text{Index} - \text{Offset}$$
> - **反推 Cache 資料容量**：
>   $$C = 2^{\text{Index}} \times k \times 2^{\text{Offset}}\ \text{(Bytes)}$$
> - **Cache 總硬體 SRAM 位元數**（含管理位元，假設 Write-Back）：
>   $$\text{Total Bits} = \#\text{Lines} \times \left(\text{Valid}_{1} + \text{Dirty}_{1} + \text{Tag} + 8B\right)$$
> - **AMAT（單層與雙層）**：
>   $$\text{AMAT}_{1} = t_{\text{hit},L1} + m_{L1} \times \text{Miss Penalty}_{L1}$$
>   $$\text{AMAT}_{2} = t_{\text{hit},L1} + m_{L1,\text{local}} \times \left(t_{\text{hit},L2} + m_{L2,\text{local}} \times \text{Miss Penalty}_{L2}\right)$$
>   - **Global Miss Rate** $= m_{L1,\text{local}} \times m_{L2,\text{local}}$（對 L2 而言，Local Miss Rate 是「沒中 L1 的存取當中，又沒中 L2 的比例」）。
> - **Row-Major 2D 陣列跨列跳距**：
>   $$\text{Stride}_{\text{col-traversal}} = N_{\text{col}} \times \text{sizeof}(T)$$
>   若 $\text{Stride} \ge B$，單一行讀取的 Compulsory Miss 數 $\approx N_{\text{row}}$（100% miss）。

#### 💡 重要觀念提醒
> | 原筆記勘誤編號 | 錯誤寫法 | 正確算式與觀念 |
> | :--- | :--- | :--- |
> | **`NB-CS-ERR-159`** | `32 - 15 - 4 = 17`（誤把 Cache Size 指數 `15` 當減數） | `32 - 15 - 4 = 13` 才對！正確算式應減去 **Index (11)**：`32 - 11 - 4 = 17 bits`（`NB-CS-068`） |
> | **`NB-CS-ERR-160`** | 題目寫 `2^2-way` (4-way)，計算卻誤除以 `2^1` 得 `128 KiB` | 必須除以 $2^2$：$\frac{2^C}{2^6 \cdot 2^2} = 2^{10} \implies C = 18$，即 **`256 KiB`**（`NB-CS-070`） |
> | **`NB-CS-ERR-003`** | Write-back 寫成「批次／週期回寫」 | Write-back 僅在資料更新時設 **Dirty Bit = 1**，待該 Line **被置換（Evict）** 時才回寫主記憶體 |
>
> - **記憶口訣**：「**組數先除 Block 再除 Way，Tag 永遠是總位元減 Index 減 Offset**」；「**C 陣列橫讀賺局部，直讀跨列全 Miss**」。
>
> 🔗 **關聯**：Chapter 5 — [陣列定址（Row-Major vs Column-Major 地址公式）]（理解 `A[i][j]` 記憶體偏移推導）；本章 [第 2 節](#sec-2)（Byte-addressable 定址空間）。

#### 📊 範例
> **題目**：某 32-bit 位址系統使用 `64 KiB`、`4-way Set-Associative`、`Write-Back` L1 資料快取，Cache Line（Block）大小為 `32 B`。請求：
> (1) `Offset`、`Index`、`Tag` 各佔幾個 bits？
> (2) 若每條 Cache Line 除了資料與 Tag 外，還需 `1` bit Valid、`1` bit Dirty（暫不計 LRU bits），則實作此快取共需多少 **總 SRAM 位元數**與 **額外管理開銷比例（Overhead %）**？
>
> **逐步解析**：
> 1. **欄位切分**：
>    - Block Size $= 32\text{ B} = 2^5\text{ B} \implies \text{Offset} = \mathbf{5\text{ bits}}$。
>    - 總 Lines 數 $= \frac{64 \times 1024}{32} = 2048$ Lines。
>    - Set 數 $S = \frac{2048}{4} = 512 = 2^9 \implies \text{Index} = \mathbf{9\text{ bits}}$。
>    - $\text{Tag} = 32 - 9 - 5 = \mathbf{18\text{ bits}}$。
> 2. **總 SRAM 位元數**：
>    - 每條 Line 資料位元 $= 32 \times 8 = 256$ bits。
>    - 每條 Line 總位元 $= 1\text{ (Valid)} + 1\text{ (Dirty)} + 18\text{ (Tag)} + 256\text{ (Data)} = 276$ bits。
>    - 總 SRAM 位元 $= 2048 \times 276 = \mathbf{565{,}248\text{ bits}}$（$= 70{,}656\text{ B} = 69.00\text{ KiB}$）。
>    - 純資料位元 $= 64 \times 1024 \times 8 = 524{,}288$ bits。
>    - 額外開銷比例 $= \frac{565{,}248 - 524{,}288}{524{,}288} = \frac{40{,}960}{524{,}288} \approx \mathbf{7.81\%}$。
>
> **最終答案**：(1) Offset = 5、Index = 9、Tag = 18 bits；(2) 565,248 bits（69.00 KiB），Overhead ≈ 7.81%。

<a id="q-sec-5"></a>
#### ✏️ 練習題

**Q11.** 某初始為空的 `2-way Set-Associative Cache` 共有 `4` 個 Sets（總計 8 個 Blocks），採用 **LRU（Least Recently Used）** 替換策略。CPU 依序存取下列 **Block 編號**：`1, 5, 1, 9, 5, 13, 9, 2, 6, 2`（對應 `Set = Block mod 4`、`Tag = floor(Block / 4)`）。請問共有幾次 **Hit**？且若改用「**同容量 8 個 Sets 的 Direct-Mapped Cache**」執行同一序列，Hit 次數會變成多少？ `[Hard]`
(A) 2-way LRU：4 Hits；Direct-Mapped：2 Hits
(B) 2-way LRU：2 Hits；Direct-Mapped：4 Hits
(C) 2-way LRU：2 Hits；Direct-Mapped：2 Hits
(D) 2-way LRU：3 Hits；Direct-Mapped：4 Hits
(E) 2-way LRU：4 Hits；Direct-Mapped：4 Hits

**Q12.** 某系統僅有 L1 Cache 時，L1 Hit Time = `1 ns`、L1 Local Miss Rate = `8%`、主記憶體存取時間（Miss Penalty）= `100 ns`。現加入 L2 Cache（Hit Time = `10 ns`、L2 **Local** Miss Rate = `25%`，若 L2 Miss 才去存取 `100 ns` 主記憶體；各層獨立計算）。請問加入 L2 後的 **AMAT** 與 **Global Miss Rate** 各為何？ `[Medium]`
(A) 單層 9.0 ns → 雙層 3.8 ns；Global Miss Rate = 2.0%
(B) 單層 9.0 ns → 雙層 4.3 ns；Global Miss Rate = 2.0%
(C) 單層 8.0 ns → 雙層 3.8 ns；Global Miss Rate = 25.0%
(D) 單層 9.0 ns → 雙層 11.8 ns；Global Miss Rate = 2.0%
(E) 單層 9.0 ns → 雙層 3.8 ns；Global Miss Rate = 33.0%

**Q13.** 某 C 程式宣告 `double A[256][256];`（每個 `double` 佔 `8 Bytes`，採 Row-Major 連續儲存，`A[0][0]` 對齊 Cache Line 開頭）。處理器配備初始為空的 `16 KiB` Direct-Mapped L1 Cache，Line Size = `64 Bytes`。下列敘述何者**正確**？ `[Hard]`
(A) 讀完第一列 `A[0][0..255]` 會發生 `256` 次 Miss，因為每條 Line 只裝得下 1 個 `double`
(B) 讀完第一行 `A[0..255][0]`（stride = 2048 B）只會發生 `32` 次 Miss
(C) 以 Column-Major 順序走訪**整個**矩陣共發生 `65,536` 次 Miss（100% Miss）；而改用 Row-Major 順序走訪整個矩陣僅發生 `8,192` 次 Miss（12.5% Miss）
(D) 以 Row-Major 順序走訪整個矩陣會因為 Conflict Miss 產生 `65,536` 次 Miss
(E) 把 Cache 大小加倍成 `32 KiB` 後，Column-Major 走訪**第一行** `A[0..255][0]` 的 Miss 次數就會從 `256` 驟降為 `32`

👉 [查看本節練習題答案與詳細解析](#ans-sec-5)

---

<a id="sec-6"></a>
### 6. I/O 定址方式：Isolated I/O vs Memory-Mapped I/O (MMIO)

> 📌 對應考點：`NB-CS-CON-033`｜UST A4：`107 Q11`、`112 Q2`

#### 📌 核心概念
> CPU 與周邊裝置的控制器（Device Controller）內部暫存器（如 Data、Status、Control Register）溝通時，有兩種硬體定址架構：
> 1. **隔離式 I/O（Isolated I/O / Port-Mapped I/O）**：
>    - I/O 裝置與主記憶體使用**各自獨立的位址空間**，因此 I/O 位址編號（Port）可以和記憶體位址重疊（例如 I/O port `500` 與 Memory address `500` 並存）。
>    - 優點：**不佔用**寶貴的主記憶體定址空間。
>    - 缺點：需要**專用的 I/O 指令**（如 x86 的 `IN` / `OUT`）與額外控制訊號（如 `M/IO#`）來區分目前存取的是記憶體還是 I/O 埠。
> 2. **記憶體映射 I/O（Memory-Mapped I/O, MMIO）**：
>    - 將 I/O 裝置的控制／資料暫存器**直接映射（map）進同一個主記憶體位址空間**（`107 Q11`：*devices and memory using the same address space*）。
>    - 優點：**不需專用 I/O 指令**，可直接使用一般存取記憶體的指令（如 `LOAD`/`STORE`、指標讀寫與算術運算）操作周邊裝置，硬體與 ISA 設計較精簡（常見於 ARM、RISC-V）。
>    - 缺點：**會消耗一部分原本可用的主記憶體位址空間**，且映射區必須設定為不可快取（Uncacheable，在 C 語言中搭配 `volatile` 避免編譯器最佳化掉重複讀取！）。

#### 📐 關鍵公式 / 定理
> - **MMIO 可支援的最大 I/O 控制器數量**（`112 Q2` 模型）：
>   $$\text{Available I/O Space} = 2^{n} - M_{\text{RAM}}$$
>   $$\#\text{Controllers} = \left\lfloor \frac{2^{n} - M_{\text{RAM}}}{R_{\text{per\_ctrl}} \times s_{\text{reg}}} \right\rfloor$$
>   - $n$：位址線位元數（總定址空間 $2^n$ 個最小定址單位）。
>   - $M_{\text{RAM}}$：實體主記憶體佔用的定址單位數。
>   - $R_{\text{per\_ctrl}}$：每個 I/O 控制器包含的暫存器數量。
>   - $s_{\text{reg}}$：每個暫存器佔用的最小定址單位數（若題目給 Word-addressable 且每暫存器 1 word，則 $s_{\text{reg}} = 1$）。

#### 💡 重要觀念提醒
> | 比較項目 | Isolated I/O（Port-Mapped） | Memory-Mapped I/O（MMIO） |
> | :--- | :--- | :--- |
> | **位址空間** | I/O 與 Memory **分離** | I/O 與 Memory **共用同一空間**（`107 Q11`） |
> | **是否佔用記憶體位址空間** | **否** | **是** |
> | **所需指令** | 需**專用 I/O 指令**（如 `IN`/`OUT`） | **共用**一般記憶體指令（`LW`/`SW`） |
> | **控制邏輯／代表架構** | 需區分 I/O vs MEM 控制線（傳統 x86 仍保留相容） | 指令集簡潔、現代主流（ARM、RISC-V、PCIe BAR） |
>
> - **常見錯誤**：在 MMIO 計算題（如 `112 Q2`：`10 bits`、RAM 最多 `1000 words`、每控制器 `2 regs`）中，誤把 $2^{10}$ 記成 `1000` 而算出 `0` 個控制器！切記 $2^{10} = \mathbf{1024}$，剩下 $1024 - 1000 = 24$ words，除以 `2` 得 **`12` 個控制器**。
> - **雙語陷阱**：`107 Q11 (C)`「repeatedly check the status flags」描述的是 **Polling**，與 MMIO 無關。
>
> 🔗 **關聯**：Chapter 4 — C 語言 `volatile` 關鍵字（`113 Q2`：MMIO 暫存器在 C 中必須宣告 `volatile` 防止編譯器快取於暫存器）；本章 [第 2 節](#sec-2)（Address Bus 寬度決定 $2^n$）。

#### 📊 範例
> **題目**：某 12-bit 位址線、採 **Word-addressable** 的微控制器使用 Memory-Mapped I/O。系統最多裝配 `4000 words` 實體 RAM，剩餘定址空間全部保留給 I/O 控制器；若每個控制器具有 `4` 個暫存器（每個暫存器佔 `1 word`），此系統最多可連接幾個 I/O 控制器？
>
> **逐步解析**：
> 1. 總定址空間 $= 2^{12} = \mathbf{4096\text{ words}}$。
> 2. 扣除主記憶體佔用空間：$4096 - 4000 = \mathbf{96\text{ words}}$ 可供 I/O 控制器使用。
> 3. 每個控制器需 `4 words`，故最大控制器數量 $= \frac{96}{4} = \mathbf{24}$ 個。
>
> **最終答案**：24 個控制器。

<a id="q-sec-6"></a>
#### ✏️ 練習題

**Q14.** 下列關於 Memory-Mapped I/O（MMIO）與 Isolated I/O 的比較敘述，何者**正確**？ `[Medium]`
(A) Isolated I/O 將裝置暫存器映射到主記憶體位址空間中，會縮減可用主記憶體的位址空間
(B) MMIO 讓 CPU 必須不斷輪詢狀態旗標（status flags），無法支援中斷驅動（interrupt-driven）I/O
(C) MMIO 與主記憶體共用同一位址空間與存取指令（如 `LOAD`/`STORE`），因此不需要額外的專用 `IN`/`OUT` I/O 指令
(D) 在 Isolated I/O 系統中，Port 位址 `0x03F8` 與主記憶體位址 `0x03F8` 絕對不能同時存在
(E) 現代 RISC-V 與 ARM 處理器主要採用 Isolated I/O 以避免記憶體映射區的快取一致性問題

**Q15.** 某系統使用 **16-bit Byte-addressable** 位址匯流排與 Memory-Mapped I/O，配置 `60 KiB` 實體 RAM（$1\text{ KiB}=1024\text{ B}$），剩餘位址空間全部用來映射 I/O 控制器。每個 I/O 控制器皆有 `8` 個暫存器。請問：(i) 若每個暫存器為 **1 Byte** 寬；(ii) 若每個暫存器為 **4 Bytes** 寬（對齊且不重疊），兩種情況下最多各可存取幾個 I/O 控制器？ `[Hard]`
(A) (i) 512 個；(ii) 128 個
(B) (i) 500 個；(ii) 125 個
(C) (i) 512 個；(ii) 256 個
(D) (i) 1024 個；(ii) 256 個
(E) (i) 64 個；(ii) 16 個

👉 [查看本節練習題答案與詳細解析](#ans-sec-6)

---

<a id="sec-7"></a>
### 7. I/O 處理、中斷、雙重模式與開機流程 (Polling/Interrupt/DMA, Dual Mode & Bootstrap)

> 📌 對應考點：`NB-CS-CON-029, 034–036, 043`、`NB-CS-079, 080, 083, 084`｜UST A4：`107 Q8`、`111 Q6`

#### 📌 核心概念
> 1. **三種 I/O 處理機制（Polling vs Interrupt vs DMA）**：
>    - **Polling I/O（輪詢／Programmed I/O／Busy Waiting I/O）**：CPU 發出 I/O 命令後，持續執行迴圈讀取裝置狀態暫存器檢查是否完成，導致 **CPU 陷入忙碌等待（Busy Waiting）**，**不會**主動切換給其他行程 $P_2$（`NB-CS-080`、勘誤 `NB-CS-ERR-037`）。
>    - **Interrupt-Driven I/O（中斷式 I/O）**：CPU 發出命令後即可切換去執行其他行程（如 $P_2$），由 **Device Controller** 監控 I/O；完成時向 CPU 發送 **Interrupt Signal（中斷訊號）**（`111 Q6`）。
>      - **OS 處理中斷（ISR）標準流程**：(1) 保存 $P_2$ 狀態並暫停；(2) 查詢**中斷向量表（Interrupt Vector Table, IVT）**找到對應的 **ISR（Interrupt Service Routine）** 入口位址；(3) 執行 ISR（如搬移完成資料、喚醒 $P_1$ 設為 **Ready**）；(4) 恢復現場，回到 $P_2$ 繼續執行（或交由排程器決定）。
>    - **DMA（Direct Memory Access，直接記憶體存取）**：用於大量區塊資料傳輸。CPU 只需設定來源位址、目的位址與傳輸長度，後續由 **DMA Controller 直接在主記憶體與 I/O 裝置間搬運資料，CPU 完全不逐字節參與**，整批傳完才發 1 次中斷！匯流排使用權優先權：**`DMA > CPU`**。
>      - **Cycle Stealing（週期竊取）**（勘誤 `NB-CS-ERR-038`：非 `Cycle Steeling`）：DMA 趁 CPU 在不需要存取記憶體匯流排的管線階段（如內部 `EX`/`DE`）暫借匯流排週期傳送資料，對 CPU 造成極小干擾。
> 2. **中斷分類**：
>    - **NMI（Non-Maskable Interrupt，不可遮蔽中斷）**：最高緊急層級硬體中斷（如硬體致命錯誤、電源故障），軟體不可關閉遮蔽。
>    - **IRQ（Interrupt Request，中斷請求）**（勘誤 `NB-CS-ERR-038`：非 `Interrupt Quest`）：一般可遮蔽硬體中斷（分為 CPU 外部 External IRQ，如 Disk/Timer/Keyboard；部分教材亦把除零／溢位等例外列入內部同步中斷）。
>    - **Trap（陷阱／軟體中斷 Software Interrupt）**：由程式指令主動觸發或錯誤引發（如 **System Call**、除零錯誤）。
> 3. **雙重模式（Dual Mode）與硬體保護**：
>    - 為防止使用者程式直接操作硬體或破壞核心，CPU 硬體設 Mode Bit 區分 **User Mode（使用者模式）** 與 **Kernel / Monitor Mode（核心／系統模式）**。
>    - **特權指令（Privileged Instruction）**（勘誤 `NB-CS-ERR-039`：非 `Priviledge`）：如直接 I/O、關中斷、修改 Timer、修改 Page Table 基底暫存器、切換模式等，**僅限 Monitor Mode 執行**；若 User Mode 嘗試執行會觸發 Trap 交給 OS 攔截。
> 4. **開機流程（Bootstrap & BIOS）**：
>    - 通電後 CPU 執行存放於**非揮發性 ROM（或現代 UEFI Flash）**中的 **Bootstrap Program（開機啟動程式）**（`107 Q8`：第一階段必為 **Bootstrap program in ROM**，絕非硬碟！）。
>    - **BIOS 五大功能**：(1) **POST**（Power-On Self-Test，開機自我測試）；(2) 硬體初始化；(3) 記錄／讀取系統設定值（CMOS/NVRAM）；(4) 提供底層常駐程式（如基本 ISR 服務）；(5) 將磁碟中的 OS Kernel 載入主記憶體（Monitor Area）並移交控制權。
> 5. **並列（Parallel）vs 序列（Serial）與常見介面**：
>    - **並列介面（Parallel）**：同一時脈週期**同時傳輸多個位元（數條資料線）**，但因訊號間的**時序偏移（Clock Skew）與串音（Crosstalk）**，僅適合**短距離**傳輸。代表：`LPT`、傳統 `IDE/PATA`、傳統 **`SCSI`**（`NB-CS-084`）。
>    - **序列介面（Serial）**：一次傳輸 **1 個位元**，抗干擾與同步容易，支援**較長距離**與極高現代頻寬。代表：`RS-232`（`NB-CS-079`）、`USB`、`SATA`、`SAS`（Serial Attached SCSI）、`IEEE 1394`、`PCIe`。
>    - **視訊介面**（`NB-CS-083`）：**`D-Sub (VGA)`** 為**類比**訊號；`HDMI`、`DisplayPort`、**`DVI-D`**（Digital）為純**數位**訊號（註：`DVI-A` 純類比、`DVI-I` 數位+類比）。
>    - **USB 速率整理**（`NB-CS-CON-029`）：USB 2.0 = `480 Mbps`、USB 3.0（USB 3.2 Gen 1）= `5 Gbps`（筆記標約 4800 Mbps，實務常記 5 Gbps）、USB 3.1（Gen 2）= `10 Gbps`、USB 3.2（Gen 2×2）= `20 Gbps`。

#### 📐 關鍵公式 / 定理
> - **I/O CPU 開銷直覺比較**（搬運 $N$ bytes、每單位 CPU 處理時間 $t_c$、中斷／DMA 初始化固定開銷 $t_s$）：
>   - Polling：CPU 全程佔用 $\propto N \times t_{\text{wait}}$（最浪費 CPU）。
>   - Interrupt：每傳 1 byte（或 1 word）觸發 1 次中斷，CPU 耗時 $\approx N \times t_{\text{ISR}}$。
>   - DMA：整批傳送僅 1 次設定與 1 次完成中斷，CPU 耗時 $\approx t_{\text{setup}} + t_{\text{ISR}}$（$O(1)$，與 $N$ 無關！）。

#### 💡 重要觀念提醒
> | 原筆記勘誤編號 | 錯誤內容 | 正確觀念 |
> | :--- | :--- | :--- |
> | **`NB-CS-ERR-037`** | Polling 流程寫「CPU 切給 $P_2$」 | **錯！** Polling 是 Busy Waiting，**不會**切給 $P_2$；切給 $P_2$ 是 **Interrupt I/O** 的流程 |
> | **`NB-CS-ERR-038`** | 誤拼 `Cycle Steeling`、`Interrupt Quest` | 正確拼寫：**`Cycle Stealing`**、**`IRQ (Interrupt Request)`** |
> | **`NB-CS-ERR-039`** | 誤拼 `Priviledge Instruction` | 正確拼寫：**`Privileged Instruction`** |
> | **`NB-CS-ERR-163`** | 附表將「並列」與「序列」的位元數與距離**完全對調** | **並列**：多 bit、**短**距離（LPT, IDE, SCSI）；**序列**：1 bit、**較長**距離（RS-232, USB, SATA, SAS） |
>
> - **記憶口訣**：「**Polling 死等、Interrupt 等完喊、DMA 整批偷週期**」；「**並列多線走不遠，序列單線跑得遠**」。
>
> 🔗 **關聯**：Chapter 3 — 作業系統行程狀態轉移（I/O 完成後由 Waiting 進 **Ready**，非直接 Running，`115 Q5`）、Fence/Base-Limit 記憶體保護與 System Call 模式切換；本章 [第 6 節](#sec-6)。

#### 📊 範例
> **題目**：某系統需將磁碟上的 `64 KB`（$65{,}536\text{ B}$）影像檔讀入主記憶體，已知每觸發一次中斷（保存現場＋ISR＋恢復現場）需耗時 `200` 個 CPU cycles；若採 DMA，前置設定暫存器需 `1000` cycles，且整批完成後僅觸發 `1` 次中斷。在 `1 GHz` CPU 上，若採「每 4 Bytes 觸發一次中斷」的 Interrupt-Driven I/O 與 DMA 相比，各佔用 CPU 多少時間？
>
> **逐步解析**：
> 1. **Interrupt-Driven I/O**：中斷次數 $= \frac{65{,}536}{4} = 16{,}384$ 次；CPU 耗時 $= 16{,}384 \times 200 = 3{,}276{,}800$ cycles。在 $1\text{ GHz}$（$1\text{ cycle}=1\text{ ns}$）下為 **$\mathbf{3.2768\text{ ms}}$**。
> 2. **DMA**：CPU 耗時 $= 1000 + 200 = 1200$ cycles $= \mathbf{1.2\ \mu\text{s}}$（其餘資料搬移由 DMA 控制器透過 Cycle Stealing 完成，CPU 可執行其他行程）。
> 3. **倍數差**：CPU 開銷差距高達 $\frac{3{,}276{,}800}{1200} \approx \mathbf{2731\times}$！
>
> **最終答案**：Interrupt-Driven 佔用 CPU `3.2768 ms`；DMA 僅佔用 CPU `1.2 μs`。

<a id="q-sec-7"></a>
#### ✏️ 練習題

**Q16.** 下列關於 Polling、Interrupt-Driven I/O 與 DMA 的敘述，何者**正確**？ `[Medium]`
(A) 在 Polling（Programmed I/O）模式下，一旦 $P_1$ 發出磁碟請求，OS 會立刻把 CPU 切換給 $P_2$，直到裝置通知完成
(B) DMA 傳輸時 CPU 仍需逐個 Byte 搬運資料，但優先權為 `CPU > DMA`
(C) Cycle Stealing（週期竊取）是指 DMA 控制器利用 CPU 未佔用記憶體匯流排的時脈週期來搬運資料，且裝置完成 I/O 後會發送 Interrupt Signal 通知處理器
(D) `NMI`（Non-Maskable Interrupt）屬於軟體主動觸發的系統呼叫中斷，可由 User Mode 程式自行遮蔽
(E) `Trap` 是指不可遮蔽的硬體晶片損毀緊急中斷

**Q17.** 關於系統保護（Dual Mode）與電腦開機（Bootstrap）流程，下列敘述何者**錯誤**？ `[Medium]`
(A) 在 Dual Mode 下，關中斷、設定 Timer 或直接操作硬體 I/O 等特權指令（Privileged Instructions）只能在 Monitor / Kernel Mode 執行
(B) 現代作業系統通電後第一階段載入並執行的程式是存放在非揮發性 **ROM**（或 UEFI Flash）中的 Bootstrap Program
(C) POST（開機自我測試）、硬體初始化、提供底層常駐程式與載入作業系統皆屬於 BIOS 的核心功能
(D) 若 User Mode 程式非法執行特權指令，硬體不會執行該指令，而是觸發 Trap 將控制權交給作業系統處理
(E) 為了方便更新開機程序，電腦通電後 CPU 的第一個指令必定直接從硬碟（HDD）的 Boot Manager 讀取執行，不需經過 ROM

**Q18.** 檢視下列傳輸介面與視訊介面之分類，何組敘述**完全正確**？ `[Medium]`
(A) 並列介面同時傳多個位元且適合長距離傳輸；`RS-232` 與 `USB` 屬於並列介面
(B) 傳統 `SCSI` 與 `LPT` 屬於並列介面（多 bit、短距離）；`RS-232`、`SATA`、`SAS`、`USB` 屬於序列介面（1 bit、較長距離）
(C) `SATA` 的 S 代表 Synchronous，屬並列硬碟介面；`SAS` 則是類比視訊介面
(D) `HDMI`、`DisplayPort` 與 `DVI-D` 皆傳輸類比視訊訊號；`D-Sub (VGA)` 傳輸純數位訊號
(E) USB 3.0 最高傳輸速率僅 `480 Mbps`，低於 USB 2.0 的 `5 Gbps`

👉 [查看本節練習題答案與詳細解析](#ans-sec-7)

---

<a id="sec-8"></a>
### 8. 磁碟管理、檔案配置與 RAID (Disk Access Time, RAID 0–6 & Disk Scheduling)

> 📌 對應考點：`NB-CS-CON-037–041, 043, 097, 098`、`NB-CS-066, 067, 081`｜UST A4：`105 Q7`

#### 📌 核心概念
> 1. **磁碟物理結構層級（由小至大）**：
>    $$\text{Sector（磁區，最小讀寫單位）} < \text{Cluster（磁叢，多個連續磁區）} < \text{Track（磁軌，單一圓周）} < \text{Cylinder（磁柱，所有磁面同半徑磁軌垂直集合）}$$
>    另 **Surface（磁面）** 為同盤面所有 Track 的水平集合。
> 2. **磁碟存取時間（Disk Access Time）與 RPM vs PPM**：
>    - 由三部分相加：**Seek Time**（尋道／搜尋時間，磁頭移至目標磁軌）＋ **Rotational Latency**（旋轉延遲，等待目標磁區轉到磁頭下方；平均為 **半圈 = 0.5 轉**）＋ **Transfer Time**（資料實際讀寫與傳輸時間）。
>    - **RPM**（Revolutions / Rotate Per Minute，磁碟每分鐘轉速）切勿與印表機 **PPM**（Pages Per Minute，每分鐘列印頁數）混淆。
> 3. **檔案配置方法（File Allocation Methods，`NB-CS-CON-097`）與檔案結構（`105 Q7`）**：
>    - **Contiguous Allocation（連續配置）**：需連續空閒區塊，隨機存取極快 $O(1)$，但會產生**外部碎裂**（解法：Compaction / Disk Defragmentation；**SSD 不用重組**！）。
>    - **Linked Allocation（鏈結配置）**：有空間即可配置（**無外部碎裂**），但隨機存取慢 $O(n)$；常見改良變形為 **FAT（File Allocation Table）**，將指標集中放記憶體表格中。
>    - **Indexed Allocation（索引配置）**：建立 Index Block 記錄各資料塊位置，支援直接／隨機存取 $O(1)$ 且無外部碎裂（如 Unix `inode`）。
>    - **辨析 `105 Q7` 檔案結構**：`Sequential file` 只能循序存取（非隨機）；`Hashed file` 才使用數學雜湊函數將 key 映射成位址（不是 Indexed file）。
> 4. **RAID（Redundant Array of Independent Disks）**：
>    - 目的：將多顆實體硬碟整合成單一邏輯磁碟，提升**效能（速度）**、**資料安全性**與**容錯性（Fault Tolerance）**。**紅筆重點**：RAID **與單顆硬碟物理壽命（Disk Life）無關**！
>    - **RAID 0（Striping）**：切割條帶化平行讀寫，速度最快、空間利用率 $100\%$，但**無任何容錯能力**（壞 1 顆全滅）。最少 **2 顆**。
>    - **RAID 1（Mirroring）**：鏡像備份，最安全，空間利用率僅 **$50\%$**（`NB-CS-081`），最少 **2 顆**（若 $N=2m$ 顆做鏡像對則可用 $N/2$ 顆）。
>    - **RAID 0+1 / 1+0**：結合 Striping 與 Mirroring，最少 **4 顆**，空間利用率 $50\%$（`RAID 0+1` 先做 RAID 0 再鏡像；`RAID 10` 先鏡像再條帶化，後者對多碟同時損壞的容忍度較高）。
>    - **RAID 3 vs RAID 4**（勘誤 `NB-CS-ERR-157`）：兩者皆使用**獨立單一 Parity 碟**（均容錯 1 顆、可用 $N-1$、最少 **3 顆**），**差異在於切割粒度**——**RAID 3 以 Bit/Byte** 為單位（需同步旋轉、小隨機寫入效能最差）；**RAID 4 以 Block** 為單位。但兩者都存在獨立 Parity 碟的寫入瓶頸。
>    - **RAID 5**：以 **Block** 為單位，將單一 **Parity 分散儲存於各顆磁碟**（解決 RAID 4 單碟瓶頸），可用空間 **$N-1$**（`NB-CS-067`），容錯 **1 顆**，最少 **3 顆**。
>    - **RAID 6**：使用**雙同位元（Dual Parity，如 Reed-Solomon Code）**分散儲存，可用空間 **$N-2$**，容錯 **2 顆**，最少 **4 顆**。
> 5. **六大磁碟排班演算法（Disk Scheduling，`NB-CS-CON-098`）**：
>    - **FCFS**：依請求到達順序服務（公平、無飢餓，但尋道距離通常最大）。
>    - **SSTF（Shortest Seek Time First）**：每次挑選離目前磁頭最近的請求（類似 SJF，移動短但遠端請求可能 **Starvation**）。
>    - **SCAN（電梯演算法）**：雙向來回掃描，**必碰磁碟兩端邊界**（`0` 或 `Max`）才折返。
>    - **C-SCAN（Circular SCAN）**：單向服務，碰到邊界後**直接跳回另一端邊界**繼續同向服務（等待時間比 SCAN 更均勻）。
>    - **LOOK**：雙向掃描，只走到該方向**最遠的請求**就折返（**不碰邊界**）。
>    - **C-LOOK**：單向服務，走到該方向最遠請求後**跳回另一端最遠請求**（**不碰邊界**）。

#### 📐 關鍵公式 / 定理
> - **平均磁碟存取時間**：
>   $$\text{Average Access Time} = \text{Avg Seek Time} + \frac{1}{2} \times \frac{60}{\text{RPM}}\text{ (s)} + \frac{\text{Data Size}}{\text{Transfer Rate}}$$
>   - 換算毫秒：$T_{\text{rot,avg}}\text{ (ms)} = \frac{30{,}000}{\text{RPM}}$（如 7200 RPM $\implies \frac{30000}{7200} = 4.167\text{ ms}$）。
> - **RAID 可用空間與容錯總表**（設共 $N$ 顆相同容量 $D$ 的硬碟）：
>
> | 等級 | 技術特徵與粒度 | 最少磁碟數 | 可用容量 | 容錯上限 |
> | :--- | :--- | :---: | :---: | :---: |
> | **RAID 0** | Striping（條帶化） | 2 | $N \cdot D$（100%） | **0 顆** |
> | **RAID 1** | Mirroring（鏡像） | 2 | $\frac{N}{2} \cdot D$（50%） | 每對 1 顆（最壞 1 顆） |
> | **RAID 0+1 / 10** | 條帶化＋鏡像 | 4 | $\frac{N}{2} \cdot D$（50%） | 最少 1 顆 |
> | **RAID 3** | **Bit/Byte** 條帶＋獨立 Parity 碟 | 3 | $(N-1) \cdot D$ | 1 顆 |
> | **RAID 4** | **Block** 條帶＋獨立 Parity 碟 | 3 | $(N-1) \cdot D$ | 1 顆 |
> | **RAID 5** | Block 條帶＋**分散**單 Parity | 3 | $(N-1) \cdot D$ | 1 顆 |
> | **RAID 6** | Block 條帶＋**分散雙** Parity (Reed-Solomon) | 4 | $(N-2) \cdot D$ | **2 顆** |

#### 💡 重要觀念提醒
> | 原筆記勘誤編號 | 原筆記問題 | 正確做法 |
> | :--- | :--- | :--- |
> | **`NB-CS-ERR-156`** | `NB-CS-066`（8 ms seek, 7200 RPM）僅算 $\frac{1}{240}\text{ s} \approx 4.17\text{ ms}$ 就作答 | **漏加 Average Seek Time `8 ms`！** 正解 $= 8 + 4.167 \approx \mathbf{12.17\text{ ms}}$ |
> | **`NB-CS-ERR-157`** | 將 RAID 3 / 4 合併寫成「以 Bit (Block) 為單位」 | **RAID 3 = Bit/Byte** 粒度；**RAID 4 = Block** 粒度，兩者不可混淆 |
> | **`NB-CS-ERR-158`** | C-LOOK 直接把 `90 → 5` 的回程跳躍距離加進總移動距離 | **教材差異提醒！** Silberschatz 等部分教材計算 C-SCAN / C-LOOK **不計入**回程快速跳躍；另有教材會計入。作答前**務必看清題意標註**！ |
>
> - **記憶口訣**：「**Access = Seek + 半圈轉 + Transfer**」；「**RAID 5 減一、RAID 6 減二；LOOK 不碰牆、C 是單向圓**」。
>
> 🔗 **關聯**：本章 [第 4 節](#sec-4)（SSD vs HDD 與「SSD 不用重組」）；Chapter 5 — 雜湊（`105 Q7` Hashed File 用雜湊函式映射位址）。

#### 📊 範例
> **題目**：某硬碟轉速為 `12,000 RPM`，Average Seek Time 為 `6.0 ms`，持續資料傳輸率為 `200 MB/s`（採十進位：$1\text{ KB}=10^3\text{ B}$、$1\text{ MB/s}=10^6\text{ B/s}$）。請求：
> (1) 隨機讀取一筆連續存放的 `200 KB` 資料，Average Access Time 為多少 ms？
> (2) 若只計算 Average Rotational Latency 而忘了加 Seek Time 與 Transfer Time，誤差會有多大？
>
> **逐步解析**：
> 1. 轉 1 圈時間 $= \frac{60}{12000}\text{ s} = 0.005\text{ s} = 5.0\text{ ms}$。
> 2. Average Rotational Latency $= \frac{5.0}{2} = \mathbf{2.5\text{ ms}}$。
> 3. Transfer Time $= \frac{200 \times 10^3\text{ B}}{200 \times 10^6\text{ B/s}} = 0.001\text{ s} = \mathbf{1.0\text{ ms}}$。
> 4. Average Access Time $= 6.0 + 2.5 + 1.0 = \mathbf{9.5\text{ ms}}$。
> 5. 若漏加 Seek 與 Transfer，會誤答 `2.5 ms`（低估高達 `7.0 ms`／`73.7%`！）。
>
> **最終答案**：(1) `9.5 ms`；(2) 低估 `7.0 ms`（73.7%）。

<a id="q-sec-8"></a>
#### ✏️ 練習題

**Q19.** 某磁碟轉速為 `10,000 RPM`，Average Seek Time = `5.5 ms`，傳輸率 = `200 MB/s`（十進位 SI：$1\text{ KB}=10^3\text{ B}, 1\text{ MB}=10^6\text{ B}$）。若讀取一筆 `300 KB` 連續資料，其 Average Access Time 為何？ `[Medium]`
(A) 3.0 ms
(B) 8.5 ms
(C) 10.0 ms
(D) 11.5 ms
(E) 13.0 ms

**Q20.** 某磁碟磁柱編號為 `0` 至 `199`，磁頭目前位於 **`60`** 並正往**高編號（`199`）方向**移動。待服務請求佇列依到達順序為：`72, 158, 28, 125, 12, 176, 46, 110`。下列關於總磁頭移動距離（cylinders）的敘述，何者**正確**？ `[Hard]`
(A) `FCFS = 796`、`SSTF = 236`、`SCAN = 326`、`LOOK = 280`
(B) `FCFS = 796`、`SSTF = 236`、`SCAN = 280`、`LOOK = 326`
(C) 若 C-SCAN 與 C-LOOK **計入**回程跳躍距離，則 `C-SCAN = 185`、`C-LOOK = 150`
(D) 若 C-SCAN 與 C-LOOK **不計入**回程跳躍距離，則 `C-SCAN = 384`、`C-LOOK = 314`
(E) `SSTF` 保證絕對不會產生 Starvation，而 `FCFS` 則會產生 Starvation

**Q21.** 某伺服器配置 **`6` 顆容量皆為 `4 TB` 的硬碟**。下列關於檔案配置與 RAID 容量的敘述，何者**錯誤**？ `[Hard]`
(A) 組成 RAID 0、RAID 10、RAID 5、RAID 6 的可用容量分別為 `24 TB`、`12 TB`、`20 TB`、`16 TB`
(B) RAID 3 與 RAID 4 最少都需要 `3` 顆硬碟，前者以 Bit/Byte 切割，後者以 Block 切割
(C) RAID 5 可容許任 `1` 顆硬碟故障，RAID 6 採用雙同位元（如 Reed-Solomon Code）可容許任 `2` 顆硬碟同時故障
(D) RAID 的設計可提升系統容錯性並延長單顆實體硬碟的物理壽命（Disk Life）
(E) OS 檔案配置中，Linked Allocation（如 FAT 變形）無外部碎裂問題；Hashed File（而非 Indexed File）才使用數學雜湊函數將 key 映射為位址

👉 [查看本節練習題答案與詳細解析](#ans-sec-8)

---

<a id="sec-9"></a>
### 9. 嵌入式系統與微控制器即時最佳化 (Embedded MCU, ISR & Thumb-2)

> 📌 對應考點：`NB-CS-CON-049`｜UST A4：`114 Q15`（900 MHz MCU / PWM / ISR / Thumb-2）

#### 📌 核心概念
> 1. **硬即時（Hard Real-Time）微控制器情境（`114 Q15`）**：
>    - 題目：「A `900 MHz` microcontroller must process each PWM cycle in `≤ 90 instruction cycles`. An ISR currently compiles to `112 cycles`. Which optimisation meets timing with **least code change**?」
>    - 先做量級檢核：$f = 900\text{ MHz} \implies T_{\text{clk}} \approx 1.11\text{ ns}$。`90 cycles` = `100 ns`；`112 cycles` ≈ `124.44 ns`。必須減少 $112 - 90 = \mathbf{22\text{ cycles}}$（約 **`19.6%`** 的執行週期降幅）。
>    - （實務批判注記：100 ns 對應 `10 MHz` PWM 頻率，在真實電機／電源 PWM 控制中極為罕見，屬偏理論化的考題數據。）
> 2. **ARM Thumb-2 指令集架構原理**：
>    - 傳統純 32-bit ARM 指令每條固定 `4 Bytes`，雖然單條表現力強（內建 barrel shifter、每條指令皆可條件執行），但佔用較多 Flash/I-Cache 空間。
>    - **Thumb-2（16-bit / 32-bit 混合編碼 Mixed-Width ISA）**：在同一個指令串流中混用 **16-bit 緊湊指令**（高頻簡單操作）與 **32-bit 完整指令**（複雜運算或大立即值），無須像舊版 Thumb-1 頻繁切換模式。
>    - **核心效益**：
>      1. **提升程式碼密度（Code Density）**：程式碼體積通常縮小約 `25%–30%`。
>      2. **降低取指開銷（Instruction Fetch Overhead）**：相同容量的 **I-Cache** 或 **Flash Prefetch Buffer** 可容納更多指令，在存在 **Flash Wait States** 或記憶體頻寬受限的 MCU 上，能大幅減少取指停頓（fetch stalls / cache misses），進而縮短實際總執行週期。
>      3. **最小程式碼改動（Least Code Change）**：往往只需調整編譯器選項（如 `-mthumb`），**無須大幅重構 C/C++ 原始碼**。
> 3. **對 `114 Q15` 五個選項的審慎批判分析（拒絕盲背標準答案！）**：
>    - **`(D) Switch to Thumb-2`（命題標準答案）**：唯一透過**編譯旗標即可達成最小程式碼改動**，並兼顧 code density、I-Cache/Flash 取指頻寬改善的架構層級手段。**但嚴格實務邊界必須指出**：**Thumb-2 並非在所有硬體上都「保證」能把動態 cycles 從 112 降到 ≤ 90！** 若 ISR 已經常駐於 **0-wait-state TCM/SRAM**（無取指停頓）且原本 32-bit ARM 指令已高度利用 barrel shifter 與條件執行，切換至 Thumb-2 反而可能因額外插入 `IT` block 或搬移常數而讓總指令數與總週期**微幅上升**。只有在**取指受限（Flash wait-state / I-cache miss）**時，縮減取指停頓的收益才會超過可能增加的指令數。
>    - **`(A) Unroll loops`**：可消除迴圈計數與分支開銷，但前提是 ISR **確實含有迴圈**；且會增加 code size（可能惡化 I-Cache），需要改動原始碼或編譯提示。
>    - **`(B) Inline all function calls`**：可消除函式呼叫的 prologue/epilogue 與跳躍成本；但「inline **all**」易造成嚴重 **code bloat（程式碼膨脹）**、拉低 I-Cache 命中率，改動與副作用皆大。
>    - **`(C) Move ISR to lower priority`**：**完全錯誤！** 降低中斷優先權只會增加**中斷延遲（interrupt latency）**與被其他中斷搶佔的機率，**完全不會縮短單次 ISR 的執行週期**，對硬即時 PWM 只會造成更嚴重的 deadline miss。
>    - **`(E) None of the above`**：若採嚴格嵌入式工程驗證標準，因為題目未交代是否為 Flash wait-state 受限、也未給 ISR 內是否有迴圈或函式呼叫，**沒有任何單一選項能從數學上保證** 112 → ≤ 90 cycles。但以台聯大命題慣例而言，考題核心欲測驗的知識點即為 **`(D) Thumb-2` 的混合編碼優勢與最小改動特性**。

#### 📐 關鍵公式 / 定理
> - **週期預算與所需縮減比例**：
>   $$T_{\text{budget}} = \frac{C_{\max}}{f_{\text{MCU}}}, \qquad \text{Required Reduction} = \frac{C_{\text{curr}} - C_{\max}}{C_{\text{curr}}}$$
> - **含取指等待週期（Flash Wait State）之總執行週期簡易模型**：
>   $$C_{\text{total}} = C_{\text{exec}} + \left\lceil \frac{N_{\text{inst}} \times \bar{B}_{\text{inst}}}{W_{\text{fetch}}} \right\rceil \times \text{WS}$$
>   - $\bar{B}_{\text{inst}}$：平均每條指令位元組數（純 32-bit ARM $= 4\text{ B}$；Thumb-2 約 $2.4\text{–}2.8\text{ B}$）。
>   - $W_{\text{fetch}}$：每次 Flash 取指寬度（Bytes，如 32-bit 匯流排為 `4 B`）。
>   - $\text{WS}$：每次 Flash 讀取的等待週期數（Wait States）。
>   - **關鍵洞見**：當 $\text{WS} = 0$ 且 Thumb-2 動態指令數略高時，ARM 勝出；當 $\text{WS}$ 夠大時，Thumb-2 靠減少 Fetch 次數反超！

#### 💡 重要觀念提醒
> | 最佳化手段 | 主要節省來源 | 程式碼改動幅度 | 主要副作用／適用條件 |
> | :--- | :--- | :---: | :--- |
> | **Thumb-2（`-mthumb`）** | Code density、取指頻寬與 I-Cache 命中 | **最小（編譯旗標）** | 需取指受限才保證省 cycles；0-WS 下未必贏 32-bit ARM |
> | **Loop Unrolling** | 分支與迴圈計數指令開銷 | 中（需改碼／pragma） | Code size 變大；前提是 ISR 內有迴圈 |
> | **Inline All** | 呼叫／返回與堆疊框開銷 | 中–大 | 嚴重 **Code Bloat**，易傷 I-Cache |
> | **Lower Priority** | **無**（不減少 ISR 執行週期） | 小 | **反效果**！增加延遲與 deadline miss 風險 |
>
> - **雙語重點**：硬即時系統（Hard Real-Time System：錯過 deadline 即視為系統失敗）vs 軟即時系統（Soft Real-Time System，見 `NB-CS-CON-049`）；**Code Density（程式碼密度）**、**Instruction Fetch Overhead（取指開銷）**、**Wait States（等待週期）**。
>
> 🔗 **關聯**：Chapter 3 — 即時排程 RMS CPU 利用率（`114 Q20`）；本章 [第 3 節](#sec-3)（RISC/CISC 與記憶體瓶頸）、[第 5 節](#sec-5)（I-Cache 容量與命中率）。

#### 📊 範例
> **題目**：某硬即時控制器時脈為 `120 MHz`，控制迴圈硬性截止期限為 `1 μs`。目前某 ISR 需 `150` 個 cycles，請計算：
> (1) 該截止期限最多容許幾個時脈週期？
> (2) 至少必須縮減多少百分比的週期數？
> (3) 若該 ISR 全由無迴圈、直接操作周邊暫存器的直線程式碼組成，且放在高 Wait-State 的 NOR Flash 上執行，應優先測試何種「最小改動」編譯最佳化？
>
> **逐步解析**：
> 1. **容許最大週期數**：$C_{\max} = 120 \times 10^6\text{ Hz} \times 10^{-6}\text{ s} = \mathbf{120\text{ cycles}}$。
> 2. **所需縮減比例**：$\frac{150 - 120}{150} = \frac{30}{150} = \mathbf{20.0\%}$。
> 3. **最佳化建議**：既然無迴圈（Loop Unrolling 無效），且置於高 Wait-State Flash 上受限於取指頻寬，應優先開啟 **`Thumb-2`（`-mthumb`）** 提升 code density、減少取指等待週期（若仍不足，工程上則進一步考慮將熱點 ISR 搬移至零等待 TCM/SRAM）。
>
> **最終答案**：(1) 120 cycles；(2) 20.0%；(3) 優先測試 Thumb-2 編譯旗標（並視實測評估是否搬入 TCM/SRAM）。

<a id="q-sec-9"></a>
#### ✏️ 練習題

**Q22.** 某段 ISR 在 32-bit ARM 模式下需執行 `100` 條指令（每條 `4 B`，總大小 `400 B`）；切換至 **Thumb-2** 模式後因部分複合操作拆解，動態指令數增為 `108` 條，其中 `70%` 為 16-bit（`2 B`）、`30%` 為 32-bit（`4 B`），總大小約 `280.8 B`。假設 Flash 取指匯流排寬度為 `32 bits`（`4 B`／次取指，無 I-Cache；無條件進位計取指次數），且每條執行指令本身耗 `1` 週期。分別在 **`WS = 0`（零等待）** 與 **`WS = 2`（每次取指等 2 週期）** 下比較總週期數，何者**正確**？ `[Hard]`
(A) `WS = 0` 時 Thumb-2 較快（100 vs 108）；`WS = 2` 時 ARM 較快（250 vs 300）
(B) `WS = 0` 時 ARM 較快（100 vs 108）；`WS = 2` 時 Thumb-2 較快（250 vs 300）
(C) 無論 `WS = 0` 或 `WS = 2`，Thumb-2 永遠比 ARM 快
(D) `WS = 2` 時 Thumb-2 需 71 次取指，總週期為 `108 + 71 = 179`
(E) 在 `WS = 0` 下，Thumb-2 的高 code density 必定能縮減 `25%` 以上的總執行週期

**Q23.** 承襲 `114 Q15` 的題目情境（`900 MHz` MCU、PWM 預算 `≤ 90 cycles`、目前 ISR `112 cycles`，要求以最小程式碼改動滿足時序），下列技術評估何者**最嚴謹且正確**？ `[Hard]`
(A) 將 PWM ISR 移至較低中斷優先權，可減少被高優先權硬體打斷時的單次 ISR 週期數，直接把 112 cycles 降到 90 cycles 以下
(B) 把所有函式呼叫無差別 `inline`（Inline all）絕對不會產生任何效能副作用，是嵌入式系統最小風險的通用法則
(C) 以考題命題意圖而言，「Switch to Thumb-2」因僅改編譯旗標即可提升 code density 並降低取指開銷而為首選；但批判性地看，在**零等待記憶體**下若動態指令數上升，Thumb-2 並不保證一定能達標 112 → ≤ 90 cycles
(D) 112 cycles 降至 90 cycles 只需縮減約 `5%` 的執行時間，因此任何編譯器選項都能輕鬆保證達標
(E) Thumb-2 是一種完全只有 `16-bit` 固定寬度指令的純精簡架構，不支援任何 `32-bit` 指令

👉 [查看本節練習題答案與詳細解析](#ans-sec-9)

---

## 📋 本章重點速記表

| # | 觀念 | 一句話定義 | 核心公式／關鍵數值 |
|:--|:-----|:----------|:-------------------|
| 1 | **Von Neumann / PC / IR** | 內儲程式＋循序執行；PC 存位址、IR 存指令本體 | $\text{CPU} = \text{CU} + \text{ALU}$；無分支時 $\text{PC} \leftarrow \text{PC} + \Delta$ |
| 2 | **系統匯流排方向** | Address 單向；Data 與 Control 整體皆**雙向** | $n$ 條位址線定址 $2^n$ 格；容量 $= 2^n \times \text{cell size}$ |
| 3 | **指令欄位計算** | 依實際使用欄位加總，忽略無關條件（如 `107 Q7`） | Opcode $\lceil\log_2 I\rceil$ + Reg $\lceil\log_2 R\rceil$ + Mem $\lceil\log_2 M\rceil$ |
| 4 | **CPU 效能與內外頻** | 真正快慢看執行時間，跨架構不可只看 MIPS | $\text{Time}=\frac{\text{IC}\cdot\text{CPI}}{f}$；$\text{內頻}=\text{外頻}\times\text{倍頻}$ |
| 5 | **Pipeline 執行時間** | 指令階段重疊加速吞吐，時脈遷就最慢階段 | $T = (k + n - 1)\tau_{\max}$；含冒險加 Stall Cycles |
| 6 | **記憶體階層與 SRAM/DRAM** | 常用放快貴小；SRAM 快免刷新、DRAM 慢需刷新 | Reg > Cache > RAM > Flash > HDD > Tape |
| 7 | **SSD SLC/MLC/TLC** | 每 Cell 存 1/2/3 bits；SSD **不用做磁碟重組** | 速度／壽命／成本：SLC > MLC > TLC |
| 8 | **Cache 映射與 AMAT** | Tag/Index/Offset 切分位址；Write-back 用 Dirty bit | $S=\frac{C}{Bk}$；$\text{Tag}=A-\text{Index}-\text{Offset}$ |
| 9 | **2D Array Cache Miss** | C 陣列 Row-Major 儲存；直讀跨列易 100% Miss | $\text{Stride}=N_{\text{col}}\times\text{sizeof}(T)$ |
| 10 | **Isolated vs MMIO** | 前者獨立空間用專用指令；後者共用空間用 LOAD/STORE | $\#\text{Ctrl}=\lfloor(2^n-M_{\text{RAM}})/(R\cdot s)\rfloor$ |
| 11 | **Polling / Interrupt / DMA** | 死等 / 通知後 ISR / 控制器直傳（Cycle Stealing） | 匯流排優先權：`DMA > CPU`；Bootstrap 在 **ROM** |
| 12 | **並列 vs 序列** | 並列多 bit 短距離；序列 1 bit 較長距離 | 並列：`SCSI/LPT/IDE`；序列：`RS-232/SATA/SAS/USB` |
| 13 | **Disk Access Time** | 尋道＋平均半圈旋轉＋傳輸，缺一不可 | $T_{\text{rot,avg}}=\frac{30000}{\text{RPM}}\text{ ms}$ |
| 14 | **RAID 0–6** | 容錯效能陣列（與硬碟物理壽命無關） | RAID 3(Bit)/4(Block) 獨立 Parity；5=$N-1$；6=$N-2$ |
| 15 | **Disk Scheduling** | LOOK 不碰牆、C 系列單向（注意是否計入回程） | FCFS / SSTF / SCAN / C-SCAN / LOOK / C-LOOK |
| 16 | **Thumb-2 即時最佳化** | 16/32-bit 混合編碼提升 code density、省取指 | 取指受限時大幅省 cycles；0-WS 下未必保證更快 |

---

## 🃏 考前速查卡片

| 正面 (問題) | 背面 (答案) |
|:-----------|:-----------|
| PC 與 IR 分別儲存什麼？ | **PC** 存下一條指令的**記憶體位址**；**IR** 存當前執行中的**指令本體**（`111 Q21`）。 |
| Address、Data、Control Bus 各自的方向為何？ | Address **單向**；Data **雙向**；Control 整體**雙向**（`NB-CS-ERR-023`）。 |
| 為什麼 `111 Q16` 問「哪種單位依處理器而異」選 Word？ | Bit(1)、Nibble(4)、Byte(8) 固定不變；**Word** 隨 CPU 架構（32/64-bit）改變。 |
| 跨架構比較效能時，為何 MIPS 不可靠？ | 因 $\text{IC}$ 不同：RISC 可能 CPI 低、MIPS 高，但需執行較多條指令，真正指標是 **CPU Execution Time**。 |
| `113 Q17` 哪一項最不能解決記憶體傳輸／頻寬瓶頸？ | **Pipelining**（提升指令吞吐量，反而拉高對 IF/MEM 頻寬的需求；另需留意 OoO 是隱藏延遲而非增加頻寬）。 |
| SRAM 與 DRAM 的儲存元件與速度誰快？ | **SRAM**（Flip-Flop、免 Refresh、Cache）**遠快於** **DRAM**（電容、需 Refresh、RAM）（`NB-CS-ERR-024`）。 |
| 為什麼 `NB-CS-072` 說「SRAM is read-only」錯？ | SRAM 是可讀寫的揮發性 RAM；唯讀記憶體才是 ROM。 |
| Write-back 何時將修改過的資料寫回主記憶體？ | 修改時只設 **Dirty Bit = 1**，待該 Cache Line **被置換（Evict）** 時才回寫（`NB-CS-ERR-003`）。 |
| `114 Q10` 中「64-MiB RAM、32-bit address」算 Tag 用哪個？ | 用題目指定的 **`32` bits**，64 MiB 是干擾項！Tag = `32 - 7 - 6 = 19` bits。 |
| `114 Q18` 為什麼直讀第一行 1024 個 int 全 Miss？ | C 陣列 Row-Major，每列 `4096 B` 遠大於 `64 B` Cache Line，每次跨列都落入全新 Line → **1024 Miss**。 |
| MMIO 的最大優缺點是什麼？ | 優：共用 `LOAD/STORE` 免專用 I/O 指令；缺：佔用可用記憶體位址空間（且需標記不可快取 / `volatile`）。 |
| Polling 與 Interrupt 最大的流程差異？ | Polling 由 CPU **忙等**（不切換 $P_2$）；Interrupt 才由控制器監控並讓 CPU 先切給 $P_2$（`NB-CS-ERR-037`）。 |
| 電腦開機第一階段 Bootstrap 存於何處？ | 非揮發性 **ROM**（或 UEFI Flash），絕非硬碟（`107 Q8`）。 |
| RAID 3、RAID 4、RAID 5、RAID 6 的最少磁碟數與粒度？ | R3 (3 顆, Bit/Byte 獨立 Parity)；R4 (3 顆, Block 獨立 Parity)；R5 (3 顆, Block 分散單 Parity)；R6 (4 顆, 雙 Parity)。 |
| 計算 Average Access Time 絕對不能漏加什麼？ | **Average Seek Time** 與 **Transfer Time**（`NB-CS-ERR-156` 曾漏加 Seek Time！）。 |
| Thumb-2 在 `114 Q15` 為何比 Lower Priority 與 Inline All 合理？ | Lower Priority 反增延遲；Inline All 造成 code bloat；Thumb-2 僅改編譯旗標即可提升 code density 降低取指開銷（但 0-WS 下不保證縮減 cycles）。 |

---

## ⚠️ 本章常見考試陷阱（含原筆記勘誤）

1. **拼寫與概念混用（`NB-CS-ERR-022`）**：原筆記寫 Turing Test「檢測學習能力」且誤拼 `VLIC`、`Van Newmann`、`Fetch Operation`、`II-Cycle` → 正解：智慧行為表現、`VLSI`、`Von Neumann`、`FO (Fetch Operand)`、`E-Cycle`。
2. **Control Bus 方向改錯（`NB-CS-ERR-023`）**：原筆記把 Control Bus 劃掉改「單向」 → 整體 **Control Bus 為雙向**（Address 單向、Data 雙向）。
3. **SRAM / DRAM 速度對調（`NB-CS-ERR-024`）**：原筆記標示 DRAM 快、SRAM 慢 → **SRAM 遠快於 DRAM**（Cache 用 SRAM、RAM 用 DRAM）。
4. **Write-back 回寫時機誤寫（`NB-CS-ERR-003`）**：原筆記簡寫為「批次／週期回寫」 → Write-back 是修改時標記 **Dirty Bit**，待 **Evict（置換）** 時才回寫。
5. **Polling 流程張冠李戴（`NB-CS-ERR-037`）**：原筆記將「切給 $P_2$」畫在 Polling → 那是 **Interrupt I/O** 的流程，Polling 會持續忙等。
6. **英文術語誤拼（`NB-CS-ERR-038, 039, 162`）**：`Cycle Steeling` → **`Cycle Stealing`**；`Interrupt Quest` → **`Interrupt Request (IRQ)`**；`Priviledge Instruction` → **`Privileged Instruction`**；`MCL` → **`MLC (Multi-Level Cell)`**。
7. **Average Access Time 漏加 Seek Time（`NB-CS-ERR-156`）**：只算半圈旋轉延遲就交卷 → 務必檢查是否要加 **Seek Time** 與 **Transfer Time**。
8. **RAID 3 與 RAID 4 粒度混淆（`NB-CS-ERR-157`）**：兩者合併標成 Bit (Block) → **RAID 3 = Bit/Byte**、**RAID 4 = Block**（兩者皆為獨立 Parity 碟）。
9. **C-SCAN / C-LOOK 回程跳躍計入與否（`NB-CS-ERR-158`）**：不同教科書標準不一（Silberschatz 常不計入回程跳躍） → 考場務必先看題幹或選項數值量級確認是否計入回程。
10. **Cache 算式與 Associativity 筆誤（`NB-CS-ERR-159, 160`）**：Tag 錯減 Cache Size 指數（`32-15-4` 其實等於 13，應減 Index `11`）；`2^2-way` (4-way) 錯除以 `2^1` → **組數必除以 `2^2`**。
11. **內外頻算術失誤（`NB-CS-ERR-161`）**：`960 / 6` 誤算為 `130 MHz` → 正解 **`160 MHz`**。
12. **並列與序列屬性完全對調（`NB-CS-ERR-163`）**：原題庫附表寫反 → **並列** = 多 bit、**短**距離；**序列** = 1 bit、**較長**距離。
13. **台聯大 114 級三大干擾陷阱**：
    - `114 Q10`：給 `64 MiB` 主記憶體干擾，但問 `32-bit address` 的 Tag → 必用 `32` 扣，非 `26`！
    - `114 Q18`：問直讀第一行 Miss 數 → 勿拿元素數除以每 Line 容納數（那是橫讀！）。
    - `114 Q15`：勿把 Thumb-2 當成「永遠保證加速」——若無取指停頓（0-WS TCM），可能不降反升。
14. **指令格式與 MMIO 盲點**：
    - `107 Q7`：`add R0 R2` 不使用記憶體，`2000 words` 為多餘干擾條件。
    - `112 Q2`：$2^{10} = 1024$，非 `1000`！

---

## 🔑 本章練習題答案與詳細解析 (Answer Key)

<a id="ans-sec-1"></a>
### 第 1 節 解析（電腦演進與 Von Neumann 架構）

[↩ 返回第 1 節練習題](#q-sec-1) ｜ [🗺️ 返回知識樹](#tree-diagram)

- **Q1. 答案：(D)**
  - **詳解**：Turing Machine 由無限長磁帶（Tape）、讀寫頭（Head）與控制器（Controller）組成（`107 Q25`）；Stored Program（`111 Q12`）允許指令與資料共存於同一主記憶體中。
  - **誘答解析**：
    - (A) **將 PC 與 IR 寫反**（極常見陷阱，`111 Q21`）：PC 存位址、IR 存指令本體。
    - (B) 散熱模組與快取不屬於 Von Neumann 五大邏輯單元（應為 Input、Output、Memory、CU、ALU，`109 Q1`）。
    - (C) 對應 `NB-CS-ERR-022`：Turing Test 檢驗的是智慧行為表現是否難以與人類區分，並非專指自主學習能力。
    - (E) 暫存器在 CPU 內部、速度最快且容量極小（`111 Q20`），非輔助儲存體。

- **Q2. 答案：(E)**
  - **詳解**：Turing Machine 是純抽象數學模型，**不含**鍵盤或計算機（`107 Q25` 明確排除 Keyboard / Calculator），故 (E) 敘述錯誤。
  - **誘答解析**：(A) Von Neumann Bottleneck 定義正確；(B) 第三代 IC、第四代 VLSI 正確；(C) `109 Q2` Turing Award 正確；(D) 現代 CPU 常以 Split L1 I/D-Cache 緩解取指與資料存取衝突，完全正確。

---

<a id="ans-sec-2"></a>
### 第 2 節 解析（系統匯流排、定址空間與機器指令格式）

[↩ 返回第 2 節練習題](#q-sec-2) ｜ [🗺️ 返回知識樹](#tree-diagram)

- **Q3. 答案：(B)**
  - **詳解**：$4\text{ GiB} = 2^2 \times 2^{30} = 2^{32}\text{ B}$。最小定址單位為 `8 Bytes` $= 2^3\text{ B}$，故總 word 數 $= 2^{32} / 2^3 = 2^{29}$ → 至少需 **29 bits** 位址線。且整體 Control Bus 與 Data Bus 皆為雙向（`NB-CS-ERR-023`）。
  - **誘答解析**：
    - (A) `32 bits` 是誤算成 Byte-addressable 的結果，且誤將 Control Bus 說成單向（中 `NB-CS-ERR-023` 陷阱）。
    - (C) Address Bus 為單向；DMA 是取得匯流排主控權後「輸出」位址，不代表 CPU 端會雙向接收。
    - (D) 單位變大（8 B）會**減少**所需位址數（$32 - 3 = 29$），而非相加成 35。
    - (E) Word 大小依處理器架構而異（`111 Q16`），非永遠固定 8 Bytes。

- **Q4. 答案：(A)**
  - **詳解**：
    - 32 種指令 → Opcode $= \lceil \log_2 32 \rceil = \mathbf{5\text{ bits}}$。
    - 64 個暫存器 → 每個暫存器欄位 $= \lceil \log_2 64 \rceil = \mathbf{6\text{ bits}}$。
    - 4096 words 記憶體 → 記憶體位址欄位 $= \lceil \log_2 4096 \rceil = \mathbf{12\text{ bits}}$。
    - 類型 I（`add R1 R2 R3`）：$5 + 6 + 6 + 6 = \mathbf{23\text{ bits}}$。
    - 類型 II（`lw R1 addr`）：$5 + 6 + 12 = \mathbf{23\text{ bits}}$。
  - **誘答解析**：(B) 把類型 I 誤算成雙暫存器（少算 1 個 R）；(D) 把記憶體位址的 12 bits 誤加進純暫存器指令類型 I（$23+12=35$，同 `107 Q7` 陷阱！）；(C) 把 `4096` 誤當 7 bits（$2^7=128$）。

- **Q5. 答案：(C)**
  - **詳解**：
    - (i) Byte-addressable：1 格 = 1 B → $2^{32} \times 1\text{ B} = \mathbf{4\text{ GiB}}$（`Data Bus` 寬度 64-bit 只影響單次讀寫速度，不增加 Byte-addressable 空間上限）。
    - (ii) 64-bit Word-addressable：1 格 = 8 B → $2^{32} \times 8\text{ B} = 2^{35}\text{ B} = \mathbf{32\text{ GiB}}$。
  - **誘答解析**：(A) 忽略 Byte-addressable 不乘 8 B；(B) 忽略 Word-addressable 須乘 8 B；(D) 誤把 `64 bits` 當成 `16 B`（寫成 $4 \times 16 = 64\text{ GiB}$）。

---

<a id="ans-sec-3"></a>
### 第 3 節 解析（CPU 效能、RISC vs CISC 與管線技術）

[↩ 返回第 3 節練習題](#q-sec-3) ｜ [🗺️ 返回知識樹](#tree-diagram)

- **Q6. 答案：(A)**
  - **詳解**：
    - 外頻 $= \frac{2.4\text{ GHz}}{4} = \frac{2400\text{ MHz}}{4} = \mathbf{600\text{ MHz}}$。
    - 平均 $\text{CPI} = 0.5(1) + 0.2(4) + 0.1(2) + 0.2(3) = 0.5 + 0.8 + 0.2 + 0.6 = \mathbf{2.1}$。
    - $\text{MIPS} = \frac{2.4 \times 10^9}{2.1 \times 10^6} = \frac{2400}{2.1} \approx \mathbf{1142.86}$。
    - 執行時間 $= \frac{10^8 \times 2.1}{2.4 \times 10^9} = 0.0875\text{ s} = \mathbf{87.5\text{ ms}}$。
  - **誘答解析**：(B) 算術平均誤把四類指令各當 25%（$(1+4+2+3)/4=2.5$）；(C) 把 `2400/4` 錯算成 `960`（對應 `NB-CS-ERR-161` 粗心型錯誤）。

- **Q7. 答案：(B)**
  - **詳解**：
    - 情境甲（同 `NB-CS-073`）：$(k + n - 1) \times c = (6 + 15 - 1) \times 2 = 20 \times 2 = \mathbf{40\text{ cycles}}$。
    - 情境乙：無冒險需 $k + n - 1 = 5 + 12 - 1 = 16$ cycles；加上 $2 \times 1 = 2$ 個 Load-Use stall cycles 與 $1 \times 2 = 2$ 個 Branch flush bubbles，共 $16 + 2 + 2 = \mathbf{20\text{ cycles}}$。
  - **誘答解析**：(A) 甲漏乘每 stage 的 `2 cycles`、乙漏加 4 個 stall cycles；(D) `180 cycles` ($15 \times 6 \times 2$) 是**無管線**所需的週期數！

- **Q8. 答案：(B)**
  - **詳解**：
    - 設機器 B 的動態指令數為 $I_B$，則 $I_A = 1.25\,I_B$。
    - $T_A = \frac{1.25\,I_B \times 1.6}{3 \times 10^9} = \frac{2.0\,I_B}{3 \times 10^9} \approx 0.6667 \times 10^{-9}\,I_B$。
    - $T_B = \frac{1.0\,I_B \times 2.5}{4 \times 10^9} = 0.625 \times 10^{-9}\,I_B$。
    - 因 $T_B < T_A$，**機器 B 較快**！相對快 $\frac{T_A - T_B}{T_B} = \frac{0.6667 - 0.625}{0.625} \approx \mathbf{6.67\%}$。
  - **誘答解析**：(A) 經典 MIPS 陷阱！$\text{MIPS}_A = 3000/1.6 = 1875 > \text{MIPS}_B = 4000/2.5 = 1600$，但忽略了 $\text{IC}_A = 1.25\,\text{IC}_B$；(D) 跨架構單看 CPI 同樣誤導；(E) 傳統 PC 為 CISC，且 RISC 非最早實作 pipelining 者（`107 Q22`）。

---

<a id="ans-sec-4"></a>
### 第 4 節 解析（記憶體階層、RAM/ROM 與 SSD）

[↩ 返回第 4 節練習題](#q-sec-4) ｜ [🗺️ 返回知識樹](#tree-diagram)

- **Q9. 答案：(C)**
  - **詳解**：EEPROM 屬非揮發性且支援**電訊號**多次抹除寫入；PROM 僅能燒錄一次；EPROM 需紫外線抹除（`NB-CS-CON-032`）。
  - **誘答解析**：(A) 對應 `NB-CS-ERR-024` 勘誤——SRAM 用 Flip-Flop 且比 DRAM 快（Cache 用 SRAM）；(B) 對應 `NB-CS-072`——SRAM 可讀寫且具揮發性；(D) 磁帶無隨機區塊定址且速度最慢；(E) 階層順序完全顛倒，且 Flash 慢於 Main Memory（`NB-CS-075`）。

- **Q10. 答案：(E)**
  - **詳解**：HDD 機械故障以外的情況常較有機會救回資料，而 **SSD 因控制器映射表（FTL）毀損或快閃電荷遺失，資料救援難度極高**（`NB-CS-CON-042`），故 (E) 錯誤。
  - **誘答解析**：(A) SLC/MLC/TLC 為 1/2/3 bits → $2^1, 2^2, 2^3$ 態；(B) 速度、壽命、成本皆 SLC > MLC > TLC（`NB-CS-076`）；(C) 「SSD 不用重組」（`NB-CS-CON-097`）；(D) 韌體定義（`NB-CS-078`）。

---

<a id="ans-sec-5"></a>
### 第 5 節 解析（快取記憶體映射與命中率分析）

[↩ 返回第 5 節練習題](#q-sec-5) ｜ [🗺️ 返回知識樹](#tree-diagram)

- **Q11. 答案：(B)**
  - **詳解**：
    - **2-way Set-Associative（4 sets，LRU；陣列左舊 LRU → 右新 MRU）**，序列 `[1, 5, 1, 9, 5, 13, 9, 2, 6, 2]`：
      1. `1` → Set 1, Tag 0：**M** → Set1: `[0]`
      2. `5` → Set 1, Tag 1：**M** → Set1: `[0, 1]`
      3. `1` → Set 1, Tag 0：**H** → **更新 LRU**！Set1: `[1, 0]`
      4. `9` → Set 1, Tag 2：**M** → 逐出 Tag 1（block 5）→ Set1: `[0, 2]`
      5. `5` → Set 1, Tag 1：**M** → 逐出 Tag 0（block 1）→ Set1: `[2, 1]`
      6. `13` → Set 1, Tag 3：**M** → 逐出 Tag 2（block 9）→ Set1: `[1, 3]`
      7. `9` → Set 1, Tag 2：**M** → 逐出 Tag 1（block 5）→ Set1: `[3, 2]`
      8. `2` → Set 2, Tag 0：**M** → Set2: `[0]`
      9. `6` → Set 2, Tag 1：**M** → Set2: `[0, 1]`
      10. `2` → Set 2, Tag 0：**H** → Set2: `[1, 0]`
      → 總計 **`2 Hits, 8 Misses`（20%）**。
    - **8 sets Direct-Mapped（1-way，`Set = Block mod 8`）**：
      `1`(s1,t0 M), `5`(s5,t0 M), `1`(s1,t0 **H**), `9`(s1,t1 M), `5`(s5,t0 **H**), `13`(s5,t1 M), `9`(s1,t1 **H**), `2`(s2,t0 M), `6`(s6,t0 M), `2`(s2,t0 **H**)
      → 總計 **`4 Hits, 6 Misses`（40%）**！（反例說明：並非關聯度越高就對**所有**存取序列都更好！）
  - **誘答解析**：若作答時**忘記在步驟 3 Hit 後將 `1` 移至 MRU（等同誤用 FIFO）**，會逐出 `1` 留下 `5` 與 `9`，誤算出 `4 Hits`（`M,M,H,M,H,M,H,M,M,H`），直接中 (A) 或 (E) 陷阱！

- **Q12. 答案：(A)**
  - **詳解**：
    - 單層 L1：$\text{AMAT}_1 = 1 + 0.08 \times 100 = \mathbf{9.0\text{ ns}}$。
    - 雙層 L1+L2：$\text{AMAT}_2 = 1 + 0.08 \times (10 + 0.25 \times 100) = 1 + 0.08 \times 35 = 1 + 2.8 = \mathbf{3.8\text{ ns}}$。
    - Global Miss Rate $= 0.08 \times 0.25 = 0.02 = \mathbf{2.0\%}$。
  - **誘答解析**：(B) 誤把 `L2 Hit Time` 當成 `10 + 1` 或加錯小數；(C) 忘記加上 L1 Hit Time `1 ns`，且把 Local 與 Global Miss Rate 混淆；(D) 直接將 `10 ns` 加到外面（漏乘 `0.08`）；(E) 把兩層 Miss Rate 相加而非相乘。

- **Q13. 答案：(C)**
  - **詳解**：
    - 陣列每列佔 $256 \times 8 = 2048\text{ B} = 32\text{ lines}$；每條 `64 B` Line 可裝 $64 / 8 = 8$ 個 `double`。
    - `16 KiB` Cache 共有 $\frac{16384}{64} = 256$ 條 Lines。
    - **Row-Major 走訪整個矩陣**：連續存取，每 8 個 `double` 發生 1 次 Cold Miss → 總 Miss $= \frac{256 \times 256}{8} = \frac{65536}{8} = \mathbf{8{,}192}$ 次（$12.5\%$）。
    - **Column-Major 走訪整個矩陣**：跨列 Stride $= 2048\text{ B} = 32\text{ lines}$。在 Direct-Mapped `256` lines 中，因 $\frac{256}{32} = 8$，每隔 8 列就會衝突在同一條 Cache Line 上（且單一行摸到 256 條不同/衝突位置，第 0 行就把可放的 8 組衝突滿且覆寫）→ 每次存取全 Miss，共 **`65,536` 次 Miss（100%）**！
  - **誘答解析**：(A) 把 `double`（8 B）誤想成獨佔 64 B Line（第一列應為 $256/8 = 32$ 次 Miss）；(B) 把第一列與第一行搞混（第一行為 `256` Miss）；(E) 就算加倍到 `32 KiB`（512 lines），第一行 256 個元素依然落在 256 條**完全不同**的 Lines 上，Compulsory Miss 仍為 **`256` 次**，不會降為 32！

---

<a id="ans-sec-6"></a>
### 第 6 節 解析（I/O 定址方式：Isolated I/O vs MMIO）

[↩ 返回第 6 節練習題](#q-sec-6) ｜ [🗺️ 返回知識樹](#tree-diagram)

- **Q14. 答案：(C)**
  - **詳解**：MMIO 將 I/O 暫存器映射到主記憶體位址空間，共用 `LOAD`/`STORE` 等一般記憶體存取指令（`107 Q11`）。
  - **誘答解析**：(A) 把 Isolated I/O 與 MMIO 定義寫反；(B) 混入 Polling 的定義（同 `107 Q11 (C)` 干擾項）；(D) Isolated I/O 的特色正是兩套位址空間可重疊；(E) RISC-V 與 ARM 主流正採用 **MMIO**（而非 Isolated I/O）。

- **Q15. 答案：(A)**
  - **詳解**：
    - 總位址空間 $= 2^{16} = 65{,}536\text{ B} = 64\text{ KiB}$。
    - 剩餘給 I/O 的位址空間 $= 64\text{ KiB} - 60\text{ KiB} = 4\text{ KiB} = \mathbf{4096\text{ B}}$。
    - (i) 每控制器需 $8 \times 1 = 8\text{ B}$ → $\frac{4096}{8} = \mathbf{512}$ 個。
    - (ii) 每控制器需 $8 \times 4 = 32\text{ B}$ → $\frac{4096}{32} = \mathbf{128}$ 個。
  - **誘答解析**：(B) 誤用十進位 `1 KB = 1000 B`（算出 $4000/8=500$）；(C) (ii) 誤除以 2 而非 4；(D) 忘了 $2^{16}=65536$ 與 `1 KiB = 1024 B` 倍率換算；(E) 漏乘 `8`（誤算 $4096/64$）。

---

<a id="ans-sec-7"></a>
### 第 7 節 解析（I/O 處理、中斷、雙重模式與開機流程）

[↩ 返回第 7 節練習題](#q-sec-7) ｜ [🗺️ 返回知識樹](#tree-diagram)

- **Q16. 答案：(C)**
  - **詳解**：Cycle Stealing 是 DMA 趁 CPU 未使用記憶體匯流排的週期搬運資料，I/O 完成後發出 **Interrupt Signal**（`111 Q6`、`NB-CS-ERR-038`）。
  - **誘答解析**：(A) 對應 `NB-CS-ERR-037`——Polling 是 Busy Waiting，不會切給 $P_2$；(B) DMA 期間 CPU 不逐 Byte 搬運，且匯流排優先權為 **`DMA > CPU`**；(D) 與 (E) 把 **NMI**（不可遮蔽硬體緊急中斷）與 **Trap**（軟體中斷）定義對調！

- **Q17. 答案：(E)**
  - **詳解**：剛通電時 CPU 不懂硬碟檔案系統，無法直接執行硬碟的 Boot Manager；第一階段必須執行位於非揮發性 **ROM**（或 UEFI Flash）中的 Bootstrap Program（`107 Q8`），再由它初始化並載入磁碟上的 OS。
  - **誘答解析**：(A)(B)(C)(D) 皆為 Dual Mode、特權指令（`NB-CS-ERR-039`）、Bootstrap 與 BIOS 五大功能之正確描述。

- **Q18. 答案：(B)**
  - **詳解**：傳統 `SCSI` / `LPT` / `IDE` 為並列介面（多 bit、短距離）；`RS-232` / `SATA` / `SAS` / `USB` 為序列介面（1 bit、較長距離），與 `NB-CS-ERR-163`、`NB-CS-079`、`NB-CS-084` 完全一致。
  - **誘答解析**：(A) 並列與序列屬性寫反（`NB-CS-ERR-163`）；(C) SATA/SAS 的 S 皆為 **Serial**（序列），SAS 亦非視訊介面；(D) 數位與類比寫反（`D-Sub` 才是類比，`DVI-D` 數位，`NB-CS-083`）；(E) USB 2.0 與 3.0 速率對調。

---

<a id="ans-sec-8"></a>
### 第 8 節 解析（磁碟管理、檔案配置與 RAID）

[↩ 返回第 8 節練習題](#q-sec-8) ｜ [🗺️ 返回知識樹](#tree-diagram)

- **Q19. 答案：(C)**
  - **詳解**：
    - Avg Seek Time $= \mathbf{5.5\text{ ms}}$。
    - Avg Rotational Latency $= \frac{30{,}000}{10{,}000} = \mathbf{3.0\text{ ms}}$（一圈 $6\text{ ms}$，平均半圈 $3\text{ ms}$）。
    - Transfer Time $= \frac{300 \times 10^3\text{ B}}{200 \times 10^6\text{ B/s}} = 0.0015\text{ s} = \mathbf{1.5\text{ ms}}$。
    - Total Average Access Time $= 5.5 + 3.0 + 1.5 = \mathbf{10.0\text{ ms}}$。
  - **誘答解析**：(A) 漏加 Seek 與 Transfer（中 `NB-CS-ERR-156` 陷阱）；(B) 漏加 Transfer Time；(D) 誤將旋轉延遲算成整圈 `6.0 ms`（$5.5 + 6.0 = 11.5$）；(E) 整圈 `6.0 ms` 再加 Transfer（$5.5 + 6.0 + 1.5 = 13.0$）。

- **Q20. 答案：(A)**
  - **詳解**：磁頭起點 `60`，往 `199` 方向移動，請求 `[72, 158, 28, 125, 12, 176, 46, 110]`：
    - **FCFS**：`60→72(12)→158(86)→28(130)→125(97)→12(113)→176(164)→46(130)→110(64)` $= \mathbf{796}$。
    - **SSTF**：`60→72(12)→46(26)→28(18)→12(16)→110(98)→125(15)→158(33)→176(18)` $= \mathbf{236}$。
    - **SCAN**（碰 `199` 折返）：`60→72→110→125→158→176→199(139) → 46→28→12(187)` $= 139 + 187 = \mathbf{326}$。
    - **LOOK**（不碰邊界）：`60→72→110→125→158→176(116) → 46→28→12(164)` $= 116 + 164 = \mathbf{280}$。
    - 參考 **C-SCAN**：計入 `199→0` 回程 $= (199-60)+199+(46-0) = \mathbf{384}$；**不計入**回程 $= (199-60)+(46-0) = \mathbf{185}$。
    - 參考 **C-LOOK**：計入 `176→12` 回程 $= (176-60)+(176-12)+(46-12) = \mathbf{314}$；**不計入**回程 $= (176-60)+(46-12) = \mathbf{150}$。
  - **誘答解析**：(B) 把 SCAN 與 LOOK 數值對調；(C) 與 (D) 把「計入／不計入回程跳躍」的數值**剛好寫反**（`NB-CS-ERR-158`）；(E) 把 Starvation 性質寫反（SSTF 會飢餓、FCFS 不會）。

- **Q21. 答案：(D)**
  - **詳解**：RAID 透過冗餘備份與同位元容錯來**保護資料不因單碟／雙碟損壞而遺失**，但**不會**延長單顆實體硬碟本身的機械或電子物理壽命（`NB-CS-CON-039` 紅筆重點：「跟 Disk Life 無關」），故 (D) 錯誤。
  - **誘答解析**：(A) $6\times 4=24$、$3\times 4=12$、$5\times 4=20$、$4\times 4=16$ TB；(B) `NB-CS-ERR-157` 正解；(C) RAID 5/6 容錯上限；(E) `NB-CS-CON-097` 與 `105 Q7`（Hashed File 才使用雜湊函數）。

---

<a id="ans-sec-9"></a>
### 第 9 節 解析（嵌入式系統與微控制器即時最佳化）

[↩ 返回第 9 節練習題](#q-sec-9) ｜ [🗺️ 返回知識樹](#tree-diagram)

- **Q22. 答案：(B)**
  - **詳解**：
    - 32-bit ARM 取指次數：$\lceil 400 / 4 \rceil = 100$ 次。
      - `WS = 0`：$100 + 100 \times 0 = \mathbf{100\text{ cycles}}$。
      - `WS = 2`：$100 + 100 \times 2 = \mathbf{300\text{ cycles}}$。
    - Thumb-2 平均指令長度 $= 0.7 \times 2 + 0.3 \times 4 = 2.6\text{ B}$；總大小 $= 108 \times 2.6 = 280.8\text{ B}$ → 取指次數 $= \lceil 280.8 / 4 \rceil = \lceil 70.2 \rceil = \mathbf{71}$ 次。
      - `WS = 0`：$108 + 71 \times 0 = \mathbf{108\text{ cycles}}$（比 ARM 慢 8 cycles！）。
      - `WS = 2`：$108 + 71 \times 2 = 108 + 142 = \mathbf{250\text{ cycles}}$（比 ARM 快 50 cycles，省下 $16.7\%$！）。
    - 因此 **`WS = 0` 時 ARM 較快；`WS = 2` 時 Thumb-2 較快**。
  - **誘答解析**：(A) 兩組比較結果寫反；(C) 忽略 Thumb-2 指令數略增時在零等待記憶體下會輸 ARM；(D) `108 + 71 = 179` 是 **`WS = 1`**（不是 `WS = 2`）的結果；(E) Code density 縮減 25%–30% 不等同於執行週期必減 25%。

- **Q23. 答案：(C)**
  - **詳解**：精準掌握 `114 Q15` 的雙層思考——考場選擇層面，Thumb-2 只需編譯旗標（`-mthumb`），改動最小且提升 code density、減少 instruction fetch stalls；工程批判層面，若瓶頸不在取指（如零等待 TCM/SRAM），切換 Thumb-2 並不保證把 `112` cycles 壓進 `≤ 90` cycles。
  - **誘答解析**：(A) 降低優先權只會拉長等待延遲、加劇錯過期限的風險；(B) 無差別 `inline all` 會造成 code bloat 惡化 I-Cache；(D) $(112 - 90)/112 \approx \mathbf{19.6\%}$（絕非 5%！）；(E) Thumb-2 正是 **16-bit + 32-bit 混合編碼**（純 16-bit 是早期 Thumb-1）。

---

## 📊 本章練習題統計

| 難度 | 題數 | 題號清單 |
|:-----|:----:|:---------|
| **Easy** | 0 | —（依備考規格鎖定 Medium–Hard 應用與陷阱題） |
| **Medium** | 13 | Q1, Q2, Q3, Q5, Q6, Q9, Q10, Q12, Q14, Q16, Q17, Q18, Q19 |
| **Hard** | 10 | Q4, Q7, Q8, Q11, Q13, Q15, Q20, Q21, Q22, Q23 |
| **合計** | **23** | 涵蓋第 1–9 節（每節 2–3 題，解答與解析全數獨立置於文末） |

> 💡 **下一步建議**：
> 1. 使用 **Question Sweeper** 針對本章 `[Hard]` 弱點進行專題掃題（例如 `Q11` LRU Cache、`Q13` 2D Column-Major Miss、`Q20` Disk Scheduling、`Q22–23` Thumb-2）。
> 2. 接著讀完本章後，可透過 **Mock Exam Generator** 產生 116 台聯大 A4 同級的計概第二章實戰練習卷並匯入 Task Commander 檢驗。
