# Chapter 7: Virtual-Memory Management (虛擬記憶體管理)

> 📚 **課程名稱**：作業系統 (Operating Systems)  
> 📖 **對應章節**：Silberschatz Chapter 9 / Lecture Chapter 7 Virtual-Memory Management  
> 👨‍🏫 **授課教師**：陳以錚 教授 (NCU IM)  
> 📄 **參考講義**：[OS-ch07.ppt](./../../Reference/NCU_Classes/作業系統/OS-ch07.ppt)（全 65 頁 / Slide 1 ~ 65）  
> 🔖 **先修觀念**：[Chapter 6 主記憶體管理策略與基本分頁](./Chapter_6_教材.md)、TLB 快取、磁碟 I/O 中斷與行程狀態轉換

---

## 🗺️ 知識架構總覽 (Tree Diagram)

```mermaid
flowchart LR
    Root(["Chapter 7: Virtual-Memory Management"])

    Root --> Sec1["1. 虛擬記憶體與需求分頁<br>(Virtual Memory & Demand Paging)<br>📄 Slide 3 ~ 19"]
    Sec1 --> Sub1_1["虛擬記憶體概念與優勢<br>(Partially-loaded & Sparse Space)"]
    Sec1 --> Sub1_2["分頁錯誤處理六大步驟<br>(Page Fault Service Routine)"]
    Sec1 --> Sub1_3["有效存取時間 EAT 計算<br>(Page Fault Rate p & EAT 公式)"]

    Root --> Sec2["2. 寫入時複製技術<br>(Copy-on-Write, COW)<br>📄 Slide 20 ~ 22"]
    Sec2 --> Sub2_1["fork 行程建立優化<br>(Shared Pages marked as COW)"]
    Sec2 --> Sub2_2["vfork 比較與陷阱<br>(Suspended Parent & Shared Space)"]

    Root --> Sec3["3. 頁面替換演算法<br>(Page Replacement Algorithms)<br>📄 Slide 23 ~ 42"]
    Sec3 --> Sub3_1["FIFO 演算法與 Belady 異常<br>(Belady's Anomaly 矛盾現象)"]
    Sec3 --> Sub3_2["Optimal 與 LRU 演算法<br>(OPT Theoretical Bound & LRU Stack)"]
    Sec3 --> Sub3_3["二次機會時鐘演算法<br>(Second-Chance / Clock Algorithm)"]

    Root --> Sec4["4. 分框配置與系統抖動<br>(Frame Allocation & Thrashing)<br>📄 Slide 43 ~ 55"]
    Sec4 --> Sub4_1["分框配置策略<br>(Equal vs Proportional Allocation)"]
    Sec4 --> Sub4_2["系統抖動成因與惡性循環<br>(Thrashing & High Paging Activity)"]
    Sec4 --> Sub4_3["工作集模型與 PFF 策略<br>(Working-Set Model & Page-Fault Frequency)"]

    Root --> Sec5["5. 核心記憶體配置機制<br>(Kernel Memory Allocation)<br>📄 Slide 56 ~ 65"]
    Sec5 --> Sub5_1["夥伴系統<br>(Buddy System 二元分割與合併)"]
    Sec5 --> Sub5_2["平板配置器<br>(Slab Allocator: Caches & Objects)"]

    click Sec1 href "#sec-1" "👉 點擊前往 1. 虛擬記憶體與需求分頁"
    click Sec2 href "#sec-2" "👉 點擊前往 2. 寫入時複製技術"
    click Sec3 href "#sec-3" "👉 點擊前往 3. 頁面替換演算法"
    click Sec4 href "#sec-4" "👉 點擊前往 4. 分框配置與系統抖動"
    click Sec5 href "#sec-5" "👉 點擊前往 5. 核心記憶體配置機制"
```

<a id="tree-diagram"></a>

### 🎯 本章學習進度檢核 (完成後打勾，建立成就反饋)

