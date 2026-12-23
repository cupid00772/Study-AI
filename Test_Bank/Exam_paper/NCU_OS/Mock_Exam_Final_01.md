# NCU 115-1 作業系統期末全真模擬考卷 #01 (Operating Systems Final Mock Exam)

> **課程**：國立中央大學 作業系統 (IM2046*，陳以錚 教授，Silberschatz 恐龍書體系)
> **對應正式考試**：**2026-12-24 (四) 09:10**（志希館 I-204）
> **範圍**：**Ch6** (Memory-Management Strategies)、**Ch7** (Virtual-Memory Management)、**Ch8** (Mass-Storage Systems)｜含跨章節與易忘考點回馬槍
> **題型與計分**：混合題型（Part I 單選 10 題 × 3 分 = 30 分 ＋ Part II 計算／追蹤／申論 8 大題 = 70 分），滿分 **100 分**（目標分數：**85–90 分**）
> **建議作答時間**：**80 分鐘**

## 測驗說明區（作答前必讀）

1. **雙階段無提示作答規範**：本卷採閉卷模擬，作答期間**禁止查閱講義 PPT、背誦表、筆記或電子裝置**。計算題請保留必要分數或至小數點後兩位，並清楚寫出中間推導步驟（無步驟或單位錯誤將扣部分分數）。
2. **信心狀態盲檢**：交卷前，請於每題旁標註信心狀態：`會寫` / `靠猜` / `忘記公式`。**即使答對但標記「靠猜」或「忘記公式」，考後一律視為實質弱點檢討。**
3. **圈選關鍵字紀律**：注意題幹中的 `NOT` / `FALSE`、`byte` vs. `bit`、`MB` vs. `KB`、`ms` vs. `ns`、邊界等號（`<` vs. `≤`）以及磁頭移動方向。
4. **互動模式**：本卷同步提供 Task Commander 互動試卷 [Mock_Exam_Final_01.exam.json](./Mock_Exam_Final_01.exam.json)（Part I 自動批改，Part II 支援步驟自評與計時）。完成後再開啟解答 [Answers_Final_01.md](./Answers_Final_01.md)。

---

## Part I: Conceptual & Trap-Check Multiple-Choice Questions（10 題 × 3 分 = 30 分）

*每題只有一個最佳答案，答錯不倒扣。*

### Q1.

Which of the following statements about **address binding** and **logical vs. physical addresses** is **CORRECT**?

- **A.** In load-time address binding, logical addresses and physical addresses are distinct, and a process can be freely relocated to another physical region during execution without hardware support.
- **B.** In compile-time address binding, the compiler generates relocatable code so that changing the starting physical address only requires reloading the program into memory.
- **C.** Logical (virtual) and physical addresses are identical in compile-time and load-time binding schemes, whereas they differ in execution-time binding, which requires hardware support such as an MMU.
- **D.** Dynamic relocation using a relocation (base) register and a limit register allows a user program to directly inspect its own physical addresses, while legal logical addresses satisfy `0 <= addr <= limit`.

`[ ] 會寫  [ ] 靠猜  [ ] 忘記公式  ｜  作答：____`

### Q2.

Which of the following statements regarding **dynamic loading**, **dynamic linking**, and **swapping** is **CORRECT**?

- **A.** Dynamic loading does not require special operating system support because it is implemented through program design, whereas dynamic linking uses a stub and relies on the OS to check whether a shared library routine is already in the process's address space.
- **B.** Dynamic linking combines all system libraries into the executable binary image at compile time, making patching shared libraries easier without recompiling applications.
- **C.** If a process is swapped out to the backing store, it must always be swapped back into the exact same physical address regardless of which address-binding scheme is used.
- **D.** In swapping, the transfer time is fixed and independent of the size of the process being swapped, and pending I/O buffers in user space never pose a hazard during swap-out.

`[ ] 會寫  [ ] 靠猜  [ ] 忘記公式  ｜  作答：____`

### Q3.

Which of the following statements comparing **contiguous memory allocation**, **segmentation**, and **paging** is **FALSE**?

