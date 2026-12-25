# Chapter 3: 作業系統 (Operating Systems)

> 📅 生成日期：2026-12-24
> 🎯 目標考科：116 台聯大 A4 清大資工（90–95+ 頂標）
> 📄 來源檔案：
> - [Notability_CS_Question_Bank.md](./../../Reference/Transfer/Notability_PDF_計概/Notability_CS_Question_Bank.md)（`NB-CS-CON-046`–`050`、`057`–`100`、`103`–`104`；`NB-CS-091`–`138`；勘誤 `NB-CS-ERR-001`–`003`、`051`–`052`、`094`–`098`、`119`–`122`、`134`–`136`、`142`–`144`、`151`–`154`）
> - [歷屆計算機概論_OCR_cache.md](./../../Reference/Transfer/台聯大考古題/計算機概論/歷屆計算機概論_OCR_cache.md)（105 Q5｜106 Q5, 23, 24, 25｜107 Q9, 10, 19, 30｜108 Q1｜109 Q3｜111 Q7, 24｜112 Q3, 5, 8, 19｜113 Q7｜114 Q3, 20｜115 Q5, 6, 12, 14）
> - [Learning_Status.md](./../../Test_Bank/Exam_paper/Transfer/計算機概論/Learning_Status.md)（Ch3 狀態：🟡 待喚醒；115 實考 Q5/Q6/Q12/Q14 全對，須嚴防 Belady's Anomaly、`fork()` 遞推與 RMS 遺忘）

---

## 🗺️ 知識架構總覽 (Tree Diagram)

```mermaid
flowchart LR
    Root(["Chapter 3: 作業系統 Operating Systems"])

    Root --> Sec1["1. OS 核心職責、演進與系統架構"]
    Sec1 --> S1A["OS 任務 vs 非 OS 任務 / 系統演進"]
    Sec1 --> S1B["Cloud IaaS-PaaS-SaaS 與 Big Data 5V"]
    Sec1 --> S1C["Offline / Buffering / Spooling / Caching"]
    Sec1 --> S1D["硬體保護、System Call、Kernel 與 VM"]

    Root --> Sec2["2. 行程、狀態轉換、PCB 與執行緒"]
    Sec2 --> S2A["5-State 狀態轉換與三層排班器"]
    Sec2 --> S2B["PCB 內容 vs 程式指令"]
    Sec2 --> S2C["User-level vs Kernel-level Threads"]

    Root --> Sec3["3. fork() 進程樹與 wait() 系統呼叫"]
    Sec3 --> S3A["fork() 回傳值與短路運算"]
    Sec3 --> S3B["迴圈進程樹遞推 (111 Q24)"]
    Sec3 --> S3C["wait() 回收與 Zombie / Orphan"]

    Root --> Sec4["4. CPU 排班與即時系統排程 (RMS)"]
    Sec4 --> S4A["FCFS / SJF / SRJF / Priority / Aging"]
    Sec4 --> S4B["Round-Robin 甘特圖與佇列順序"]
    Sec4 --> S4C["MLFQ 與效能指標 (WT / TT / RT)"]
    Sec4 --> S4D["RMS 利用率與 Liu-Layland 上界"]

    Root --> Sec5["5. 行程同步、IPC 與臨界區間"]
    Sec5 --> S5A["Message Passing vs Shared Memory"]
    Sec5 --> S5B["Critical Section 三大要件"]
    Sec5 --> S5C["Algorithm 1/2、Peterson 與 Bakery"]
    Sec5 --> S5D["Semaphore / Mutex / Livelock"]

    Root --> Sec6["6. 死結：四要件、預防、避免與偵測恢復"]
    Sec6 --> S6A["四必要條件與 Prevention 對照"]
    Sec6 --> S6B["RAG 單實例 vs 多實例 Cycle"]
    Sec6 --> S6C["Safe State 與 Banker's Algorithm"]
    Sec6 --> S6D["Deadlock-Free 最少資源數公式"]

    Root --> Sec7["7. 連續記憶體配置與碎裂問題"]
    Sec7 --> S7A["First / Best / Worst / Next Fit"]
    Sec7 --> S7B["Internal vs External Fragmentation"]
    Sec7 --> S7C["Compaction 與 Dynamic Binding"]

    Root --> Sec8["8. 分頁、分段與位址轉換"]
    Sec8 --> S8A["Paging vs Segmentation 觀點與碎裂"]
    Sec8 --> S8B["LA / PA 位元計算與 Page Table Size"]
    Sec8 --> S8C["Multi-level Page Table 與 TLB EMAT"]

    Root --> Sec9["9. 虛擬記憶體、頁面置換與猛移"]
    Sec9 --> S9A["Overlay vs Virtual Memory / Demand Paging"]
    Sec9 --> S9B["FIFO / OPT / LRU / Second Chance"]
    Sec9 --> S9C["Belady's Anomaly 與 Stack Algorithm"]
    Sec9 --> S9D["Thrashing、Working Set 與 PFF"]

    click Sec1 href "#sec-1" "點擊前往 1. OS 核心職責、演進與系統架構"
    click Sec2 href "#sec-2" "點擊前往 2. 行程、狀態轉換、PCB 與執行緒"
    click Sec3 href "#sec-3" "點擊前往 3. fork() 進程樹與 wait() 系統呼叫"
    click Sec4 href "#sec-4" "點擊前往 4. CPU 排班與即時系統排程 (RMS)"
    click Sec5 href "#sec-5" "點擊前往 5. 行程同步、IPC 與臨界區間"
    click Sec6 href "#sec-6" "點擊前往 6. 死結：四要件、預防、避免與偵測恢復"
    click Sec7 href "#sec-7" "點擊前往 7. 連續記憶體配置與碎裂問題"
    click Sec8 href "#sec-8" "點擊前往 8. 分頁、分段與位址轉換"
    click Sec9 href "#sec-9" "點擊前往 9. 虛擬記憶體、頁面置換與猛移"
```

<a id="tree-diagram"></a>

### 🎯 本章學習進度檢核 (完成後打勾，建立成就反饋)