- [ ] [1. 虛擬記憶體與需求分頁 (Demand Paging, 6 Steps of Page Fault, EAT with Page Fault) 📄 (Slide 3 ~ 19)](#sec-1)
- [ ] [2. 寫入時複製技術 (Copy-on-Write, fork vs vfork) 📄 (Slide 20 ~ 22)](#sec-2)
- [ ] [3. 頁面替換演算法 (FIFO & Belady's Anomaly, OPT, LRU, Second-Chance / Clock) 📄 (Slide 23 ~ 42)](#sec-3)
- [ ] [4. 分框配置與系統抖動 (Frame Allocation, Thrashing, Working-Set Model, PFF) 📄 (Slide 43 ~ 55)](#sec-4)
- [ ] [5. 核心記憶體配置機制 (Buddy System, Slab Allocation) 📄 (Slide 56 ~ 65)](#sec-5)

---

## 📖 知識點教材

<a id="sec-1"></a>

### 1. 虛擬記憶體與需求分頁 (Virtual Memory & Demand Paging) 📄 [Slide 3 ~ 19]

> 📍 **講義對應範圍**：[OS-ch07.ppt](./../../Reference/NCU_Classes/作業系統/OS-ch07.ppt) Slide 3 ~ 19

#### 📌 核心概念

傳統記憶體管理要求行程的完整代碼必須全部載入實體 RAM 方能執行。然而實務上，程式中許多代碼極少被呼叫（如錯誤處理副程式、超大型陣列宣告、未點擊的選單功能）。
**虛擬記憶體（Virtual Memory）**將使用者邏輯記憶體與實體記憶體徹底解耦，允許程式在**僅部分載入（Partially-loaded）**的狀態下執行。
這帶來三大突破性好處：

1. 行程的邏輯位址空間大小**可遠大於實體實體記憶體（Physical RAM）容量**。
2. 每個行程佔用更少的實體記憶體，系統可同時容納更多行程，大幅提升**多元程式規劃程度（Degree of Multiprogramming）**與 CPU 利用率。
3. 減少了程式啟動時的磁碟 I/O 搬移量，程式載入與切換速度倍增。

#### 📐 關鍵公式 / 定理

1. **需求分頁機制 (Demand Paging)**：
   只有當某個 Page 真正被 CPU 存取時，才將其從輔助儲存裝置（磁碟 Swap Space）調入記憶體。
   - 分頁表中加入一個旗標：**有效/無效位元（Valid-Invalid Bit）**。
     - `v (valid)`：該頁面合法且**目前已存在實體記憶體中**。
     - `i (invalid)`：該頁面非法（超出定址界限），**或者合法的頁面目前仍在磁碟中**。

2. **分頁錯誤處理六大步驟 (Page Fault Service Routine, 必考申論流程)**：
   當 CPU 試圖存取標記為 `i` 的分頁時，硬體 MMU 會觸發 **Page Fault Trap**：

   ```
   1. CPU 存取未在 RAM 中的頁面 -> 硬體 MMU 發出 Page Fault Trap 中斷給 OS
   2. OS 核心介入，暫停目前行程，檢查內部行程控制表 (PCB) 判定是否為合法虛擬位址：
      - 若為非法存取 -> 終止行程 (Segmentation Fault)
      - 若為合法頁面只是尚未進駐 RAM -> 啟動 Demand Paging
   3. OS 在實體記憶體中尋找空閒分框 (Free Frame)，若無空框則啟動「頁面替換 (Page Replacement)」
   4. 發出磁碟 I/O 請求，將目標分頁從磁碟 Swap Space 讀入該 Free Frame
   5. 磁碟 I/O 完成中斷觸發，OS 將分頁表中該頁的 Frame 欄位更新，並將旗標改為 'v'
   6. 重新啟動（Restart）剛才被中斷的 CPU 指令，行程如無其事地繼續執行
   ```

3. **需求分頁的有效存取時間公式 (EAT with Page Fault)**：
   設主記憶體存取時間為 $t_m$，Page Fault 發生機率為 $p$ ($0 \le p \le 1$)，Page Fault 處理時間為 $t_{pf}$：
   $$\text{EAT} = (1 - p) \times t_m + p \times t_{pf}$$
   *重要數值感知*：$t_m$ 通常為數十奈秒（如 $100\text{ ns} = 10^{-7}\text{ s}$），而磁碟 I/O 處理時間 $t_{pf}$ 高達數毫秒（如 $8\text{ ms} = 8 \times 10^{-3}\text{ s}$）。兩者相差近 **80,000 倍**！因此 $p$ 必須控制在極低水準（通常小於 $0.0001\%$），否則系統效能將呈斷崖式崩潰。

#### 💡 重要觀念提醒

- **純需求分頁 (Pure Demand Paging)**：行程開始執行時實體記憶體中連 1 個 Page 都沒有，首條指令執行立即引發 Page Fault，之後隨著執行漸漸藉由**局部性原理（Locality of Reference）**穩定下來。
- **指令重啟難題 (Instruction Restart)**：部分 CPU 指令在執行一半時發生 Page Fault（例如 `block move` 指令跨越兩個頁面，來源資料已讀取但寫入目的地引發 Fault）。硬體必須支援微狀態備份與回復暫存器，確保重啟指令時資料不會被破壞。

#### 📊 範例

**【題目】** 某系統的記憶體存取時間為 $200\text{ ns}$，平均 Page Fault 處理時間為 $8\text{ ms}$ ($8,000,000\text{ ns}$)。
若我們希望虛擬記憶體帶來的效能降幅不超過 $10\%$（即 EAT $\le 220\text{ ns}$），則系統允許的最大 Page Fault 機率 $p$ 為多少？

**【逐步解題】**

1. 帶入 EAT 公式：
   $$\text{EAT} = (1 - p) \times 200 + p \times 8,000,000 = 200 - 200p + 8,000,000p = 200 + 7,999,800p$$
2. 依題意要求 $\text{EAT} \le 220$：
   $$200 + 7,999,800p \le 220 \implies 7,999,800p \le 20$$
   $$p \le \frac{20}{7,999,800} \approx \frac{20}{8,000,000} = 2.5 \times 10^{-6} = 0.00025\%$$
3. **結論**：每存取 400,000 次記憶體，最多只能發生 1 次 Page Fault！

<a id="q-sec-1"></a>

#### ✏️ 練習題

**Q1.** [Medium] 關於需求分頁（Demand Paging）與分頁錯誤（Page Fault）的敘述，下列何者正確？
(A) 當 Page Fault 發生時，表示該行程發生了嚴重的記憶體存取越界，作業系統必須立即將其終止  
(B) 純需求分頁（Pure Demand Paging）在程式剛啟動時的 Page Fault 頻率極低，隨執行時間增長而逐漸上升  
(C) Page Fault 處理完成後，作業系統會重啟（Restart）剛才被中斷的那條機器指令  
(D) 因為分頁表中有 Valid-Invalid bit，因此 CPU 在執行存取時無須再進行邊界檢查  

**Q2.** [Hard] 某電腦主記憶體存取時間為 $100\text{ ns}$，若有 $70\%$ 的被替換分頁是乾淨的（Clean / Unmodified，處理需 $5\text{ ms}$），另有 $30\%$ 是被修改過的（Dirty / Modified，處理需 $10\text{ ms}$）。若要求有效存取時間不超過 $200\text{ ns}$，則 Page Fault 率 $p$ 不得超過多少？
(A) $1.54 \times 10^{-5}$  
(B) $1.54 \times 10^{-6}$  
(C) $1.54 \times 10^{-4}$  
(D) $2.15 \times 10^{-5}$  

👉 [查看本節練習題答案與詳細解析](#ans-sec-1)

---

<a id="sec-2"></a>

### 2. 寫入時複製技術 (Copy-on-Write, COW) 📄 [Slide 20 ~ 22]

> 📍 **講義對應範圍**：[OS-ch07.ppt](./../../Reference/NCU_Classes/作業系統/OS-ch07.ppt) Slide 20 ~ 22

#### 📌 核心概念

在 Unix / Linux 系統中，傳統建立新行程的系統呼叫 `fork()` 會將父行程（Parent Process）的整份位址空間完整複製一份給子行程（Child Process）。
然而，子行程建立後幾乎立即會呼叫 `exec()` 載入全新的執行檔，**這使得剛才昂貴的完整記憶體複製完全白費**！
為了解決這個嚴重的效能瓶頸，現代作業系統普遍採用**寫入時複製（Copy-on-Write, COW）**技術。

#### 📐 關鍵公式 / 定理

1. **COW 運作機制**：
   - 當呼叫 `fork()` 時，作業系統暫時**不複製任何實體記憶體頁面**。
   - 父行程與子行程**共用相同的實體分頁**。
   - 作業系統將所有共享的頁面全部標記為 **唯讀且寫入時複製（Read-Only, Copy-on-Write）**。
   - 若父行程或子行程僅對頁面進行「讀取（Read）」，兩者共享運作，零記憶體複製開銷！
   - 當其中一方試圖發出「寫入（Write）」指令時，硬體 MMU 立即引發保護中斷（Protection Trap）。
   - 作業系統介入：配置一個全新 Free Frame，將該修改頁面的內容複製進去，將修改者的分頁表指向新 Frame 並改回 `Read-Write` 權限，隨後允許寫入操作完成。

2. **vfork() 系統呼叫之比較**：
   - 某些系統提供極端特化的 `vfork()`：父行程直接完全掛起（Suspended），子行程直接在父行程的位址空間中裸奔運行。
   - **極度危險**：子行程若修改任何全域變數或堆疊，會直接摧毀父行程的狀態！`vfork()` 僅允許子行程立即呼叫 `exec()` 或 `_exit()`，其餘任何操作都是未定義行為。

#### 💡 重要觀念提醒

| 特性 | 傳統 fork() | 支援 COW 的 fork() | vfork() |
| :--- | :--- | :--- | :--- |
| **記憶體頁面處理** | 立即完整複製所有 Frame | **僅複製分頁表，Frame 標記 COW 共享** | **不複製分頁表，直接共用記憶體** |
| **父行程狀態** | 與子行程並行執行 | 與子行程並行執行 | **父行程強制暫停（Blocked）**直到子行程 exec |
| **安全性** | 絕對安全 | **絕對安全且效能極高（現代首選）** | 危險，可能污染父行程空間 |

#### 📊 範例

**【情境演練】** 行程 A（父）擁有分頁 1, 2, 3。此時呼叫 `fork()` 產生行程 B（子）。隨後行程 B 對分頁 2 寫入數值。
請說明實體記憶體與分頁表之演變歷程。

1. **呼叫 `fork()` 當下**：
   - 行程 A 與行程 B 的分頁表皆指向實體 Frame X, Y, Z。
   - Frame X, Y, Z 的權限被 OS 標記為 `Copy-on-Write`（唯讀）。
2. **行程 B 讀取分頁 1**：
   - 正常讀取 Frame X，無中斷發生。
3. **行程 B 寫入分頁 2**：
   - 觸發 Write-Protection Trap。
   - OS 分配新空框 Frame W，將 Frame Y（分頁 2）內容複製到 Frame W。
   - 行程 B 的分頁表將分頁 2 更新指向 Frame W，權限設為讀寫。
   - 行程 A 的分頁 2 仍指向 Frame Y。
   - 只有真正被修改的「分頁 2」發生了複製，其餘未修改分頁依然零成本共享！

<a id="q-sec-2"></a>

#### ✏️ 練習題

**Q1.** [Medium] 關於寫入時複製（Copy-on-Write, COW）技術，下列敘述何者正確？
(A) 在呼叫 fork() 時，作業系統會預先將父行程的資料段完整複製一份到 Swap 空間  
(B) 只有當父行程或子行程試圖對共享分頁進行寫入修改時，才會配置新的 Frame 並執行頁面複製  
(C) COW 技術僅適用於唯讀的程式碼區段（Code Segment），無法應用於資料區段（Data Segment）  
(D) 使用 COW 建立子行程後，父行程會被強制進入等待狀態，直到子行程呼叫 exit()  

👉 [查看本節練習題答案與詳細解析](#ans-sec-2)

---

<a id="sec-3"></a>

### 3. 頁面替換演算法 (Page Replacement Algorithms) 📄 [Slide 23 ~ 42]

> 📍 **講義對應範圍**：[OS-ch07.ppt](./../../Reference/NCU_Classes/作業系統/OS-ch07.ppt) Slide 23 ~ 42

#### 📌 核心概念

當 Page Fault 發生且實體記憶體中**已經沒有任何空閒分框（No Free Frame）**時，作業系統必須從記憶體中挑選出一個犧牲者頁面（Victim Page），將其移出記憶體（若被修改過則寫回磁碟），以騰出空間容納新載入的頁面。
這就是**頁面替換（Page Replacement）**。好的替換演算法能將未來的 Page Fault 次數降到最低。

#### 📐 關鍵公式 / 定理

1. **FIFO (First-In, First-Out) 演算法與 Belady's Anomaly**：
   - 淘汰最早進入記憶體的頁面（停留時間最久者）。
   - **Belady 異常（Belady's Anomaly）**：**一般直覺認為「分配給行程的實體 Frame 越多，Page Fault 次數應該越少或不變」；但對 FIFO 而言，增加 Frame 數量反而可能導致 Page Fault 次數增加**！
   - *經典考題參考串列*：`1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5`
     - 配置 3 個 Frames 時發生 **9 次** Page Fault。
     - 配置 4 個 Frames 時反而發生 **10 次** Page Fault！

2. **Optimal (OPT) 最佳頁面替換演算法**：
   - **規則**：淘汰**在未來最長時間內不會被使用到（Will not be used for longest period of time）**的頁面。
   - **地位**：理論上的絕對最佳基準（Minimum Page Faults），且絕對**不具 Belady 異常**。
   - **缺點**：作業系統無法預知未來的存取序列，故實務上無法實作，僅作為評估其他演算法優劣的標竿。

3. **LRU (Least Recently Used) 演算法**：
   - **規則**：以「過去預測未來」。淘汰**在過去最長時間未被存取過**的頁面。
   - **性質**：屬於**堆疊演算法（Stack Algorithm）**的一種（$N$ 個 Frame 能容納的集合必定是 $N+1$ 個 Frame 的子集），數學上保證**絕不會產生 Belady's Anomaly**！
   - **實作方式**：
     - **計數器法 (Counters)**：每次存取給予時脈計數，替換時需全表線性搜尋最小值，開銷過高。
     - **雙向鏈結堆疊法 (Stack)**：每次被存取就抽到堆疊頂端，底部即為 Victim，但硬體指標更新代價高昂。

4. **二次機會時鐘演算法 (Second-Chance / Clock Algorithm)**：
   LRU 的高效硬體近似版本。利用硬體提供的 1 個 **參考位元（Reference Bit）**：
   - 頁面排列為環狀佇列，時鐘指針指向候選頁面。
   - 遇到指針所指頁面時：
     - 若參考位元為 `1`：給予「二次機會」，將該位元**清為 `0`**，指針往前走。
     - 若參考位元為 `0`：此頁為犧牲者（Victim），立即替換！
   - **增強型二次機會 (Enhanced Second-Chance)**：結合 `(Reference, Modify)` 兩個位元劃分四種優先順序：
     1. $(0, 0)$：最近未存取、未修改（最佳替換，無須寫回磁碟）。
     2. $(0, 1)$：最近未存取、已被修改（需寫回磁碟）。
     3. $(1, 0)$：最近存取過、未修改。
     4. $(1, 1)$：最近存取過、已被修改。

#### 💡 重要觀念提醒

| 演算法 | 替換準則 | 具備 Belady 異常？ | 實務可行性 |
| :--- | :--- | :---: | :--- |
| **FIFO** | 進入時間最久者 | **⚠️ 是（唯一常見具異常者）** | 簡單但效能差 |
| **OPT** | 未來最久不被使用 | ❌ 否（堆疊演算法） | 理論上限，無法預知未來 |
| **LRU** | 過去最久未被使用 | ❌ 否（堆疊演算法） | 效果極佳，但純硬體實作成本高 |
| **Clock** | 循環掃描，檢查 Ref Bit | ❌ 否 | **現代作業系統最常採用之標準** |

#### 📊 範例

**【題目】** 給定分頁參考序列：`7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2`，系統配置 **3 個實體 Frames**（初始為空）。
請分別計算 **FIFO**、**LRU** 與 **OPT** 各產生幾次 Page Fault？

**【逐步解題】**

1. **FIFO（隊列最先進最先出）**：
   - 7 (F), 0 (F), 1 (F) $\to [7, 0, 1]$
   - 2 (F, 淘汰 7) $\to [2, 0, 1]$
   - 0 (Hit) $\to [2, 0, 1]$
   - 3 (F, 淘汰 0) $\to [2, 3, 1]$
   - 0 (F, 淘汰 1) $\to [2, 3, 0]$
   - 4 (F, 淘汰 2) $\to [4, 3, 0]$
   - 2 (F, 淘汰 3) $\to [4, 2, 0]$
   - 3 (F, 淘汰 0) $\to [4, 2, 3]$
   - 0 (F, 淘汰 4) $\to [0, 2, 3]$
   - 3 (Hit), 2 (Hit) $\to [0, 2, 3]$
   - **總 Page Fault 次數 $= 10\text{ 次}$**。
2. **OPT（淘汰未來最遠才用者）**：
   - 7 (F), 0 (F), 1 (F) $\to [7, 0, 1]$
   - 2 (F, 未來使用時間：0緊接著用，1不再用，7不再用 $\implies$ 淘汰 7) $\to [2, 0, 1]$
   - 0 (Hit) $\to [2, 0, 1]$
   - 3 (F, 未來 0、2 馬上用，1 不再用 $\implies$ 淘汰 1) $\to [2, 0, 3]$
   - 0 (Hit) $\to [2, 0, 3]$
   - 4 (F, 未來 2、3 馬上用，0 最遠 $\implies$ 淘汰 0) $\to [2, 4, 3]$
   - 2 (Hit), 3 (Hit) $\to [2, 4, 3]$
   - 0 (F, 淘汰 4) $\to [2, 0, 3]$
   - 3 (Hit), 2 (Hit)
   - **總 Page Fault 次數 $= 7\text{ 次}$**。
3. **LRU（淘汰過去最久未用者）**：
   - 7 (F), 0 (F), 1 (F) $\to [7, 0, 1]$
   - 2 (F, 過去最近順序 1, 0, 7 $\implies$ 淘汰 7) $\to [2, 0, 1]$
   - 0 (Hit, 更新 0 最新)
   - 3 (F, 過去最近 0, 2, 1 $\implies$ 淘汰 1) $\to [2, 0, 3]$
   - 0 (Hit)
   - 4 (F, 過去最近 0, 3, 2 $\implies$ 淘汰 2) $\to [4, 0, 3]$
   - 2 (F, 過去最近 4, 0, 3 $\implies$ 淘汰 3) $\to [4, 0, 2]$
   - 3 (F, 過去最近 2, 4, 0 $\implies$ 淘汰 0) $\to [4, 3, 2]$
   - 0 (F, 過去最近 3, 2, 4 $\implies$ 淘汰 4) $\to [0, 3, 2]$
   - 3 (Hit), 2 (Hit)
   - **總 Page Fault 次數 $= 9\text{ 次}$**。

<a id="q-sec-3"></a>

#### ✏️ 練習題

**Q1.** [Medium] 關於 Belady 異常現象（Belady's Anomaly）的定義與特性，下列敘述何者正確？
(A) 當系統發生 Thrashing 時，CPU 利用率反而上升的異常現象稱為 Belady 異常  
(B) 只有堆疊演算法（Stack Algorithm）才會產生 Belady 異常  
(C) 給予行程更多的實體分框，Page Fault 次數反而增加的現象  
(D) LRU 演算法在特定存取序列下也會呈現 Belady 異常  

**Q2.** [Hard] 某系統採用二次機會時鐘演算法（Clock Algorithm）。當前實體分框環狀佇列有 4 個頁面，其狀態依序為：$P_A (1)$、$P_B (0)$、$P_C (1)$、$P_D (1)$（括號內為 Reference Bit），指針目前正指向 $P_A$。此時發生一次 Page Fault，需要載入新分頁 $P_E$。請問被替換淘汰的犧牲者頁面為何？替換完成後指針指向何處？
(A) 淘汰 $P_B$，指針指向 $P_C$  
(B) 淘汰 $P_A$，指針指向 $P_B$  
(C) 淘汰 $P_C$，指針指向 $P_D$  
(D) 淘汰 $P_B$，指針指向 $P_D$  

👉 [查看本節練習題答案與詳細解析](#ans-sec-3)

---

<a id="sec-4"></a>

### 4. 分框配置與系統抖動 (Frame Allocation & Thrashing) 📄 [Slide 43 ~ 55]

> 📍 **講義對應範圍**：[OS-ch07.ppt](./../../Reference/NCU_Classes/作業系統/OS-ch07.ppt) Slide 43 ~ 55

#### 📌 核心概念

如果一個行程沒有分配到足夠支撐其目前執行階段所需的最小分框數（Minimum Number of Frames），該行程將會以極高頻率不斷發生 Page Fault。
當多個行程皆缺乏足夠 Frame 時，整個系統會陷入**所有行程都在等待磁碟 I/O、CPU 空轉、系統吞吐量暴跌至接近零**的崩潰狀態，這就是著名的**系統抖動（Thrashing）**！

#### 📐 關鍵公式 / 定理

1. **分框配置演算法 (Allocation Algorithms)**：
   - **平均配置 (Equal Allocation)**：$m$ 個 Frame 平均分配給 $n$ 個行程，每人得 $m/n$ 個。缺點是不論行程大小一視同仁，大行程極易 Fault，小行程浪費空間。
   - **依比例配置 (Proportional Allocation)**：依行程虛擬大小 $s_i$ 佔總大小 $S = \sum s_i$ 的比例分配：
     $$a_i = \frac{s_i}{S} \times m$$

2. **全域替換 vs 區域替換 (Global vs Local Replacement)**：
   - **全域替換 (Global)**：行程可在所有 Frames 中挑選犧牲者（搶奪其他行程的 Frame）。整體吞吐量高，但單一行程可能被其他惡劣行程拖垮引發連鎖反應。
   - **區域替換 (Local)**：行程只能從自己已被分配的 Frames 集合中挑選犧牲者。有效防止單一行程的 Thrashing 擴散至全系統。

3. **系統抖動成因與惡性循環 (Thrashing Mechanism)**：

   ```
   行程缺乏足夠 Frame -> Page Fault 頻繁爆發 -> 行程排隊等待磁碟 I/O -> CPU 利用率急遽下降
   -> 作業系統排程器 (CPU Scheduler) 誤判「負載太輕」
   -> 排程器提高多元程式規劃程度 (引進更多新行程進入 RAM)
   -> 記憶體更加擁擠，每個行程分配到的 Frame 更少
   -> 全面死鎖性暴跌：所有時間都在做 Page Swapping (Thrashing)
   ```

4. **工作集模型 (Working-Set Model, 解決 Thrashing 的核心理論)**：
   - 基於程式執行的**局部性假說（Locality Model）**：程式在任一時期只會密集存取某個局部的分頁集合。
   - **工作集參數 $\Delta$ (Working-Set Window)**：固定大小的最近分頁存取次數視窗。
   - **工作集大小 $WSS_i$**：行程 $P_i$ 在最近 $\Delta$ 次存取中所有相異分頁的集合大小。
   - **系統總框需求 $D$**：
     $$D = \sum WSS_i$$
   - **防抖動決策準則**：
     - 若 $D \le m$（$m$ 為實體總框數）：系統安全，可允許多元程式規劃。
     - 若 $D > m$：實體記憶體無法滿足工作集，**Thrashing 必定發生**！作業系統必須主動暫停（Suspend / Swap out）若干行程，將釋放的 Frame 補足其他行程。

5. **分頁錯誤頻率法 (Page-Fault Frequency, PFF)**：
   更直接的動態反饋控制法。為行程設定 Page Fault 率的**上限值（Upper Bound）**與**下限值（Lower Bound）**：
   - Fault 率高於上限 $\implies$ 該行程缺 Frame，為其增加 Frame。
   - Fault 率低於下限 $\implies$ 該行程 Frame 過剩，收回其部分 Frame。

#### 💡 重要觀念提醒

| 控制機制 | 核心運作邏輯 | 優點 | 缺點 |
| :--- | :--- | :--- | :--- |
| **Working-Set Model** | 追蹤最近 $\Delta$ 次存取所包含的頁面集合 | 理論完備，從根源保證局部性 | 需硬體即時記錄存取位元與滑動視窗，開銷大 |
| **PFF 策略** | 測量 Page Fault 間隔時間判定頻率高低 | 實作簡單，直接根據中斷次數動態調整 | 當行程切換局部性（Transition phase）時反應較慢 |

#### 📊 範例

**【題目】** 某系統有 $m = 100$ 個可用實體 Frames。目前系統中有三個行程 $P_1, P_2, P_3$，其大小分別為：
$s_1 = 20\text{ KB}, s_2 = 30\text{ KB}, s_3 = 50\text{ KB}$。
(1) 若採用 Proportional Allocation，各行程分別分配到幾個 Frame？
(2) 若監測發現 $P_1$ 的工作集 $WSS_1 = 25$，$WSS_2 = 40$，$WSS_3 = 45$，系統是否會發生 Thrashing？OS 應如何反應？

**【逐步解題】**

1. **依比例配置**：
   - 總大小 $S = 20 + 30 + 50 = 100\text{ KB}$。
   - $a_1 = \frac{20}{100} \times 100 = 20$ 個 Frame。
   - $a_2 = \frac{30}{100} \times 100 = 30$ 個 Frame。
   - $a_3 = \frac{50}{100} \times 100 = 50$ 個 Frame。
2. **評估 Thrashing**：
   - 總工作集需求 $D = WSS_1 + WSS_2 + WSS_3 = 25 + 40 + 45 = 110$ 個 Frame。
   - 檢查：$D = 110 > m = 100$（需求超越實體容量！）。
   - **結論**：系統即將爆發 Thrashing。作業系統必須立即挑選一個行程（如暫停 $P_1$ 或 $P_2$）Swapped out 至磁碟，將其 Frames 讓渡給其他行程，使剩餘行程之 $D \le 100$。

<a id="q-sec-4"></a>

#### ✏️ 練習題

**Q1.** [Medium] 關於系統抖動（Thrashing）現象，下列何者是導致抖動發生的核心連鎖因素？
(A) 磁碟損壞導致分頁資料遺失  
(B) CPU 速度過快，記憶體匯流排頻寬跟不上  
(C) 行程分配到的實體分框數不足以容納其當前的局部性工作集（Working Set）  
(D) 系統過度使用區域替換（Local Replacement）而非全域替換  

**Q2.** [Hard] 當作業系統偵測到 CPU 利用率極低且分頁磁碟設備（Paging Device）佇列極度壅塞時，最適當的排程介入處置方式為何？
(A) 提高多元程式規劃程度（Degree of Multiprogramming），讓更多行程進入 CPU 競爭  
(B) 降低多元程式規劃程度，將部分行程 Swap out 並釋放其 Frame  
(C) 重新格式化磁碟 Swap 分割區  
(D) 將所有行程的分頁表大小減半  

👉 [查看本節練習題答案與詳細解析](#ans-sec-4)

---

<a id="sec-5"></a>

### 5. 核心記憶體配置機制 (Allocating Kernel Memory) 📄 [Slide 56 ~ 65]

> 📍 **講義對應範圍**：[OS-ch07.ppt](./../../Reference/NCU_Classes/作業系統/OS-ch07.ppt) Slide 56 ~ 65

#### 📌 核心概念

作業系統核心（Kernel）自身的記憶體配置需求與一般使用者行程截然不同：

1. **實體連續性要求**：許多核心資料結構需要與底層硬體裝置直接透過 DMA（Direct Memory Access）互動，**硬體 DMA 通常要求記憶體實體位址必須連續**，無法透過分頁表跳轉。
2. **微型結構頻繁配置**：核心經常需要頻繁建立與銷毀極小的資料結構（如 PCB、行程信號遮罩、檔案描述符、核心執行緒堆疊，大小常僅數十至數百 Bytes）。若每次都分配一個 4 KB Page，內部碎裂將極其驚人。
因此核心專門採用兩種高效的記憶體配置架構：**夥伴系統（Buddy System）** 與 **平板配置器（Slab Allocator）**。

#### 📐 關鍵公式 / 定理

1. **夥伴系統 (Buddy System)**：
   - 記憶體以固定大小且為 **2 的次方（Power-of-2 Allocator）** 進行配置（如 4 KB, 8 KB, 16 KB, ..., 1024 KB）。
   - **分割機制**：當收到大小為 $S$ 的請求時，向上取最近的 2 的次方 $2^k$。若目前現有區塊大於 $2^k$，則均分為兩個大小相同的「夥伴區塊（Buddies）」，重複遞迴分割直到大小剛好為 $2^k$。
   - **合併機制 (Coalescing)**：當某個區塊被釋放時，核心檢查其相鄰的同級「夥伴」是否也處於空閒狀態。若是，則立即**合併為大一倍的連續區塊**。
   - **缺點**：因為必須向上對齊 2 的次方，容易產生高達近 50% 的**內部碎裂**（例如請求 33 KB 必須分配 64 KB 區塊）。

2. **平板配置器 (Slab Allocator, Linux 核心標竿)**：
   為徹底消除微小結構的內部碎裂而設計。
   - **快取區 (Cache)**：核心為每一種常用特定資料結構各建一個獨立 Cache（例如 `task_struct cache`、`inode cache`、`mm_struct cache`）。
   - **平板 (Slab)**：每個 Cache 由一個或多個 Slab 組成，Slab 是由一個或多個實體連續分頁組成的空間。
   - **物件 (Object)**：每個 Slab 被預先精確劃分成若干個與目標結構大小完全吻合的**物件空間（Objects）**。
   - **狀態管理**：Slab 具有三種狀態：`Full`（全滿）、`Empty`（全空）、`Partial`（部分填滿）。配置請求到達時直接從 `Partial`（或 `Empty`）指派預先初始化好的物件，釋放時標記為可用，**零內部碎裂，且無須重複進行結構初始化開銷**！

#### 💡 重要觀念提醒

| 機制 | 配置單位 | 內部碎裂 | 外部碎裂 | 核心特色 |
| :--- | :--- | :---: | :---: | :--- |
| **Buddy System** | 2 的次方大小區塊 | **較大（最高接近 50%）** | 較小（快速 Coalescing） | 實體連續，快速二元位址合併 |
| **Slab Allocator** | 特定資料結構的物件大小 | **極小（幾乎為零）** | 無 | 預先初始化物件池，速度極快 |

#### 📊 範例

**【題目】** 某夥伴系統（Buddy System）初始有一塊 256 KB 的連續記憶體。
現依序發生以下事件：
(1) 行程 A 請求 20 KB；(2) 行程 B 請求 60 KB；(3) 行程 A 釋放其記憶體。
請追蹤各步驟的記憶體分割與合併狀態。

**【逐步解題】**

1. **初始狀態**：`[256 KB]`
2. **行程 A 請求 20 KB**：
   - 20 KB 向上對齊為 32 KB ($2^5$)。
   - 256 KB 分割為兩個夥伴：`[128 KB] [128 KB]`
   - 第一個 128 KB 分割為：`[64 KB] [64 KB]`
   - 第一個 64 KB 分割為：`[32 KB] [32 KB]`
   - 將第一個 32 KB 配給 A。
   - 記憶體結構：`[A: 32 KB] [空: 32 KB] [空: 64 KB] [空: 128 KB]`
3. **行程 B 請求 60 KB**：
   - 60 KB 向上對齊為 64 KB ($2^6$)。
   - 直接將現有的 `[空: 64 KB]` 分配給 B。
   - 記憶體結構：`[A: 32 KB] [空: 32 KB] [B: 64 KB] [空: 128 KB]`
4. **行程 A 釋放記憶體**：
   - A 釋放其 32 KB。檢查其夥伴（相鄰的 `[空: 32 KB]`），發現空閒！
   - 立即合併（Coalesce）：$32 + 32 = 64\text{ KB}$。
   - 檢查該 64 KB 的夥伴：相鄰的是 `[B: 64 KB]`（已被使用，無法合併！）。
   - 最終記憶體結構：`[空: 64 KB] [B: 64 KB] [空: 128 KB]`。

<a id="q-sec-5"></a>

#### ✏️ 練習題

**Q1.** [Medium] 關於 Linux 核心中的平板配置器（Slab Allocator），下列敘述何者**錯誤**？
(A) Slab 是由一或多個實體上連續的分頁所構成  
(B) 每一種核心資料結構（如 process descriptor）都有專屬對應的快取區（Cache）  
(C) 物件配置時必須向上對齊為 2 的次方大小，因此會有較嚴重的內部碎裂  
(D) Slab Allocator 能避免核心頻繁配置與銷毀物件時重複進行初始化的額外開銷  

**Q2.** [Hard] 某夥伴系統現有 512 KB 區塊。若有一核心驅動程式先後請求 $P_1 = 35\text{ KB}$、$P_2 = 130\text{ KB}$，則在配置完成後，系統中內部碎裂（Internal Fragmentation）的總和大小為多少 KB？
(A) 29 KB  
(B) 155 KB  
(C) 165 KB  
(D) 126 KB  

👉 [查看本節練習題答案與詳細解析](#ans-sec-5)

---

## 📋 本章重點速記表

| # | 觀念 / 機制 | 講義出處 | 一句話定義 | 核心公式 / 關鍵規則 |
| :-- | :--- | :---: | :--- | :--- |
| 1 | **虛擬記憶體** | Slide 3~8 | 邏輯與實體解耦，程式部分載入即可執行 | 突破實體 RAM 限制，提升多元程式規劃度 |
| 2 | **Page Fault** | Slide 11~15 | CPU 存取未進駐實體記憶體的分頁所引發的中斷 | 經由 OS 走 6 大步驟從磁碟 Swap 調入 |
| 3 | **Demand Paging EAT** | Slide 16~18 | 包含 Page Fault 嚴重懲罰時間的平均存取時間 | $\text{EAT} = (1-p)t_m + p \cdot t_{pf}$ |
| 4 | **Copy-on-Write** | Slide 20~22 | fork 時共享唯讀 Frame，待寫入修改時才複製 | 大幅降低行程建立開銷 |
| 5 | **Belady 異常** | Slide 30~32 | 分配更多 Frame，Page Fault 次數反而增加 | FIFO 會產生；Stack 演算法（OPT, LRU）絕不會產生 |
| 6 | **OPT 最佳演算法** | Slide 33~34 | 淘汰未來最長時間不被使用的頁面 | 理論最佳標竿，無法實作 |
| 7 | **LRU 演算法** | Slide 35~37 | 淘汰過去最久未被使用的頁面 | 效果接近 OPT，以計數器或堆疊實作 |
| 8 | **Clock 演算法** | Slide 38~40 | 利用 Reference Bit 給予二次機會的時鐘走訪 | 現代 OS 最普遍採用的 LRU 近似解法 |
| 9 | **Thrashing** | Slide 47~50 | 系統耗損所有時間在做 Page Swapping 的癱瘓現象 | 發生主因：分配框數小於當前 Working Set |
| 10 | **Working-Set** | Slide 51~55 | 行程在最近 $\Delta$ 時間內所存取的相異頁面集合 | 當 $\sum WSS_i > m$ 時必發生 Thrashing，需掛起行程 |
| 11 | **Slab Allocator** | Slide 59~60 | 專為核心微型結構設計的預配置物件池快取 | 零內部碎裂，極速分配核心記憶體 |

---

## 🃏 考前速查卡片

| 正面 (問題) | 背面 (答案) |
| :--- | :--- |
| 什麼是堆疊演算法 (Stack Algorithm)？ | 任何配置 $N$ 個 Frame 能保留的頁面集合，永遠是配置 $N+1$ 個 Frame 能保留頁面集合的子集；保證絕不出現 Belady 異常。 |
| 為什麼 CPU 利用率極低時，作業系統可能誤判而引發更嚴重的 Thrashing？ | OS 的排程機制看見 CPU 空閒，誤以為系統工作量不足，因而引進更多行程，進一步瓜分本已不足的 Frame，導致集體 Fault。 |
| 時鐘演算法中，若指針繞了一整圈都沒找到 Reference bit 為 0 的頁面，會發生什麼事？ | 指針走過時會將所有遇到的 1 清為 0，因此繞完一圈後所有頁面皆變為 0，最終會退化為挑選起始頁面淘汰（類似 FIFO）。 |
| 為什麼核心記憶體不能直接用一般的使用者分頁機制配置？ | 核心驅動常需直接控制硬體進行 DMA 傳輸，要求實體位址連續；且核心資料結構微小，傳統分頁會造成巨大內部碎裂。 |

---

## ⚠️ 本章常見考試陷阱

1. **計算 Demand Paging EAT 時的單位轉換**：
   - 陷阱：主記憶體存取為奈秒（$\text{ns} = 10^{-9}\text{ s}$），磁碟 Page Fault 處理時間為毫秒（$\text{ms} = 10^{-3}\text{ s}$）。
   - 正確觀念：計算時務必統一化為相同單位（通常統一轉為 $\text{ns}$，差距為 $10^6$ 倍）。
2. **Belady 異常與 LRU 的關係**：
   - 陷阱：題目問「增加 Frame 數是否保證 Page Fault 必定減少？」
   - 正確觀念：若採用 LRU 或 OPT，只能保證「不會增加（即小於或等於）」；若採用 FIFO，則「可能增加」！
3. **Dirty Bit (Modify Bit) 對 Page Replacement 的影響**：
   - 陷阱：誤以為所有被淘汰的頁面都必須寫回磁碟。
   - 正確觀念：若頁面在進入記憶體後未被寫入修改（`Dirty bit = 0`），直接釋放 Frame 即可，無須磁碟寫入 I/O，處理時間減半！

---

## 📊 本章練習題統計

| 難度 | 題數 |
| :--- | :---: |
| Easy | 0 |
| Medium | 5 |
| Hard | 5 |
| **合計** | **10** |

---

<a id="ans-sec-1"></a>

## 🔑 本章練習題答案與詳細解析 (Answer Key)

### Section 1 練習題解析

**Q1 答案：(C)**  

- **詳細解析**：
  - (A) 錯誤：Page Fault 是正常的需求分頁機制，代表目標頁面目前在磁碟上，OS 會負責調入而非終止行程。
  - (B) 錯誤：純需求分頁在剛啟動時實體記憶體無任何頁面，因此初期的 Page Fault 頻率極高，之後隨局部性穩定而下降。
  - (C) 正確：Page Fault 處理完畢後，硬體會精確重新執行被中斷的那條指令（Instruction Restart）。
  - (D) 錯誤：Valid-Invalid bit 是表示是否已在實體記憶體，邏輯位址是否越界依然需要檢查。
- ↩️ [返回 Section 1 題目](#q-sec-1)

**Q2 答案：(A)**  

- **詳細解析**：
  - 平均 Page Fault 處理時間 $t_{pf} = 0.7 \times 5\text{ ms} + 0.3 \times 10\text{ ms} = 3.5 + 3.0 = 6.5\text{ ms} = 6,500,000\text{ ns}$。
  - $\text{EAT} = (1 - p) \times 100 + p \times 6,500,000 = 100 + 6,499,900p \le 200$。
  - $6,499,900p \le 100 \implies p \le \frac{100}{6,499,900} \approx 1.538 \times 10^{-5}$。
  - 選 (A)。
- ↩️ [返回 Section 1 題目](#q-sec-1)

---

<a id="ans-sec-2"></a>

### Section 2 練習題解析

**Q1 答案：(B)**  

- **詳細解析**：
  - (A) 錯誤：COW 不會預先複製到 Swap，而是在記憶體中標記頁面為唯讀共享。
  - (B) 正確：只有在真正發出寫入修改時，觸發 Protection Trap，OS 才分配新 Frame 進行單頁複製。
  - (C) 錯誤：COW 核心保護對象正是可讀寫的資料段與堆疊段；程式碼段本身本來就是唯讀的，無須 COW 即可永久共享。
  - (D) 錯誤：父行程無須等待，能正常與子行程並行執行（會等待的是 `vfork()`）。
- ↩️ [返回 Section 2 題目](#q-sec-2)

---

<a id="ans-sec-3"></a>

### Section 3 練習題解析

**Q1 答案：(C)**  

- **詳細解析**：
  - (A) 錯誤：這是對 Thrashing 的混淆描述。
  - (B) 錯誤：Stack Algorithm 數學上嚴格證明「絕不」產生 Belady 異常。
  - (C) 正確：Belady's Anomaly 的標準定義即為增加分配的 Frame 數反而引致更多 Page Fault。
  - (D) 錯誤：LRU 是標準堆疊演算法，絕無 Belady 異常。
- ↩️ [返回 Section 3 題目](#q-sec-3)

**Q2 答案：(A)**  

- **詳細解析**：
  - 指針從 $P_A$ 開始：
    1. 檢查 $P_A$：Ref bit $= 1$，給予二次機會，將其清為 $0$（變為 $P_A(0)$），指針移向 $P_B$。
    2. 檢查 $P_B$：Ref bit $= 0$，找到犧牲者！
  - 故 $P_B$ 被淘汰替換為 $P_E$（$P_E$ 的 Ref bit 設為 1）。
  - 替換後，時鐘指針前進一格，停留在下一個候選頁面 $P_C$。
  - 選 (A)。
- ↩️ [返回 Section 3 題目](#q-sec-3)

---

<a id="ans-sec-4"></a>

### Section 4 練習題解析

**Q1 答案：(C)**  

- **詳細解析**：Thrashing 的根本原因是行程分配到的 Frame 數小於其當前執行所必須的局部性工作集（$\text{Allocated Frames} < WSS$），導致每一次指令存取都觸發 Page Fault，全系統所有進程都在排隊等待磁碟換頁。故選 (C)。  
- ↩️ [返回 Section 4 題目](#q-sec-4)

**Q2 答案：(B)**  

- **詳細解析**：CPU 利用率極低且分頁設備佇列爆滿，是系統陷入 **Thrashing** 的標準特徵。此時絕不能增加新行程（A 做法正是造成惡性循環的元兇）；正確解法是立即**降低多元程式規劃程度（Decrease degree of multiprogramming）**，暫停部分行程並 Swapped out，將搶奪的 Frame 歸還剩餘行程，讓其湊齊完整工作集完成執行。故選 (B)。  
- ↩️ [返回 Section 4 題目](#q-sec-4)

---

<a id="ans-sec-5"></a>

### Section 5 練習題解析

**Q1 答案：(C)**  

- **詳細解析**：Slab Allocator 是直接根據核心特定資料結構的實際大小精準劃分 Object（例如 `inode` 物件大小剛好等於 `struct inode`），**完全沒有向上對齊 2 的次方的限制**，因此其最著名的特性就是**幾乎零內部碎裂**。故 (C) 敘述錯誤，選 (C)。  
- ↩️ [返回 Section 5 題目](#q-sec-5)

**Q2 答案：(B)**  

- **詳細解析**：
  - 初始為 512 KB。
  - $P_1$ 請求 $35\text{ KB}$：向上對齊至 2 的次方為 $64\text{ KB}$ ($2^6$)。
    - 內部碎裂 $= 64 - 35 = 29\text{ KB}$。
  - $P_2$ 請求 $130\text{ KB}$：向上對齊至 2 的次方為 $256\text{ KB}$ ($2^8$)。
    - 內部碎裂 $= 256 - 130 = 126\text{ KB}$。
  - 系統總內部碎裂 $= 29 + 126 = 155\text{ KB}$！故選 (B)。
- ↩️ [返回 Section 5 題目](#q-sec-5)