- **A.** Under contiguous variable-partition allocation, the 50-percent rule observed in first-fit analysis estimates that given $N$ allocated blocks, roughly $0.5N$ blocks are lost to fragmentation—meaning about $1/3$ of memory may be unusable.
- **B.** Compaction can eliminate external fragmentation in variable-partition systems only when address binding is performed dynamically at execution time.
- **C.** Pure paging eliminates external fragmentation by dividing logical and physical memory into fixed-size blocks (pages and frames), though internal fragmentation may still occur in the last page of a process.
- **D.** Pure segmentation completely eliminates external fragmentation because segments correspond to logical units of a program, and segment lengths are fixed as powers of two.

`[ ] 會寫  [ ] 靠猜  [ ] 忘記公式  ｜  作答：____`

### Q4.

Which of the following statements about **page table hardware and advanced page table structures** is **CORRECT**?

- **A.** When a TLB entry does not contain an Address-Space Identifier (ASID), the OS may safely keep all TLB entries across context switches without flushing them because virtual page numbers are globally unique across processes.
- **B.** An inverted page table maintains one entry per real physical frame rather than per logical page of each process, which reduces page-table memory overhead but makes lookup slower (often accelerated by hashing) and complicates shared memory mapping.
- **C.** A hashed page table is designed primarily for 16-bit logical address spaces, where each hash-chain node stores only the physical frame number and no virtual page number comparison is needed.
- **D.** On a machine without a TLB, storing a single-level page table in main memory via PTBR requires only one memory access for each data/instruction fetch.

`[ ] 會寫  [ ] 靠猜  [ ] 忘記公式  ｜  作答：____`

### Q5.

Which of the following statements about **demand paging**, **pure demand paging**, and **Copy-on-Write (COW)** is **FALSE**?

- **A.** A lazy swapper that operates on pages rather than entire processes is called a pager, and pure demand paging starts a process with zero pages in memory so that every page is faulted in only on first reference.
- **B.** Hardware support for demand paging requires a page table with a valid–invalid bit, secondary memory (swap space), and the ability to restart an instruction after a page fault is resolved.
- **C.** Under Copy-on-Write (COW), parent and child processes initially share the same physical pages after `fork()`; a physical page copy is created only when either process attempts to modify that shared page.
- **D.** `vfork()` suspends the parent process and gives the child an immediate full physical copy of the parent's address space, making `vfork()` slower than traditional `fork()` when the child promptly calls `exec()`.

`[ ] 會寫  [ ] 靠猜  [ ] 忘記公式  ｜  作答：____`

### Q6.

Which of the following statements regarding **page-replacement algorithms** is **CORRECT**?

- **A.** Belady's anomaly occurs in LRU and Optimal algorithms when more frames are allocated, whereas FIFO is immune to it because FIFO is a stack algorithm.
- **B.** In the enhanced second-chance algorithm using ordered pair `(reference bit, modify bit)`, the preferred replacement priority order from best (evict first) to worst (evict last) is `(0, 0) → (0, 1) → (1, 0) → (1, 1)`.
- **C.** In the LFU (Least Frequently Used) replacement algorithm, a page with a very small reference count is kept in memory on the reasoning that it was probably just brought in and has yet to be used.
- **D.** Implementing exact LRU requires no special hardware support or table/stack maintenance overhead, making it cheaper to update on every memory reference than the Clock (second-chance) algorithm.

`[ ] 會寫  [ ] 靠猜  [ ] 忘記公式  ｜  作答：____`

### Q7.

A multitasking system exhibits **very low CPU utilization** alongside **extremely high disk swap activity** because processes do not have enough frames to hold their active localities (**thrashing**). Which of the following actions or statements is **CORRECT**?

- **A.** The OS should decrease the degree of multiprogramming (e.g., suspend or swap out one or more processes) so remaining processes receive enough frames to satisfy $\sum WSS_i \le m$; using local or priority replacement can also help contain thrashing.
- **B.** To raise CPU utilization immediately, the long-term scheduler should admit additional ready processes from disk into main memory.
- **C.** Global replacement guarantees consistent per-process execution times and completely prevents one process from stealing frames from another process.
- **D.** Under Page-Fault Frequency (PFF) control, if a process's actual page-fault rate falls below the lower threshold, the OS should allocate additional frames to that process.