- [ ] [1. OS 核心職責、演進與系統架構](#sec-1)
- [ ] [2. 行程、狀態轉換、PCB 與執行緒](#sec-2)
- [ ] [3. `fork()` 進程樹與 `wait()` 系統呼叫](#sec-3)
- [ ] [4. CPU 排班與即時系統排程 (RMS)](#sec-4)
- [ ] [5. 行程同步、IPC 與臨界區間](#sec-5)
- [ ] [6. 死結：四要件、預防、避免與偵測恢復](#sec-6)
- [ ] [7. 連續記憶體配置與碎裂問題](#sec-7)
- [ ] [8. 分頁、分段與位址轉換](#sec-8)
- [ ] [9. 虛擬記憶體、頁面置換與猛移](#sec-9)

---

## 📖 知識點教材

<a id="sec-1"></a>
### 1. OS 核心職責、演進與系統架構 (OS Roles, Cloud, Big Data & VM)

#### 📌 核心概念

> 作業系統（Operating System, OS）是管理電腦硬體資源並作為使用者與硬體間中介的**系統軟體（System Software）**。其核心職責包含：提供使用者介面（User Interface）、有效的資源配置（Resource Allocation）、CPU 與程式排程（Scheduling）、記憶體管理（Memory Management）、檔案系統與 I/O 控制及安全保護。反之，如電子郵件（Email）、瀏覽器、文書編輯器等皆屬**應用軟體（Application Software）**，非 OS 核心任務（**112 Q8**）。
>
> 1. **作業系統演進與系統類型**：
>    - **批次系統（Batch System）**：將同質性工作集中成批並週期性處理（如傳統會計結帳），缺乏即時互動。
>    - **多元程式規劃（Multiprogramming）**：同時載入多個程式至主記憶體（Main Memory），當目前行程（Process）等待 I/O 時立即切換 CPU 給其他行程，以降低 CPU 閒置時間並提高 **CPU 利用率（CPU Utilization）**。
>    - **分時系統（Time-Sharing System）**：為多元程式規劃的互動式延伸，以固定時間片（Time Slice / Time Quantum）輪流分配 CPU（典型採用 Round-Robin），核心目標為**縮短回應時間（Response Time）與提升使用者互動性（Responsiveness）**（**106 Q25(A)**）。
>    - **多處理器系統（Multiprocessor System）**：緊密耦合（Tightly Coupled），多顆 CPU 共享主記憶體與時脈，具備提升吞吐量（Throughput）、規模經濟與容錯性（Fault Tolerance）優勢。
>    - **分散式系統（Distributed System）**：鬆散耦合（Loosely Coupled），透過網路連接各自擁有 CPU、記憶體與 OS 的獨立節點。建置分散式系統的三大經典動機為：**資源共享（Resource Sharing）**、**計算加速（Computation Speedup）**與**通訊協作（Communication）**（**106 Q5**；另有提升可靠性 Reliability）。
>    - **即時系統（Real-Time System）**：**硬即時（Hard Real-Time）**要求任務絕對不可錯過截止時間（Deadline），否則系統失敗；**軟即時（Soft Real-Time）**給予關鍵任務較高優先權，允許偶發輕微延遲。
>    - **嵌入式系統（Embedded System）與物聯網（IoT）三層架構**：嵌入式系統將專用晶片與輕量 OS 植入裝置中；IoT 三層由下而上依序為**感知層（Perception Layer，如 RFID、感測器）→ 網路層（Network Layer，如 Bluetooth、Wi-Fi、4G/5G/6G）→ 應用層（Application Layer，如智慧家電）**。
>
> 2. **雲端運算（Cloud Computing）與大數據（Big Data）**：
>    - **三大服務模式**：`IaaS`（Infrastructure as a Service，虛擬化底層 CPU/RAM/Storage，例：AWS EC2、Microsoft Azure、Google **GCP**）；`PaaS`（Platform as a Service，提供開發與部署執行環境，例：Google App Engine / GAE）；`SaaS`（Software as a Service，直接透過網路使用應用軟體，例：Gmail、Dropbox、YouTube）。
>    - **四大部署模式**：公有雲（Public Cloud）、私有雲（Private Cloud，自建機房、安全性高、成本高）、混合雲（Hybrid Cloud = Public + Private）、社群雲（Community Cloud，由特定共同利益組織共享）。
>    - **Big Data 5V**：`Volume`（巨量性）、`Velocity`（高速性：資料產生與處理速度快）、`Variety`（多樣性：結構化/非結構化）、`Veracity`（真實性／可信度）、`Value`（商業／應用價值）。
>
> 3. **I/O 處理與資料緩衝演進**：
>    - **離線作業（Offline Processing）**：早期離峰時透過磁帶（Tape）中介低速讀卡機（Card Reader）或印表機，避免高速 CPU 直接停等低速裝置。
>    - **緩衝（Buffering）**：在主記憶體（MEM）中配置緩衝區（如 Disk ↔ MEM），讓 CPU 運算與**同一行程自身的 I/O 操作**能重疊進行。
>    - **假離線（Spooling, Simultaneous Peripheral Operations On-Line）**：利用磁碟（Disk）作為大型共享佇列，讓 CPU 計算與**多個行程／其他裝置的 I/O** 同時重疊（典型應用：印表機佇列 Printer Spooler），亦可視為 I/O 裝置的虛擬化技術。
>    - **快取（Caching）**：將高頻存取資料複製於高速記憶體（如 MEM ↔ Cache），寫回策略分為 `Write-through`（寫入 Cache 時同步立即寫回下層記憶體）與 `Write-back`（寫入時僅更新 Cache 並標記 Dirty Bit，待該區塊被置換 Evict 時才寫回主記憶體）。
>
> 4. **雙模式保護、介面與核心架構**：
>    - **硬體保護機制**：**Timer（計時器）**防止單一行程霸佔 CPU；**雙模式（Dual-Mode: User Mode / Kernel(Monitor) Mode）**防止使用者直接執行特權指令（Privileged Instructions）或直接存取 I/O；記憶體保護則使用 **Fence Register**（界限暫存器，隔離 OS 監視區與使用者區，要求存取位址 `>= Fence`）及 **Base & Limit Registers**（隔離多行程使用者區，合法條件為 `Base <= Address < Base + Limit`）。
>    - **命令直譯器（Command Interpreter / Shell）**：分為**整合式（Integrated）**（指令內建於 OS 中，執行快但擴充彈性差）與**隔離式（Isolated）**（指令為磁碟上的獨立可執行程式，易擴充但啟動較慢）。
>    - **系統呼叫（System Call）**：使用者程式（含 C 標準函式庫的 Runtime Routine）在 **User Mode** 執行，遇 I/O 或核心服務需求時觸發 **Trap / Software Interrupt**，切換至 **Kernel / Monitor Mode** 執行對應核心常式，完成後再切回 User Mode。
>    - **巨核心（Monolithic Kernel）vs 微核心（Microkernel）**：巨核心將檔案系統、驅動程式、排程與記憶體管理皆置於核心空間，溝通開銷低、效能佳，但隔離性與擴充維護性較弱（例：Linux、**Android**）；微核心僅保留最小必要機制（排程、IPC、基本記憶體管理），其餘服務移至 User Space 以訊息傳遞互動，可靠性與模組化佳但 IPC 切換成本高（例：Mach、QNX、L4）；現代如 Windows NT 採**混合核心（Hybrid Kernel）**。
>    - **虛擬機器（Virtual Machine, VM）與 Hypervisor**：VM 利用系統軟體在一套實體硬體上抽象並模擬多個彼此隔離的虛擬執行環境（提供給使用者一組由系統軟體建立的服務與資源，**111 Q7**）。**Type-1（Bare-Metal / 原生型）** Hypervisor 直接建置於硬體之上（效能較佳，如 VMware ESXi、Xen、KVM）；**Type-2（Hosted / 寄生型）** 作為應用程式執行於 Host OS 之上（安裝便利但多一層開銷，如 VirtualBox、VMware Workstation）。三大資源虛擬化對應：CPU → CPU Scheduling、Memory → Virtual Memory、I/O → Spooling。

#### 📐 關鍵公式 / 定理

> - **Fence Register 合法位址條件**（保護 OS Monitor Area）：
>   $$\text{Address} \ge \text{Fence}$$
>   若 $\text{Address} < \text{Fence}$，硬體立即發出 Trap 交由 OS 處理（保護低位址 OS 區域）。
> - **Base & Limit Registers 合法位址條件**（隔離 User Program Area 內各行程）：
>   $$\text{Base} \le \text{Address} < \text{Base} + \text{Limit}$$
>   其中 $\text{Base}$ 為行程實體起始位址（物理位址），$\text{Limit}$ 為行程合法位址長度（大小）；注意右側為**嚴格小於 `<`**（偏移範圍為 $0$ 至 $\text{Limit} - 1$）。
> - **三大硬體資源虛擬化映射**：
>   - CPU 虛擬化 $\iff$ CPU Scheduling / Time-Sharing
>   - Memory 虛擬化 $\iff$ Virtual Memory（Demand Paging）
>   - I/O 虛擬化 $\iff$ Spooling（利用磁碟佇列共享獨佔式慢速裝置）

#### 💡 重要觀念提醒

> | 比較項目 | Offline | Buffering | Spooling | Caching |
> |:---|:---|:---|:---|:---|
> | **中介媒體** | 磁帶（Tape） | 主記憶體（RAM） | 磁碟（Disk） | 高速快取（Cache/RAM） |
> | **重疊對象** | 離峰批次預先搬移 | CPU 與**本身** I/O 重疊 | CPU 與**其他行程** I/O 重疊 | 降低慢速層級存取延遲 |
> | **關鍵特色** | 非同時、人工/離線 | 速度匹配、單一裝置 | 共享佇列、I/O 虛擬化 | 保留**副本**、局部性原理 |
>
> | 核心架構 | 放置於 Kernel Space 之服務 | 效能 | 穩定/擴充性 | 典型代表 |
> |:---|:---|:---|:---|:---|
> | **Monolithic** | 排程、IPC、MEM、FS、驅動程式 | 高（直接函式呼叫） | 較低（單一驅動錯誤易崩潰） | Linux、Unix、Android |
> | **Microkernel** | 僅最小 IPC、排程、基本 MEM | 較低（頻繁 User/Kernel IPC） | 高（服務故障不拖垮核心） | Mach、QNX、L4 |
> | **Hybrid** | 依效能考量混合保留部分服務於核心 | 中高 | 中 | Windows NT 核心家族、macOS XNU |
>
> - **勘誤與高頻陷阱修正**：
>   - `NB-CS-ERR-001`：原筆記將 Google 公有雲誤寫為 `GAP`，正確縮寫為 **`GCP`（Google Cloud Platform）**。
>   - `NB-CS-ERR-002`：原筆記將 Big Data 5V 第 4 項拼寫為 `Verocity`，正確拼寫為 **`Veracity`（真實性）**。
>   - `NB-CS-ERR-003`：原筆記將 `Write-back` 簡寫為「批次／週期回寫」不夠精確；正確定義為資料修改時僅寫入 Cache 並標記 **Dirty Bit**，待該 Cache Block **被置換（Evict）時**才回寫至主記憶體（非固定週期寫回）。
>   - `NB-CS-ERR-051`：原筆記將整合式 Command Interpreter 拼為 `Intergrated`，正確拼寫為 **`Integrated`**。
>   - `NB-CS-ERR-052`：原筆記有三處關鍵錯誤：(1) **C Library 的 Runtime Routine 執行於 `User Mode`**，透過 Trap / System Call 才切入 `Monitor / Kernel Mode`（非執行於 Monitor Mode 內）；(2) 正確英文為 **`Virtual Machine`**（非 `Visual Machine`）；(3) **Android 採用基於 Linux 的 Monolithic Kernel**，Windows NT 屬 **Hybrid Kernel**，純 **Microkernel** 代表為 Mach、QNX、L4。
> - **考古題座標**：`106 Q5`（分散式三大動機）、`111 Q7`（Virtual Machine 定義）、`112 Q8`（非 OS 任務：Email）。
> - 🔗 **關聯**：Chapter 2 — Cache Write-through / Write-back 策略與記憶體階層；Chapter 3 — [Section 4](#sec-4) 分時系統目標與 [Section 9](#sec-9) 虛擬記憶體。

#### 📊 範例

> **題目**：某採用 Base & Limit 暫存器進行實體記憶體保護的系統中，行程 P1 的 `Base = 48000`、`Limit = 12000`，而 OS 佔據低位址 `[0, 32767]`（故 `Fence = 32768`）。當 CPU 於 User Mode 下依序存取下列實體位址時，請判斷哪些合法、哪些會觸發 Trap，並說明若程式呼叫 `fwrite()` 寫檔，模式切換順序為何。
> 1. `48000`  2. `59999`  3. `60000`  4. `32767`
>
> **逐步解題**：
> 1. **檢查 P1 的合法位址區間**：`Base <= Address < Base + Limit`，即 $48000 \le \text{Address} < 48000 + 12000 = 60000$（亦即 `[48000, 59999]`）。
>    - 位址 `48000`：符合下界 $48000 \le 48000 < 60000$ → **合法**。
>    - 位址 `59999`：符合上界 $48000 \le 59999 < 60000$ → **合法**（最後 1 個合法位元組）。
>    - 位址 `60000`：等於 `Base + Limit`，已越界進入相鄰空間 → **非法，觸發 Trap（Memory Protection Fault）**。
>    - 位址 `32767`：小於 `Base`（且小於 `Fence = 32768`，屬於 OS Monitor Area） → **非法，觸發 Trap**。
> 2. **`fwrite()` 模式切換順序**：使用者程式（User Mode）→ 呼叫 C Library 的 Runtime Routine `fwrite()`（仍在 **User Mode**）→ 內部發出 `write()` System Call / Trap（硬體將 Mode Bit 設為 Kernel Mode）→ OS 核心執行檔案系統與驅動程式寫入（**Kernel Mode**）→ 回傳結果並將 Mode Bit 切回 **User Mode**。
>
> **最終答案**：`48000` 與 `59999` 合法；`60000` 與 `32767` 觸發 Trap；`fwrite()` 的 C 函式庫執行於 User Mode，僅於 System Call Trap 後才進入 Kernel Mode。

<a id="q-sec-1"></a>
#### ✏️ 練習題

**Q1.1.** 下列關於雲端運算、大數據、快取與 I/O 虛擬化的敘述，何者**正確**？ `[Medium]`
(A) 在 `Write-back` 快取策略中，每次 CPU 修改資料後，系統會等待固定時鐘週期到期再將所有快取區塊寫回主記憶體
(B) `Spooling` 主要是在主記憶體中配置空間，使 CPU 計算僅能與同一行程自身的 I/O 操作重疊
(C) 若新創公司希望自行部署應用程式與資料庫邏輯，但不願維護底層作業系統與虛擬機更新，最適合選擇 `PaaS` 服務模式
(D) 在 Big Data 5V 中，資料同時包含結構化表格、串流影片與非結構化日誌檔的特性屬於 `Veracity`

**Q1.2.** 關於作業系統介面、核心架構與虛擬機器（Virtual Machine），下列敘述何者**錯誤**？ `[Medium]`
(A) 在標準 Linux/POSIX 系統呼叫流程中，C 標準函式庫中的 `printf()` Runtime Routine 本身執行於 User Mode，真正切入 Kernel Mode 是發生在 Trap / System Call 指令之後
(B) 相較於 Monolithic Kernel，Microkernel 將檔案系統與裝置驅動程式移至 User Space，因此核心本身更小且隔離性較高，但模組間溝通必須透過訊息傳遞而增加額外開銷
(C) Type-1（Bare-Metal）Hypervisor 直接建置於實體硬體之上；Type-2（Hosted）Hypervisor 則作為一般程式執行於 Host OS 之上，故前者通常具有較佳的效能表現
(D) Android 為了模組化與安全性考量，採用典型的純微核心（Pure Microkernel）架構；而隔離式（Isolated）Command Interpreter 因指令直接內建於 Kernel 中，故執行速度較快

**Q1.3.**（複選）關於分散式系統（Distributed System）、系統類型與硬體保護機制，下列敘述哪些**正確**？ `[Hard]`
(A) 建置分散式系統的常見動機包含資源共享（Resource Sharing）、運算加速（Speedup）與節點間通訊（Communication）
(B) 若採用 Base = `25600`、Limit = `4096` 的保護暫存器，則位址 `29696` 為該行程最後一個合法位址
(C) 分時系統（Time-Sharing）設計 CPU 排班時的首要目標是最小化上下文切換次數，而非改善使用者回應時間
(D) 一個提供系統軟體抽象化資源與隔離執行環境，使單一實體硬體能模擬多個獨立執行環境的架構稱為虛擬機器（Virtual Machine）
(E) 傳統 IoT 三層架構由底層至高層依序為：感知層（Perception）→ 網路層（Network）→ 應用層（Application）

👉 [查看本節練習題答案與詳細解析](#ans-sec-1)

---

<a id="sec-2"></a>
### 2. 行程、狀態轉換、PCB 與執行緒 (Processes, States, PCB & Threads)

#### 📌 核心概念

> 1. **程式（Program）vs 行程（Process）**：Program 是存放在磁碟上被動的指令集合（Passive Entity）；Process 則是**執行中的程式（Program in Execution）**，為主動實體（Active Entity），擁有自己的記憶體空間（Text / Data / Heap / Stack）、暫存器狀態與行程控制區塊。
>
> 2. **五狀態轉換圖（5-State Process Transition Model）**：
>    - `New` → `Ready`：長期排班器（Long-Term Scheduler）將行程載入主記憶體（Admitted）。
>    - `Ready` → `Running`：短期排班器（Short-Term / CPU Scheduler）挑選行程分配 CPU（Dispatch）。
>    - `Running` → `Ready`：**計時器中斷（Timer Interrupt / Time Quantum Expired）**或被更高優先權行程搶奪（Preempted）。
>    - `Running` → `Waiting (Blocked)`：行程發出 I/O 請求或等待某事件發生（如 `wait()`、`sem_wait()`），主動放棄 CPU。
>    - `Waiting` → `Ready`：**I/O 操作或等待事件完成**（I/O Completion Interrupt）；行程**必須先回到 Ready Queue 排隊等待 CPU**，**絕對不會直接從 Waiting 跳至 Running**（**112 Q5**、**115 Q5**）！
>    - `Running` → `Terminated`：行程正常執行完畢（`exit()`）或發生致命錯誤被終止。
>    - *（延伸：7 狀態模型加上 `Suspended Ready` 與 `Suspended Blocked`，由中期排班器執行 Swap Out / Swap In。）*
>    - 重要辨析：**Waiting 狀態的行程是在等待 I/O 或事件完成**，而非等待 CPU 資源；**等待 CPU 資源的是 Ready 狀態**（**106 Q23(E)**）。
>
> 3. **行程控制區塊（Process Control Block, PCB / Process Table Entry）**：
>    - PCB 是 OS 用來記錄並管理單一行程執行現場的資料結構，內容包含：Process State（目前是 Ready / Running / Waiting 等）、PID、Program Counter (PC)、CPU Registers 備份、CPU 排班資訊（如 **Priority**、佇列指標）、記憶體管理資訊（如 Base/Limit、**Page Table / 分配的記憶體區域位置**）、Account 資訊與 I/O 狀態（已開啟檔案清單）。
>    - **PCB 不包含什麼？** 行程實際執行的**機器語言指令（Machine Language Instructions）**與程式資料皆位於主記憶體的 Text/Data/Heap/Stack 區段中，絕不會直接塞進 PCB 表格（**108 Q1**）。
>
> 4. **三層排班器（Three-Level Schedulers）**：
>    - **長期排班器（Long-Term Scheduler / Job Scheduler）**：決定磁碟 Job Queue 中哪些程式能進入記憶體 Ready Queue，直接控制**多元程式規劃程度（Degree of Multiprogramming）**；執行頻率最低，並需妥善混合 CPU-bound 與 I/O-bound 行程。
>    - **短期排班器（Short-Term Scheduler / CPU Scheduler）**：從 Ready Queue 挑選下一個獲得 CPU 的行程，執行頻率極高（毫秒等級），演算法必須快速輕量。
>    - **中期排班器（Medium-Term Scheduler / Swapper）**：當記憶體壓力過大或發生猛移（Thrashing）風險時，執行 **Swap Out / Swap In** 暫時移出部分行程以降低 Degree of Multiprogramming。
>
> 5. **執行緒（Thread / Lightweight Process）與切換成本**：
>    - Thread 是 **CPU 排班與執行的最小單位**；Process 是**資源配置與保護的最小單位**。
>    - **共享 vs 獨立**：同一 Process 內的所有 Threads **共享** Code（Text）、Data、Heap、開啟檔案與全域變數（故溝通快，但可能引發 Race Condition）；每個 Thread **獨立擁有**自己的 Thread ID、Program Counter (PC)、**Registers** 與 **Stack**。
>    - **User-Level Thread (ULT) vs Kernel-Level Thread (KLT)**：
>      - `ULT` 完全由使用者空間的執行緒函式庫（Thread Library）管理，核心**完全不知道**其存在，因此**核心無法直接排程 ULT**（**107 Q30(D)**）！優點是切換免進 Kernel Mode、速度極快；缺點是若其中一條 ULT 呼叫阻塞式系統呼叫（Blocking System Call），在 Many-to-One 模型下會導致整個 Process 阻塞，且無法善用多核心平行執行。
>      - `KLT` 由 OS 核心直接建立與排程，單一執行緒阻塞不會影響同 Process 其他執行緒，且可分配至多核心平行執行；缺點是建立與切換需進入 Kernel Mode，成本高於 ULT。
>    - **切換成本比較**：同 Process 內切換 Thread 時，不需更換位址空間（Address Space）、不需更換 Page Table（`PTBR`）、**不需清空（Flush）TLB**，只需保存/載入暫存器與 Stack Pointer；而跨 Process 的 Context Switch 必須切換記憶體映射並 Flush TLB，成本遠高於同行程 Thread Switch。

#### 📐 關鍵公式 / 定理

> - **合法的 5-State 轉換邊集合**：
>   $$E = \{(\text{New}, \text{Ready}),\; (\text{Ready}, \text{Running}),\; (\text{Running}, \text{Ready}),\; (\text{Running}, \text{Waiting}),\; (\text{Waiting}, \text{Ready}),\; (\text{Running}, \text{Terminated})\}$$
>   關鍵否定式：$(\text{Waiting}, \text{Running}) \notin E$；$(\text{Ready}, \text{Waiting}) \notin E$（必須先取得 CPU 才能主動發出 I/O 請求）。
> - **上下文切換（Context Switch）開銷關係**：
>   $$\text{Cost}(\text{ULT Switch}) < \text{Cost}(\text{KLT Switch, same Process}) \ll \text{Cost}(\text{Process Switch})$$

#### 💡 重要觀念提醒

> | 比較維度 | User-Level Thread (ULT) | Kernel-Level Thread (KLT) | Process |
> |:---|:---|:---|:---|
> | **排程與管理者** | User-space Thread Library | OS Kernel | OS Kernel |
> | **Kernel 能否直接排程** | **不能**（僅排程所屬 Process） | **能** | **能** |
> | **單一阻塞影響** | 阻塞整個 Process（Many-to-One） | 不影響同 Process 其他 Threads | 僅阻塞該 Process |
> | **多核心平行度** | 無法（單 Process 一次僅佔 1 核） | 可同時於多核心平行執行 | 可平行執行 |
> | **切換成本 / TLB Flush** | 極低 / 免 Flush | 中 / 同 Process 免 Flush | 高 / 須 Flush TLB（無 ASID） |
>
> | 項目 | 是否存於 PCB？ | 實際位置或說明 |
> |:---|:---:|:---|
> | Process State / PID / Priority | ✅ | PCB 核心欄位 |
> | PC / 暫存器備份 / 排班指標 | ✅ | Context Switch 儲存於 PCB |
> | Page Table 指標（PTBR）或 Base/Limit | ✅ | 記憶體管理欄位 |
> | 正在執行的機器碼指令（Machine Code） | ❌ | 位於記憶體 **Text (Code) Segment**（**108 Q1**） |
> | 函式區域變數與動態配置區塊 | ❌ | 位於記憶體 **Stack / Heap Segment** |
>
> - **考古題座標**：`106 Q23(E)`（Waiting 等事件/I/O 非 CPU）、`107 Q30(D)`（ULT 不可由 Kernel 排程）、`108 Q1`（PCB 不含機器指令）、`112 Q5`（無 Waiting → Running）、`115 Q5`（I/O 完成先回 Ready）。
> - 🔗 **關聯**：Chapter 3 — [Section 4](#sec-4) 排班演算法與 Context Switch、[Section 8](#sec-8) TLB Context Switch Flush。

#### 📊 範例

> **題目**：某單核心、支援搶奪式排班的作業系統採用 Many-to-One 執行緒模型（所有 User-Level Threads 映射到單一 KLT）。行程 P1 內有 ULT `T1`、`T2`，行程 P2 為單執行緒。若 P1 的 `T1` 正在 CPU 上執行並發出同步磁碟讀取（Blocking Read I/O），請逐步說明：(1) P1 與 `T2` 的狀態變化；(2) 磁碟讀取完成中斷發生後，P1 最先進入哪個狀態？(3) 當 OS 從 P1 切換至 P2 時，為何比同行程內 `T1 → T2` 切換昂貴許多？
>
> **逐步解題**：
> 1. **發出 Blocking Read I/O 時**：核心只能看見單一 KLT（代表 P1）。當系統呼叫阻塞時，核心將 **P1 由 `Running` 轉為 `Waiting`**；因採 Many-to-One 模型，即使 `T2` 本身仍有計算工作，使用者層執行緒庫也無法取得 CPU 排程 `T2`，故 **`T2` 被連帶阻塞**，無法執行。
> 2. **I/O 完成中斷後**：磁碟控制器發出中斷，OS 的中斷處理常式將 P1 的狀態由 **`Waiting` 移至 `Ready`**（放入 Ready Queue）。即便 CPU 當下執行的是低優先權行程或閒置，標準 5-State 模型中 P1 仍先進入 `Ready`，等待短期排班器 Dispatch 後才進入 `Running`。
> 3. **P1 → P2 切換 vs `T1 → T2` 切換成本**：P1 與 P2 擁有各自獨立的虛擬位址空間與 Page Table。切換至 P2 必須：(a) 儲存 P1 的暫存器與 PC 至 P1 的 PCB；(b) 更新 `PTBR` 指向 P2 的 Page Table；(c) 清空 TLB（若無 ASID）並造成 Cache 冷啟動 Miss 上升。反之，同行程內 `T1 → T2` 共享同一位址空間，不需切換 `PTBR` 或 Flush TLB。
>
> **最終答案**：(1) P1 轉為 `Waiting`，`T2` 連帶無法執行；(2) 先進入 `Ready`；(3) 跨行程切換需更換位址空間與 Page Table 並 Flush TLB（及增加 Cache Miss）。

<a id="q-sec-2"></a>
#### ✏️ 練習題

**Q2.1.** 下列關於五狀態行程轉換（5-State Model）的敘述，何者**正確**？ `[Medium]`
(A) 當一處於 `Waiting` 狀態的行程所等待的磁碟 I/O 完成時，若系統採搶奪式排班，它一定會直接從 `Waiting` 轉為 `Running`
(B) 當時間片（Time Quantum）用完且系統發出 Timer Interrupt 時，目前執行中的行程會由 `Running` 轉為 `Waiting`
(C) 若某行程剛從 `Ready` 被短期排班器選中前發現仍缺某筆資料，它可以直接從 `Ready` 轉為 `Waiting`
(D) 在標準五狀態模型中，`Running → Ready` 與 `Waiting → Ready` 皆為合法轉換，但 `Waiting → Running` 與 `Ready → Waiting` 皆不會發生

**Q2.2.** 下列哪一組項目**全部屬於** PCB（Process Control Block）通常保存的資訊，而不包含非 PCB 內容？ `[Medium]`
(A) 行程優先權（Priority）、行程目前狀態（State）、Program Counter、配置給該行程的記憶體起始位址／分頁表指標
(B) 行程 ID（PID）、CPU 暫存器備份、行程正在執行的機器語言指令（Machine Code）
(C) 已開啟檔案清單、Heap 動態配置資料本體、排班佇列指標
(D) Process State、Priority、函式區域變數的完整 Stack 記憶體陣列內容

**Q2.3.** 假設某 4 核心系統上執行一個多執行緒程式 P，共建立 4 條計算密集型（CPU-bound）執行緒，其中 1 條偶爾會發出阻塞式磁碟 I/O。請比較系統採用 **User-Level Threads（Many-to-One）** 與 **Kernel-Level Threads（One-to-One）** 時，在「(a) 最大可同時利用的 CPU 核心數」、「(b) 單一執行緒阻塞的影響」、「(c) 執行緒切換是否需 Kernel Mode 介入」三項指標的差異。下列敘述何者**正確**？ `[Hard]`
(A) Many-to-One：(a) 4 核、(b) 不影響其餘 3 條、(c) 需 Kernel Mode
(B) Many-to-One：(a) 1 核、(b) 阻塞整個行程 P、(c) 不需 Kernel Mode；One-to-One：(a) 4 核、(b) 僅阻塞發出 I/O 者、(c) 需 Kernel Mode
(C) One-to-One：(a) 4 核、(b) 阻塞整個行程 P、(c) 不需 Kernel Mode
(D) Many-to-One：(a) 1 核、(b) 不影響其餘 3 條、(c) 由 Kernel 直接排程各 ULT

👉 [查看本節練習題答案與詳細解析](#ans-sec-2)

---

<a id="sec-3"></a>
### 3. `fork()` 進程樹與 `wait()` 系統呼叫 (`fork()` Process Creation & `wait()`)

#### 📌 核心概念

> 1. **POSIX `fork()` 系統呼叫語意**：
>    - 呼叫 `fork()` 會複製目前呼叫行程（Parent Process）的位址空間（實務常以 Copy-on-Write 最佳化），建立一個全新的子行程（Child Process），兩者皆從 `fork()` **返回點之後的下一行指令**繼續執行。
>    - **回傳值區分身分**（考題核心）：
>      - 在 **Parent Process** 中：`fork()` 回傳新建立的 **Child PID（正整數 `> 0`）** → 在 C 語言布林條件中為 **True**。
>      - 在 **Child Process** 中：`fork()` 回傳 **`0`** → 在 C 語言布林條件中為 **False**。
>      - 失敗時（通常考試假設皆成功）：僅在 Parent 回傳 `-1`，不產生 Child。
>
> 2. **迴圈與條件式 `fork()` 進程樹遞推法**：
>    - **無條件單一迴圈**：`for (int i = 0; i < n; i++) fork();` 每輪所有現存行程數變為 $2$ 倍，總行程數（含初始 `main`）為 $2^n$，**新建子行程數**則為 $2^n - 1$（務必看清題意是否包含 `main`！）。
>    - **含 `if (fork() == 0)` 分支的逐輪乘法遞推（台聯大 `111 Q24` 必考陷阱！）**：
>      - 絕對不要「用眼睛數有幾個 `fork()` 關鍵字就直接 $+1$」！
>      - **正確方法**：追蹤單一進入該輪的行程，經過分支後會分裂成幾個行程：
>        - 在 `111 Q24` 中：
>          ```c
>          for (int i = 1; i < 5; i++) {
>              if ((fork()) == 0)
>                  fork();
>              else {
>                  fork();
>                  fork();
>              }
>          }
>          ```
>        - **單輪分裂倍數分析**：進入迴圈的 1 個行程執行 `if ((fork()) == 0)`：
>          - `Child`（回傳 `0`，條件為真）進入 `if` 分支，再執行 **1 次** `fork()` → 變成 $2^1 = 2$ 個行程。
>          - `Parent`（回傳 `> 0`，條件為假）進入 `else` 分支，連續執行 **2 次** `fork()`；重點是**第 1 次 `fork()` 生出的子行程，也會繼續執行第 2 次 `fork()`** → 變成 $2^2 = 4$ 個行程！
>          - 每輪 1 個行程總共變為 $2 + 4 = \mathbf{6}$ 個行程！
>          - 迴圈執行 `i = 1, 2, 3, 4` 共 **4 輪**，故總行程數 $= 6^4 = \mathbf{1296}$（選項 `(D)`）！
>        - **常見誤判剖析**：誤將「初始 1 個 + `if` 生 1 + `if` 內生 1 + `else` 兩行生 2」加成 `5` 而誤選 $5^4 = 625$（選項 `(B)`）；亦有人誤算 `i = 1..5` 為 5 輪而誤選 $6^5 = 7776$（選項 `(E)`）。
>
> 3. **C 語言短路求值（Short-Circuit Evaluation）與 `fork()`**：
>    - `A && B`：只有當 `A` 為真（`fork() > 0`，即 **Parent**）時才會執行 `B`；Child（回傳 `0`）會直接短路跳過 `B`！
>    - `A || B`：只有當 `A` 為假（`fork() == 0`，即 **Child**）時才會執行 `B`；Parent（回傳 `> 0`）會直接短路跳過 `B`！
>
> 4. **`wait()` 回收機制、Zombie 與 Orphan Process**：
>    - **`wait(&status)`**：Parent 呼叫 `wait()` 會暫停（Blocked / Waiting），直到某個 Child 終止，並可透過 `status` **取得 Child 的結束返回值（Exit Value）**（**106 Q23(C)**），同時回收 Child 的 PCB 與系統表格欄位。
>    - **殭屍行程（Zombie Process）**：Child 已經執行完畢終止，記憶體多已釋放，但 Parent 尚未呼叫 `wait()` 讀取其結束狀態，導致該 Child 的 PCB（退出碼與 PID）仍殘留於系統行程表（Process Table）中。
>    - **孤兒行程（Orphan Process）**：Parent 先於 Child 結束，Child 仍在執行中；在 UNIX/Linux 系統中，Orphan 通常會被系統根行程（如 PID 1 `init` / `systemd`）收養並於結束後協助 `wait()` 回收。

#### 📐 關鍵公式 / 定理

> - **無條件連續 $k$ 次 `fork()`**：
>   $$\text{Total Processes} = 2^k, \qquad \text{Newly Created Children} = 2^k - 1$$
> - **對稱條件迴圈遞推（無 `break` / `continue` / `return`）**：若每輪單一行程分支產生倍數為 $r$，執行 $t$ 輪後：
>   $$N(t) = r^t$$
>   以 `111 Q24` 為例：$r = \underbrace{2^1}_{\text{if 分支}} + \underbrace{2^2}_{\text{else 分支}} = 6$，$t = 4$（`i = 1, 2, 3, 4`），故 $N(4) = 6^4 = 1296$。
> - **含 `break` 之非對稱迴圈遞推**：務必分別維護兩個狀態變數——第 $i$ 輪開始時「仍在迴圈內之行程數 $L_i$」與「已提前跳出（不再參與後續迴圈）之累計行程數 $B_i$」，總數為 $L_t + B_t$。

#### 💡 重要觀念提醒

> | 表達式 / 條件 | Parent (`fork() > 0`) | Child (`fork() == 0`) | 單行程經過後總數 |
> |:---|:---|:---|:---:|
> | `fork();` | 繼續往下 | 繼續往下 | 2 |
> | `fork() && fork();` | 執行右側 `fork()`（變 2） | 短路跳過右側（維持 1） | 3 |
> | `fork() || fork();` | 短路跳過右側（維持 1） | 執行右側 `fork()`（變 2） | 3 |
> | `if (fork()==0) fork(); else { fork(); fork(); }` | 走 `else`（$2^2=4$） | 走 `if`（$2^1=2$） | **6**（非 5！） |
>
> - **考場防呆三步法（`111 Q24` 驗證）**：
>   1. 確認迴圈**確切執行次數**（`i=1; i<5` 是 4 次，不是 5 次！）。
>   2. 確認問的是「**含 `main` 的總行程數**」還是「**新建子行程數**」（差 1！）。
>   3. **用「進程數向量」逐行追蹤**，絕不用「數 `fork()` 個數」的心算法，以免漏掉 `else` 裡連續兩個 `fork()` 的乘積效應（Python 模擬驗證：`111 Q24` 精確輸出 **`1296`**，陷阱值 $5^4 = 625$、$6^5 = 7776$、$4^4 = 256$）。
> - **注意 `exit()` 與 `wait()` 搭配**：`Zombie` 佔用 PCB 欄位（非大量 RAM）；`Orphan` 並不會造成 PCB 洩漏，因為 `init` / `systemd` 會定期收養並回收。
> - **考古題座標**：`106 Q23(C)`（`wait()` 取得子行程結束值）、`111 Q24`（`fork()` 巢狀條件迴圈總行程數 $= 6^4 = 1296$）。
> - 🔗 **關聯**：Chapter 3 — [Section 2](#sec-2) PCB 欄位與行程終止狀態；Chapter 4 — C 語言短路求值（`&&` / `||`）。

#### 📊 範例

> **題目**：執行下列 C 程式碼（假設所有 `fork()` 皆成功，且忽略 I/O 緩衝差異），請問總共會產生幾個行程（含初始 `main` 行程）？其中有多少個行程是經由 `break` 跳出迴圈的？
> ```c
> int main() {
>     for (int i = 0; i < 3; i++) {
>         if (fork() == 0) {
>             fork();
>             break;
>         }
>         fork();
>     }
>     return 0;
> }
> ```
>
> **逐步解題**：
> 維護每輪開始前：仍在迴圈內行程數 $L_i$、先前已 `break` 跳出之累計行程數 $B_i$。初始 $L_0 = 1,\; B_0 = 0$。
> - **單輪規則**：$L_i$ 個行程執行 `if (fork() == 0)`，分裂為 $L_i$ 個 Child（進 `if`）與 $L_i$ 個 Parent（跳過 `if`）。
>   - Child 執行 `fork(); break;` → 變為 $2 L_i$ 個，**全部跳出迴圈**：$B_{i+1} = B_i + 2 L_i$。
>   - Parent 跳過 `if`，執行最後的 `fork();` → 變為 $2 L_i$ 個，**全部留在迴圈內**：$L_{i+1} = 2 L_i$。
> - **逐輪追蹤**：
>   - $i = 0$：$B_1 = 0 + 2(1) = 2$，$L_1 = 2(1) = 2$（此時總計 $4$）。
>   - $i = 1$：$B_2 = 2 + 2(2) = 6$，$L_2 = 2(2) = 4$（此時總計 $10$）。
>   - $i = 2$：$B_3 = 6 + 2(4) = 14$，$L_3 = 2(4) = 8$（此時總計 $22$）。
>
> **最終答案**：總行程數（含 `main`）$= 14 + 8 = \mathbf{22}$ 個（其中 **14** 個經由 `break` 跳出，**8** 個自然跑完 3 輪迴圈）。

<a id="q-sec-3"></a>
#### ✏️ 練習題

**Q3.1.** 執行下列 C 程式碼（假設所有 `fork()` 皆成功），請問包含 `main` 行程在內，總共存在幾個行程？ `[Hard]`
```c
int main() {
    for (int i = 0; i < 3; i++) {
        if (fork() == 0) {
            fork();
            if (i >= 1)
                break;
        } else {
            fork();
        }
    }
    return 0;
}
```
(A) 24
(B) 32
(C) 40
(D) 64
(E) 48

**Q3.2.** 執行下列 C 程式片段（假設所有 `fork()` 皆成功，且行末無換行緩衝問題），請回答：(1) 總共會產生幾個行程（含 `main`）？(2) 若最後一行加上 `printf("X");`，共會印出幾個 `X`？(3) 若改為 `if (fork() && (fork() || fork())) fork();`（不執行獨立的最後一次 `fork();`），總行程數為何？ `[Hard]`
```c
fork() && (fork() || fork());
fork();
```

**Q3.3.** 下列關於 UNIX/POSIX 行程建立與 `wait()` 回收機制的敘述，何者**錯誤**？ `[Medium]`
(A) 若某子行程呼叫 `exit(7)` 結束，而父行程仍在忙於計算且尚未呼叫 `wait()`，該子行程會暫時成為 Zombie Process，保留 PCB 中的退出資訊供父行程讀取
(B) 若父行程在子行程尚未結束前就先終止，該子行程會成為 Orphan Process，通常會被 PID 1（如 `init` / `systemd`）收養
(C) 父行程呼叫 `wait(&status)` 後，若已有子行程結束，可用來取得該子行程的退出狀態值並釋放其殘留的 PCB 資源
(D) 呼叫 `fork()` 成功後，子行程會從 `main()` 的第一行重新開始執行，且父子行程共享同一個 `fork()` 回傳值（皆大於 0）

👉 [查看本節練習題答案與詳細解析](#ans-sec-3)

---

<a id="sec-4"></a>
### 4. CPU 排班與即時系統排程 (CPU Scheduling & Rate Monotonic Scheduling)

#### 📌 核心概念

> 1. **排班效能指標（Scheduling Criteria）**：
>    - **周轉時間（Turnaround Time, TT）**：行程從**交付／到達系統（Arrival Time, AT）**到**完全結束（Completion Time, CT）**的總時間間隔（**107 Q30(E)**）。
>    - **等待時間（Waiting Time, WT）**：行程在 **Ready Queue** 中等待 CPU 的累計時間（不含執行時間與 I/O 等待時間）。
>    - **回應時間（Response Time, RT）**：行程到達後到**首次開始執行／產生回應**的時間（`First Start - Arrival`）。
>    - **分時系統（Time-Sharing）的最適指標**：**最小化回應時間（Response Time）與維持公平互動性**，而非單純最大化 CPU 利用率（**106 Q23(A)**）。
>
> 2. **經典 CPU 排班演算法**：
>    - **FCFS（First-Come, First-Served）**：不可搶奪（Non-Preemptive）、不會 Starvation；缺點是有嚴重的**護衛效應（Convoy Effect）**——長行程排在前面會拖垮後方短行程的等待時間。
>    - **SJF（Shortest Job First）**：**不可搶奪式（Non-Preemptive）**！屬於**短期排班器（Short-Term CPU Scheduling）**可實作之演算法（**106 Q23(D)**）。若同時到達，可證明達成**理論最小平均等待時間（Optimal AWT）**；缺點是無法精確預知下次 CPU Burst 長度，且長行程可能發生**飢餓（Starvation）**。
>    - **SRJF / SRTF（Shortest Remaining Job/Time First）**：為 SJF 的**可搶奪式（Preemptive）**版本！每當有新行程到達且其 Burst Time 嚴格小於目前行程的剩餘時間（Remaining Time）時，立刻搶奪 CPU。平均等待時間優於或等於 SJF，但**上下文切換（Context Switching）**次數更多。
>    - **Priority Scheduling（優先權排班）**：優先服務最高優先權行程（通常數字越小優先權越高，**107 Q30(B)**）；低優先權行程易發生 **Starvation**，經典解法為**老化技術（Aging）**——隨等待時間拉長逐步提高其優先權。
>    - **Round-Robin (RR)**：必為**可搶奪式（Preemptive）**（**106 Q23(B)**）！設定固定時間片 **Time Quantum (`TQ`)**，未完成者排回 Ready Queue 尾端。`TQ` 過大 → 退化為 FCFS；`TQ` 過小 → **Context Switch** 開銷暴增。
>    - **多層回饋佇列（Multilevel Feedback Queue, MLFQ）**：設有多條不同優先權與 `TQ` 的 Ready Queue，並**允許行程依據其 CPU/I/O 行為在佇列間上下移動**（**107 Q30(C)**）——例如耗盡時間片的 CPU-bound 行程降級至較低佇列，避免長期霸佔；等待過久者可透過 Aging 升級防 Starvation。
>
> 3. **即時系統排程：Rate Monotonic Scheduling (RMS)**（**114 Q20** 必考！）：
>    - 專為硬即時（Hard Real-Time）**週期性任務（Periodic Tasks）**設計的**靜態優先權可搶奪排程演算法（Static-Priority Preemptive）**。
>    - **優先權指派原則**：**週期 $T_i$ 越短（頻率越高），優先權越高**。假設任務截止時間等於其週期（$D_i = T_i$）。
>    - **Liu-Layland 可排程性檢定**（**極關鍵陷阱！**）：$U \le U_{\text{LL}}(n)$ 是 RMS 可排程的**充分條件（Sufficient Condition），而非必要條件（Necessary Condition）**！
>      - 若 $U \le U_{\text{LL}}(n)$：**保證一定可排程**（所有任務絕不錯過截止時間）。
>      - 若 $U_{\text{LL}}(n) < U \le 1$：**不一定無法排程**！須進一步用**回應時間分析（Response Time Analysis, RTA）**或時間軸甘特圖驗證；特別是週期成倍數關係（Harmonic Periods）時，可排程利用率可達 **100%**。
>      - 若 $U > 1$：物理上**絕對不可排程**（單核心 CPU 必要條件違反）。

#### 📐 關鍵公式 / 定理

> - **基本排班時間關係**：
>   $$\text{TT}_i = \text{CT}_i - \text{AT}_i, \qquad \text{WT}_i = \text{TT}_i - \text{BT}_i = \text{CT}_i - \text{AT}_i - \text{BT}_i$$
>   **速算交叉驗算式（必用！）**：
>   $$\text{ATT} - \text{AWT} = \frac{1}{n}\sum_{i=1}^n \text{BT}_i = \overline{\text{BT}}$$
> - **RMS CPU 利用率（CPU Utilization）**：
>   $$U = \sum_{i=1}^n \frac{C_i}{T_i}$$
>   其中 $C_i$ 為任務 $i$ 單週期執行時間（Execution / Burst Time），$T_i$ 為任務 $i$ 週期（Period），單位須一致。
> - **Liu-Layland 充分可排程上界**：
>   $$U_{\text{LL}}(n) = n\left(2^{1/n} - 1\right)$$
>   常用數值：$n=1 \Rightarrow 1.000$；$n=2 \Rightarrow 0.8284$；$n=3 \Rightarrow 0.7798$；$n=4 \Rightarrow 0.7568$；$n \to \infty \Rightarrow \ln 2 \approx 0.6931$。
> - **精確檢定：回應時間分析（RTA）**（任務按 $T_1 \le T_2 \le \dots \le T_n$ 排序）：
>   $$R_i^{(k+1)} = C_i + \sum_{j=1}^{i-1} \left\lceil \frac{R_i^{(k)}}{T_j} \right\rceil C_j, \qquad R_i^{(0)} = C_i$$
>   收斂且滿足 $R_i \le T_i$ 對所有 $i$ 成立 $\iff$ 任務集在 RMS 下精確可排程。

#### 💡 重要觀念提醒

> | 演算法 | 可搶奪？ | Starvation？ | Convoy Effect？ | 核心特點 / 適用情境 |
> |:---|:---:|:---:|:---:|:---|
> | **FCFS** | ❌ | ❌ | ✅（嚴重） | 依到達序服務，簡單公平 |
> | **SJF** | ❌ | ✅（長工作） | ❌ | 非搶奪，理論最佳 AWT（短工作優先） |
> | **SRJF / SRTF** | ✅ | ✅（長工作） | ❌ | 搶奪版 SJF，Context Switch 較多 |
> | **Priority** | 視設計 | ✅（低優先權） | ❌ | 低優先權解方：**Aging** |
> | **Round-Robin** | ✅ | ❌ | ❌ | 固定 TQ，分時互動佳，TQ 影響切換率 |
> | **MLFQ** | ✅ | 搭配 Aging 可解 | ❌ | 行程可跨佇列升降級（動態適應） |
> | **RMS** | ✅ | 低頻任務可能遲滯 | — | 靜態優先權（$T$ 越短越優先），硬即時週期任務 |
>
> - **RR 同時間點入列（Tie-Breaking）陷阱**：當行程 $P_a$ 的時間片在時刻 $t$ 到期被搶奪，而新行程 $P_b$ 恰好也在時刻 $t$ 到達時，**必須明確區分規則**：
>   - **慣例 A（新到達優先入列，多數教材/考題預設）**：$P_b$ 先入 Ready Queue，再將 $P_a$ 塞回 Queue 尾端。
>   - **慣例 B（被搶奪者優先入列）**：$P_a$ 先排回 Queue 尾端，再放入 $P_b$。
>   - **絕不可發生插隊**：較晚到達的行程（如 $t=3$ 才到）絕不可能排到較早入列者（如 $t=2$ 已回 Queue）的前面！
> - **勘誤與高頻陷阱修正**：
>   - `NB-CS-ERR-094`：原筆記比較表將「搶奪？」寫反成 `SJF: O / SRJF: X`！正確應為 **`SJF` 不可搶奪（X）、`SRJF` 可搶奪（O）**；且英文術語為 **`Context Switching`**（上下文／內文切換），而非 `Content Switching`。
>   - `NB-CS-ERR-095`：Priority Scheduling 例題（`P1(10,3), P2(1,1), P3(2,3), P4(1,4), P5(5,2)`）原筆記將 P3 的 WT 誤加為 `6`（實為 `16`）；Python 驗算正確 `AWT = (6+0+16+18+1)/5 = 41/5 = 8.2`、`ATT = 12`（驗算：`12 - 3.8 = 8.2` ✅）。
>   - `NB-CS-ERR-096`：RR（`TQ=5`, `A=20, B=12, C=5, D=3`）原筆記分子誤加為 `63/4`；Python 驗算正確 `WT = {A:20, B:23, C:10, D:15}`、`AWT = 68/4 = 17`、`ATT = 108/4 = 27`（驗算：`27 - 10 = 17` ✅）。
>   - `NB-CS-ERR-097`：FCFS 例題（`P1(0,8), P2(1,4), P3(2,2), P4(3,1)`）原筆記 AWT 算式括號內漏寫扣除 Arrival Time；正確應寫 `[(0-0)+(8-1)+(12-2)+(14-3)]/4 = 28/4 = 7`，`ATT = (8+11+12+12)/4 = 43/4 = 10.75`。
>   - `NB-CS-ERR-098`：RR（`TQ=2`, `P1(0,8), P2(1,4), P3(2,2), P4(3,1)`）原筆記於 $t=3$ 誤讓 P4 插隊至已被搶奪的 P1 前（算出錯誤 `AWT=9/2`），且將 P3 的 TT 誤寫 `6-4`。Python 驗算：
>     - **慣例 A（新到達優先）**：甘特圖 `P1(0-2)→P2(2-4)→P3(4-6)→P1(6-8)→P4(8-9)→P2(9-11)→P1(11-15)`，`WT={P1:7, P2:6, P3:2, P4:5}`，**`AWT = 5`、`ATT = 35/4 = 8.75`**（P3 TT = `6-2 = 4`）。
>     - **慣例 B（被搶奪優先）**：甘特圖 `P1(0-2)→P2(2-4)→P1(4-6)→P3(6-8)→P4(8-9)→P2(9-11)→P1(11-15)`，`WT={P1:7, P2:6, P3:4, P4:5}`，**`AWT = 22/4 = 5.5`、`ATT = 37/4 = 9.25`**（驗算：`ATT - AWT = 9.25 - 5.5 = 3.75 = Avg(BT)` ✅）。
> - **考古題座標**：`106 Q23(A)(B)(D)`、`107 Q30(B)(C)(E)`、`114 Q20`（RMS: $10/50 + 20/100 + 40/200 = 0.2+0.2+0.2 = \mathbf{60\%}$，且 $\le 77.98\%$ 故可排程！）。
> - 🔗 **關聯**：Chapter 3 — [Section 2](#sec-2) 短期排班器與 Context Switch 成本。

#### 📊 範例

> **題目**：
> **(Part A)** 設有 4 個行程：`P1(AT=0, BT=7)`、`P2(AT=1, BT=4)`、`P3(AT=2, BT=3)`、`P4(AT=4, BT=2)`。採用 Round-Robin（`TQ=2`，且同時間點「**新到達行程優先於時間片到期者**」排入 Ready Queue），求甘特圖、`AWT` 與 `ATT`。
> **(Part B)** 另有 3 個硬即時週期性任務：`T1(C=10, T=40)`、`T2(C=15, T=50)`、`T3(C=20, T=100)`，求 RMS CPU 利用率並用 Liu-Layland 上界判定是否保證可排程。
>
> **逐步解題**：
> - **Part A（RR, `TQ=2`, 新到達優先）**：
>   - $t=0$：`[P1]` → 執行 `P1(0-2)`；期間 `t=1` `P2` 到、`t=2` `P3` 到，皆先入列，再將剩餘 `5` 的 `P1` 放尾端 → Queue: `[P2, P3, P1]`。
>   - $t=2$：執行 `P2(2-4)`；期間 `t=4` `P4` 到先入列，再放剩餘 `2` 的 `P2` → Queue: `[P3, P1, P4, P2]`。
>   - $t=4$：執行 `P3(4-6)`；剩餘 `1` 放尾端 → Queue: `[P1, P4, P2, P3]`。
>   - $t=6$：執行 `P1(6-8)`；剩餘 `3` 放尾端 → Queue: `[P4, P2, P3, P1]`。
>   - $t=8$：執行 `P4(8-10)` **完成** → Queue: `[P2, P3, P1]`。
>   - $t=10$：執行 `P2(10-12)` **完成** → Queue: `[P3, P1]`。
>   - $t=12$：執行 `P3(12-13)` **完成**（只用 1 單位）→ Queue: `[P1]`。
>   - $t=13$：執行 `P1(13-16)` **完成**（`13-15`, `15-16` 連續）。
>   - **計算指標**：
>     - `P1`：`CT=16, TT=16-0=16, WT=16-7=9`
>     - `P2`：`CT=12, TT=12-1=11, WT=11-4=7`
>     - `P3`：`CT=13, TT=13-2=11, WT=11-3=8`
>     - `P4`：`CT=10, TT=10-4=6, WT=6-2=4`
>     - `AWT = (9+7+8+4)/4 = 28/4 = 7.0`；`ATT = (16+11+11+6)/4 = 44/4 = 11.0`。
>     - **驗算**：$\overline{\text{BT}} = (7+4+3+2)/4 = 4.0$，而 `ATT - AWT = 11.0 - 7.0 = 4.0` ✅。（若改採慣例 B 被搶奪者優先，則甘特圖為 `P1(0-2)→P2(2-4)→P1(4-6)→P3(6-8)→P2(8-10)→P4(10-12)→P1(12-14)→P3(14-15)→P1(15-16)`，`AWT = 7.5, ATT = 11.5`。）
> - **Part B（RMS）**：
>   - $U = \frac{10}{40} + \frac{15}{50} + \frac{20}{100} = 0.25 + 0.30 + 0.20 = \mathbf{0.75\ (75\%)}$。
>   - $U_{\text{LL}}(3) = 3(2^{1/3} - 1) \approx \mathbf{0.7798\ (77.98\%)}$。
>   - 因 $U = 0.75 \le 0.7798$，**保證可排程**（進一步 RTA 驗證最壞回應時間：`T1=10<=40`、`T2=25<=50`、`T3=70<=100`）。
>
> **最終答案**：Part A：`AWT = 7.0`、`ATT = 11.0`；Part B：$U = 75\% \le 77.98\%$，保證 RMS 可排程。

<a id="q-sec-4"></a>
#### ✏️ 練習題

**Q4.1.** 已知 4 個行程：`A(AT=0, BT=9)`、`B(AT=1, BT=5)`、`C(AT=3, BT=2)`、`D(AT=4, BT=6)`。若分別採用 **(1) 可搶奪式 SRTF** 與 **(2) Round-Robin（`TQ=3`，且同時間點「新到達行程優先於時間片到期者」）**，請求出兩者的 `(AWT, ATT)` 分別為何？下列選項何者**正確**？ `[Hard]`
(A) SRTF `(4.75, 10.25)`；RR `(8.75, 14.25)`
(B) SRTF `(7.00, 12.50)`；RR `(8.75, 14.25)`
(C) SRTF `(4.75, 10.25)`；RR `(9.50, 15.00)`
(D) SRTF `(4.75, 10.25)`；RR `(7.00, 12.50)`

**Q4.2.** 考慮兩組硬即時週期性任務集（單核心、搶奪式 RMS，截止時間 $D_i = T_i$）：
- **任務集 X**：`T1(C=2, T=5)`、`T2(C=2, T=8)`、`T3(C=3, T=15)`
- **任務集 Y**：`T1(C=10, T=25)`、`T2(C=10, T=35)`、`T3(C=12, T=60)`
已知 $n=3$ 之 Liu-Layland 上界約為 $0.7798$。請問以下哪一項判斷**正確**？ `[Hard]`
(A) 任務集 X 與 Y 的 CPU 利用率皆大於 $0.7798$，因此兩者在 RMS 下**皆必定不可排程**
(B) 任務集 X 的利用率為 $85\%$，但經回應時間分析（RTA）驗證**仍可排程**；任務集 Y 的利用率約為 $88.57\%$，且 `T3` 會錯過截止時間而**不可排程**
(C) 任務集 X 不可排程，任務集 Y 反而可排程
(D) 任務集 X 的利用率為 $85\%$，因小於 $100\%$，單憑 Liu-Layland 定理即可直接保證其可排程

**Q4.3.** 下列關於 CPU 排班演算法的比較敘述，何者**錯誤**？ `[Medium]`
(A) SJF（Non-Preemptive）雖可達到理論上最佳的平均等待時間，但可能導致長行程發生飢餓（Starvation）；FCFS 不會 Starvation，但有護衛效應（Convoy Effect）
(B) 在優先權排班（Priority Scheduling）中，可使用老化（Aging）技術動態提升久候行程的優先權，以防範 Starvation
(C) 在 MLFQ（Multilevel Feedback Queue）中，行程一旦被分配至某一層佇列後，終生不可移動至其他佇列，以確保排程公平性
(D) 若 Round-Robin 的 Time Quantum 趨近於無窮大，其行為將退化為 FCFS；若過小，Context Switching 開銷比例會大幅提高

👉 [查看本節練習題答案與詳細解析](#ans-sec-4)

---

<a id="sec-5"></a>
### 5. 行程同步、IPC 與臨界區間 (IPC, Critical Section & Classic Solutions)

#### 📌 核心概念

> 1. **行程間通訊（Inter-Process Communication, IPC）兩大架構**：
>    - **訊息傳遞（Message Passing）**：行程間不共享記憶體，透過 OS 核心提供的 `send()` / `receive()` 介面傳遞訊息；實作簡單、無須處理記憶體競爭，適合分散式系統或小量資料，但涉及多次 Kernel 複製與系統呼叫，速度較慢。
>    - **共享記憶體（Shared Memory）**：多個行程共同映射並直接讀寫同一塊實體記憶體，建置後無需核心介入即可高速通訊；缺點是必須由使用者／同步機制自行防止**競爭條件（Race Condition）**。
>
> 2. **競爭條件（Race Condition）與臨界區間（Critical Section, CS）三要件**：
>    - 當多個行程／執行緒並發存取並修改共享資源，且最終結果取決於**指令交錯執行順序**時，即發生 Race Condition。
>    - 任何合法的 Critical Section 解決方案必須**同時滿足**三大要件：
>      1. **互斥（Mutual Exclusion）**：任一時刻最多只能有 **1 個**行程處於 Critical Section 內。
>      2. **可進行性（Progress）**：若目前無行程在 CS 內，且有行程想進入，則**只有不在剩餘區間（Remaining Section, RS）的行程**能參與決定誰可進入，且此決定**不可無限期延後**（防止死結／無人進入）。
>      3. **有限等待（Bounded Waiting）**：當某行程提出進入 CS 的請求後，在它獲准進入之前，其他行程獲准進入 CS 的次數必須有**有限上界**（防止飢餓 Starvation）。
>
> 3. **雙行程軟體解法演進（Algorithm 1 → Algorithm 2 → Peterson's Solution）**：
>    - **Algorithm 1（Strict Alternation，嚴格交替）**：共用 `turn`；`P_i` 進入前執行 `while (turn != i);`，離開後設 `turn = j`。滿足 Mutual Exclusion，但**違反 Progress**（若 `P_j` 在 RS 中不想再進 CS，`P_i` 連續想進兩次會被卡死）。
>    - **Algorithm 2（`flag` 陣列）**：
>      - 標準版（先設再查）：`flag[i] = true; while (flag[j]);` → 滿足互斥，但若兩者同時執行完 `flag[i] = true` 與 `flag[j] = true`，會雙雙卡在 `while` 中形成死結，**違反 Progress**。
>      - 對調版（先查再設）：`while (flag[j]); flag[i] = true;` → 若兩者同時通過 `while` 檢查再各自設 `flag = true`，會同時進入 CS，**違反 Mutual Exclusion**！
>    - **Algorithm 3（Peterson's Solution）**：結合 `flag[2]`（表達意願）與 `turn`（表達禮讓）：
>      ```c
>      // Entry Section of Pi (j = 1 - i)
>      flag[i] = true;
>      turn = j;                          // 主動禮讓給對方！
>      while (flag[j] && turn == j);      // 對方也想進且輪到對方時才等
>      /* Critical Section */
>      // Exit Section of Pi
>      flag[i] = false;                   // 離開後回 Remaining Section
>      ```
>      在循序一致性（Sequential Consistency）記憶體模型下，**同時滿足 Mutual Exclusion、Progress 與 Bounded Waiting**（最多等對方 1 次）。*進階註記：在現代會做指令重排（Reordering）的 CPU 上，若未加 Memory Barrier 而讓 `flag[i]=true` 與 `turn=j` 重排，互斥可能失效。*
>
> 4. **多行程軟體解法：Lamport's Bakery Algorithm（麵包店演算法）**：
>    - 解決 **$n$ 個行程**的互斥問題，使用 `choosing[0..n-1]`（布林陣列）與 `number[0..n-1]`（號碼牌整數陣列）。
>    - 每個行程進入前先設 `choosing[i] = true`，領取 `number[i] = max(number[0..n-1]) + 1`（可能同時讀到相同最大值而抽到**相同號碼**！），再設 `choosing[i] = false`。
>    - 接著對每個 $j \in \{0, \dots, n-1\}$ 執行兩道迴圈：
>      1. `while (choosing[j]);`（確保對方已完成抽號，否則可能漏看其將寫入的小號碼！）
>      2. `while (number[j] != 0 && (number[j], j) < (number[i], i));`
>    - 離開 CS 時設 `number[i] = 0`。滿足互斥、Progress 與 Bounded Waiting。
>
> 5. **號誌（Semaphore）、互斥鎖（Mutex）與活性異常比較**：
>    - **Mutex（互斥鎖）**：具「擁有權（Ownership）」概念，僅由上鎖的執行緒解鎖，專用於互斥保護。
>    - **Semaphore（號誌）**：整數變數，僅透過兩個**原子操作（Atomic Operations）**修改：`wait(S)`（或 `P`）將 `S` 減 1（若資源不足則阻塞等待）、`signal(S)`（或 `V`）將 `S` 加 1 並喚醒等待者。二元號誌（Binary Semaphore）值為 `0/1`；計數號誌（Counting Semaphore）用於控管多個同類資源實例。
>    - **Deadlock vs Starvation vs Livelock**：
>      - `Deadlock`：行程皆處於**阻塞等待狀態**，永遠無法前進。
>      - `Starvation`：行程可執行但長期未被排程／資源分配（不公平）。
>      - `Livelock`：行程並**未阻塞**，反而持續改變狀態以回應對方（如兩人禮讓過門反覆同時側移），消耗 CPU 卻**完全沒有實質進展**！

#### 📐 關鍵公式 / 定理

> - **Bakery Algorithm 字典序（Lexicographical Order）比較規則**：
>   $$(a, b) < (c, d) \iff (a < c) \;\lor\; (a = c \land b < d)$$
>   號碼牌**越小**者越先進入 CS；若兩人同時領到相同號碼（$a = c$），則以行程編號**較小**者（$b < d$）優先，確保全序唯一性！
> - **Counting Semaphore 不變量**（初值為 $K$）：當沒有負值等待計數約定時，任何時刻最多同時有 $K$ 個行程進入受保護區域。

#### 💡 重要觀念提醒

> | 演算法 | Mutual Exclusion | Progress | Bounded Waiting | 主要缺陷 / 特色 |
> |:---|:---:|:---:|:---:|:---|
> | **Alg 1 (`turn`)** | ✅ | ❌ | ✅ | 嚴格交替，閒置者會阻擋對方 |
> | **Alg 2 (先設 `flag` 再查)** | ✅ | ❌ | ❌（因死結） | 雙方同時設 `true` → Deadlock |
> | **Alg 2 變形 (先查再設 `flag`)** | ❌ | — | — | 雙方同時通過檢查 → 違反互斥 |
> | **Alg 3 (Peterson's)** | ✅ | ✅ | ✅（$\le 1$ 次） | 最後寫 `turn` 者禮讓對方先入 |
> | **Lamport's Bakery ($n$ 行程)** | ✅ | ✅ | ✅ | 字典序破除同號平手，需 `choosing[]` |
>
> | 異常現象 | 行程狀態 | CPU 消耗 | 典型案例 |
> |:---|:---|:---|:---|
> | **Deadlock（死結）** | 永久等待 / 卡死（Blocked/Spin） | 阻塞式為 0 | 互等對方釋放資源 |
> | **Livelock（活結）** | **不斷執行與重試** | **持續消耗 CPU** | 雙方反覆釋放重抓資源卻無進展 |
> | **Starvation（飢餓）** | 永遠輪不到 | 視排程而定 | 低優先權行程被高優先權插隊 |
>
> - **勘誤與高頻陷阱修正**：
>   - `NB-CS-ERR-134`：原筆記將 Algorithm 1 寫成抽象的 `while (turn <> T)`（應具體寫為 `P_i` 判斷 `turn != i`、`P_j` 判斷 `turn != j`）；且 Algorithm 2 exit section 紅字誤寫「設為 `false` 後進入 C.S.」——正確應為設 `flag[i] = false` 後進入 **`R.S.`（Remaining Section，剩餘區間）**！
>   - `NB-CS-ERR-135`：原筆記 Peterson's Solution 追蹤表第 3、4 步誤寫成 `P_i: turn = i`、`P_j: turn = j`。**嚴重錯誤！** 正確的 Peterson's Solution 是**主動禮讓對方**：`P_i` 執行 **`turn = j`**、`P_j` 執行 **`turn = i`**！只有這樣，`turn` 才會被最後寫入者設為對方的編號，使先寫完的另一方能通過 `while` 檢查並進入 CS。
>   - `NB-CS-ERR-136`：原筆記 Bakery Algorithm 序對比較誤寫為 `(a, b) < (c, d)` ⇔ `a > c or (a = c && b < d)`。**符號完全寫反！** 正確應為 **`a < c` or `(a == c && b < d)`**（號碼**越小**越優先！）。
> - 🔗 **關聯**：Chapter 3 — [Section 2](#sec-2) 執行緒共享記憶體引發 Race Condition、[Section 6](#sec-6) 死結與飢餓之辨析。

#### 📊 範例

> **題目**：追蹤正確版 **Peterson's Solution** 與 **Bakery Algorithm**：
> **(A)** 在 Peterson's Solution 中，`P0` 與 `P1` 皆欲進入 CS，實際交錯執行序如下：(1) `P0: flag[0]=true` → (2) `P1: flag[1]=true` → (3) `P1: turn=0` → (4) `P0: turn=1` → (5) `P1` 執行 `while(flag[0] && turn==0)` → (6) `P0` 執行 `while(flag[1] && turn==1)`。請問誰先進入 CS？
> **(B)** 在 3 行程 Bakery Algorithm 中，目前 `number = [0, 0, 0]`，`P1` 與 `P2` 同時執行 `max(number)+1` 皆抽到 `1`，並完成 `choosing[1]=choosing[2]=false`。請問 `(number[1], 1)` 與 `(number[2], 2)` 誰先進入 CS？
>
> **逐步解題**：
> - **(A) Peterson's Solution**：
>   - 第 (3) 步 `P1` 禮讓設 `turn = 0`；第 (4) 步 `P0` 禮讓設 `turn = 1`（覆蓋掉 `0`！）。
>   - 第 (5) 步 `P1` 檢查 `flag[0] (true) && turn==0 (false)` → 條件為 **false** → **`P1` 立刻跳出 `while` 進入 CS！**
>   - 第 (6) 步 `P0` 檢查 `flag[1] (true) && turn==1 (true)` → 條件為 **true** → `P0` 原地忙等，直到 `P1` 離開 CS 並將 `flag[1]` 設為 `false`。
>   - **直覺口訣**：**「誰最後寫 `turn`（最後講『你先請』），誰就真的得等對方！」**
> - **(B) Bakery Algorithm**：
>   - 比較序對 `(1, 1)` 與 `(1, 2)`：因第一位號碼相同（`1 == 1`），改比第二位行程編號：$1 < 2 \implies (1, 1) < (1, 2)$。
>   - 故 `P1` 檢查 `P2` 時 `(1, 2) < (1, 1)` 為 false，`P1` 先進入 CS；`P2` 則在 `(1, 1) < (1, 2)` 為 true 下等待 `P1` 離開將 `number[1]` 歸零。
>
> **最終答案**：(A) **`P1` 先進入 CS**；(B) **`P1` 先進入 CS**。

<a id="q-sec-5"></a>
#### ✏️ 練習題

**Q5.1.** 考慮將雙行程 Peterson's Solution 的 Entry Section **前兩行對調**為如下版本（`j = 1 - i`，初值 `flag[0]=flag[1]=false`）：
```c
turn = j;
flag[i] = true;
while (flag[j] && turn == j);
/* Critical Section */
flag[i] = false;
```
請問此修改後的演算法會出現什麼問題？ `[Medium]`
(A) 同時滿足 Mutual Exclusion、Progress 與 Bounded Waiting，完全等價於原版
(B) 可能發生 Deadlock（違反 Progress），但仍保證 Mutual Exclusion
(C) 可能發生**兩行程同時進入 Critical Section（違反 Mutual Exclusion）**
(D) 會退化為嚴格交替（Strict Alternation），僅違反 Progress

**Q5.2.** 在 Lamport's Bakery Algorithm 中，假設有人為了「減少迴圈次數」而**刪除了 `while (choosing[j]);` 這一行**（僅保留 `while (number[j] != 0 && (number[j], j) < (number[i], i));`）。請判斷下列敘述何者**正確**？ `[Hard]`
(A) 不影響正確性，因為 `number[i]` 已經保證唯一或可由 PID 字典序打破平手
(B) **違反 Mutual Exclusion**：當 `P0` 與 `P1` 同時讀到 `max=0` 且 `P0` 先寫完 `number[0]=1`，在 `P1` 尚未寫入 `number[1]=1` 前，`P0` 看到 `number[1]==0` 就先進入 CS，隨後 `P1` 寫完 `number[1]=1` 並見 `(1,0)<(1,1)` 停等——真正會同時進入的狀況是 `P1` 較小编号且慢寫入（如 `P1` 讀 `max=0` 卡住、`P2` 拿 `1` 先入、接著 `P1` 寫 `1` 並因 `(1,1)<(1,2)` 直接進入！）
(C) 僅會造成 Starvation（違反 Bounded Waiting），絕不會違反 Mutual Exclusion
(D) 會導致 Livelock，所有行程永遠重複抽號無法停止

**Q5.3.** 關於 IPC 與並發同步異常，下列敘述何者**錯誤**？ `[Medium]`
(A) 相較於 Message Passing，Shared Memory 建立完成後通常傳輸速率較高，但開發者必須自行確保同步以避免 Race Condition
(B) Livelock 與 Deadlock 的差異在於：Deadlock 的行程處於阻塞或原地等待狀態；Livelock 的行程會持續執行狀態切換以回應衝突，卻仍無法推進有效工作
(C) 在 Critical Section 的 Progress 要件中，正在 Remaining Section 執行且無意進入 CS 的行程，絕不可阻礙其他想進入 CS 的行程
(D) 若某雙行程互斥演算法中把 `turn` 改成 `P_i` 寫 `turn = i`、`P_j` 寫 `turn = j`（`flag[i]=true; turn=i; while(flag[j] && turn==j);`），該設計依然能正確滿足 Mutual Exclusion

👉 [查看本節練習題答案與詳細解析](#ans-sec-5)

---

<a id="sec-6"></a>
### 6. 死結：四要件、預防、避免與偵測恢復 (Deadlock & Banker's Algorithm)

#### 📌 核心概念

> 1. **死結四大必要條件（Four Necessary Conditions）**（**107 Q9**、**112 Q19**、**113 Q7**）：
>    死結發生的**必要條件**（必須**同時成立**才可能發生死結）：
>    1. **互斥（Mutual Exclusion）**：資源一次只能被一個行程獨佔使用。
>    2. **佔有並等待（Hold and Wait / Resource Holding）**：行程至少持有一份資源，同時又在等待其他行程持有的資源。
>    3. **不可搶奪（No Preemption）**：已分配的資源只能由持有者主動釋放，OS 不能強行奪回。
>    4. **循環等待（Circular Wait）**：存在行程集合 $\{P_0, P_1, \dots, P_n\}$，使得 $P_0$ 等 $P_1$、$P_1$ 等 $P_2$、……、$P_n$ 等 $P_0$ 形成封閉環路。
>    - ⚠️ **高頻考點**：**Starvation（飢餓）**與「必須先擁有全部資源才允許執行（Many resource restrictions）」皆**不是**死結的必要條件（後者反而是用來**破壞 Hold and Wait** 的預防手段！見 **112 Q19**、**113 Q7**、**115 Q6**）。
>
> 2. **死結處理四大策略**：
>    - **忽略（Ostrich Algorithm）**：假裝死結不會發生（多數通用桌面 OS 如 Windows/Linux 的預設作法）。
>    - **預防（Deadlock Prevention）**：靜態設計限制，**至少破壞四個必要條件之一**（**105 Q5**、**115 Q6**）。
>    - **避免（Deadlock Avoidance）**：動態檢查每次資源申請是否讓系統維持在**安全狀態（Safe State）**，典型代表為**銀行家演算法（Banker's Algorithm）**（**114 Q3**）。
>    - **偵測與恢復（Detection & Recovery）**：允許死結發生，定期執行偵測（Single Instance 用 **Wait-for Graph** 找環；Multiple Instances 用偵測演算法），偵測到後再以**終止行程（Abort Process，一次終止全部或逐一終止直到解除）**或**資源搶奪（Preemption + Rollback）**恢復（**107 Q9(D)**：終止所有死結行程是 **Recovery**，不是 **Avoidance**！）。
>
> 3. **資源配置圖（Resource Allocation Graph, RAG）與 Cycle 充要性**：
>    - RAG 是**行程節點 $P$ 與資源類型節點 $R$ 之間的二分圖（Bipartite Graph）**——請求邊 $P_i \to R_j$、配置邊 $R_j \to P_i$；**絕不可能出現 $R \to R$ 或 $P \to P$ 的邊**！
>    - **單一實例（Single Instance per resource type）**：RAG 有 Cycle $\iff$ **一定發生 Deadlock**（充要條件，**106 Q24(C)**）。
>    - **多重實例（Multiple Instances）**：RAG 有 Cycle 只是死結的**必要非充分條件**——有 Cycle **不一定**有 Deadlock（若環上某資源尚有其他未卡住行程持有之實例，該行程結束釋放後即可解開循環！見 **106 Q24(A)**）。
>
> 4. **Safe State vs Unsafe State**：
>    - **Safe State（安全狀態）**：存在至少一條**安全序列（Safe Sequence）** $\langle P_{i_1}, P_{i_2}, \dots, P_{i_n} \rangle$，讓系統依序滿足每個行程的最大剩餘需求 `Need` 並順利回收其資源，最終全數完成。
>    - **重要邏輯關係**：
>      $$\text{Safe State} \subseteq \text{Deadlock-Free}, \qquad \text{Deadlocked} \subseteq \text{Unsafe State}$$
>      因此：**Unsafe State $\neq$ 一定發生 Deadlock！**（只是系統失去「保證無死結」的能力，**106 Q24(D)**。）
>
> 5. **銀行家演算法（Banker's Algorithm）四步流程**（**115 Q14**）：
>    當行程 $P_i$ 提出 `Request_i` 時：
>    1. **合法性檢查**：若 $\text{Request}_i \le \text{Need}_i$ 則繼續，否則報錯（超出宣告最大需求）。
>    2. **可用性檢查**：若 $\text{Request}_i \le \text{Available}$ 則繼續，否則 $P_i$ 須等待。
>    3. **試算暫時配置（Tentative Allocation）**：**同步更新三項資料**！
>       - $\text{Available}' = \text{Available} - \text{Request}_i$
>       - $\text{Allocation}_i' = \text{Allocation}_i + \text{Request}_i$
>       - $\text{Need}_i' = \text{Need}_i - \text{Request}_i$
>    4. **執行 Safety Algorithm**：令 `Work = Available'`、`Finish[k] = false`；重複尋找尚未完成且 `Need[k] <= Work` 的行程，模擬其完成並令 `Work += Allocation[k]`、`Finish[k] = true`。若最終全為 `true`，狀態安全 → **正式核准**；否則回復原狀 → **拒絕並令 $P_i$ 等待**。

#### 📐 關鍵公式 / 定理

> - **需求矩陣**：
>   $$\text{Need}[i] = \text{Max}[i] - \text{Allocation}[i]$$
> - **保證無死結（Deadlock-Free）充要條件**（$n$ 個行程競爭 $m$ 個**相同類型**資源，且滿足 $1 \le \text{Max}_i \le m$）：
>   $$\sum_{i=1}^n (\text{Max}_i - 1) < m \iff \sum_{i=1}^n \text{Max}_i < m + n$$
> - **最少資源數（異質需求）**：
>   $$m_{\min} = \sum_{i=1}^n (\text{Max}_i - 1) + 1$$
> - **最多行程數（均質需求 $\text{Max}_i = k$）**：
>   $$n_{\max} = \left\lfloor \frac{m - 1}{k - 1} \right\rfloor \quad (k \ge 2)$$
>   驗證 **106 Q24(B)**：$m = 9, k = 3 \Rightarrow n_{\max} = \lfloor (9-1)/(3-1) \rfloor = \mathbf{4}$（題目寫 `3` 是錯的！若 4 個行程各拿 2 台共 8 台，仍剩 1 台可讓其一完成釋放；直到 5 個行程各拿 2 台共需 10 台 $> 9$ 才會卡死！）。

#### 💡 重要觀念提醒

> | 欲破壞之條件 | Deadlock Prevention 具體手段 | 副作用 / 實務限制 |
> |:---|:---|:---|
> | **Mutual Exclusion** | 讓資源改為可共享（如唯讀檔、Spooling） | 非共享資源本質上無法打破 |
> | **Hold and Wait** | (1) **執行前一次申請所有資源**（**115 Q6**）；(2) 申請新資源前必須先釋放所有已持有資源 | 資源利用率低、易 Starvation |
> | **No Preemption** | 申請失敗時釋放已持有資源（或強奪其他等待中行程的資源） | 僅適合易儲存/回復狀態之資源（如 CPU 暫存器、記憶體），不適合印表機 |
> | **Circular Wait** | **資源全域遞增編號（Resource Ordering）**：僅能申請編號大於目前所持有最大編號之資源 | 限制彈性；反證法：$R_0 < R_1 < \dots < R_n < R_0$ 矛盾 |
>
> - **勘誤與高頻陷阱修正**：
>   - `NB-CS-ERR-119`：原筆記誤寫「若有多個 Instance，則不會有 Deadlock」。**嚴重觀念錯誤！** 多實例資源系統**依然可能發生死結**（例如 2 個同類印表機被 2 行程各佔 1 台又各再要 1 台，一樣卡死！）；多實例只是讓「RAG 有 Cycle」從充要條件降級為**必要非充分條件**。
>   - `NB-CS-ERR-120`：Banker's Algorithm 經典題（`P0..P4`, `A=10,B=5,C=7`, `P1 Request=(1,0,2)`）中，原筆記將 `P1` 的 `Need` 誤寫 `(1,2,0)`。Python 驗算：原始 `Need_1 = (3,2,2)-(2,0,0) = (1,2,2)`；暫時配置 `(1,0,2)` 後，**`Available'=(2,3,0)`、`Alloc_1'=(3,0,2)`、`Need_1'=(0,2,0)`**，可找到 8 組安全序列（如 `⟨P1, P3, P0, P4, P2⟩`），核准配置！
>   - `NB-CS-ERR-121`：原筆記左側 RAG 圖誤畫出資源直接指向資源的邊（`R1 → R2 → R4`）且漏了 `P2`。記住：**RAG 必為行程與資源之間的二分圖**，只有簡化後的 **Wait-for Graph**（僅適用 Single Instance）才有 `P → P` 邊！
>   - `NB-CS-ERR-122`：原筆記開頭籠統寫「有 Cycle 則有 Deadlock」。作答必先檢查前提：**Single Instance 才是充要，Multiple Instances 只是必要！**
> - **考古題座標**：`105 Q5`、`106 Q24`（(A)(B)(D) 皆錯，(C)(E) 對）、`107 Q9`（(D) 錯）、`112 Q19`（(C) 非必要條件）、`113 Q7`（(E) Starvation 非必要條件）、`114 Q3`（Banker's = Avoidance）、`115 Q6`（全拿才執行破壞 Hold and Wait）、`115 Q14`（Banker's 雙資源安全序列：`<P1, P0, P2>` 或 `<P1, P2, P0>`，僅 `(D)` 符合！）。
> - 🔗 **關聯**：Chapter 3 — [Section 5](#sec-5) Deadlock vs Starvation vs Livelock。

#### 📊 範例

> **題目**：
> **(A)** 系統有 4 個行程與 3 類資源 `(A, B, C)`，目前狀態如下，`Available = (2, 2, 1)`：
>
> | Process | Allocation | Max |
> |:---:|:---:|:---:|
> | `P0` | `(1, 0, 1)` | `(4, 2, 2)` |
> | `P1` | `(2, 1, 0)` | `(3, 2, 2)` |
> | `P2` | `(1, 1, 1)` | `(4, 3, 2)` |
> | `P3` | `(0, 1, 2)` | `(2, 3, 3)` |
>
> 請問：(1) 初始 `Need` 矩陣與所有安全序列為何？(2) 若 `P2` 提出 `Request = (1, 0, 0)`，是否核准？(3) 若 `P3` 提出 `Request = (1, 0, 1)`，是否核准？
> **(B)** 若 3 個行程共享同類資源，最大需求分別為 `3, 5, 6`，保證 Deadlock-Free 最少需幾個資源？
>
> **逐步解題**：
> - **(A)(1) 求初始 `Need = Max - Allocation`**：
>   - `Need_0 = (3, 2, 1)`、`Need_1 = (1, 1, 2)`、`Need_2 = (3, 2, 1)`、`Need_3 = (2, 2, 1)`。
>   - 以 `Work = (2, 2, 1)` 檢查：只有 `P3` 滿足 `(2,2,1) <= (2,2,1)`！
>   - 完成 `P3` → `Work = (2,2,1)+(0,1,2) = (2,3,3)`；接著僅 `P1(1,1,2)` 可行 → 完成 `P1` → `Work = (4,4,3)`；剩餘 `P0(3,2,1)` 與 `P2(3,2,1)` 皆可行。
>   - 故全部安全序列為：**`⟨P3, P1, P0, P2⟩` 與 `⟨P3, P1, P2, P0⟩`**。
> - **(A)(2) `P2` 申請 `(1, 0, 0)`**：
>   - Step 1：`(1,0,0) <= Need_2(3,2,1)` ✅；Step 2：`(1,0,0) <= Available(2,2,1)` ✅。
>   - Step 3：`Available' = (1, 2, 1)`，`Alloc_2' = (2, 1, 1)`，`Need_2' = (2, 2, 1)`。
>   - Step 4：檢視所有行程 `Need'`：`P0(3,2,1)`、`P1(1,1,2)`、`P2(2,2,1)`、`P3(2,2,1)`——**無任何一個 `<= (1,2,1)`！** 進入 **Unsafe State** → **拒絕核准**，`P2` 等待。
> - **(A)(3) `P3` 申請 `(1, 0, 1)`**：
>   - Step 1：`(1,0,1) <= Need_3(2,2,1)` ✅；Step 2：`(1,0,1) <= Available(2,2,1)` ✅。
>   - Step 3：`Available' = (1, 2, 0)`，`Alloc_3' = (1, 1, 3)`，`Need_3' = (1, 2, 0)`。
>   - Step 4：`P3` 滿足 `(1,2,0) <= (1,2,0)` → 完成 `P3` 得 `Work = (2,3,3)` → `P1` 得 `(4,4,3)` → `P0, P2` 依序完成！存在安全序列 `⟨P3, P1, P0, P2⟩`、`⟨P3, P1, P2, P0⟩` → **核准配置**。
> - **(B) 最少資源數**：$m_{\min} = (3-1) + (5-1) + (6-1) + 1 = 2 + 4 + 5 + 1 = \mathbf{12}$。
>
> **最終答案**：(A)(1) `⟨P3, P1, P0, P2⟩`、`⟨P3, P1, P2, P0⟩`；(A)(2) 拒絕（Unsafe）；(A)(3) 核准；(B) **12 個**資源。

<a id="q-sec-6"></a>
#### ✏️ 練習題

**Q6.1.** 某系統有 4 個行程與 3 類資源 `(A, B, C)`，目前 `Available = (2, 1, 2)`： `[Hard]`

| Process | Allocation | Max |
|:---:|:---:|:---:|
| `P0` | `(1, 1, 0)` | `(3, 2, 2)` |
| `P1` | `(2, 0, 1)` | `(3, 1, 3)` |
| `P2` | `(0, 1, 2)` | `(2, 3, 3)` |
| `P3` | `(1, 0, 0)` | `(2, 2, 2)` |

假設分別**獨立測試**以下兩個請求（皆從上述初始狀態起算）：
- **請求 X**：`P2` 提出 `Request = (1, 1, 0)`
- **請求 Y**：`P2` 提出 `Request = (1, 0, 0)`
下列關於銀行家演算法判定結果的敘述，何者**正確**？
(A) X 違反 `Request <= Need` 而被拒絕；Y 安全，安全序列可為 `⟨P0, P1, P2, P3⟩`
(B) X 與 Y 皆滿足 `Request <= Need` 與 `Request <= Available`，但 X 會進入 Unsafe State 而被拒絕；Y 安全，且在 Y 核准後的狀態下**所有**安全序列皆必須以 `P1` 開頭（如 `⟨P1, P0, P2, P3⟩`、`⟨P1, P0, P3, P2⟩`）
(C) X 與 Y 皆安全，核准後都存在安全序列 `⟨P2, P0, P1, P3⟩`
(D) X 與 Y 皆會進入 Unsafe State，兩者都必須拒絕

**Q6.2.** 回答下列兩題 Deadlock-Free 資源計算問題： `[Medium]`
1. 設有 4 個行程競爭同一類不可搶奪資源，每個行程最大需求皆為 `4` 個，請問保證系統**絕對不會發生死結**所需的最少資源數 $m_{\min}$ 為何？
2. 某系統共有 `17` 個相同類型資源與 4 個行程，其中前 3 個行程的最大需求分別為 `4, 5, 5`，第 4 個行程最大需求為正整數 $x$。欲保證系統在任何分配順序下皆為 Deadlock-Free，請問 $x$ 的最大值為何？

**Q6.3.**（複選）下列關於死結（Deadlock）的敘述，哪些**正確**？ `[Hard]`
(A) 資源配置圖（RAG）為行程與資源節點間的二分圖；若每種資源皆僅有單一實例（Single Instance），則圖中出現 Cycle 是死結的充要條件
(B) 若某資源擁有多個實例（Multiple Instances），即使存在 Cycle 也絕對不可能發生死結
(C) 只要系統處於 Unsafe State，就代表系統當下已經進入 Deadlock 狀態，必須立即終止行程恢復
(D) 在 Deadlock Prevention 中，規定所有行程必須依照資源編號嚴格遞增順序申請資源，主要是為了打破 Circular Wait 條件
(E) 飢餓（Starvation）並非死結的四個必要條件之一；且「將所有已死結行程強制中止」屬於 Deadlock Recovery，而非 Deadlock Avoidance

👉 [查看本節練習題答案與詳細解析](#ans-sec-6)

---

<a id="sec-7"></a>
### 7. 連續記憶體配置與碎裂問題 (Contiguous Allocation & Fragmentation)

#### 📌 核心概念

> 1. **連續記憶體配置（Contiguous Memory Allocation）與動態分割配置策略**：
>    在可變分割區（Variable Partition）中，OS 以空閒區塊串列（Free Block List / Hole List）管理可用空間。當行程請求大小為 $n$ 的空間時，常見四大搜尋策略如下（僅考慮大小 $\ge n$ 的空閒區塊）：
>    - **First Fit**：每次皆從**串列開頭**搜尋，配置**第一個**大小 $\ge n$ 的區塊（速度快、碎片易集中低位址）。
>    - **Next Fit**：規則同 First Fit，但每次從**上一次配置結束的位置**繼續往下（環狀）搜尋（分散碎片，但可能較易拆散尾部大區塊）。
>    - **Best Fit**：掃描所有可用區塊，選擇大小 $\ge n$ 中**最小（剩餘最少）**的區塊（常留下極小、難以再利用的碎片）。
>    - **Worst Fit**：掃描所有可用區塊，選擇大小 $\ge n$ 中**最大**的區塊（意圖保留較大的可用剩餘空間，但會快速耗盡大區塊）。
>
> 2. **內部碎裂（Internal Fragmentation）vs 外部碎裂（External Fragmentation）**：
>    - **內部碎裂（Internal Fragmentation）**：系統**實際配置給行程的空間大於行程所請求的大小**，多出的空間位於已配置區塊**內部**且無法分配給其他行程使用（**107 Q10**；常見於**固定大小分割區 Fixed Partitioning** 與 **分頁 Paging** 的最後一頁）。
>    - **外部碎裂（External Fragmentation）**：系統中**所有空閒區塊的總和 $\ge$ 請求大小 $n$**，但因這些空閒區塊彼此**不連續**，導致沒有單一連續空閒區塊能容納該行程（常見於**動態連續配置**與 **分段 Segmentation**）。
>
> 3. **外部碎裂解法與壓縮（Compaction）的關鍵前提**：
>    - **壓縮（Compaction / Memory Defragmentation）**：移動記憶體中已配置之行程，將所有零散空閒區塊合併成一塊大的連續空間。
>    - **關鍵硬體/軟體條件**：**Compaction 只有在系統支援執行期動態位址繫結（Execution-Time Dynamic Binding）時才可行！** 若程式採用編譯期（Compile-Time）或載入期（Load-Time）靜態繫結，行程被搬移後內部寫死的位址將會全部失效。
>    - **重要辨析**：**Compaction 只能解決「外部碎裂」，無法解決「內部碎裂」**（**106 Q25(C)**）！其他解法尚包含允許非連續配置的分頁式（Paging）與多組 Base-Limit Registers。

#### 📐 關鍵公式 / 定理

> - **外部碎裂判定條件**：
>   $$\sum_{k} \text{Free}_k \ge n \quad \land \quad \max_{k} \text{Free}_k < n$$
> - **內部碎裂大小**：
>   $$\text{Internal Frag} = \text{Allocated Size} - \text{Requested Size}$$
> - **50% Rule（First Fit 經驗法則）**：統計分析顯示在 First Fit 下，若有 $N$ 個已配置區塊，約有 $0.5N$ 個區塊會因外部碎裂而損失（即約 $1/3$ 記憶體可能因碎裂無法使用）。

#### 💡 重要觀念提醒

> | 比較項目 | Internal Fragmentation（內部碎裂） | External Fragmentation（外部碎裂） |
> |:---|:---|:---|
> | **成因** | 區塊**固定/向上取整**，多給用不到 | 空閒空間總量夠，但**分散不連續** |
> | **位置** | 已被配置區塊**內部**（OS 已交出） | 未配置空閒區塊**之間** |
> | **典型發生機制** | Fixed Partition、**Paging** | Dynamic Contiguous Allocation、**Segmentation** |
> | **可用 Compaction 解決？** | ❌ **不行** | ✅ **可以**（須 Execution-time Dynamic Binding） |
>
> - **勘誤與高頻陷阱修正**：
>   - `NB-CS-ERR-142`（第 1 部分）：原筆記將「從上次配置結束位置往下搜尋」誤稱為 **`Fast Fit`**！正確標準術語為 **`Next Fit`**；真正的 `Fast Fit` 是另依常見需求大小維護多條獨立 Free List（如 Quick Fit）之機制。
>   - `NB-CS-ERR-142`（第 2 部分，詳見 [Section 8](#sec-8)）：原筆記誤將 `Segmentation` 歸於內部碎裂！**Segmentation 產生的是外部碎裂（External Fragmentation）**，**Paging** 才會產生內部碎裂。
> - **考古題座標**：`106 Q25(C)`（Compaction 解外部非內部）、`107 Q10`（配置比行程略大 → Internal Fragmentation）。
> - 🔗 **關聯**：Chapter 3 — [Section 8](#sec-8) Paging 與 Segmentation 的碎裂對照。

#### 📊 範例

> **題目**：記憶體目前有 5 個依序排列的空閒區塊：`[60K, 120K, 90K, 40K, 150K]`（索引 `b0..b4`）。現依序收到 4 筆配置請求：`80K, 30K, 50K, 100K`（假設期間無釋放，且 Next Fit 初始指標位於 `b0`、每次配置後指標停留在剛配置完的剩餘區塊上）。請分別追蹤 **First Fit、Next Fit、Best Fit、Worst Fit** 的最終剩餘空閒區塊串列，並指出哪個策略發生配置失敗及是否屬外部碎裂。
>
> **逐步解題**：
> - **First Fit**（每次從 `b0` 掃描）：
>   1. `80K` → `b1(120K)` → `[60, 40, 90, 40, 150]`
>   2. `30K` → `b0(60K)` → `[30, 40, 90, 40, 150]`
>   3. `50K` → `b2(90K)` → `[30, 40, 40, 40, 150]`
>   4. `100K` → `b4(150K)` → **`[30, 40, 40, 40, 50]`**（全數成功）
> - **Next Fit**（從上次位置環狀往下）：
>   1. `80K` → `b1(120K)`，指標留 `b1` → `[60, 40, 90, 40, 150]`
>   2. `30K` → `b1(40K)`，指標留 `b1` → `[60, 10, 90, 40, 150]`
>   3. `50K` → `b2(90K)`，指標留 `b2` → `[60, 10, 40, 40, 150]`
>   4. `100K` → `b4(150K)`，指標留 `b4` → **`[60, 10, 40, 40, 50]`**（全數成功，且與 First Fit 不同！）
> - **Best Fit**（挑 $\ge n$ 中最小者）：
>   1. `80K` → `b2(90K)` → `[60, 120, 10, 40, 150]`
>   2. `30K` → `b3(40K)` → `[60, 120, 10, 10, 150]`
>   3. `50K` → `b0(60K)` → `[10, 120, 10, 10, 150]`
>   4. `100K` → `b1(120K)` → **`[10, 20, 10, 10, 150]`**（全數成功）
> - **Worst Fit**（挑 $\ge n$ 中最大者）：
>   1. `80K` → `b4(150K)` → `[60, 120, 90, 40, 70]`
>   2. `30K` → `b1(120K)` → `[60, 90, 90, 40, 70]`
>   3. `50K` → `b2(90K)` → `[60, 90, 40, 40, 70]` *(註：依慣例若 `b1` 與 `b2` 同為最大 `90K`，Python `max((sz, i))` 取後者 `b2`；若取前者 `b1` 則變 `[60, 40, 90, 40, 70]`，最大空閒同樣僅 `90K`！)*
>   4. `100K` → 最大可用區塊僅 `90K < 100K`，**配置失敗（FAIL）**！此時總空閒空間為 $60+90+40+40+70 = 300\text{K} \ge 100\text{K}$，屬於典型的**外部碎裂**。
>
> **最終答案**：`First Fit: [30,40,40,40,50]`、`Next Fit: [60,10,40,40,50]`、`Best Fit: [10,20,10,10,150]`、`Worst Fit: FAIL（外部碎裂，總剩餘 300K 但最大僅 90K）`。

<a id="q-sec-7"></a>
#### ✏️ 練習題

**Q7.1.** 已知 5 個依序排列的空閒記憶體區塊為 `[50K, 130K, 80K, 110K, 60K]`（`b0..b4`），依序收到配置請求 `90K, 40K, 105K, 55K`（Next Fit 指標從 `b0` 開始，每次配置後留在原配置區塊索引上；若某請求無法配置則跳過該請求繼續下一筆）。下列哪一組**最終剩餘區塊**描述**完全正確**？ `[Hard]`
(A) First Fit: `[10, 40, 25, 5, 60]`；Next Fit: `[50, 0, 80, 5, 5]`；Best Fit: `[10, 25, 80, 20, 5]`；Worst Fit: 第 3 筆 `105K` 失敗，最終 `[50, 40, 25, 70, 60]`
(B) First Fit 與 Next Fit 結果必定相同，皆為 `[10, 40, 25, 5, 60]`
(C) Best Fit 在第 3 筆 `105K` 失敗，因為它一開始就把 `b3` 切碎
(D) Worst Fit 四筆請求皆可成功配置，最終為 `[50, 40, 25, 5, 5]`

**Q7.2.** 下列關於記憶體碎裂與 Compaction（壓縮）的敘述，何者**正確**？ `[Medium]`
(A) 若系統採用編譯期靜態位址繫結（Compile-Time Binding），只要 OS 核心具備搬移記憶體資料的能力，依然可以安全執行 Compaction
(B) Compaction 專門用於消除固定分割區（Fixed Partition）與 Paging 中常見的內部碎裂
(C) 只有當系統支援執行期動態位址繫結（Execution-Time Dynamic Binding）時，才能安全執行 Compaction 以合併並消除外部碎裂
(D) 若某系統總空閒空間為 `120K`，卻無法配置一筆 `100K` 的連續請求，該現象稱為內部碎裂

**Q7.3.** 某系統採用固定大小分割區（Fixed Partitioning），共有 4 個固定分割區大小分別為 `16K, 32K, 64K, 128K`。現依序到達三個行程，需求分別為 `14K, 25K, 50K`，且系統採最佳匹配分割區配置（每個分割區至多容納 1 個行程）。請問：(1) 已配置分割區所產生的**總內部碎裂**大小為何？(2) 若此時再來一個需要 `100K` 的行程是否可行？若接著再來一個需要 `20K` 的行程，總空閒未配置空間是否夠大？此時屬於哪種碎裂？ `[Medium]`

👉 [查看本節練習題答案與詳細解析](#ans-sec-7)

---

<a id="sec-8"></a>
### 8. 分頁、分段與位址轉換 (Paging, Segmentation, Page Table Size & TLB)

#### 📌 核心概念

> 1. **分頁（Paging）vs 分段（Segmentation）**：
>    - **Paging**：從**作業系統／硬體實體記憶體管理**的觀點出發，將邏輯位址空間切成**固定大小**的分頁（`Page`），實體記憶體切成相同大小的頁框（`Frame`），滿足 $\text{Page Size} = \text{Frame Size}$。透過 **Page Table** 映射 `Page # → Frame #`，允許**非連續配置**，徹底**消除外部碎裂**（**106 Q25(B)**），但最後一頁若未裝滿會產生**內部碎裂**。同時支援透過共享 Page Table 項目實現 Shared Memory。
>    - **Segmentation**：從**使用者／程式設計師（人）**的觀點出發，依程式邏輯結構（如 Main、Function、Stack、Array）切分成**大小不一**的區段（`Segment`）。透過 **Segment Table** 記錄各段的 `(Base, Limit)`，位址為二維 `(s, d)`；硬體先檢查 `d < Limit`（越界則 Trap），再算實體位址 `Base + d`。**無內部碎裂，但有外部碎裂！**
>    - **考古陷阱（`109 Q3`）**：基本 **Paging 並不必須使用 Virtual Memory**；邏輯關係是反過來的——**Virtual Memory 才利用 Demand Paging / Demand Segmentation 技術**！
>
> 2. **邏輯位址（Logical/Virtual Address）與實體位址（Physical Address）位元拆分**：
>    - **MMU（Memory Management Unit）**是 CPU 內負責將邏輯位址轉換成實體位址的硬體元件（**絕非**「實體記憶體本身」在執行轉換！見 **106 Q25(D)**）。
>    - Page 與 Frame 大小相同，故兩者的 **Offset（`d`）位元數必完全相同**；但 Logical Pages 總數與 Physical Frames 總數未必相同，因此 Page Number (`p`) 與 Frame Number (`f`) 的位元數**可能不同**（**112 Q3**）。
>
> 3. **Page Table 實作、Single-Level Page Table Size（`115 Q12`）與 Multi-Level Page Table**：
>    - **Single-Level Page Table**：直接以 `VPN` 為索引，若虛擬位址寬度為 $V$ bits、頁面大小為 $2^k$ Bytes、每筆 PTE 佔 $E$ Bytes，則單層分頁表最多涵蓋 $2^{V-k}$ 筆項目，**總大小 $= 2^{V-k} \times E$ Bytes**。對於 64-bit 或大位址空間，單層表會龐大無比且必須連續配置。
>    - **Multi-Level Page Table（多層分頁表）**：將單層 Page Table 本身再切割成大小為 1 個 Page Frame 的小表，採樹狀階層索引，**未使用的虛擬位址區間不需建立下層表**，大幅節省實體記憶體。缺點是 TLB Miss 時需查閱 $L$ 層表 + $1$ 次實際資料存取（共 $L+1$ 次記憶體存取）。
>    - *（補充：反向分頁表 Inverted Page Table 以實體 Frame 數量為大小，大幅省空間但查詢耗時。）*
>
> 4. **TLB（Translation Lookaside Buffer）與 Context Switch Flush**：
>    - TLB 是由高速關聯式記憶體（Associative Registers / CAM）構成的 **Page Table 快取**，可平行比對 `VPN` 加速位址轉換。
>    - **TLB Miss 時會發生什麼？** 僅是去**主記憶體中的 Page Table** 查詢該筆映射（硬體 Page Table Walker 或 OS 介入），**絕不會直接從硬碟（Disk）載入 TLB**（**106 Q25(E)**）；只有當該 Page Table 項目的 Valid/Invalid Bit 標記為 `Invalid` 時，才會額外觸發 **Page Fault** 去存取磁碟！
>    - **Context Switch 考點**：切換行程時，由於不同行程共用同一組虛擬位址範圍卻對應不同實體 Frame，若 TLB 未標記 **ASID（Address Space ID）**，就必須**清空（Flush）整個 TLB**，帶來顯著的效能損耗。

#### 📐 關鍵公式 / 定理

> - **十進位 Paging 位址轉換**：
>   $$p = \left\lfloor \frac{\text{LA}}{\text{Page Size}} \right\rfloor, \qquad d = \text{LA} \bmod \text{Page Size}, \qquad \text{PA} = f \times \text{Frame Size} + d$$
> - **位元寬度計算**（Byte-addressable，Page Size $= 2^k$ B）：
>   $$\text{Offset bits} = k, \qquad \text{VPN bits} = V - k, \qquad \text{PFN bits} = P - k$$
> - **單層分頁表大小（Single-Level Page Table Size）**（**115 Q12**）：
>   $$\text{Page Table Size} = \#\text{Pages} \times \text{PTE Size} = 2^{V - k} \times E \text{ Bytes}$$
> - **分段合法性檢查與位址轉換**：
>   $$\text{if } d \ge \text{Limit}[s] \Rightarrow \text{Trap}; \qquad \text{else } \text{PA} = \text{Base}[s] + d$$
> - **TLB 有效記憶體存取時間（EMAT / EAT）**（無 Page Fault，命中率 $h$，TLB 時間 $ta$，記憶體存取時間 $ma$，$L$ 層 Page Table）：
>   $$\text{EMAT} = h \cdot (ta + ma) + (1 - h) \cdot (ta + (L + 1) \cdot ma)$$
>   （單層 $L = 1$ 時即 $h(ta+ma)+(1-h)(ta+2ma)$；題幹若給 **Miss Rate** $m$，務必先轉換 $h = 1 - m$！）
> - **多層分頁表層數計算**（每層分頁表恰佔 1 個 Page）：
>   $$\text{Entries per PT Page} = \frac{\text{Page Size}}{E} = 2^b, \qquad L = \left\lceil \frac{\text{VPN bits}}{b} \right\rceil$$

#### 💡 重要觀念提醒

> | 比較維度 | Paging（分頁） | Segmentation（分段） |
> |:---|:---|:---|
> | **設計觀點** | **系統／硬體觀點**（固定管理） | **使用者／程式設計師觀點**（邏輯模組） |
> | **區塊大小** | 固定相同（Page Size = Frame Size） | 可變長度（各 Segment 大小不一） |
> | **邏輯位址結構** | 一維（可自動拆分 `p, d`） | 二維（程式須區分 `s, d`） |
> | **碎裂種類** | **內部碎裂**（無外部碎裂） | **外部碎裂**（無內部碎裂） |
> | **邊界保護檢查** | 通常僅看 Valid/Invalid（最後頁餘數） | 必檢 `d < Limit[s]` |
> | **共享與保護便利性** | 需切齊 Page 邊界 | 天然適合以函式／資料段共享與授權 |
>
> - **勘誤與高頻陷阱修正**：
>   - `NB-CS-ERR-142`（第 2 部分）：原筆記誤將 `Segmentation` 歸類於內部碎裂。務必修正：**Segmentation = External Fragmentation；Paging = Internal Fragmentation**！
>   - `NB-CS-ERR-143`：原筆記分頁計算草稿中將 `101_2 + 1011_2`（$5 + 11$）誤算成 `1110_2`（$14$）。正確應為 **`10000_2`（$16$）**，別漏掉最高位進位！
>   - `NB-CS-ERR-144`：原筆記將觀點寫反！正確應為：**Segmentation = 人／程式設計師觀點；Paging = OS／硬體觀點**。
> - **單位陷阱**：題目計算 Page Table Size 時，小心 `bit` vs `Byte`（`1 Byte = 8 bits`）以及 `2^31 Bytes = 2 GB`（不是 `2^32`！）。
> - **考古題座標**：`106 Q25(B)(D)(E)`、`109 Q3`（(C) 為錯：非 Paging 使用 VM，而是 VM 使用 Demand Paging）、`112 Q3`（4KB page, 256 pages, 64 frames → LA=20 bits, PA=18 bits）、`115 Q12`（32-bit VA, 8KB page, 4B PTE → $2^{32-13} \times 4 = 2^{21}$ B = **2 MB**）。
> - 🔗 **關聯**：Chapter 2 — 位址寬度與 Byte-Addressable 計算；Chapter 3 — [Section 9](#sec-9) Demand Paging 與 Valid/Invalid Bit。

#### 📊 範例

> **題目**：某 64 位元架構的精簡處理器採用 **36-bit 虛擬位址**、**40-bit 實體位址**（Byte-addressable）、**16 KB Page Size**，每筆 Page Table Entry (PTE) 佔 **8 Bytes**。
> (1) 求 Offset、`VPN`、`PFN` 各占幾 bits？
> (2) 若採單層 Page Table 涵蓋整個虛擬位址空間，單一行程的 Page Table 需多大？
> (3) 若改採 **3-level Page Table**，且 `TLB` 存取時間 `ta = 8 ns`、主記憶體 `ma = 120 ns`、`TLB` 命中率 `h = 92%`（不計 Page Fault），求 `EMAT`。
>
> **逐步解題**：
> 1. **位元拆分**：`Page Size = 16 KB` $= 2^4 \times 2^{10} = 2^{14}$ Bytes → **`Offset = 14 bits`**。
>    - `VPN = 36 - 14 = 22 bits`（共 $2^{22}$ 個 Pages）。
>    - `PFN = 40 - 14 = 26 bits`（共 $2^{26}$ 個 Frames）。
> 2. **單層 Page Table 大小**：
>    $$2^{22} \times 8\text{ B} = 2^{22} \times 2^3\text{ B} = 2^{25}\text{ B} = \mathbf{32\text{ MB}}$$
> 3. **3-level Page Table EMAT**：
>    - Hit 路徑（$92\%$）：$ta + ma = 8 + 120 = 128\text{ ns}$。
>    - Miss 路徑（$8\%$）：查 TLB + 3 層表 + 1 次實際資料 $= ta + (3+1)ma = 8 + 4 \times 120 = 488\text{ ns}$。
>    - $\text{EMAT} = 0.92 \times 128 + 0.08 \times 488 = 117.76 + 39.04 = \mathbf{156.8\text{ ns}}$。
>
> **最終答案**：(1) Offset = `14 bits`、VPN = `22 bits`、PFN = `26 bits`；(2) `32 MB`；(3) `156.8 ns`。

<a id="q-sec-8"></a>
#### ✏️ 練習題

**Q8.1.** 某 Byte-addressable 電腦採用 **38-bit 虛擬位址**、**4 KB Page Size**、每筆 PTE 佔 **8 Bytes**，且規定每一層分頁表大小不得超過 1 個 Page Frame。請問：(1) 需要幾層（Levels）多層分頁表？頂層（Top-level）分頁表包含幾筆項目（佔多少 Bytes）？(2) 若 `TLB hit rate = 95%`、`ta = 5 ns`、`ma = 100 ns`（忽略 Page Fault），有效記憶體存取時間 `EMAT` 為何？ `[Hard]`
(A) 3 層（頂層 256 筆 / 2048 B）；EMAT = `120 ns`
(B) 4 層（頂層 512 筆 / 4096 B）；EMAT = `125 ns`
(C) 3 層（頂層 256 筆 / 2048 B）；EMAT = `115 ns`
(D) 3 層（頂層 512 筆 / 4096 B）；EMAT = `105 ns`

**Q8.2.** 某採用分段（Segmentation）的系統其 Segment Table 如下：`Seg 0 (Base=219, Limit=600)`、`Seg 1 (Base=2300, Limit=14)`、`Seg 2 (Base=90, Limit=100)`、`Seg 3 (Base=1327, Limit=580)`。請求出下列邏輯位址 `(s, d)` 轉換後的實體位址（若非法請標註 Trap）：`(0, 430)`、`(1, 14)`、`(2, 99)`、`(3, 581)`。並簡要說明 Segmentation 與 Paging 在「設計觀點」與「碎裂種類」兩項的本質差異。 `[Medium]`

**Q8.3.** 下列關於 Paging、Page Table 與 TLB 的敘述，何者**錯誤**？ `[Medium]`
(A) 當 TLB 發生 Miss 時，系統會去主記憶體查詢 Page Table，並不會直接到磁碟（Disk）把對應項載入 TLB（除非該頁同時發生 Page Fault）
(B) 某系統有 `32-bit` 邏輯位址、`2 GB` 實體記憶體、`8 KB` Page Size，則邏輯分頁數為 $2^{19}$，實體頁框數為 $2^{18}$
(C) 若 TLB 不支援 ASID，每次進行跨 Process 的 Context Switch 時都必須清空（Flush）TLB，以免存取到前一行程的錯誤實體位址
(D) 在位址轉換過程中，主記憶體（Physical Memory）硬體本身負責將邏輯位址翻譯為實體位址；而 Paging 屬於「程式設計師觀點」且會產生外部碎裂

👉 [查看本節練習題答案與詳細解析](#ans-sec-8)

---

<a id="sec-9"></a>
### 9. 虛擬記憶體、頁面置換與猛移 (Virtual Memory, Page Replacement & Thrashing)

#### 📌 核心概念

> 1. **虛擬記憶體（Virtual Memory）動機與覆蓋（Overlay）對比**：
>    - **動機**：允許「**程式邏輯空間 $>$ 實體記憶體（MEM）大小**」仍能順利執行，並支援部分載入（Partial Loading），提升多元程式規劃程度。
>    - **Overlay（覆蓋技術）**：早期由**程式設計師手動規劃**哪些副程式互斥，輪流將不用的模組覆蓋掉；開發繁瑣且不可靠。
>    - **Virtual Memory（虛擬記憶體）**：由 **OS 與硬體自動管理**，透過磁碟上的 **Swap Space / Page File** 將暫時不用的頁面 `Swap Out`、需要時再 `Swap In`。缺點是若 Swap 過於頻繁，Disk I/O 會拖垮效能。
>
> 2. **需求分頁（Demand Paging）與 Valid/Invalid Bit**：
>    - 當程式執行到某個頁面時才**按需求將其從輔助記憶體（Disk）載入主記憶體**的機制稱為 Demand Paging（**107 Q19**）。
>    - Page Table 增設 **Valid/Invalid Bit**：`V`（Valid）表示位址合法且該頁**已在主記憶體**；`I`（Invalid）表示位址非法（終止程式）或該頁合法但**目前仍在磁碟中**，觸發 **Page Fault（頁面缺失）**中斷，由 OS 尋找空閒 Frame（或執行頁面置換）載入該頁後重啟指令。
>    - **影響 Page Fault Rate ($p$) 的三大因素**：(1) 配置的 Frame 數越多，$p$ 越低；(2) Page Size 切越細（減少內部碎裂），在相同總容量下因局部空間分散，$p$ 傾向較高（但實務過大亦會載入無用資料）；(3) 頁面置換演算法選擇。
>
> 3. **五大頁面置換演算法（Page Replacement Algorithms）**：
>    - **FIFO（First-In, First-Out）**：換出**最早載入**的頁面。實作簡單但忽略使用頻率，**可能發生 Belady's Anomaly**。
>    - **OPT（Optimal / MIN）**：換出**未來最久才會再被參考（或再也不用）**的頁面。具理論最小 Page Fault 次數，但需預知未來故不可實作，僅作評估基準（Baseline）。屬 **Stack Algorithm**。
>    - **LRU（Least Recently Used）**：換出**過去最久未被參考**的頁面，符合局部性原理（Principle of Locality），屬 **Stack Algorithm**（保證無 Belady's Anomaly）。硬體精確實作（Counter / Doubly Linked List Stack）成本高。
>    - **Second Chance（Clock）**：基於 **FIFO 循環佇列**，加上 **Reference Bit (`RB`)**。檢視指標所指頁面：若 `RB == 0` 直接置換；若 `RB == 1` 給予第二次機會（將 `RB` 清為 `0` 並移至隊尾／推進指標），繼續往下找。若全部皆為 `1`，繞一圈清零後**退化回 FIFO**。**非 Stack Algorithm！仍可能發生 Belady's Anomaly！**
>    - **Enhanced Second Chance（強化型二次機會）**：同時考量 `Reference Bit (RB)` 與 `Modification/Dirty Bit (MB)`，將頁面分為 4 類優先換出順序：
>      $$\mathbf{(0, 0) \;\longrightarrow\; (0, 1) \;\longrightarrow\; (1, 0) \;\longrightarrow\; (1, 1)}$$
>      （優先挑未參考且**乾淨免寫回磁碟**的 `(0,0)`；注意 `(0,1)` 優先於 `(1,0)`！同樣**非 Stack Algorithm**。）
>
> 4. **Belady's Anomaly 與 Stack Algorithm**：
>    - **Belady's Anomaly（畢雷帝異常）**：配置給行程的 Frame 數量**增加**時，Page Fault 次數反而**不減反增**的異常現象。
>    - **Stack Algorithm（具包含性 Inclusion Property）**：令 $M(m, t)$ 為配置 $m$ 個 Frames 在時刻 $t$ 的駐留頁面集合；若永遠滿足 $M(m, t) \subseteq M(m+1, t)$，則該演算法保證**絕不會發生 Belady's Anomaly**（典型代表：**OPT、LRU、LFU？注意：僅 OPT 與 LRU 屬經典必考 Stack Algorithm**；LFU 依實作一般非純 Stack，但考試核心焦點是 **FIFO / Second Chance 會發生，OPT / LRU 不會發生**！）。
>    - **經典驗證案例**：參考字串 `3, 2, 1, 0, 3, 2, 4, 3, 2, 1, 0, 4`（與 Notability 的 `1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5` 同構）在 **FIFO** 下：3 個 Frames 為 **9 次 PF**，4 個 Frames 反增為 **10 次 PF**！
>
> 5. **猛移現象（Thrashing）與兩大解法**：
>    - **成因與惡性循環**：行程獲得的 Frame 數低於其工作集需求 → 頻繁發生 Page Fault → 大量時間耗在磁碟 Swap In/Out → **CPU 閒置等待 I/O，利用率暴跌** → 若 OS 誤判「負載不足」而拉高 Degree of Multiprogramming 導入更多行程 → 搶奪更多 Frame → **CPU 利用率急遽崩跌**（`Spent too much time on swapping`）。
>    - **解法 1：Working Set Model（WSM，工作集模型）**：利用局部性原理，定義視窗大小 $\Delta$ 內參考到的**相異頁面集合**為 $WS_i$，其元素個數 $WSS_i = |WS_i|$。系統總需求 $D = \sum WSS_i$；若 $D \le m$（可用總 Frame 數）才允許執行，若 $D > m$ 則**暫停（Suspend）部分行程**釋放 Frame 給其餘行程。
>    - **解法 2：Page-Fault Frequency（PFF，頁面缺失頻率）**：直接監控各行程的 Page Fault Rate 並設定**上限**與**下限**門檻：
>      - `PF Rate > 上限` → Frame 給太少 → **多配置 Frame**。
>      - `PF Rate < 下限` → Frame 給太多（浪費）→ **回收／少給 Frame**。

#### 📐 關鍵公式 / 定理

> - **需求分頁有效存取時間（Demand Paging EMAT）**：
>   $$\text{EMAT} = (1 - p) \cdot ma + p \cdot \text{PFPT}$$
>   其中 $p$ 為 Page Fault Rate（$0 \le p \le 1$）、$ma$ 為記憶體存取時間、$\text{PFPT}$（Page Fault Processing Time，含中斷處理、Swap Out 髒頁、Swap In 目標頁、更新 Page Table）遠大於 $ma$（$\text{PFPT} \gg ma$，通常相差 $10^4 \sim 10^5$ 倍！）。
> - **Page Fault 次數 vs Page Replacement 次數**：
>   $$\text{Page Replacements} = \text{Page Faults} - \text{Cold-start Empty Frame Loads}$$
>   （若參考字串包含足夠多種相異頁面以填滿 $m$ 個空 Frame，則 $\text{Replacements} = \text{PF} - m$。）
> - **Working Set 總需求與防猛移條件**：
>   $$D = \sum_{i} |WS_i(\Delta)| \le m$$

#### 💡 重要觀念提醒

> | 演算法 | 置換依據 | Stack Algorithm？ | 會有 Belady's Anomaly？ | 實務特性 |
> |:---|:---|:---:|:---:|:---|
> | **FIFO** | 最早載入者 | ❌ | ✅ **會** | 簡單但忽略熱點 |
> | **OPT** | 未來最久不用者 | ✅ | ❌ **不會** | 理論最佳，無法實作 |
> | **LRU** | 過去最久未用者 | ✅ | ❌ **不會** | 貼合局部性，硬體開銷高 |
> | **Second Chance (Clock)** | FIFO + `RB` | ❌ | ✅ **會** | 近似 LRU，成本低 |
> | **Enhanced Second Chance** | `(RB, MB)` 4 級 | ❌ | ✅ **會** | 優先踢出乾淨未用 `(0,0)` |
>
> - **勘誤與高頻陷阱修正**：
>   - `NB-CS-ERR-151`：原筆記標題拼錯為 `Visual Memory`，正確為 **`Virtual Memory`**；且優點欄不等式方向寫反，正確應為允許 **「程式空間 $>$ 實體 MEM」** 仍可執行！
>   - `NB-CS-ERR-152`：原筆記追蹤 **LRU（3 Frames）** 參考序列 `1,2,3,4,1,2,5,1,2,3,4,5` 時，誤把第 7 步 `5` 當 Hit（無紅勾）、把第 9 步 `2` 當 PF（有紅勾）。Python 驗證：第 6 步後 Stack 為 `[4,1,2]`，**第 7 步存取 `5` 不在記憶體中，必為 PF**（換出 `4` → `[1,2,5]`）；**第 8 步 `1` 與第 9 步 `2` 皆為 Hit**！雖湊巧總 PF 仍為 10，但中間步驟判斷不可顛倒。
>   - `NB-CS-ERR-153`：原筆記誤寫「LRU 近似法則不會有 Belady's Anomaly」！**高頻致命陷阱！** `Second Chance / Clock` 與 `Enhanced Second Chance` **都不是 Stack Algorithm，仍可能發生 Belady's Anomaly**！（Python 驗證：筆記參考序列 `[5,5,6,1,1,6,4,2,4,2,1,3,4,3,2]` 在 `RB` 載入初值為 `0` 的 Second Chance 慣例下，3 Frames 為 **6 PF**、4 Frames 反升為 **7 PF**；而 `Q9.2` 更證實即使在 `RB` 載入初值為 `1` 的標準 Clock 慣例下，依然存在 **6 PF → 7 PF** 的反例！）
>   - `NB-CS-ERR-154`：原筆記將 PFF 下限寫反為 `> 下限 => 少給 Frame`。正確應為：**`> 上限` → 多給 Frame；`< 下限` → 少給／回收 Frame**！
> - **考古題座標**：`107 Q19`（依需求從輔助記憶體載入主記憶體 → **Demand Paging**）、`109 Q3`（Demand Segmentation 使用 Swapping 為真；基本 Paging 使用 VM 為假）。
> - 🔗 **關聯**：Chapter 3 — [Section 8](#sec-8) Paging 與 Valid/Invalid Bit；Chapter 2 — Disk I/O 存取時間遠慢於 RAM。

#### 📊 範例

> **題目**：
> **(A)** 給定參考字串 `4, 6, 2, 7, 4, 5, 2, 4, 6, 7, 5, 2, 6`（共 13 次參考），假設初始記憶體為空且當 OPT 有多頁未來皆不再出現時以 **FIFO（最早載入者）**打破平手。請分別求出 **FIFO (3 與 4 Frames)**、**OPT (3 Frames)**、**LRU (3 與 4 Frames)** 的 **Page Fault 次數**與 **Page Replacement 次數**。
> **(B)** 若主記憶體存取時間 `ma = 100 ns`、頁面缺失處理時間 `PFPT = 8 ms`、Page Fault Rate `p = 0.001`（僅 `0.1%`），求 `EMAT` 與效能退化倍率。
>
> **逐步解題**：
> - **(A) 追蹤各演算法（`H` = Hit，`F(x)` = Fault 並置換 `x`，`F(-)` = 冷啟動填入空 Frame）**：
>
> | 步 | 頁 | FIFO (3F) | FIFO (4F) | OPT (3F) | LRU (3F) | LRU (4F) |
> |:---:|:---:|:---|:---|:---|:---|:---|
> | 1 | `4` | `F(-) [4]` | `F(-) [4]` | `F(-) [4]` | `F(-) [4]` | `F(-) [4]` |
> | 2 | `6` | `F(-) [4,6]` | `F(-) [4,6]` | `F(-) [4,6]` | `F(-) [4,6]` | `F(-) [4,6]` |
> | 3 | `2` | `F(-) [4,6,2]` | `F(-) [4,6,2]` | `F(-) [4,6,2]` | `F(-) [4,6,2]` | `F(-) [4,6,2]` |
> | 4 | `7` | `F(4) [6,2,7]` | `F(-) [4,6,2,7]` | `F(6) [4,2,7]` | `F(4) [6,2,7]` | `F(-) [4,6,2,7]` |
> | 5 | `4` | `F(6) [2,7,4]` | `H [4,6,2,7]` | `H [4,2,7]` | `F(6) [2,7,4]` | `H [6,2,7,4]` |
> | 6 | `5` | `F(2) [7,4,5]` | `F(4) [6,2,7,5]` | `F(7) [4,2,5]` | `F(2) [7,4,5]` | `F(6) [2,7,4,5]` |
> | 7 | `2` | `F(7) [4,5,2]` | `H [6,2,7,5]` | `H [4,2,5]` | `F(7) [4,5,2]` | `H [7,4,5,2]` |
> | 8 | `4` | `H [4,5,2]` | `F(6) [2,7,5,4]` | `H [4,2,5]` | `H [5,2,4]` | `H [7,5,2,4]` |
> | 9 | `6` | `F(4) [5,2,6]` | `F(2) [7,5,4,6]` | `F(4) [2,5,6]` | `F(5) [2,4,6]` | `F(7) [5,2,4,6]` |
> | 10 | `7` | `F(5) [2,6,7]` | `H [7,5,4,6]` | `F(6) [2,5,7]` | `F(2) [4,6,7]` | `F(5) [2,4,6,7]` |
> | 11 | `5` | `F(2) [6,7,5]` | `H [7,5,4,6]` | `H [2,5,7]` | `F(4) [6,7,5]` | `F(2) [4,6,7,5]` |
> | 12 | `2` | `F(6) [7,5,2]` | `F(7) [5,4,6,2]` | `H [2,5,7]` | `F(6) [7,5,2]` | `F(4) [6,7,5,2]` |
> | 13 | `6` | `F(7) [5,2,6]` | `H [5,4,6,2]` | `F(2) [5,7,6]` | `F(7) [5,2,6]` | `H [7,5,2,6]` |
> | **統計** | — | **PF=12, Rep=9** | **PF=8, Rep=4** | **PF=8, Rep=5** | **PF=12, Rep=9** | **PF=9, Rep=5** |
>
>   *(註：OPT 第 13 步未來已空，`2, 5, 7` 平手，依最早載入順序換出第 3 步載入的 `2`；`FIFO-4` 此題未觸發 Belady's Anomaly，反證 FIFO **可能**而非**必然**發生異常！)*
> - **(B) Demand Paging EMAT**：`8 ms = 8,000,000 ns`：
>   $$\text{EMAT} = (1 - 0.001) \times 100 + 0.001 \times 8{,}000{,}000 = 99.9 + 8000 = \mathbf{8099.9\text{ ns}}$$
>   退化倍率 $= 8099.9 / 100 \approx \mathbf{81.0\text{ 倍}}$！（僅 0.1% 缺失率就拖慢 81 倍！）
>
> **最終答案**：(A) `FIFO(3F): 12/9`、`FIFO(4F): 8/4`、`OPT(3F): 8/5`、`LRU(3F): 12/9`、`LRU(4F): 9/5`；(B) `8099.9 ns`（慢約 **81 倍**）。

<a id="q-sec-9"></a>
#### ✏️ 練習題

**Q9.1.** 給定頁面參考字串 `6, 3, 9, 1, 3, 6, 2, 9, 3, 1, 2, 6`（初始記憶體為空；OPT 遇未來皆不再使用時依 FIFO 最早載入者破平手）。分別求 **FIFO (3F)、FIFO (4F)、OPT (3F)、LRU (3F)** 的 `(Page Fault, Page Replacement)` 次數，下列何者**正確**？ `[Hard]`
(A) FIFO(3F) `(11, 8)`；FIFO(4F) `(6, 2)`；OPT(3F) `(8, 5)`；LRU(3F) `(11, 8)`
(B) FIFO(3F) `(11, 8)`；FIFO(4F) `(12, 8)`；OPT(3F) `(7, 4)`；LRU(3F) `(10, 7)`
(C) FIFO(3F) `(10, 7)`；FIFO(4F) `(6, 2)`；OPT(3F) `(8, 5)`；LRU(3F) `(9, 6)`
(D) FIFO(3F) `(11, 8)`；FIFO(4F) `(6, 2)`；OPT(3F) `(8, 8)`；LRU(3F) `(11, 11)`

**Q9.2.** 考慮 **Second Chance（Clock）** 演算法（約定：頁面載入與 Hit 時皆將 `RB` 設為 `1`；初始指標指向槽位 `0`，置換後指標移向下一槽位 mod Frame 數），以及參考字串 `5, 1, 3, 1, 4, 1, 5, 1, 2, 5, 1, 2, 1`。請問：(1) 配置 **3 個 Frames** 與 **4 個 Frames** 時的 Page Fault 次數各為何？(2) 這組實驗直接否證了哪一項常見誤解？(3) 若另有 **Enhanced Second Chance** 記憶體內 4 頁 `(RB, MB)` 分別為 `P1(1,0)`、`P2(0,1)`、`P3(1,1)`、`P4(0,1)`，指標掃描時會優先換出哪一類狀態（請寫出完整 4 級優先順序）？ `[Hard]`

**Q9.3.** 假設某虛擬記憶體系統之 `ma = 200 ns`、`PFPT = 8 ms`。若系統設計師要求**平均效能退化不超過 10%**（亦即 `EMAT <= 220 ns`），則最大可容許的 Page Fault Rate $p$ 約為何？（請計算至兩位有效數字並換算約每幾次存取至多容許 1 次缺失。）同時判斷：在 **PFF（Page-Fault Frequency）** 控制中，若某行程缺失率「**低於下限門檻**」應如何調整 Frame 數量？ `[Medium]`

👉 [查看本節練習題答案與詳細解析](#ans-sec-9)

---

## 📋 本章重點速記表

| # | 觀念 | 一句話定義 | 核心公式 / 判斷式 |
|:--|:-----|:----------|:---------|
| 1 | Fence / Base-Limit | 硬體隔離 OS 與多行程實體位址空間 | $\text{Address} \ge \text{Fence}$；$\text{Base} \le \text{Address} < \text{Base}+\text{Limit}$ |
| 2 | OS 核心架構 | Monolithic 全放核心；Microkernel 僅留最小 IPC/排程/MEM | Linux/Android = Monolithic；Mach/QNX/L4 = Microkernel |
| 3 | 5-State 轉換 | I/O 完成與時間片到期皆回到 `Ready` | 無 `Waiting → Running`、無 `Ready → Waiting` |
| 4 | PCB vs Text | PCB 存狀態/PID/Priority/PC/暫存器/頁表指標 | 機器指令存於 Text Segment，**不在 PCB** |
| 5 | ULT vs KLT | ULT 由 User Library 管理，Kernel 看不見 | Kernel **無法**直接排程 ULT |
| 6 | `fork()` 遞推 | Parent 得 `>0`、Child 得 `0`，逐輪追蹤倍數 | 111 Q24：$(2^1 + 2^2)^4 = 6^4 = 1296$ |
| 7 | CPU 排班 | SJF 不可搶奪；SRJF/RR 可搶奪；MLFQ 可升降佇列 | $\text{ATT} - \text{AWT} = \overline{\text{BT}}$ |
| 8 | RMS 即時排程 | 週期 $T_i$ 越短優先權越高（充分非必要條件） | $U = \sum C_i / T_i \le n(2^{1/n}-1)$（$n=3 \approx 0.7798$） |
| 9 | Peterson's Solution | `flag` 表達意願 + `turn` 禮讓對方 | `flag[i]=true; turn=j; while(flag[j] && turn==j);` |
| 10 | Bakery Algorithm | 多行程抽號，號碼小先入、同號比 PID | $(a,b)<(c,d) \iff a<c \lor (a=c \land b<d)$ |
| 11 | Deadlock 4 要件 | 互斥、佔有並等待、不可搶奪、循環等待 | **不含 Starvation**；全拿破壞 Hold & Wait |
| 12 | RAG / Safe State | 單實例環 ⇔ 死結；多實例環僅必要非充分 | `Unsafe ≠ Deadlock`；$m_{\min} = \sum(Max_i-1)+1$ |
| 13 | 連續配置與碎裂 | First/Next/Best/Worst Fit；Compaction 解外部碎裂 | 須 **Execution-time Dynamic Binding** |
| 14 | Paging / Seg / TLB | Paging=系統觀/內部碎裂；Seg=人觀/外部碎裂 | PT Size $= 2^{V-k} E$；EMAT $= h(ta+ma)+(1-h)(ta+(L+1)ma)$ |
| 15 | 置換與 Belady | Frame 增而 PF 反增；僅 Stack Alg 保證不發生 | FIFO/SC **會**；OPT/LRU **不會** |
| 16 | Thrashing 解法 | 工作集需求超可用 Frame → 狂 Swap 使 CPU 暴跌 | WSM: $\sum WSS_i \le m$；PFF: `>上限`加、`<下限`減 |

---

## 🃏 考前速查卡片

| 正面 (問題) | 背面 (答案) |
|:-----------|:-----------|
| C 函式庫 `printf()` 的 Runtime Routine 執行於哪種模式？ | **User Mode**；直到發出 Trap / System Call 才切換至 Kernel/Monitor Mode（`ERR-052`）。 |
| Write-back 快取何時將修改的資料寫回主記憶體？ | 該 Cache Block **被置換（Evict）** 且 Dirty Bit 為 1 時，非固定週期回寫（`ERR-003`）。 |
| `Waiting` 狀態的行程是在等 CPU 嗎？I/O 完成先去哪？ | 不是，是在等 **I/O 或事件完成**；完成後先回 **`Ready`**（`106 Q23(E)`、`115 Q5`）。 |
| `111 Q24` 迴圈 4 輪、`if` 一層 `fork()`、`else` 兩層 `fork()` 總行程數？ | 每輪 $2^1 + 2^2 = 6$ 倍，4 輪 $= 6^4 = \mathbf{1296}$（陷阱 $5^4 = 625$）。 |
| `SJF` 與 `SRJF` 哪一個是可搶奪式？ | **`SRJF`（Preemptive）**、`SJF`（Non-preemptive）（`ERR-094`）。 |
| RMS 的 $U \le n(2^{1/n}-1)$ 超過了就一定不可排程嗎？ | **不一定！** Liu-Layland 是**充分條件而非必要條件**，須以 RTA 或時間軸進一步驗證。 |
| 哪種並發異常「沒有阻塞卻持續消耗 CPU 且無進展」？ | **Livelock（活結）**。 |
| Banker's Algorithm 屬於哪種死結處理策略？ | **Deadlock Avoidance（死結避免）**（`114 Q3`）。 |
| $m = 9$ 個磁帶機、每行程最多要 3 個，無死結最多幾行程？ | $\lfloor (9-1)/(3-1) \rfloor = \mathbf{4}$（`106 Q24(B)` 寫 3 是錯的）。 |
| `Next Fit` 與 `Fast Fit` 差在哪？ | 從上次位置往下找叫 **`Next Fit`**；依大小維持多條 Free List 叫 `Fast Fit`（`ERR-142`）。 |
| TLB Miss 時系統會去磁碟（Disk）撈頁表嗎？ | **不會**，去**主記憶體 Page Table** 查；只有 `Invalid`（Page Fault）才讀磁碟（`106 Q25(E)`）。 |
| `32-bit` VA、`8 KB` page、`4 B` PTE，單層頁表多大？ | $2^{32-13} \times 4 = 2^{21}\text{ B} = \mathbf{2\text{ MB}}$（`115 Q12`）。 |
| Enhanced Second Chance 的 `(RB, MB)` 置換順序？ | `(0,0) → (0,1) → (1,0) → (1,1)`。 |
| Second Chance / Clock 會不會發生 Belady's Anomaly？ | **會！** 它基於 FIFO 修改，非 Stack Algorithm（`ERR-153`）。 |
| PFF 偵測到 `PF Rate < 下限` 時該加還是減 Frame？ | **減（回收）Frame**，代表目前配置過多浪費（`ERR-154`）。 |

---

## ⚠️ 本章常見考試陷阱（含原筆記勘誤）

1. **`NB-CS-ERR-001`｜GCP 誤拼為 GAP**：公有雲範例應為 AWS、Azure、**`GCP`**（Google Cloud Platform）。
2. **`NB-CS-ERR-002`｜Big Data 拼寫陷阱**：5V 真實性正確英文為 **`Veracity`**，非 `Verocity`。
3. **`NB-CS-ERR-003`｜Write-back 寫回時機誤解**：不是「週期／批次」回寫，而是標記 Dirty Bit 後於區塊被**置換（Evict）**時回寫。
4. **`NB-CS-ERR-051`｜Command Interpreter 拼寫**：整合式正確拼寫為 **`Integrated`**（非 `Intergrated`）。
5. **`NB-CS-ERR-052`｜User Mode 與核心分類三大錯**：Runtime Routine 執行於 **User Mode**；正確拼寫 **`Virtual Machine`**；**Android 屬 Linux Monolithic Kernel**、Windows NT 屬 **Hybrid Kernel**、純 Microkernel 為 Mach / QNX / L4。
6. **`NB-CS-ERR-094`｜SJF vs SRJF 搶奪性寫反**：原筆記誤標 `SJF: O / SRJF: X`；正確為 **`SJF` 不可搶奪、`SRJF` 可搶奪**，且術語為 **`Context Switching`**。
7. **`NB-CS-ERR-095`｜Priority 漏加十位數**：P3 等待時間為 `16` 非 `6`；正確 `AWT = 41/5 = 8.2`、`ATT = 12`（必用 `ATT - AWT = Avg(BT)` 驗算！）。
8. **`NB-CS-ERR-096`｜RR 加總錯誤**：`TQ=5` 題正確 `AWT = 68/4 = 17`（非 `63/4`），`ATT = 27`。
9. **`NB-CS-ERR-097`｜FCFS 漏減 Arrival Time**：算式必顯式扣除各行程 AT：`[(0-0)+(8-1)+(12-2)+(14-3)]/4 = 7`。
10. **`NB-CS-ERR-098`｜RR FIFO 佇列插隊與 TT 算式錯**：晚到達的 P4（`t=3`）絕不可插隊至已回 Queue 的 P1（`t=2`）之前！新到達優先得 `AWT=5, ATT=8.75`；被搶奪優先得 `AWT=5.5, ATT=9.25`（且 P3 的 TT 是 `6-2=4` 非 `6-4`）。
11. **`NB-CS-ERR-119`｜誤以為多實例資源不會死結**：**絕對會死結！** 多實例僅讓 RAG Cycle 成為必要非充分條件。
12. **`NB-CS-ERR-120`｜Banker's 未同步更新 Need'**：暫時配置 `(1,0,2)` 後，`Need_1'` 必須從 `(1,2,2)` 更新為 **`(0,2,0)`**（非 `(1,2,0)`）。
13. **`NB-CS-ERR-121`｜RAG 誤畫 `R → R` 邊**：RAG 必為行程與資源的二分圖；只有 Wait-for Graph 才有 `P → P` 邊。
14. **`NB-CS-ERR-122`｜RAG 有 Cycle 漏寫前提**：必須區分「單實例＝充要條件」vs「多實例＝必要非充分條件」。
15. **`NB-CS-ERR-134`｜Alg 1 條件與 Alg 2 Exit 去向**：`P_i` 須寫 `while (turn != i)`；退出 CS 設 `flag[i]=false` 後進入的是 **`Remaining Section`**，非 CS。
16. **`NB-CS-ERR-135`｜Peterson's `turn` 寫反**：`P_i` 必設 **`turn = j`**、`P_j` 必設 **`turn = i`**（主動禮讓對方！）。
17. **`NB-CS-ERR-136`｜Bakery 比較方向寫反**：`(a,b) < (c,d)` 正確為 **`a < c` or `(a == c && b < d)`**（號碼小先入！）。
18. **`NB-CS-ERR-142`｜`Next Fit` 與碎裂歸類兩錯**：從上次位置續找叫 **`Next Fit`**（非 `Fast Fit`）；**Segmentation 產生外部碎裂**（非內部碎裂）。
19. **`NB-CS-ERR-143`｜分頁二進位加法漏進位**：`101_2 + 1011_2 = 10000_2`（$16$），非 `1110_2`（$14$）。
20. **`NB-CS-ERR-144`｜Paging / Segmentation 觀點寫反**：**Segmentation ＝ 程式設計師／人的觀點**；**Paging ＝ 系統／硬體觀點**。
21. **`NB-CS-ERR-151`｜`Virtual Memory` 拼寫與不等式反轉**：英文為 **`Virtual`**（非 `Visual`）；允許 **「程式空間 $>$ 實體 MEM」**（非 `MEM > 程式空間`）。
22. **`NB-CS-ERR-152`｜LRU 追蹤步驟顛倒**：`1,2,3,4,1,2,5,1,2,3,4,5`（3F）第 7 步 `5` 是 **PF**、第 8 步 `1` 與第 9 步 `2` 皆為 **Hit**。
23. **`NB-CS-ERR-153`｜誤以為 Second Chance 無 Belady's Anomaly**：**錯！** Second Chance / Clock 與 Enhanced Second Chance 非 Stack Algorithm，**仍會發生 Belady's Anomaly**！
24. **`NB-CS-ERR-154`｜PFF 下限方向寫反**：`PF Rate > 上限` → 多給 Frame；**`PF Rate < 下限` → 少給 Frame**。
25. **考古題高頻綜合陷阱**：`fork()` 別用眼睛數關鍵字（`111 Q24` $= 6^4 = 1296$ 非 $5^4 = 625$）；`Deadlock` 必要條件不含 **Starvation**（`113 Q7`）；`Unsafe ≠ Deadlock`（`106 Q24(D)`）；`RMS` 超過 Liu-Layland 上界不等於必然不可排程；基本 `Paging` 並不等同 `Virtual Memory`（`109 Q3`）。

---

## 🔑 本章練習題答案與詳細解析 (Answer Key)

<a id="ans-sec-1"></a>
### Section 1 解答｜[⬆️ 返回題目](#q-sec-1)｜[🗺️ 返回架構圖](#tree-diagram)

- **Q1.1**：**`(C)`**
  - **詳解**：`PaaS`（Platform as a Service）提供執行環境、OS 與中介軟體代管，開發者僅須專注應用程式碼與資料，完全符合題意。
  - **干擾項解析**：
    - `(A)` 錯（`NB-CS-ERR-003`）：`Write-back` 是區塊**被置換（Evict）**時才將髒資料寫回，並非等固定週期；此選項看似合理是因為原筆記簡寫容易誤導為「週期性批次寫回」。
    - `(B)` 錯：那是 **`Buffering`** 的定義；`Spooling` 是利用**磁碟（Disk）**讓 CPU 與**其他行程／裝置的 I/O** 同時重疊。
    - `(D)` 錯（`NB-CS-ERR-002`）：多樣資料格式屬於 **`Variety`**；`Veracity` 是真實性／可信度。

- **Q1.2**：**`(D)`**
  - **詳解**：`Android` 採用基於 Linux 的 **Monolithic Kernel**（非純微核心）；且 **Isolated** Command Interpreter 是將指令存於磁碟按需載入，彈性高但速度**較慢**（`Integrated` 才內建於核心且較快，`NB-CS-ERR-051`、`NB-CS-ERR-052`）。
  - **干擾項解析**：`(A)`、`(B)`、`(C)` 皆完全正確；`(D)` 容易騙到只背了「Android 是新系統＝微核心」口訣的考生。

- **Q1.3**：**`(A)(D)(E)`**
  - **詳解**：`(A)` 對應 `106 Q5`；`(D)` 對應 `111 Q7`；`(E)` 為 IoT 三層由下至上正確順序。
  - **干擾項解析**：
    - `(B)` 錯：`Base + Limit = 25600 + 4096 = 29696`，合法區間為 `[25600, 29695]`，右端為嚴格小於 `<`，故 **`29696` 已越界**（`29695` 才是最後合法位址）。
    - `(C)` 錯（`106 Q25(A)`）：分時系統首要目標是**縮短回應時間、提升使用者互動性**，而非最小化上下文切換次數。

---

<a id="ans-sec-2"></a>
### Section 2 解答｜[⬆️ 返回題目](#q-sec-2)｜[🗺️ 返回架構圖](#tree-diagram)

- **Q2.1**：**`(D)`**
  - **詳解**：標準 5-State 模型中，合法轉換為 `New→Ready`、`Ready→Running`、`Running→Ready`、`Running→Waiting`、`Waiting→Ready`、`Running→Terminated`；絕不存在 `Waiting→Running`（`112 Q5`、`115 Q5`）與 `Ready→Waiting`。
  - **干擾項解析**：
    - `(A)` 錯：即便採搶奪式，硬體中斷後 OS 仍先將該行程置入 **`Ready`** 狀態，再由短期排班器決定是否搶奪當前 CPU。
    - `(B)` 錯：Timer Interrupt 到期代表行程**仍可執行**，故轉為 **`Ready`** 而非等待 I/O 的 `Waiting`。
    - `(C)` 錯：必須先處於 `Running` 執行到 I/O 指令或系統呼叫，才會轉入 `Waiting`。

- **Q2.2**：**`(A)`**
  - **詳解**：`Priority`、`State`、`PC`、記憶體邊界/分頁表指標皆為 PCB 的標準欄位（`108 Q1`）。
  - **干擾項解析**：`(B)` 含「機器語言指令」（在 Text Segment，不在 PCB）；`(C)` 含「Heap 資料本體」（在主記憶體 Heap，PCB 頂多存指標）；`(D)` 含「完整 Stack 陣列內容」（在主記憶體 Stack，PCB 僅存 Stack Pointer 等暫存器備份）。

- **Q2.3**：**`(B)`**
  - **詳解**：Many-to-One 將所有 ULT 映射至單一 KLT，核心一次只排程一個 CPU，且單一 Blocking System Call 會阻塞整個 KLT（進而連帶阻塞整組 ULT）；但切換僅在使用者空間操作暫存器，免進 Kernel Mode。One-to-One（KLT）則每條執行緒各自可被核心派送至不同核心、互不阻塞，但切換需 Kernel Mode 介入（`107 Q30(D)`）。
  - **干擾項解析**：`(A)` 誤以為多執行緒就能自動用 4 核；`(C)` 把 KLT 切換與阻塞特性寫反；`(D)` 違反「Kernel 無法排程 ULT」鐵律。

---

<a id="ans-sec-3"></a>
### Section 3 解答｜[⬆️ 返回題目](#q-sec-3)｜[🗺️ 返回架構圖](#tree-diagram)

- **Q3.1**：**`(C) 40`**
  - **詳解**：維護「迴圈內行程數 $L_i$」與「已 `break` 跳出累計 $B_i$」。初始 $L_0 = 1, B_0 = 0$。
    - 單輪執行 `if (fork() == 0)`：$L_i$ 個 Child 進 `if` 並執行 `fork()` → 變 $2 L_i$ 個；$L_i$ 個 Parent 進 `else` 並執行 `fork()` → 變 $2 L_i$ 個。
    - **$i = 0$**：`i >= 1` 為假，**無人跳出** → $L_1 = 2(1) + 2(1) = 4,\; B_1 = 0$（總數 4）。
    - **$i = 1$**：`i >= 1` 為真！Child 產生的 $2(4)=8$ 個全部 `break` 跳出；Parent 產生的 $2(4)=8$ 個留在迴圈 → $L_2 = 8,\; B_2 = 8$（總數 16）。
    - **$i = 2$**：Child 產生的 $2(8)=16$ 個全部 `break` 跳出；Parent 產生的 $2(8)=16$ 個自然結束 → $L_3 = 16,\; B_3 = 8 + 16 = 24$（總數 **$24 + 16 = \mathbf{40}$**）。
    - （Python 模擬驗證結果：`40`。）
  - **干擾項解析**：`(D) 64` 是忘記 `i >= 1` 會 `break` 直接算成 $4^3 = 64$；`(B) 32` 是誤以為第 2 輪跳出者只有一半或只算 $4 \times 8$；`(A) 24` 只數到 `break` 跳出者而漏算留在迴圈的 16 個。

- **Q3.2**：**`(1) 8 個行程；(2) 印出 8 個 X；(3) 6 個行程`**
  - **詳解**：追蹤短路求值（`fork()` 對 Parent 回傳 `>0` 即 True、對 Child 回傳 `0` 即 False）：
    - 初始 `main` 執行第 1 個 `fork()` → 生出 `c1`（回傳 `0`，短路跳過 `&&` 右側）與 `p1`（回傳 `>0`，必須評估 `fork() || fork()`）。
    - `p1` 執行第 2 個 `fork()` → 生出 `p2`（回傳 `>0`，短路跳過 `||` 右側，整個表達式為 True）與 `c2`（回傳 `0`，必須評估第 3 個 `fork()`）。
    - `c2` 執行第 3 個 `fork()` → 生出 `p3`（True）與 `c3`（False）。
    - 至第一行結束，共存在 **`c1, p2, p3, c3` 共 4 個行程**。
    - **(1)** 第二行無條件執行 `fork();` → 所有 4 個行程各分裂成 2 個 → $4 \times 2 = \mathbf{8}$ 個行程。
    - **(2)** 若結尾有 `printf("X");`，這 8 個行程各自執行一次 → **印出 8 個 `X`**。
    - **(3)** 改為 `if (fork() && (fork() || fork())) fork();` 時，只有表達式結果為 **True** 的行程會再執行 `fork()`：`p2` (True) 與 `p3` (True) 各變 2 個（共 4 個），`c1` (False) 與 `c3` (False) 維持各 1 個（共 2 個）→ 總計 $4 + 2 = \mathbf{6}$ 個行程。

- **Q3.3**：**`(D)`**
  - **詳解**：呼叫 `fork()` 後，子行程是從 **`fork()` 返回處的下一行**繼續執行（而非從 `main()` 第一行重來），且回傳值**不同**：Parent 得到 Child PID（`> 0`），Child 得到 **`0`**。
  - **干擾項解析**：`(A)`、`(B)`、`(C)` 皆精確描述 Zombie、Orphan 與 `wait()` 行為（對應 `106 Q23(C)`）。

---

<a id="ans-sec-4"></a>
### Section 4 解答｜[⬆️ 返回題目](#q-sec-4)｜[🗺️ 返回架構圖](#tree-diagram)

- **Q4.1**：**`(A)`**
  - **詳解**（皆經 Python 模擬驗算）：
    - **SRTF**：`A(0-1, 剩8)` → `t=1 B(5<8)` 搶奪 → `B(1-3, 剩3)` → `t=3 C(2<3)` 搶奪 → `C(3-5 完成)` → `t=5` 剩 `A(8), B(3), D(6)` 選 `B(5-8 完成)` → 選 `D(8-14 完成)` → 選 `A(14-22 完成)`。
      - `WT`: `A=22-0-9=13`, `B=8-1-5=2`, `C=5-3-2=0`, `D=14-4-6=4` → **`AWT = 19/4 = 4.75`**。
      - `TT`: `A=22, B=7, C=2, D=10` → **`ATT = 41/4 = 10.25`**（驗算 `10.25 - 4.75 = 5.5 = (9+5+2+6)/4` ✅）。
    - **RR（`TQ=3`, 新到達優先）**：
      - `t=0`：`A(0-3)`（`t=1 B`、`t=3 C` 到先入列，再放 `A` 剩6）→ `[B, C, A]`
      - `t=3`：`B(3-6)`（`t=4 D` 到先入列，再放 `B` 剩2）→ `[C, A, D, B]`
      - `t=6`：`C(6-8 完成)` → `[A, D, B]`
      - `t=8`：`A(8-11)`（剩3放尾端）→ `[D, B, A]`
      - `t=11`：`D(11-14)`（剩3放尾端）→ `[B, A, D]`
      - `t=14`：`B(14-16 完成)` → `[A, D]`
      - `t=16`：`A(16-19 完成)` → `D(19-22 完成)`。
      - `WT`: `A=19-0-9=10`、`B=16-1-5=10`、`C=8-3-2=3`、`D=22-4-6=12` → **`AWT = (10+10+3+12)/4 = 35/4 = 8.75`**、`TT = {A:19, B:15, C:5, D:18}` → **`ATT = 57/4 = 14.25`**（驗算 `14.25 - 8.75 = 5.5` ✅）。
  - **干擾項解析**：`(B)` 的 `(7.00, 12.50)` 其實是**非搶奪式 SJF** 的結果（陷阱對應 `NB-CS-ERR-094`）；`(C)` 的 `(9.50, 15.00)` 是採用「被搶奪者優先入列」的 RR 慣例（陷阱對應 `NB-CS-ERR-098`）。

- **Q4.2**：**`(B)`**
  - **詳解**（RTA 逐輪計算，經 Python 驗證）：
    - **任務集 X**：$U = \frac{2}{5} + \frac{2}{8} + \frac{3}{15} = 0.40 + 0.25 + 0.20 = \mathbf{0.85 > 0.7798}$。
      - `T1`：$R_1 = 2 \le 5$ ✅
      - `T2`：$R_2^{(0)} = 2 \to 2 + \lceil 2/5 \rceil(2) = 4 \to 2 + \lceil 4/5 \rceil(2) = 4 \le 8$ ✅
      - `T3`：$R_3^{(0)} = 3 \to 3 + \lceil 3/5 \rceil(2) + \lceil 3/8 \rceil(2) = 7 \to 3 + 2(2) + 1(2) = 9 \to 3 + 2(2) + 2(2) = 11 \to 3 + 3(2) + 2(2) = 13 \to 3 + 3(2) + 2(2) = \mathbf{13} \le 15$ ✅ → **X 可排程！**
    - **任務集 Y**：$U = \frac{10}{25} + \frac{10}{35} + \frac{12}{60} = 0.40 + 0.2857 + 0.20 = \mathbf{0.8857 > 0.7798}$。
      - `T1`：$R_1 = 10 \le 25$ ✅；`T2`：$R_2 = 10 + 10 = 20 \le 35$ ✅；
      - `T3`：$R_3^{(0)} = 12 \to 12 + 10 + 10 = 32 \to 12 + \lceil 32/25 \rceil(10) + \lceil 32/35 \rceil(10) = 42 \to 12 + 2(10) + 2(10) = 52 \to 12 + 3(10) + 2(10) = \mathbf{62 > 60}$ ❌ → **Y 不可排程！**
  - **干擾項解析**：`(A)` 與 `(D)` 分別錯把 Liu-Layland 充分條件誤當成「必要條件」與「只要 $\le 100\%$ 即可」——這正是 `114 Q20` 延伸的最強考點。

- **Q4.3**：**`(C)`**
  - **詳解**：`MLFQ` 的核心特徵就是允許行程**動態在多條佇列間升降移動**（`107 Q30(C)`）——CPU-bound 降級、久候者透過 Aging 升級，絕非終生固定。
  - **干擾項解析**：`(A)`、`(B)`、`(D)` 皆完全正確；`(C)` 語氣強調「公平性」以誘騙誤判。

---

<a id="ans-sec-5"></a>
### Section 5 解答｜[⬆️ 返回題目](#q-sec-5)｜[🗺️ 返回架構圖](#tree-diagram)

- **Q5.1**：**`(C)`**
  - **詳解**：追蹤交錯序列即可推翻互斥：
    1. `P0` 執行 `turn = 1`；
    2. `P1` 執行 `turn = 0`（目前 `turn == 0`）；
    3. `P1` 執行 `flag[1] = true`；
    4. `P1` 檢查 `while (flag[0] && turn == 0)` → 因 `P0` **尚未設定 `flag[0] = true`**（仍為 `false`），`P1` **直接進入 CS**！
    5. `P0` 接著執行 `flag[0] = true`；
    6. `P0` 檢查 `while (flag[1] && turn == 1)` → 因目前 `turn == 0`（`turn == 1` 為 `false`），**`P0` 也直接進入 CS！**
    故兩者同時進入 CS，**違反 Mutual Exclusion**。
  - **干擾項解析**：`(A)` 看似只是兩條獨立賦值語句順序交換，實則破壞了「先舉手表明意願，再禮讓」的邏輯不變量！

- **Q5.2**：**`(B)`**
  - **詳解**：拿掉 `while (choosing[j]);` 後，可能出現：編號較小的 `P1` 讀取 `max=0` 後被搶奪（尚未寫入 `number[1]=1`）；接著 `P2` 讀 `max=0`、寫 `number[2]=1`、看 `number[1]==0` 而**直接進入 CS**；隨後 `P1` 恢復執行寫入 `number[1]=1`，檢查 `(1, 2) < (1, 1)` 為 **false**，於是 **`P1` 也衝進 CS**，破壞 Mutual Exclusion！
  - **干擾項解析**：`(A)` 忽略了多行程讀取與寫入 `number[j]` 之間並非原子操作；`(C)` 低估了破壞的安全性質。

- **Q5.3**：**`(D)`**
  - **詳解**：若改成 `flag[i]=true; turn=i; while(flag[j] && turn==j);`，考慮以下交錯序列即可直接推翻互斥：(1) `P0: flag[0]=true` → (2) `P0: turn=0` → (3) `P0` 檢查 `flag[1]` (false) **直接進入 CS** → (4) `P1: flag[1]=true` → (5) `P1: turn=1` → (6) `P1` 檢查 `while(flag[0] && turn==0)` → 因 **`turn` 剛被 `P1` 自己覆蓋成 `1`**（`turn==0` 為 false！），**`P1` 也直接闖進 CS！** 兩人同時在 CS 內，嚴重違反 Mutual Exclusion！（對應 `NB-CS-ERR-135`。）
  - **干擾項解析**：`(D)` 故意讓學生以為只看一次同時進入交錯就不會出事，必須考慮「`P0` 已先進入，`P1` 再將 `turn` 改寫為自己編號」的致命交錯！

---

<a id="ans-sec-6"></a>
### Section 6 解答｜[⬆️ 返回題目](#q-sec-6)｜[🗺️ 返回架構圖](#tree-diagram)

- **Q6.1**：**`(B)`**
  - **詳解**（皆經 Python 窮舉全部安全序列驗證）：
    - 初始 `Need`：`P0(2,1,2)`、`P1(1,1,2)`、`P2(2,2,1)`、`P3(1,2,2)`；`Available = (2,1,2)`。
    - **請求 X：`P2 (1,1,0)`**：`(1,1,0) <= Need_2(2,2,1)` ✅ 且 `<= Available(2,1,2)` ✅。暫時配置後 `Available' = (1,0,2)`；檢查所有 `Need'`：`P0(2,1,2)`、`P1(1,1,2)`、`P2(1,1,1)`、`P3(1,2,2)`，由於資源 `B` 全都至少需要 `1` 而 `Available'.B = 0`，**無人可行 → Unsafe State，拒絕 X！**
    - **請求 Y：`P2 (1,0,0)`**：`(1,0,0) <= Need_2(2,2,1)` ✅ 且 `<= Available(2,1,2)` ✅。暫時配置後 `Available' = (1,1,2)`、`Alloc_2' = (1,1,2)`、`Need_2' = (1,2,1)`。
      - 第一步誰可行？`P0(2,1,2)` ❌（A 不足）、**`P1(1,1,2)` ✅**、`P2(1,2,1)` ❌（B 不足）、`P3(1,2,2)` ❌（B 不足）。**唯一能先跑的是 `P1`！**
      - 完成 `P1` → `Work = (1,1,2)+(2,0,1) = (3,1,3)` → 下一步僅 `P0(2,1,2)` 可行 → 完成 `P0` → `Work = (4,2,3)` → 接著 `P2`、`P3` 任意順序皆可。
      - 故安全序列**僅有 `⟨P1, P0, P2, P3⟩` 與 `⟨P1, P0, P3, P2⟩`**！
  - **干擾項解析**：`(A)` 錯在 `X` 其實有通過 Step 1 & 2（考驗不可跳過 Step 4 Safety Check！）；`(C)` 錯在 `P2` 無法放第一位；`(D)` 誤殺安全的請求 `Y`。

- **Q6.2**：**`(1) 13 個；(2) x_max = 6`**
  - **詳解**：
    1. $m_{\min} = 4 \times (4 - 1) + 1 = 4 \times 3 + 1 = \mathbf{13}$。（若只有 12 個，4 行程各持 3 個即全面死結。）
    2. 代入異質需求條件 $\sum (Max_i - 1) < m$：$(4-1) + (5-1) + (5-1) + (x-1) < 17 \implies 3 + 4 + 4 + x - 1 < 17 \implies 10 + x < 17 \implies x < 7$。故正整數最大值 **$x_{\max} = \mathbf{6}$**。（驗算：$x=6$ 時 $3+4+4+5 = 16 < 17$ ✅；$x=7$ 時 $3+4+4+6 = 17$ 不小於 $17$，各持 `3,4,4,6` 會卡死 ❌。）

- **Q6.3**：**`(A)(D)(E)`**
  - **詳解**：`(A)` 正確（`106 Q24(C)`、`NB-CS-ERR-121, 122`）；`(D)` 正確（Resource Ordering 反證法）；`(E)` 正確（`113 Q7`、`107 Q9(D)`）。
  - **干擾項解析**：`(B)` 錯（`NB-CS-ERR-119`：多實例仍可能死結，只是有環非必然死結）；`(C)` 錯（`106 Q24(D)`：Unsafe ≠ 已經死結）。

---

<a id="ans-sec-7"></a>
### Section 7 解答｜[⬆️ 返回題目](#q-sec-7)｜[🗺️ 返回架構圖](#tree-diagram)

- **Q7.1**：**`(A)`**
  - **詳解**（經 Python 逐策略模擬驗證）：初始 `[50, 130, 80, 110, 60]`，請求 `90, 40, 105, 55`：
    - **First Fit**：`90→b1` `[50,40,80,110,60]` → `40→b0` `[10,40,80,110,60]` → `105→b3` `[10,40,80,5,60]` → `55→b2` **`[10,40,25,5,60]`**。
    - **Next Fit**（指標從 `b0`）：`90→b1(留b1)` `[50,40,80,110,60]` → `40→b1(留b1)` `[50,0,80,110,60]` → `105→b3(留b3)` `[50,0,80,5,60]` → `55→b4(留b4)` **`[50,0,80,5,5]`**。
    - **Best Fit**：`90→b3` `[50,130,80,20,60]` → `40→b0` `[10,130,80,20,60]` → `105→b1` `[10,25,80,20,60]` → `55→b4` **`[10,25,80,20,5]`**。
    - **Worst Fit**：`90→b1` `[50,40,80,110,60]` → `40→b3` `[50,40,80,70,60]` → `105→FAIL`（最大僅 `80K`，總剩餘 `300K`！）→ 跳過繼續 `55→b2` **`[50,40,25,70,60]`**。
  - **干擾項解析**：`(B)` 忘記 `Next Fit` 在 `b1` 配置完 `90K` 剩 `40K` 後不會回頭掃 `b0`（`NB-CS-ERR-142`）；`(C)` 與 `(D)` 混淆了 Best Fit 與 Worst Fit 在保留最大區塊上的反直覺結果！

- **Q7.2**：**`(C)`**
  - **詳解**：搬移執行中行程必須能在執行期重新計算實體位址，因此 Compaction 強制要求 **Execution-Time Dynamic Binding**，且僅針對**外部碎裂**有效（`106 Q25(C)`）。
  - **干擾項解析**：`(A)` 錯（Compile-Time 綁定的是絕對實體位址，搬移會崩潰）；`(B)` 錯（Compaction 無法解決內部碎裂）；`(D)` 錯（總空間夠但不連續是**外部碎裂**）。

- **Q7.3**：**`(1) 23K；(2) 可行（配置 128K，四區合計總內部碎裂 51K >= 20K），但因無剩餘分割區且皆為內部碎裂，無法配置 20K 行程`**
  - **詳解**：
    1. 最佳匹配配置：`14K → 16K`（內部碎裂 `2K`）；`25K → 32K`（內部碎裂 `7K`）；`50K → 64K`（內部碎裂 `14K`）。合計內部碎裂為 $2 + 7 + 14 = \mathbf{23\text{K}}$。
    2. 剩餘唯一的空閒分割區為 `128K`，故 `100K` 可成功放入（再產生 **`28K`** 內部碎裂，四區合計總內部碎裂為 $23 + 28 = \mathbf{51\text{K}}$）。
    3. 此時所有「未配置給行程的浪費空間」雖然加總高達 `51K >= 20K`（前 3 區 `23K` + 第 4 區 `28K`），但這些空間皆鎖死在各已配置分割區內部，無法再給 `20K` 行程使用——本質上屬於**內部碎裂（Internal Fragmentation）**（`107 Q10`），而非連續配置下的外部碎裂，且 Compaction 亦無法救回！

---

<a id="ans-sec-8"></a>
### Section 8 解答｜[⬆️ 返回題目](#q-sec-8)｜[🗺️ 返回架構圖](#tree-diagram)

- **Q8.1**：**`(A)`**
  - **詳解**：
    - `Page Size = 4 KB = 2^{12}` B → `Offset = 12 bits`、`VPN = 38 - 12 = 26 bits`。
    - 單一分頁表頁可存筆數：$\frac{4096}{8} = 512 = 2^9$ 筆 → **每層最多使用 `9 bits` 索引**。
    - 層數：$L = \lceil 26 / 9 \rceil = \mathbf{3}$ 層（由頂至底拆為 `8 + 9 + 9 = 26 bits`）。
    - 頂層（Top-level）使用 `8 bits` → $2^8 = \mathbf{256}$ 筆，佔 $256 \times 8 = \mathbf{2048\text{ B}}$。
    - `EMAT` $= 0.95 \times (5 + 100) + 0.05 \times (5 + (3 + 1) \times 100) = 99.75 + 0.05 \times 405 = 99.75 + 20.25 = \mathbf{120\text{ ns}}$。
  - **干擾項解析**：`(B)` 是誤把 `38` 當作 `VPN` 去算或忘減 `12`；`(C)` 是 TLB Miss 漏加最後 1 次資料存取（只算 `3*100` 得 `115 ns`！經典陷阱）；`(D)` 是把單層 `L=1` 代入。

- **Q8.2**：**`(0,430)→649`；`(1,14)→Trap`；`(2,99)→189`；`(3,581)→Trap`**
  - **詳解**：
    - `(0, 430)`：$430 < 600$ 合法 → `219 + 430 = 649`。
    - `(1, 14)`：$14 \not< 14$（偏移必須**嚴格小於** `Limit`！）→ **Trap（越界錯誤）**。
    - `(2, 99)`：$99 < 100$ 合法 → `90 + 99 = 189`。
    - `(3, 581)`：$581 \not< 580$ → **Trap（越界錯誤）**。
    - **差異比較**：`Segmentation` 是從**使用者／程式設計師（人）**的邏輯觀點切分可變長度段，產生**外部碎裂**；`Paging` 是從**系統／硬體**管理觀點切分固定長度頁，產生**內部碎裂**（`NB-CS-ERR-142, 144`）。

- **Q8.3**：**`(D)`**
  - **詳解**：(1) 將邏輯位址轉換為實體位址的硬體元件是 CPU 內的 **MMU**，並非實體記憶體本身（`106 Q25(D)`）；(2) `Paging` 屬於**系統／硬體觀點**且產生**內部碎裂**（非程式設計師觀點與外部碎裂，`NB-CS-ERR-142, 144`）。
  - **干擾項解析**：`(A)` 對應 `106 Q25(E)`；`(B)` 中 `2 GB = 2^{31}` B、`8 KB = 2^{13}` B，故 Frames $= 2^{18}$、Pages $= 2^{32-13} = 2^{19}$；`(C)` 為標準 TLB Context Switch 考點。

---

<a id="ans-sec-9"></a>
### Section 9 解答｜[⬆️ 返回題目](#q-sec-9)｜[🗺️ 返回架構圖](#tree-diagram)

- **Q9.1**：**`(A)`**
  - **詳解**（皆經 Python 模擬驗算，參考字串 `6, 3, 9, 1, 3, 6, 2, 9, 3, 1, 2, 6`）：
    - **FIFO (3F)**：`6(F) 3(F) 9(F) 1(F,ev6) 3(H) 6(F,ev3) 2(F,ev9) 9(F,ev1) 3(F,ev6) 1(F,ev2) 2(F,ev9) 6(F,ev3)` → **`PF=11, Rep=8`**。
    - **FIFO (4F)**：`6(F) 3(F) 9(F) 1(F) 3(H) 6(H) 2(F,ev6) 9(H) 3(H) 1(H) 2(H) 6(F,ev3)` → **`PF=6, Rep=2`**。（此字串無異常。）
    - **OPT (3F)**：`6(F) 3(F) 9(F) 1(F,ev9) 3(H) 6(H) 2(F,ev6) 9(F,ev2) 3(H) 1(H) 2(F,ev3) 6(F,ev1)` → **`PF=8, Rep=5`**（第 11 步未來僅剩 `6`，`3,1,9` 皆不用，FIFO 踢最早進的 `3`；第 12 步未來空，踢 `1`）。
    - **LRU (3F)**：`6(F)[6] 3(F)[6,3] 9(F)[6,3,9] 1(F)[3,9,1] 3(H)[9,1,3] 6(F)[1,3,6] 2(F)[3,6,2] 9(F)[6,2,9] 3(F)[2,9,3] 1(F)[9,3,1] 2(F)[3,1,2] 6(F)[1,2,6]` → **`PF=11, Rep=8`**（註：若漏掉第 5 步 `3` Hit 時把 `3` 移至 MRU 頂端，就會錯算成不同軌跡！）。
  - **干擾項解析**：`(B)` 盲猜 FIFO 必出現 Belady's Anomaly；`(D)` 把 `Page Fault` 與 `Page Replacement` 混為一談（忘記扣掉冷啟動空 Frame 載入）。

- **Q9.2**：**`(1) 3 Frames = 6 PF；4 Frames = 7 PF；(2) 否證「LRU 近似法則不會發生 Belady's Anomaly」；(3) (0,0) → (0,1) → (1,0) → (1,1)，此例會換出第一個掃到的 (0,1) 頁`**
  - **詳解**（Python 驗算參考字串 `5, 1, 3, 1, 4, 1, 5, 1, 2, 5, 1, 2, 1`，載入與 Hit 時 `RB=1`）：
    - **3 Frames（`PF=6, Rep=3`）**：
      - 1–3：`5(1), 1(1), 3(1)`（3 PF，hand=0）；4 `1` Hit。
      - 5 `4`：hand=0 見 `5(1)→0`, `1(1)→0`, `3(1)→0` 繞一圈回 0 → **換出 `5`** → `[(4,1),(1,0),(3,0)]`（PF#4, hand=1）。
      - 6 `1`：Hit → `1(1)`。
      - 7 `5`：hand=1 見 `1(1)→0`, `3(0)` → **換出 `3`** → `[(4,1),(1,0),(5,1)]`（PF#5, hand=0）。
      - 8 `1`：Hit → `1(1)`。
      - 9 `2`：hand=0 繞圈清零 → **換出 `4`** → `[(2,1),(1,0),(5,0)]`（PF#6, hand=1）。
      - 10 `5` Hit、11 `1` Hit、12 `2` Hit、13 `1` Hit → 總計 **`PF = 6`**。
    - **4 Frames（`PF=7, Rep=3`）**：
      - 1–3：`5(1), 1(1), 3(1)`（3 PF）；4 `1` Hit；5 `4`（PF#4，填滿 `[(5,1),(1,1),(3,1),(4,1)]`，hand=0）；6 `1` Hit、7 `5` Hit、8 `1` Hit。
      - 9 `2`：繞圈清零 → **換出 `5`** → `[(2,1),(1,0),(3,0),(4,0)]`（PF#5, hand=1）。
      - 10 `5`：hand=1 見 `1(0)` → **換出 `1`** → `[(2,1),(5,1),(3,0),(4,0)]`（PF#6, hand=2）。
      - 11 `1`：hand=2 見 `3(0)` → **換出 `3`** → `[(2,1),(5,1),(1,1),(4,0)]`（PF#7, hand=3）。
      - 12 `2` Hit、13 `1` Hit → 總計 **`PF = 7`**！
    - **(2)** 直接否證了 `NB-CS-ERR-153`（原筆記誤稱「LRU 近似法則不會有 Belady's Anomaly」）：只要不是 Stack Algorithm（如 Second Chance / Clock、Enhanced Second Chance），增加 Frame 數仍可能使 PF 上升。
    - **(3)** Enhanced Second Chance 優先換出順序：`(0,0) → (0,1) → (1,0) → (1,1)`。本例無 `(0,0)`，故次佳為 `(0,1)`（`P2` 與 `P4`，依指標目前位置先遇到者換出）。

- **Q9.3**：**`p <= 2.5 × 10^{-6}`（約每 40 萬次存取至多容許 1 次 Page Fault）；PFF 低於下限時應「減少／回收 Frame」**
  - **詳解**：
    - 單位統一：`ma = 200 ns`，`PFPT = 8 ms = 8,000,000 ns`，要求 $\text{EMAT} \le 200 \times 1.10 = 220\text{ ns}$。
    - 代入公式：$(1 - p) \times 200 + p \times 8{,}000{,}000 \le 220 \implies p \times (8{,}000{,}000 - 200) \le 20$。
    - $p \le \frac{20}{7{,}999{,}800} \approx \mathbf{2.50006 \times 10^{-6}}$，倒數約 $399{,}990$ 次（即**約每 40 萬次記憶體存取至多容許 1 次 Page Fault**！）。
    - **PFF 門檻方向**（`NB-CS-ERR-154`）：缺失率**低於下限**代表目前 Frame 配置過度寬裕、浪費實體記憶體，故 OS 應**收回／減少 Frame**，讓給其他缺頁率高於上限的行程使用。

---

## 📊 本章練習題統計

| 難度 | 題數 | 分布明細 |
|:-----|:----:|:---------|
| Easy | 0 | — |
| Medium | 14 | Q1.1, Q1.2, Q2.1, Q2.2, Q3.3, Q4.3, Q5.1, Q5.3, Q6.2, Q7.2, Q7.3, Q8.2, Q8.3, Q9.3 |
| Hard | 13 | Q1.3, Q2.3, Q3.1, Q3.2, Q4.1, Q4.2, Q5.2, Q6.1, Q6.3, Q7.1, Q8.1, Q9.1, Q9.2 |
| **合計** | **27** | **每節 3 題（Section 1–9，共 9 節）** |

> [!TIP]
> 讀完本章後建議搭配以下複習流程：
> 1. 使用 **Mock Exam Generator** 針對台聯大 A4 實戰風格出一份 OS 專項模擬考（特別加強 `fork()`、`RR`、`Banker's`、`RMS`、`Belady's Anomaly`）。
> 2. 使用 **Question Sweeper** 逐節掃題，優先重刷標記為 `[Hard]` 的 13 題與 `NB-CS-ERR` 紅燈勘誤條目。
> 3. 完成後返回 [Learning_Status.md](./../../Test_Bank/Exam_paper/Transfer/計算機概論/Learning_Status.md) 更新 Chapter 3 熟練度狀態。
