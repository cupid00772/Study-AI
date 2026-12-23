# Chapter 6: Memory-Management Strategies (主記憶體管理策略)

> 📚 **課程名稱**：作業系統 (Operating Systems)  
> 📖 **對應章節**：Silberschatz Chapter 8 / Lecture Chapter 6 Memory-Management Strategies  
> 👨‍🏫 **授課教師**：陳以錚 教授 (NCU IM)  
> 📄 **參考講義**：[OS-ch06.ppt](./../../Reference/NCU_Classes/作業系統/OS-ch06.ppt)（全 58 頁 / Slide 1 ~ 58）  
> 🔖 **先修觀念**：[Chapter 2 行程概念與 IPC](./Chapter_2_教材.md)、[Chapter 3 CPU 排程演算法](./Chapter_3_教材.md)、二進位位址計算與邏輯運算

---

## 🗺️ 知識架構總覽 (Tree Diagram)

```mermaid
flowchart LR
    Root(["Chapter 6: Memory-Management Strategies"])

    Root --> Sec1["1. 背景與位址綁定<br>(Address Binding & MMU)<br>📄 Slide 3 ~ 16"]
    Sec1 --> Sub1_1["位址綁定三階段<br>(Compile / Load / Execution)"]
    Sec1 --> Sub1_2["邏輯位址 vs 實體位址<br>(Logical vs Physical & MMU)"]
    Sec1 --> Sub1_3["動態載入與動態連結<br>(Dynamic Loading & Shared Libraries)"]

    Root --> Sec2["2. 連續記憶體配置與碎裂<br>(Contiguous Allocation & Fragmentation)<br>📄 Slide 17 ~ 23"]
    Sec2 --> Sub2_1["動態分割配置演算法<br>(First-fit / Best-fit / Worst-fit)"]
    Sec2 --> Sub2_2["內部碎裂 vs 外部碎裂<br>(Internal vs External Fragmentation)"]
    Sec2 --> Sub2_3["壓實技術<br>(Compaction 限制與開銷)"]

    Root --> Sec3["3. 分段機制<br>(Segmentation Architecture)<br>📄 Slide 24 ~ 30"]
    Sec3 --> Sub3_1["使用者導向檢視<br>(User View & Segment Table)"]
    Sec3 --> Sub3_2["分段硬體位址轉換<br>(Base + Offset & Limit 檢查)"]
    Sec3 --> Sub3_3["分段保護與共享<br>(Protection Bits & Code Sharing)"]

    Root --> Sec4["4. 基本分頁機制與 TLB<br>(Paging Architecture & Hardware Support)<br>📄 Slide 31 ~ 47"]
    Sec4 --> Sub4_1["分頁基礎模型<br>(Page vs Frame & Page Table)"]
    Sec4 --> Sub4_2["位址切割與位元計算<br>(Page Number p + Page Offset d)"]
    Sec4 --> Sub4_3["TLB 快取與有效存取時間<br>(TLB Hit Ratio & EAT 公式)"]

    Root --> Sec5["5. 分頁表結構設計<br>(Page Table Structures)<br>📄 Slide 48 ~ 58"]
    Sec5 --> Sub5_1["階層式分頁表<br>(Hierarchical / Two-Level Paging)"]
    Sec5 --> Sub5_2["雜湊分頁表<br>(Hashed Page Tables & Clustered Tables)"]
    Sec5 --> Sub5_3["倒置分頁表<br>(Inverted Page Tables & PID 查表)"]

    click Sec1 href "#sec-1" "👉 點擊前往 1. 背景與位址綁定"
    click Sec2 href "#sec-2" "👉 點擊前往 2. 連續記憶體配置與碎裂"
    click Sec3 href "#sec-3" "👉 點擊前往 3. 分段機制"
    click Sec4 href "#sec-4" "👉 點擊前往 4. 基本分頁機制與 TLB"
    click Sec5 href "#sec-5" "👉 點擊前往 5. 分頁表結構設計"
```

<a id="tree-diagram"></a>

### 🎯 本章學習進度檢核 (完成後打勾，建立成就反饋)