`[ ] 會寫  [ ] 靠猜  [ ] 忘記公式  ｜  作答：____`

### Q8.

Which of the following statements comparing **kernel memory allocation** strategies (**Buddy System** vs. **Slab Allocator**) is **CORRECT**?

- **A.** The Buddy System eliminates internal fragmentation completely by allocating arbitrary byte-exact chunks, whereas the Slab Allocator suffers severe internal fragmentation from rounding every request up to the next power of two.
- **B.** The Buddy System prevents coalescing of adjacent free blocks to maximize security, whereas the Slab Allocator allocates kernel objects solely from non-contiguous virtual user pages.
- **C.** The Buddy System allocates memory in power-of-two units allowing rapid coalescing of unused buddies (with internal fragmentation as its drawback), while the Slab Allocator creates per-data-structure caches composed of physically contiguous slabs to provide fast allocation with no fragmentation.
- **D.** Neither the Buddy System nor the Slab Allocator can satisfy device I/O requests that require physically contiguous memory.

`[ ] 會寫  [ ] 靠猜  [ ] 忘記公式  ｜  作答：____`

### Q9.

Which of the following statements regarding **mass-storage structure and attachment** is **FALSE**?

- **A.** Low-level formatting divides a disk into sectors and creates a 1-dimensional array of logical blocks mapped sequentially from the outermost cylinder inward; bad sectors disrupt the simple logical-to-physical mapping.
- **B.** A SCSI bus can attach up to 16 devices (initiator and targets) on a cable, where each target can have up to 8 logical units (LUNs), and Fibre Channel (FC) switched fabric uses a 24-bit address space commonly used as the basis for SANs.
- **C.** NAS (Network-Attached Storage) provides remote file-system access over an IP network via protocols such as NFS and CIFS, whereas iSCSI carries block-level SCSI commands over an IP network.
- **D.** Magnetic tape provides random-access latency comparable to magnetic disks, which is why modern operating systems prefer magnetic tape over SSDs for active virtual-memory swap partitions.

`[ ] 會寫  [ ] 靠猜  [ ] 忘記公式  ｜  作答：____`

### Q10.

Which of the following statements regarding **RAID, ZFS, and stable-storage implementation** is **CORRECT**?

- **A.** Standard RAID (such as RAID 1 or RAID 5) automatically detects and corrects silent data corruption caused by buggy firmware or bit flips in unchanged sectors without needing additional file-system checksums.
- **B.** Solaris ZFS stores checksums of all data and metadata (together with object pointers) to detect and repair silent corruption, and replaces fixed partitions/volumes with pooled storage shared across file systems; meanwhile, stable storage replicates writes across two independent physical blocks and declares a write complete only after both succeed.
- **C.** In stable-storage disk writes, a *partial failure* means the failure occurred before the write began so the previous block value on disk remains completely intact.
- **D.** Adding a hot-spare disk to a RAID array reduces the mean time to failure (MTTF) of each individual disk, thereby eliminating the need for backups or replication.

`[ ] 會寫  [ ] 靠猜  [ ] 忘記公式  ｜  作答：____`

---

## Part II: Calculation, Address Translation & Algorithm Tracing（8 大題，共 70 分）

*請完整寫出推導過程、表格與最終結果，並檢查單位與邊界條件。*

### Q11. [Ch6] Segmentation, Paging & Dynamic Storage Allocation（8 分）

**(a) (3 分)** 某系統採用分段（Segmentation），`STLR = 4`，分段表內容如下：

| Segment | Base | Limit |
| :---: | :---: | :---: |
| 0 | 250 | 500 |
| 1 | 2300 | 140 |
| 2 | 90 | 100 |
| 3 | 1327 | 580 |

請判斷下列 5 個邏輯位址 `<s, d>` 是否合法；若合法，算出對應實體位址，若非法，寫明觸發陷阱原因（`TRAP` 與違規條件）：
`<0, 420>`、`<1, 140>`、`<2, 85>`、`<3, 600>`、`<4, 10>`。

**(b) (3 分)** 某系統採分頁（Paging），邏輯位址為 **32 bits**，頁面大小為 **4 KB (`4,096 bytes`)**。
1. 一個大小為 **`105,310 bytes`** 的行程共需要幾個分頁（Pages）？其**內部碎裂（Internal Fragmentation）**為多少 bytes？
2. 若分頁表中 `page 3` 對應 `frame 0x1A`（十六進位），則邏輯位址 `0x00003A4C` 轉換後的**實體位址（十六進位）**為何？

**(c) (2 分)** 記憶體依序有五個空閒洞（Holes）：**`150 KB, 500 KB, 220 KB, 300 KB, 600 KB`**。現依序收到四個配置請求：**`212 KB, 417 KB, 112 KB, 426 KB`**。分別追蹤 **First-fit**、**Best-fit**、**Worst-fit** 的配置結果，並說明哪一種策略能成功滿足全部 4 個請求？失敗者體現了何種碎裂現象？

`[ ] 會寫  [ ] 靠猜  [ ] 忘記公式`

---

### Q12. [Ch6] Multi-Level Page Tables, TLB EAT, TLB Reach & Inverted Page Table（9 分）

**(a) (3 分)** 考慮 **32-bit** 邏輯位址空間、頁面大小 **`4 KB` (`2^12 bytes`)**、每個 Page Table Entry (PTE) 佔 **`4 bytes`**：
1. 單層分頁表（Single-level page table）每個行程需佔用多少記憶體（以 MB 表示）？
2. 若改採**兩層分頁表（Two-level paging）**，且每個內層分頁表（Inner page table）恰好填滿一個 `4 KB` 分頁，請寫出邏輯位址 `(p1, p2, d)` 各欄位的位元數。
3. 若 TLB 有 **`128` 筆項目**，比較頁面大小為 `4 KB` 與 `16 KB` 時各自的 **TLB Reach**。

**(b) (3 分)** 假設記憶體存取時間為 **`100 ns`**、TLB 查詢時間為 **`15 ns`**、TLB 命中率（Hit ratio）為 **`90%`**。請分別計算下列兩種架構的 **Effective Access Time (EAT)**（單位：`ns`）：
1. **單層分頁表**（Single-level paging）
2. **兩層分頁表**（Two-level paging，假設 TLB Miss 時需查閱外層與內層分頁表各一次再存取資料）

**(c) (3 分)** 若某機器具 **`16 GB`** 實體記憶體、頁面大小 **`4 KB`**、每個 **Inverted Page Table** 項目佔 **`8 bytes`**（含 PID 與虛擬頁號等資訊）：
1. 整套系統的 Inverted Page Table 總共需佔用多少 MB？
2. 相較於每個行程各維護一張分頁表，Inverted Page Table 有何**主要優點**與**兩項缺點／限制**？

`[ ] 會寫  [ ] 靠猜  [ ] 忘記公式`

---

### Q13. [Ch7] Demand Paging: Page Fault Steps & Performance Degradation Limit（10 分）

**(a) (4 分)** 當程式存取到一個在分頁表中 `valid-invalid bit = i` 的頁面時，請依序寫出作業系統處理 **Page Fault** 的 **6 大標準步驟**（需明確涵蓋「檢查內部表格區分非法位址或僅不在記憶體」與「重啟指令」）。

**(b) (6 分)** 某 Demand Paging 系統中，正常主記憶體存取時間為 **`100 ns`**。發生 Page Fault 時：
- 若被置換頁面為 **clean**（未修改，只需 swap-in），平均服務時間為 **`4 ms`**；
- 若被置換頁面為 **dirty**（已修改，需先 swap-out 再 swap-in），平均服務時間為 **`12 ms`**。

假設被置換的頁面有 **`75%`** 是 **dirty**（其餘 25% 為 clean），且上述服務時間已包含所有 trap、排隊與指令重啟開銷。請計算：
1. 加權平均 Page Fault 服務時間（單位：`ms` 與 `ns`）。
2. 當 Page Fault 率為 $p = 10^{-4}$（每 10,000 次記憶體存取發生 1 次 Page Fault）時，**EAT** 為多少 `ns`？相較正常記憶體存取慢了幾倍（Slowdown factor）？
3. 若要求效能退化**低於 `20%`**（即 `EAT < 120 ns`），可容許的**最大 Page Fault 率 $p_{\max}$** 為何？（亦即平均每幾次存取最多只能發生 1 次 Page Fault？）