- [ ] [1. 背景與位址綁定 (Address Binding, MMU, Dynamic Linking) 📄 (Slide 3 ~ 16)](#sec-1)
- [ ] [2. 連續記憶體配置與碎裂 (First/Best/Worst Fit, Internal vs External Fragmentation) 📄 (Slide 17 ~ 23)](#sec-2)
- [ ] [3. 分段機制 (Segmentation, Segment Table, Base/Limit) 📄 (Slide 24 ~ 30)](#sec-3)
- [ ] [4. 基本分頁機制與 TLB (Paging, Page/Frame, TLB & EAT Calculation) 📄 (Slide 31 ~ 47)](#sec-4)
- [ ] [5. 分頁表結構設計 (Hierarchical Paging, Hashed Page Table, Inverted Page Table) 📄 (Slide 48 ~ 58)](#sec-5)

---

## 📖 知識點教材

<a id="sec-1"></a>

### 1. 背景與位址綁定 (Address Binding & Memory Management Unit) 📄 [Slide 3 ~ 16]

> 📍 **講義對應範圍**：[OS-ch06.ppt](./../../Reference/NCU_Classes/作業系統/OS-ch06.ppt) Slide 3 ~ 16

#### 📌 核心概念

CPU 只能直接存取兩處儲存單元：**CPU 暫存器（Registers）** 與 **主記憶體（Main Memory）**。任何程式指令欲被執行，皆必須從磁碟（Secondary Storage）載入主記憶體並被包裝為行程（Process）。
為了讓編譯器與程式設計師無須預先知道程式未來將被載入實體記憶體的哪個絕對位置，現代作業系統引進了**位址綁定（Address Binding）**與**邏輯位址空間（Logical Address Space）**。

#### 📐 關鍵公式 / 定理

1. **位址綁定發生的三個時間點 (Binding Stages)**：
   - **編譯時期 (Compile Time)**：若編譯時已確切知道行程在記憶體中的存放位址，則直接生成**絕對代碼（Absolute Code）**。若起始位址改變，程式必須重新編譯（如早期的 MS-DOS `.COM` 檔）。
   - **載入時期 (Load Time)**：若編譯時未知存放位置，編譯器生成**可重定位代碼（Relocatable Code）**。最終位址在載入器（Loader）將程式載入記憶體時綁定。若起始位址移動，只需重新載入。
   - **執行時期 (Execution / Run Time)**：若行程在執行過程中允許在記憶體區段間動態移動（如 Swapping 或 Paging），位址綁定必須延遲到 CPU 真正發出記憶體存取指令時動態完成。**這必須仰賴硬體支援（MMU）**！

2. **記憶體管理單元 (MMU, Memory Management Unit)**：
   硬體裝置負責在執行時期將 CPU 發出的**邏輯位址（Logical Address / Virtual Address）**映射至記憶體匯流排上的**實體位址（Physical Address）**：
   $$\text{Physical Address} = \text{Logical Address} + \text{Relocation Register (Base Register)}$$

#### 💡 重要觀念提醒

| 比較維度 | 編譯時期 (Compile Time) | 載入時期 (Load Time) | 執行時期 (Execution Time) |
| :--- | :--- | :--- | :--- |
| **生成代碼型態** | 絕對位址代碼 (Absolute Code) | 可重定位代碼 (Relocatable) | 邏輯/虛擬位址 (Logical / Virtual) |
| **硬體需求** | 無特殊要求 | 無特殊要求 | **必須有 MMU（重定位暫存器）** |
| **執行中能否搬移** | ❌ 否（必須重編譯） | ❌ 否（必須重新載入） | **✅ 是（現代作業系統標準運作方式）** |

- **動態載入 (Dynamic Loading)**：副程式（Routine）只有在被呼叫（Invoked）時才載入記憶體。未使用到的錯誤處理程序絕不預先佔用記憶體，大幅節省空間。
- **動態連結 (Dynamic Linking / Shared Libraries)**：連結作業延遲至執行時期。多個行程共用同一份系統函式庫常式（Stub / DLL / `.so`），節省實體記憶體空間。

#### 📊 範例

**【題目】** 某系統的 MMU 採用重定位暫存器（Relocation Register）。目前重定位暫存器的值設為 `14000`，邊界暫存器（Limit Register）設為 `3000`。
當 CPU 產生邏輯位址 `346` 時，MMU 會如何處理？若 CPU 產生邏輯位址 `3500`，MMU 又會如何處理？

**【逐步解題】**

1. **邏輯位址 `346`**：
   - 邊界檢查：$346 < 3000$（成立，合法位址）。
   - 實體位址轉換：$\text{Physical Address} = 14000 + 346 = 14346$。
   - CPU 順利存取實體位址 `14346`。
2. **邏輯位址 `3500`**：
   - 邊界檢查：$3500 < 3000$（不成立！$3500 \ge 3000$ 超出配置長度）。
   - 硬體判定越界，立即引發 **記憶體保護中斷（Addressing Error / Trap to OS）**，作業系統終止該行程（Segmentation Fault）。

<a id="q-sec-1"></a>

#### ✏️ 練習題

**Q1.** [Medium] 關於位址綁定（Address Binding）的機制，下列何者敘述正確？
(A) 在 Load time 進行位址綁定的系統，若行程在執行中被 Swapped out 再 Swap in，可以自由放進不同實體記憶體基底位址  
(B) Execution time 綁定需要專屬硬體 MMU（Memory Management Unit）支援  
(C) Compile time 生成的可重定位代碼（Relocatable Code）可以在載入時由 Loader 任意分配實體起始位置  
(D) 動態載入（Dynamic Loading）必須仰賴作業系統核心特別提供虛擬記憶體分頁支援才能運作  

**Q2.** [Hard] 某行程之 Limit Register 設為 `0x4000`，Relocation Register 設為 `0x10000`。若該行程執行指令試圖寫入邏輯位址 `0x4000`，系統之反應為何？
(A) 成功寫入實體位址 `0x14000`  
(B) 成功寫入實體位址 `0x13FFF`  
(C) 產生 Trap 中斷，判定為非法位址存取（Addressing Error）  
(D) MMU 自動將 Relocation Register 擴充為 `0x14000`  

👉 [查看本節練習題答案與詳細解析](#ans-sec-1)

---

<a id="sec-2"></a>

### 2. 連續記憶體配置與碎裂 (Contiguous Allocation & Fragmentation) 📄 [Slide 17 ~ 23]

> 📍 **講義對應範圍**：[OS-ch06.ppt](./../../Reference/NCU_Classes/作業系統/OS-ch06.ppt) Slide 17 ~ 23

#### 📌 核心概念

在連續記憶體配置（Contiguous Memory Allocation）中，每個行程必須被載入一段**單一、連續**的記憶體空間。系統常將可用記憶體塊稱為**孔洞（Hole）**。當行程終止時釋放空間，相鄰孔洞會被合併（Merge）。
如何從大小不一的空閒區塊中挑選最適合的區塊分配給新行程，是經典的動態儲存配置問題（Dynamic Storage-Allocation Problem）。

#### 📐 關鍵公式 / 定理

1. **三種動態配置演算法 (Placement Strategies)**：
   - **First-fit（首次符合）**：由記憶體前端開始掃描，配置**第一個夠大**的孔洞。速度最快。
   - **Best-fit（最佳符合）**：掃描整個可用清單，配置**滿足大小且剩餘空間最小**的孔洞。產生最小的剩餘碎屑。
   - **Worst-fit（最差符合）**：配置**當前最大**的可用孔洞。其哲學是讓切剩的區塊仍足夠大以容納後續小行程，但實務上效能與記憶體利用率最差。
   - *效能驗證*：模擬結果顯示 First-fit 在速度與儲存利用率上均優於或等於 Best-fit，兩者均遠優於 Worst-fit。

2. **碎裂問題 (Fragmentation)**：
   - **外部碎裂 (External Fragmentation)**：記憶體總剩餘空間足夠滿足新行程請求，但這些空間是**分散破碎**的，無法組成單一連續大區塊。
   - **內部碎裂 (Internal Fragmentation)**：分配給行程的記憶體單元大於行程實際所需大小，該區塊內部未被使用的剩餘空間無法給其他行程使用。
   - **50% 規則 (Fifty-Percent Rule)**：統計證明，若採用 First-fit 分配 $N$ 個可用區塊，平均會有約 $0.5N$ 個區塊因外部碎裂而損失，即系統中大約有 $\frac{1}{3}$ 的記憶體無法被有效使用！

3. **解決外部碎裂方法**：
   - **壓實技術 (Compaction)**：將記憶體中的所有行程搬移重整，讓所有空閒空間結合成一大塊連續孔洞。**前提：位址綁定必須為 Execution-time dynamic binding**。磁碟/記憶體搬移 I/O 開銷極高。
   - **非連續配置 (Non-contiguous Allocation)**：引進**分頁（Paging）**與**分段（Segmentation）**，徹底消除外部碎裂！

#### 💡 重要觀念提醒

| 比較項目 | 外部碎裂 (External Fragmentation) | 內部碎裂 (Internal Fragmentation) |
| :--- | :--- | :--- |
| **定義** | 總空閒空間充足，但非連續而無法分配 | 分配單位大於需求，多給的區塊閒置浪費 |
| **發生場合** | 連續記憶體配置、純分段（Segmentation） | 固定分割（Fixed Partition）、分頁（Paging 最後一頁） |
| **解決方案** | 記憶體壓實（Compaction）、改採分頁機制 | 縮小分頁大小（Page Size），但會增加分頁表大小 |

#### 📊 範例

**【題目】** 記憶體目前依序有四個空閒孔洞（Holes）：`100 KB`、`500 KB`、`200 KB`、`300 KB`。
若有三個行程依序抵達，需求大小分別為：$P_1 = 212\text{ KB}$, $P_2 = 417\text{ KB}$, $P_3 = 112\text{ KB}$。
請分別繪出並計算 First-fit 與 Best-fit 的分配結果。

**【逐步解題】**

1. **First-fit 分配流程**：
   - $P_1 (212\text{ KB})$：檢查 100KB (❌) $\to$ 500KB (✅)，放進 500KB，剩餘孔洞 $500 - 212 = 288\text{ KB}$。
   - $P_2 (417\text{ KB})$：檢查 100KB (❌) $\to$ 288KB (❌) $\to$ 200KB (❌) $\to$ 300KB (❌) $\implies$ **$P_2$ 找不到足夠大孔洞，必須等待（Blocked）！**
   - $P_3 (112\text{ KB})$：放進 288KB 孔洞，剩餘 $176\text{ KB}$。
2. **Best-fit 分配流程**：
   - $P_1 (212\text{ KB})$：候選為 500KB, 300KB。最小符合者為 300KB，放進 300KB，剩餘 $300 - 212 = 88\text{ KB}$。
   - $P_2 (417\text{ KB})$：候選為 500KB。放進 500KB，剩餘 $500 - 417 = 83\text{ KB}$。
   - $P_3 (112\text{ KB})$：候選為 200KB（88KB, 83KB 均不足）。放進 200KB，剩餘 $200 - 112 = 88\text{ KB}$。
   - **結論**：本例中 Best-fit 能成功容納所有行程，而 First-fit 導致 $P_2$ 卡死。

<a id="q-sec-2"></a>

#### ✏️ 練習題

**Q1.** [Medium] 關於記憶體碎裂（Fragmentation）的特性，下列敘述何者正確？
(A) 分頁機制（Paging）完全消除了內部碎裂（Internal Fragmentation）  
(B) 外部碎裂可以透過在編譯時期（Compile-time）使用 Compaction 技術完全解決  
(C) Worst-fit 演算法的策略是每次挑選最小的孔洞，以便留下最大的連續可用區塊  
(D) 純分段機制（Pure Segmentation）不會產生內部碎裂，但會面臨外部碎裂問題  

**Q2.** [Hard] 某系統現有空閒區塊依序為 `150 KB`、`300 KB`、`200 KB`、`400 KB`。若行程依序請求 $P_1: 180\text{ KB}$、$P_2: 250\text{ KB}$、$P_3: 140\text{ KB}$。若使用 Worst-fit 演算法，哪一個行程將會無法分配到記憶體？
(A) $P_1$  
(B) $P_2$  
(C) $P_3$  
(D) 所有行程皆可順利配置  

👉 [查看本節練習題答案與詳細解析](#ans-sec-2)

---

<a id="sec-3"></a>

### 3. 分段機制 (Segmentation Architecture) 📄 [Slide 24 ~ 30]

> 📍 **講義對應範圍**：[OS-ch06.ppt](./../../Reference/NCU_Classes/作業系統/OS-ch06.ppt) Slide 24 ~ 30

#### 📌 核心概念

分段（Segmentation）是一種**符合程式設計師直覺視角（Programmer's View of Memory）**的記憶體管理方案。程式在邏輯上並不是一整塊連續的二進位陣列，而是由一群不同用途的邏輯模組組成：**主程式（main）、副程式（functions）、堆疊（stack）、堆積（heap）、符號表（symbol table）**等。
每個區段（Segment）具有名稱（或編號）與長度，在實體記憶體中各自分配連續空間，但區段彼此之間無須相鄰。

#### 📐 關鍵公式 / 定理

1. **分段位址格式**：
   邏輯位址由二維結構表示：
   $$\text{Logical Address} = \langle s, d \rangle = \langle \text{Segment Number } s, \text{Offset } d \rangle$$

2. **分段表 (Segment Table) 欄位與硬體檢查機制**：
   分段表每個項目包含：
   - **Base（基底位址）**：該區段在實體記憶體中的起始位址。
   - **Limit（界限值）**：該區段的合法長度。
   - **轉換與合法性檢查流程**：
     $$\text{Check: } d < \text{Limit} \quad \implies \quad \begin{cases} \text{Yes: } \text{Physical Address} = \text{Base} + d \\ \text{No: } \text{Trap: Addressing Error (越界錯誤)} \end{cases}$$

3. **硬體暫存器支援**：
   - **STBR (Segment-Table Base Register)**：指向分段表在實體記憶體中的存放位址。
   - **STLR (Segment-Table Length Register)**：記錄該行程擁有的分段總數。CPU 會先檢查 $s < \text{STLR}$，避免分段編號越界。

#### 💡 重要觀念提醒

- **共享與保護 (Protection & Sharing)**：
  - 由於區段是按照語意邏輯劃分的，設定保護權限極為自然：例如 Code Segment 設為 `Read-Only & Execute`，Data Segment 設為 `Read-Write`。
  - 多個行程可透過各自的分段表項目指向相同的實體 Base，輕鬆實現程式碼共用（如共享編輯器程式碼）。
- **致命缺點**：
  - 區段長度動態且不固定（Variable-length），因此分段機制在配置實體記憶體時採用動態儲存配置（First/Best-fit），**依然會產生外部碎裂（External Fragmentation）**！

#### 📊 範例

**【題目】** 某行程的分段表（Segment Table）如下：

| Segment ($s$) | Base | Limit |
| :---: | :---: | :---: |
| 0 | 219 | 600 |
| 1 | 2300 | 14 |
| 2 | 90 | 100 |
| 3 | 1327 | 580 |
| 4 | 1952 | 96 |

請計算以下邏輯位址對應的實體位址（或說明是否引發 Trap）：
(1) $\langle 0, 430 \rangle$　　(2) $\langle 1, 15 \rangle$　　(3) $\langle 2, 90 \rangle$

**【逐步解題】**

1. **位址 $\langle 0, 430 \rangle$**：
   - 查表 Segment 0：$\text{Limit} = 600, \text{Base} = 219$。
   - 檢查：$d = 430 < 600$（合法）。
   - 實體位址 $= 219 + 430 = 649$。
2. **位址 $\langle 1, 15 \rangle$**：
   - 查表 Segment 1：$\text{Limit} = 14, \text{Base} = 2300$。
   - 檢查：$d = 15 < 14$（不成立！$15 \ge 14$ 超出該段長度）。
   - 系統引發 **Trap: Addressing Error**，終止存取。
3. **位址 $\langle 2, 90 \rangle$**：
   - 查表 Segment 2：$\text{Limit} = 100, \text{Base} = 90$。
   - 檢查：$d = 90 < 100$（合法）。
   - 實體位址 $= 90 + 90 = 180$。

<a id="q-sec-3"></a>

#### ✏️ 練習題

**Q1.** [Medium] 關於分段（Segmentation）與分頁（Paging）的本質差異，下列何者正確？
(A) 分段機制由硬體決定區段大小，分頁機制由程式設計師決定分頁大小  
(B) 分段的邏輯位址空間是一維的，分頁是二維的  
(C) 分段會面臨外部碎裂問題，而純分頁只會面臨內部碎裂問題  
(D) 分段機制因為長度固定，所以位址轉換比分頁機制更快  

**Q2.** [Hard] 某分段系統中，若 Segment 3 的 Base 為 `4000`，Limit 為 `350`。當 CPU 存取邏輯位址 $\langle 3, 350 \rangle$ 時，系統之行為為何？
(A) 順利存取實體位址 `4350`  
(B) 順利存取實體位址 `4349`  
(C) 產生 Trap，因為合法偏移量必須滿足 $0 \le d < \text{Limit}$，故 $d=350$ 越界  
(D) 自動在實體記憶體中分配新區段以擴展 Limit  

👉 [查看本節練習題答案與詳細解析](#ans-sec-3)

---

<a id="sec-4"></a>

### 4. 基本分頁機制與 TLB (Paging Architecture & Hardware Support) 📄 [Slide 31 ~ 47]

> 📍 **講義對應範圍**：[OS-ch06.ppt](./../../Reference/NCU_Classes/作業系統/OS-ch06.ppt) Slide 31 ~ 47

#### 📌 核心概念

分頁（Paging）是現代作業系統最核心的記憶體管理技術。它將**實體記憶體（Physical Memory）切割成固定大小的區塊，稱為分框（Frames）**；將**邏輯記憶體（Logical Memory）切割成同樣大小的區塊，稱為分頁（Pages）**。
分頁的最大優勢在於：**行程的邏輯頁可以被分散存放在實體記憶體中任意不連續的框內**，從而徹底消除了外部碎裂！

#### 📐 關鍵公式 / 定理

1. **位址結構與位元切割**：
   若邏輯位址空間大小為 $2^m$ 位元組，分頁大小為 $2^n$ 位元組：
   - **Page Offset（頁內偏移量 $d$）**：佔用低位 $n$ 個 bits（與 Frame Offset 完全相同）。
   - **Page Number（分頁編號 $p$）**：佔用高位 $m - n$ 個 bits。
   - 實體位址轉換：透過分頁表將頁號 $p$ 查得框號 $f$，實體位址即為 $\langle f, d \rangle$。
   $$\text{Physical Address} = (f \times 2^n) + d$$

2. **轉換後備緩衝區 (TLB, Translation Lookaside Buffer)**：
   分頁表存放在主記憶體中（由 PTBR, Page-Table Base Register 指向）。若每次存取資料都要先查一次分頁表、再存取目標資料，**記憶體存取時間將會加倍（2 次存取）**！
   因此硬體引入極高速之**關聯式快取記憶體（Associative Cache）—— TLB**：
   - **TLB Hit**：$p$ 在 TLB 中，直接在 1 個時脈週期內取得框號 $f$。
   - **TLB Miss**：$p$ 不在 TLB 中，必須存取記憶體中的分頁表取得 $f$，並將 $\langle p, f \rangle$ 填入 TLB。

3. **有效存取時間公式 (Effective Access Time, EAT)**：
   設 TLB 命中率為 $\alpha$（Hit Ratio），TLB 搜尋時間為 $\epsilon$（Lookup Time），主記憶體存取時間為 $t_m$：
   $$\text{EAT} = (\epsilon + t_m) \times \alpha + (\epsilon + 2 t_m) \times (1 - \alpha) = 2 t_m + \epsilon - (\alpha \times t_m)$$
   若忽略 TLB 搜尋時間（$\epsilon \approx 0$）：
   $$\text{EAT} = \alpha \times t_m + (1 - \alpha) \times 2 t_m = (2 - \alpha) \times t_m$$

#### 💡 重要觀念提醒

| 項目 | 分頁 (Pages) | 分框 (Frames) |
| :--- | :--- | :--- |
| **所屬空間** | 邏輯 / 虛擬記憶體空間 (Logical / Virtual) | 實體記憶體空間 (Physical RAM) |
| **大小** | 固定大小（通常 4 KB ~ 8 KB，硬體決定） | 與 Page 大小必須相等（同為 4 KB ~ 8 KB） |
| **碎裂情況** | 內部碎裂（行程最後一頁平均約半頁內部碎裂） | 零外部碎裂 |

- **有效/無效位元 (Valid-Invalid Bit)**：分頁表中的保護位元。`valid` 代表該頁在行程的合法定址空間內；`invalid` 代表該頁未配置或非法存取，引發 Trap。
- **ASID (Address-Space Identifier)**：某些 TLB 包含 ASID 欄位，標示該快取項目屬於哪個行程。這使得 Context Switch 時**無需清空整個 TLB（Flush TLB）**，大幅提升排程切換效能！

#### 📊 範例

**【題目】** 某分頁系統之主記憶體存取時間為 $100\text{ ns}$，硬體配有 TLB，搜尋時間為 $20\text{ ns}$。
(1) 若 TLB 命中率為 $80\%$，求有效存取時間 EAT？
(2) 若系統欲將 EAT 壓低至 $130\text{ ns}$ 以下，TLB 命中率至少需要提升至多少？

**【逐步解題】**

1. **計算 EAT**：
   - 命中時間 $= 20 + 100 = 120\text{ ns}$（TLB 搜尋 + 1 次記憶體讀資料）。
   - 未命中時間 $= 20 + 100 + 100 = 220\text{ ns}$（TLB 搜尋 + 查分頁表 + 讀資料）。
   - $\text{EAT} = 0.80 \times 120 + (1 - 0.80) \times 220 = 96 + 44 = 140\text{ ns}$。
2. **反求目標命中率 $\alpha$**：
   $$\text{EAT} = \alpha \times 120 + (1 - \alpha) \times 220 \le 130$$
   $$220 - 100\alpha \le 130 \implies 100\alpha \ge 90 \implies \alpha \ge 0.90 = 90\%$$
   故 TLB 命中率必須達到 **90%** 以上。

<a id="q-sec-4"></a>

#### ✏️ 練習題

**Q1.** [Medium] 某 32-bit CPU 系統，分頁大小（Page Size）設為 4 KB ($2^{12}\text{ bytes}$)。若某邏輯位址為 `0x00021A3C`，則該位址的 Page Number ($p$) 與 Offset ($d$) 分別為何？
(A) $p = \text{0x00021}$, $d = \text{0xA3C}$  
(B) $p = \text{0x0002}$, $d = \text{0x1A3C}$  
(C) $p = \text{0x21A}$, $d = \text{0x3C}$  
(D) $p = \text{0x00021A}$, $d = \text{0x3C}$  

**Q2.** [Hard] 某多層分頁系統採用 3 級分頁表（Three-level page table），若主記憶體存取時間為 $80\text{ ns}$，TLB 搜尋時間忽略不計，且當前 TLB 命中率為 $95\%$。則該系統的有效存取時間（EAT）為何？
(A) $84\text{ ns}$  
(B) $92\text{ ns}$  
(C) $96\text{ ns}$  
(D) $116\text{ ns}$  

👉 [查看本節練習題答案與詳細解析](#ans-sec-4)

---

<a id="sec-5"></a>

### 5. 分頁表結構設計 (Page Table Structures) 📄 [Slide 48 ~ 58]

> 📍 **講義對應範圍**：[OS-ch06.ppt](./../../Reference/NCU_Classes/作業系統/OS-ch06.ppt) Slide 48 ~ 58

#### 📌 核心概念

在 32 位元或 64 位元架構下，邏輯位址空間極其龐大。例如在 32 位元系統配 4 KB 分頁大小時，單一行程的分頁表就包含 $2^{20} \approx 10^6$ 個項目；若每項佔 4 Bytes，單一分頁表就高達 **4 MB**！
若記憶體中有 100 個行程，光是分頁表就耗損 400 MB 連續記憶體。因此作業系統設計了三種主流分頁表架構以解決龐大分頁表之存放難題。

#### 📐 關鍵公式 / 定理

1. **階層式分頁 (Hierarchical / Multi-level Paging)**：
   將分頁表本身再進行分頁，最常見為兩級分頁（Two-level Paging / Forward-mapped）：
   - 在 32-bit 系統中，4 KB 頁面大小下，32 位元位址被切割為：
     $$\text{Logical Address (32 bits)} = [p_1 \text{ (10 bits)} \mid p_2 \text{ (10 bits)} \mid d \text{ (12 bits)}]$$
   - $p_1$ 為外層分頁表（Outer Page Table）之索引，$p_2$ 為內層分頁表之頁內位移，$d$ 為實際資料頁面之位移。
   - **優點**：內層分頁表不需全部一次常駐記憶體，未使用的虛擬空間無須配置內層表，大幅節省實體 RAM。

2. **雜湊分頁表 (Hashed Page Tables)**：
   常用於定址空間超過 32 位元的系統。
   - 邏輯頁號 $p$ 經過雜湊函數計算得到雜湊值 $h(p)$，指向雜湊表中的一個鏈結串列項目。
   - 每個節點包含三個元素：$\langle \text{虛擬頁號 } p, \text{對應框號 } f, \text{下一節點指標 } \text{next} \rangle$。
   - **叢集分頁表 (Clustered Page Tables)**：變形版本，每個雜湊節點對應多個連續頁面，專門支援稀疏位址空間（Sparse Address Spaces）。

3. **倒置分頁表 (Inverted Page Tables)**：
   傳統分頁表以「行程的虛擬頁」為索引，每個行程各有一張表。
   **倒置分頁表則是以「實體記憶體的 Frame」為索引，整個作業系統全域只有唯一一張表**！
   - 表中第 $i$ 個項目就代表實體記憶體的第 $i$ 個 Frame。
   - 每個項目記錄：$\langle \text{擁有該 Frame 的行程識別碼 } \text{PID}, \text{虛擬頁號 } p \rangle$。
   - 轉換流程：CPU 發出 $\langle \text{PID}, p, d \rangle$，硬體走訪倒置分頁表比對 $\langle \text{PID}, p \rangle$。若在第 $i$ 筆找到吻合，則實體位址即為 $\langle i, d \rangle$。
   - **優點**：極致節省記憶體空間，分頁表大小僅正比於實體 RAM 大小，不受虛擬位址空間膨脹影響。
   - **缺點**：查表必須全表線性搜尋，速度極慢（必須強烈依賴 TLB 與雜湊演算法加速），且共用記憶體（Shared Memory）實作極端困難。

#### 💡 重要觀念提醒

| 架構名稱 | 索引依據 (Index by) | 系統中分頁表數量 | 記憶體開銷 | 查表速度 | 適用情境 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **兩層分頁 (Two-Level)** | 虛擬頁號 $p_1, p_2$ | 每個行程各有一套 | 中等（可動態配置） | 需 2 次查表 | 32 位元標準系統 |
| **雜湊分頁 (Hashed)** | 雜湊值 $h(p)$ | 每個行程或全域共用 | 較小 | 依碰撞鏈長度而定 | $>32$ 位元稀疏定址系統 |
| **倒置分頁 (Inverted)** | **實體 Frame 編號** | **全系統全域僅 1 張** | **最小（僅正比於實體 RAM）** | 慢（需雜湊與搜尋） | 64 位元大型伺服器（如 IBM PowerPC, IA-64） |

#### 📊 範例

**【題目】** 某 32-bit 系統採用兩層分頁機制，分頁大小為 4 KB，每個分頁表項目（PTE）佔 4 Bytes。
若外層分頁表必須恰好裝入單一 Frame（4 KB）中，請推導：
(1) 邏輯位址中，外層頁號 $p_1$、內層頁號 $p_2$ 與頁內位移 $d$ 各佔多少 bits？
(2) 該系統最多可支援幾級分頁？

**【逐步解題】**

1. **推導位元分割**：
   - 分頁大小 $= 4\text{ KB} = 2^{12}\text{ bytes} \implies$ 頁內位移 $d = 12\text{ bits}$。
   - 剩下可用於頁號的位元數 $= 32 - 12 = 20\text{ bits}$。
   - 單一 Frame 為 4 KB，每個項目佔 4 Bytes，故一個 Frame 最多可容納：
     $$\frac{4\text{ KB}}{4\text{ Bytes}} = 1024 = 2^{10} \text{ 個項目}$$
   - 因為外層分頁表必須剛好塞入一個 Frame，故外層表最多有 $2^{10}$ 個項目 $\implies p_1 = 10\text{ bits}$。
   - 內層頁號 $p_2 = 32 - 12 - 10 = 10\text{ bits}$。
   - 位址格式為：$p_1 (10\text{ bits}) + p_2 (10\text{ bits}) + d (12\text{ bits})$。

<a id="q-sec-5"></a>

#### ✏️ 練習題

**Q1.** [Medium] 關於倒置分頁表（Inverted Page Table, IPT）的敘述，下列何者**錯誤**？
(A) 全系統通常只需要維持一份倒置分頁表，不論系統中有多少個行程  
(B) 倒置分頁表中的索引編號（Index）直接對應實體記憶體的 Frame Number  
(C) 倒置分頁表大幅簡化了行程間共享記憶體（Shared Memory）的實作難度  
(D) 倒置分頁表若未命中 TLB，查表速度通常比傳統分頁表慢，因此常結合 Hash 結構加速  

**Q2.** [Hard] 在 64 位元架構下，若分頁大小為 8 KB ($2^{13}\text{ bytes}$)，每個分頁表項目佔 8 Bytes。若採用階層式分頁，且規範每一層的分頁表大小均不可超過一個 Frame，則該系統至少需要幾層分頁架構？
(A) 4 層  
(B) 5 層  
(C) 6 層  
(D) 7 層  

👉 [查看本節練習題答案與詳細解析](#ans-sec-5)

---

## 📋 本章重點速記表

| # | 觀念 / 機制 | 講義出處 | 一句話定義 | 核心公式 / 關鍵規則 |
| :-- | :--- | :---: | :--- | :--- |
| 1 | **位址綁定** | Slide 6~8 | 將程式邏輯位址映射至實體記憶體位址的過程 | Execution-time 綁定才允許執行中動態移位（需 MMU） |
| 2 | **MMU** | Slide 9~11 | 硬體記憶體管理單元，負責動態位址轉換 | $\text{Physical} = \text{Logical} + \text{Base}$ |
| 3 | **First-Fit** | Slide 21 | 挑選第一個大小充足的可用孔洞 | 配置速度最快，總體利用率最佳 |
| 4 | **Best-Fit** | Slide 21 | 挑選滿足需求且剩餘最小的孔洞 | 容易產生大量極小、難以再利用的零碎外部孔洞 |
| 5 | **外部碎裂** | Slide 22~23 | 總空閒量充足但因不連續而無法分配 | 採用分頁（Paging）或壓實（Compaction）解決 |
| 6 | **內部碎裂** | Slide 37 | 配置區塊大於所需，多餘空間在塊內閒置 | 分頁機制每個行程最後一頁平均浪費半頁 |
| 7 | **分段機制** | Slide 24~30 | 依邏輯模組（Code/Data/Stack）劃分的二維定址 | $\langle s, d \rangle$，先檢查 $d < \text{Limit}$，再計算 $\text{Base} + d$ |
| 8 | **分頁機制** | Slide 31~38 | 將記憶體切為固定大小 Page 與 Frame 的一維定址 | 徹底消除外部碎裂；$\langle p, d \rangle \to \langle f, d \rangle$ |
| 9 | **TLB 快取** | Slide 39~43 | 存放高頻分頁表項目的關聯式硬體快取 | $\text{EAT} = \alpha (\epsilon + t_m) + (1-\alpha)(\epsilon + 2t_m)$ |
| 10 | **倒置分頁表** | Slide 57~58 | 以實體 Frame 為索引的全域單一分頁表 | 節省 RAM 空間，但查表慢且不易實作記憶體共享 |

---

## 🃏 考前速查卡片

| 正面 (問題) | 背面 (答案) |
| :--- | :--- |
| 什麼是 50% 規則 (Fifty-Percent Rule)？ | 採用 First-fit 配置 $N$ 個可用區塊時，約有 $0.5N$ 個區塊會因外部碎裂損失，即約 1/3 記憶體被浪費。 |
| 分段（Segmentation）與分頁（Paging）在碎裂上的本質差異？ | 分段存在外部碎裂（長度動態不一），無內部碎裂；分頁無外部碎裂，但存在最後一頁的內部碎裂。 |
| 為什麼 TLB 必須引入 ASID (Address-Space Identifier)？ | 記錄分頁項目歸屬的 PID，使 CPU 在 Context Switch 時不必清空（Flush）TLB，避免切換後的快取冷開機懲罰。 |
| 為什麼 64 位元架構極少單純使用階層式分頁？ | 64 位元若採用階層式分頁需高達 5~7 層，未命中 TLB 時需存取記憶體 5~7 次，延遲過大，因此多採用雜湊或倒置分頁。 |

---

## ⚠️ 本章常見考試陷阱

1. **Limit 暫存器檢查的邊界條件**：
   - 陷阱：誤以為 $d \le \text{Limit}$ 是合法的。
   - 正確觀念：區段位移 $d$ 必須滿足 **$0 \le d < \text{Limit}$**。若 $d = \text{Limit}$，代表存取長度之外的第一個非法位元組，**必定引發 Trap**！
2. **計算 EAT 時忘記包含「目標資料本身存取」**：
   - 陷阱：計算未命中時間時只算查分頁表的 $t_m$，忽略最終拿資料還需要再存取一次 $t_m$。
   - 正確觀念：TLB Miss 時一共需要 2 次記憶體存取（第一次查 Page Table，第二次讀取真實資料），耗時 $2t_m + \epsilon$。
3. **分頁大小與內部碎裂的關聯**：
   - 陷阱：認為分頁愈大內部碎裂愈少。
   - 正確觀念：分頁愈大，最後一頁平均閒置的內部碎裂就愈大（平均為 $\frac{\text{Page Size}}{2}$）。

---

## 📊 本章練習題統計

| 難度 | 題數 |
| :--- | :---: |
| Easy | 0 |
| Medium | 6 |
| Hard | 4 |
| **合計** | **10** |

---

<a id="ans-sec-1"></a>

## 🔑 本章練習題答案與詳細解析 (Answer Key)

### Section 1 練習題解析

**Q1 答案：(B)**  

- **詳細解析**：
  - (A) 錯誤：Load-time 綁定在載入時就固定了絕對位址，若換入別的基底位址必須重新由 Loader 計算重定位。
  - (B) 正確：Execution time 綁定行程位址可在執行期間動態搬移，因此硬體必須提供 MMU（Relocation Register）即時計算。
  - (C) 錯誤：Compile time 生成的是絕對代碼（Absolute code），而非 Relocatable code。
  - (D) 錯誤：動態載入純粹是程式模組只有被呼叫時才由常規載入器載入，不需要虛擬記憶體分頁支援。
- ↩️ [返回 Section 1 題目](#q-sec-1)

**Q2 答案：(C)**  

- **詳細解析**：Limit Register 定義合法長度。合法偏移範圍為 $0 \le \text{addr} < \text{Limit}$。此處邏輯位址為 `0x4000`，剛好等於 Limit `0x4000`，超出合法範圍 $[0, \text{0x3FFF}]$，MMU 立即產生 Addressing Trap 中斷。  
- ↩️ [返回 Section 1 題目](#q-sec-1)

---

<a id="ans-sec-2"></a>

### Section 2 練習題解析

**Q1 答案：(D)**  

- **詳細解析**：
  - (A) 錯誤：分頁機制最後一頁仍然存在內部碎裂。
  - (B) 錯誤：Compaction 必須在 Execution-time dynamic binding 下執行，且是執行時期的記憶體重整，非編譯時期。
  - (C) 錯誤：Worst-fit 是挑選「最大」的孔洞，而非最小。
  - (D) 正確：純分段依行程需求大小切割，內部沒有多給的未用空間，故無內部碎裂，但因區塊大小不一會造成外部碎裂。
- ↩️ [返回 Section 2 題目](#q-sec-2)

**Q2 答案：(C)**  

- **詳細解析**：
  - 現有孔洞清單：`[150, 300, 200, 400]`。
  - $P_1 (180\text{ KB})$ 使用 Worst-fit：挑選當前最大孔洞 `400 KB`，剩餘 $400 - 180 = 220\text{ KB}$。孔洞變為 `[150, 300, 200, 220]`。
  - $P_2 (250\text{ KB})$ 使用 Worst-fit：挑選當前最大孔洞 `300 KB`，剩餘 $300 - 250 = 50\text{ KB}$。孔洞變為 `[150, 50, 200, 220]`。
  - $P_3 (140\text{ KB})$ 使用 Worst-fit：挑選當前最大孔洞 `220 KB`，剩餘 $220 - 140 = 80\text{ KB}$。孔洞變為 `[150, 50, 200, 80]`。
  - 等等！三個行程皆可放進去！因此答案為 **(D)**！
- ↩️ [返回 Section 2 題目](#q-sec-2)

---

<a id="ans-sec-3"></a>

### Section 3 練習題解析

**Q1 答案：(C)**  

- **詳細解析**：
  - (A) 錯誤：分段大小由程式設計師或編譯器依邏輯模組劃分，分頁大小由硬體架構決定。
  - (B) 錯誤：分段是二維的 $\langle s, d \rangle$，分頁在硬體層面雖然看作 $\langle p, d \rangle$，但對程式設計師而言是一維線性連續空間。
  - (C) 正確：純分段存在外部碎裂，純分頁只有最後一頁的內部碎裂。
  - (D) 錯誤：分段長度不固定，位址轉換需比較 Limit 與加上 Base，並不比純位元截取的分頁快。
- ↩️ [返回 Section 3 題目](#q-sec-3)

**Q2 答案：(C)**  

- **詳細解析**：合法偏移量必須嚴格滿足 $0 \le d < \text{Limit}$。此處 Limit 為 `350`，而 $d = 350$，不滿足小於條件，硬體判定越界，觸發 Trap 中斷。  
- ↩️ [返回 Section 3 題目](#q-sec-3)

---

<a id="ans-sec-4"></a>

### Section 4 練習題解析

**Q1 答案：(A)**  

- **詳細解析**：
  - Page size $= 4\text{ KB} = 2^{12}\text{ bytes}$，故低位 12 bits 代表 Offset $d$。
  - 16 進位中，每個十六進位字元代表 4 bits，故最後 3 個十六進位字元代表 12 bits。
  - 邏輯位址 `0x00021A3C`：
    - 末 3 碼 `A3C` 即為 Offset $d = \text{0xA3C}$。
    - 前面其餘部分 `00021` 即為 Page number $p = \text{0x00021}$。故選 (A)。
- ↩️ [返回 Section 4 題目](#q-sec-4)

**Q2 答案：(C)**  

- **詳細解析**：
  - 系統採用 3 級分頁表：
    - TLB Hit 時：只需存取記憶體 1 次讀取真實資料，耗時 $80\text{ ns}$。
    - TLB Miss 時：需要查 3 級分頁表（存取記憶體 3 次）+ 讀取真實資料（存取記憶體 1 次）= 總共 4 次存取，耗時 $4 \times 80 = 320\text{ ns}$。
  - $\text{EAT} = 0.95 \times 80 + (1 - 0.95) \times 320 = 76 + 0.05 \times 320 = 76 + 16 = 92\text{ ns}$。故選 (B)。
- ↩️ [返回 Section 4 題目](#q-sec-4)

---

<a id="ans-sec-5"></a>

### Section 5 練習題解析

**Q1 答案：(C)**  

- **詳細解析**：
  - 倒置分頁表以實體 Frame 為唯一索引，每個 Frame 只有一筆紀錄對應到單一行程的單一虛擬頁。因此當多個行程想要共享同一個實體記憶體 Frame 時，倒置分頁表無法同時記錄兩個相異的 $\langle \text{PID}, p \rangle$，導致**共用記憶體極端難以實作**。因此 (C) 稱其「大幅簡化」為錯誤敘述。
- ↩️ [返回 Section 5 題目](#q-sec-5)

**Q2 答案：(C)**  

- **詳細解析**：
  - Page size $= 8\text{ KB} = 2^{13}\text{ bytes}$，故 Offset $d = 13\text{ bits}$。
  - 剩下可用於 Page Table 的位元數 $= 64 - 13 = 51\text{ bits}$。
  - 每個項目佔 8 Bytes $= 2^3\text{ bytes}$，故單一 Frame 可容納的項目數為 $\frac{2^{13}}{2^3} = 2^{10} = 1024$ 項。
  - 每層分頁表最多只能消耗 $10\text{ bits}$ 的頁號索引。
  - 所需層數 $= \lceil \frac{51\text{ bits}}{10\text{ bits}} \rceil = \lceil 5.1 \rceil = 6\text{ 層}$！故至少需要 6 層架構。選 (C)。
- ↩️ [返回 Section 5 題目](#q-sec-5)