`[ ] 會寫  [ ] 靠猜  [ ] 忘記公式`

---

### Q14. [Ch7] Page Replacement Tracing & Belady's Anomaly（10 分）

給定頁面參考字串（Reference String，共 12 次存取）：

> **`2, 3, 2, 1, 5, 2, 4, 5, 3, 2, 5, 2`**

系統分配給該行程 **`3` 個初始為空的 Frames**。

**(a) (8 分)** 請分別畫出以下 4 種演算法的逐步追蹤表（需標示每步是否 Hit/Miss、汰換哪一頁及最終狀態），並列出各自總 **Page Faults 數**（每種演算法 2 分）：
1. **FIFO**
2. **LRU**
3. **Optimal (OPT)**（若有多個頁面後續皆不再出現，優先汰換**較早載入**者）
4. **Clock (Second-Chance)**（明確約定：3 個槽位組成環狀緩衝區；**每次新頁載入時 `reference bit = 1`，指標 `hand` 移至下一格**；**Hit 時將該頁 `reference bit` 設為 `1`，`hand` 不動**；**Miss 且已滿時從 `hand` 開始掃描，遇 `1` 清為 `0` 並前移，遇 `0` 立即汰換、寫入新頁並設 `1`、`hand` 前移一格**）

**(b) (2 分)** 以經典序列 **`1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5`** 為例，計算 **FIFO** 在 **`3 frames`** 與 **`4 frames`** 下各自的 Page Faults 數，說明這展現了什麼現象，以及為何 **LRU** 與 **OPT** 絕對不會出現此現象？

`[ ] 會寫  [ ] 靠猜  [ ] 忘記公式`

---

### Q15. [Ch7] Working-Set Model, Program Structure & Buddy System（9 分）

**(a) (3 分)** 已知某行程的頁面參考序列（索引 `t = 1` 到 `16`）：

`t`: `1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16`
`p`: `2  6  1  5  7  7  7  5  1  6  2  3  4  4  3  4`

若工作集視窗大小 $\Delta = 5$，定義 $WS(t)$ 為**包含第 $t$ 次存取在內、最近 $\Delta$ 次存取**的不重複頁面集合：
1. 求 $WS(5)$、$WS(10)$、$WS(16)$ 及其大小 $|WS(t)|$。
2. 說明 $\Delta$ 設得過小與過大各有何問題？系統發生 **Thrashing** 的判斷不等式為何？

**(b) (3 分)** 某系統頁面大小為 **`1 KB` (`1,024 bytes`)**，整數 `int` 佔 **`4 bytes`**。二維陣列 `int data[256][256];` 以**列優先（Row-major）**方式連續存放（每列恰好佔滿 1 頁）。假設作業系統採用 Demand Paging 且僅分配給該行程 **`1` 個空 Frame**，比較下列兩段初始化程式碼各會產生幾次 **Page Faults**？並簡述原因：

```c
// Program A
for (int j = 0; j < 256; j++)
    for (int i = 0; i < 256; i++)
        data[i][j] = 0;

// Program B
for (int i = 0; i < 256; i++)
    for (int j = 0; j < 256; j++)
        data[i][j] = 0;
```

**(c) (3 分)** 核心記憶體採 **Buddy System**，初始有一塊 **`512 KB`** 連續空間 `[0, 512)`。請依序追蹤下列配置與釋放操作（寫出每次配置區塊起訖區間、大小與內部碎裂，以及釋放時每次合併過程與最終空閒區塊清單）：
1. 配置 `P1 = 50 KB`
2. 配置 `P2 = 110 KB`
3. 配置 `P3 = 20 KB`
4. 釋放 `P1`
5. 釋放 `P3`

`[ ] 會寫  [ ] 靠猜  [ ] 忘記公式`

---

### Q16. [Ch8] Magnetic Disk Performance Calculation（8 分）

某傳統機械硬碟（HDD）規格如下（本題統一採十進位單位：$1\text{ KB} = 10^3\text{ Bytes}$，$1\text{ MB} = 10^6\text{ Bytes}$）：
- 主軸轉速：**`10,000 RPM`**
- 平均搜尋時間（Average seek time）：**`6.00 ms`**
- 控制器開銷（Controller overhead）：**`0.20 ms`**
- 實際有效傳輸率（Effective transfer rate）：**`100 MB/s`**

**(a) (4 分)** 請計算此硬碟的：(1) 旋轉一圈所需時間（`ms`）、(2) 平均旋轉延遲（`ms`）、(3) 平均存取時間 / Positioning time（`ms`）、(4) 單次連續讀取一個 **`16 KB`** 區塊的總平均 I/O 時間（`ms`）。

**(b) (4 分)** 若上述 `16 KB` 資料分散在磁碟上 **4 個不連續位置**，改以 **4 次隨機 `4 KB` 讀取**完成（每次皆須重新承擔完整 seek、平均旋轉延遲與控制器開銷）：
1. 計算總平均 I/O 時間（`ms`），以及相較於單次連續讀取 `16 KB` 慢了幾倍？
2. 指出定位時間（seek + rotational latency）在單次 `16 KB` I/O 中佔比約多少 %，並說明為何 **SSD** 在隨機 I/O 場景遠勝 HDD？

`[ ] 會寫  [ ] 靠猜  [ ] 忘記公式`

---

### Q17. [Ch8] Disk Scheduling Algorithms Tracing（9 分）

某磁碟共有 **`200` 個磁柱**（編號 **`0` 到 `199`**）。當前磁頭位於磁柱 **`60`**，且**前一次**服務的磁柱為 **`48`**（即目前正往**磁柱編號增加 / `199` 方向**移動）。待服務的請求佇列依到達順序為：

> **`95, 180, 34, 119, 11, 123, 62, 64`**

請分別寫出下列 6 種磁碟排程演算法的**完整磁頭移動序列**與**總移動磁柱數（Total Head Movement）**（每項 1.5 分；本題採 Silberschatz 課本標準約定：**C-SCAN 的 `199 → 0` 返回跳躍與 C-LOOK 的「最遠請求 → 最小請求」返回跳躍皆計入總移動磁柱數**，若有等距情況取磁柱編號較小者）：

1. **FCFS**
2. **SSTF**
3. **SCAN**（Elevator）
4. **C-SCAN**
5. **LOOK**
6. **C-LOOK**

`[ ] 會寫  [ ] 靠猜  [ ] 忘記公式`

---

### Q18. [Ch8] RAID Capacity, MTTDL & RAID 1+0 vs. RAID 0+1 Reliability Proof（7 分）

**(a) (3 分)** 現有 **`8` 顆相同的 `2 TB` 硬碟**，請填寫下表比較各 RAID 等級的可用容量（TB）、空間利用率（%）與**保證可同時容錯損壞的硬碟顆數**（若有「視損壞位置而定」的上限，請一併註明）：

| RAID 等級 | 可用容量 (TB) | 空間利用率 (%) | 保證可容錯顆數 (與最佳情況上限) |
| :---: | :---: | :---: | :---: |
| RAID 0 | | | |
| RAID 1 | | | |
| RAID 5 | | | |
| RAID 6 | | | |
| RAID 1+0 | | | |

**(b) (2 分)** 單組 **RAID 1 鏡像硬碟對**（兩顆獨立故障之硬碟），若單顆硬碟 **`MTTF = 200,000` 小時**、**`MTTR = 20` 小時**，請依講義公式計算該鏡像組的**平均資料遺失時間（MTTDL）**（分別以「小時」與「年」表示，1 年以 `8,760` 小時計）。

**(c) (2 分)** 使用 **4 顆相同硬碟**建立 **RAID 0+1**（Mirrored Stripes）與 **RAID 1+0**（Striped Mirrors）。假設任意一顆硬碟已先故障且尚未替換，其後其餘 3 顆中再隨機壞掉 1 顆。請推導並比較兩種架構**發生資料遺失的條件機率**，指出哪一種架構較可靠及原因。

`[ ] 會寫  [ ] 靠猜  [ ] 忘記公式`

