# 作業系統 (Operating Systems) — 教材總覽

> 📅 最新更新日期：2026-12-19  
> 📂 來源目錄：[Reference/NCU_Classes/作業系統/](./../../Reference/NCU_Classes/作業系統/)  
> 👨‍🏫 授課體系：NCU CSIE / IM 經典恐龍書體系 (Abraham Silberschatz et al.)  
> 📄 共 8 份講義（全書 8 份章節已全數生成完畢：含期中 Ch1~Ch5 與期末 Ch6~Ch8）  

---

## 📚 章節目錄與進度

| 章節 | 考試階段 | 來源檔案 | 知識點核心 | 狀態 | 教材連結 |
| :--- | :---: | :--- | :--- | :---: | :---: |
| **Chapter 1** | 期中考 | [OS-ch01.ppt](./../../Reference/NCU_Classes/作業系統/OS-ch01.ppt) | 作業系統角色、中斷與 DMA 架構、儲存階層、雙重模式與特權保護指令、定時器 | ✅ 已完成 | [開啟 Chapter 1 教材](./Chapter_1_教材.md) |
| **Chapter 2** | 期中考 | [OS-ch02.ppt](./../../Reference/NCU_Classes/作業系統/OS-ch02.ppt) | 行程概念、記憶體四分區、PCB 與排程佇列、Context Switch、fork/exec/wait、IPC (共享記憶體 vs. 訊息傳遞) | ✅ 已完成 | [開啟 Chapter 2 教材](./Chapter_2_教材.md) |
| **Chapter 3** | 期中考 | [OS-ch03.ppt](./../../Reference/NCU_Classes/作業系統/OS-ch03.ppt) | CPU-I/O Burst、排程五大準則、FCFS (護航效應)、SJF/SRTF (指數平滑)、Priority (Aging)、RR (時間片選取)、MLFQ、即時排程 (RMS vs. EDF) | ✅ 已完成 | [開啟 Chapter 3 教材](./Chapter_3_教材.md) |
| **Chapter 4** | 期中考 | [OS-ch04.ppt](./../../Reference/NCU_Classes/作業系統/OS-ch04.ppt) | 執行緒共享 vs. 私有項目、多核心程式設計 (資料 vs. 任務平行)、阿姆達爾定律、執行緒模型 (1:1, M:1, M:M)、隱式執行緒 (Thread Pools, OpenMP, GCD) | ✅ 已完成 | [開啟 Chapter 4 教材](./Chapter_4_教材.md) |
| **Chapter 5** | 期中考 | [OS-ch05.ppt](./../../Reference/NCU_Classes/作業系統/OS-ch05.ppt) | 死結四大必要條件、資源配置圖 (RAG)、死結預防 (遞增排序破除環)、死結避免 (安全狀態與銀行家演算法)、死結偵測與復原、鴕鳥策略 | ✅ 已完成 | [開啟 Chapter 5 教材](./Chapter_5_教材.md) |
| **Chapter 6** | **期末考** | [OS-ch06.ppt](./../../Reference/NCU_Classes/作業系統/OS-ch06.ppt) (全 58 頁 / Slide 1~58) | 位址綁定三階段、MMU 重定位、動態載入/連結、連續記憶體配置 (First/Best/Worst Fit)、內部與外部碎裂、分段架構、基本分頁與 TLB、多層/雜湊/倒置分頁表 | ✅ **全新完成** | [開啟 Chapter 6 教材](./Chapter_6_教材.md) |
| **Chapter 7** | **期末考** | [OS-ch07.ppt](./../../Reference/NCU_Classes/作業系統/OS-ch07.ppt) (全 65 頁 / Slide 1~65) | 需求分頁 (Demand Paging)、Page Fault 6 步驟、EAT 公式、Copy-on-Write (fork/vfork)、頁面替換 (FIFO Belady 異常、OPT、LRU、Clock 演算法)、分框配置、Thrashing 與 Working Set Model、核心記憶體 (Buddy System, Slab Allocator) | ✅ **全新完成** | [開啟 Chapter 7 教材](./Chapter_7_教材.md) |
| **Chapter 8** | **期末考** | [OS-ch08.ppt](./../../Reference/NCU_Classes/作業系統/OS-ch08.ppt) (全 37 頁 / Slide 1~37) | 磁盤實體結構 (Platter, Track, Sector, Cylinder)、存取時間 (Seek Time, Rotational Latency, Transfer)、磁碟排程演算法 (FCFS, SSTF, SCAN, C-SCAN, LOOK, C-LOOK)、低階格式化、壞軌處理、Swap 空間管理、RAID 架構 (RAID 0, 1, 4, 5, 6, RAID 10 vs 01) | ✅ **全新完成** | [開啟 Chapter 8 教材](./Chapter_8_教材.md) |
| ⚡ **期末速記** | **期末考** | **Ch6 · Ch7 · Ch8 全覆蓋** | 54 核心考點背誦表、必考公式與申論流程、PPT 原題數值、遮答案默背與進度追蹤 | 🔥 已發布 | [📱 開啟期末互動背誦網頁](./OS_期末背誦表.html) / [📄 閱讀期末背誦表 Markdown](./OS_期末背誦表.md) |

---

## 🗺️ 跨章節知識關聯圖

```mermaid
graph TD
    CH1["Chapter 1: 系統導論與架構<br>(中斷、DMA、雙重模式、特權指令保護)"] --> CH2["Chapter 2: 行程觀念與 IPC<br>(記憶體佈局、PCB、fork/exec、共享記憶體 vs 訊息)"]
    CH2 --> CH3["Chapter 3: CPU 排程演算法<br>(Short-term 排程、甘特圖、FCFS、SJF、RR、即時排程)"]
    CH2 --> CH4["Chapter 4: 多執行緒程式設計<br>(輕量化排程單位、資源共享、多核心平行、Amdahl 定律)"]
    CH2 --> CH5["Chapter 5: 死結原理與應對<br>(資源競爭、四大條件、銀行家演算法、等待圖)"]
    CH3 --> CH5
    CH4 --> CH5

    CH2 --> CH6["Chapter 6: 主記憶體管理策略<br>(位址綁定、MMU、連續配置、分段、分頁與 TLB)"]
    CH6 --> CH7["Chapter 7: 虛擬記憶體管理<br>(需求分頁、Page Fault 六步、COW、替換演算法、Thrashing、Working Set)"]
    CH7 --> CH8["Chapter 8: 大量儲存系統與磁碟排程<br>(Seek Time、磁碟排程 SSTF/SCAN/C-LOOK、壞軌備用、RAID 0/1/5/6/10)"]

    %% 章節節點點擊跳轉事件
    click CH1 href "./Chapter_1_教材.md" "👉 開啟 Chapter 1 教材"
    click CH2 href "./Chapter_2_教材.md" "👉 開啟 Chapter 2 教材"
    click CH3 href "./Chapter_3_教材.md" "👉 開啟 Chapter 3 教材"
    click CH4 href "./Chapter_4_教材.md" "👉 開啟 Chapter 4 教材"
    click CH5 href "./Chapter_5_教材.md" "👉 開啟 Chapter 5 教材"
    click CH6 href "./Chapter_6_教材.md" "👉 開啟 Chapter 6 教材"
    click CH7 href "./Chapter_7_教材.md" "👉 開啟 Chapter 7 教材"
    click CH8 href "./Chapter_8_教材.md" "👉 開啟 Chapter 8 教材"
```

---

## 🎯 全科考前必背精選清單

1. **核心 (Kernel) 與 Bootstrap 流程**：Kernel 是電腦開機後無時無刻常駐執行的單一核心程式。Bootstrap 儲存於 ROM/EPROM 韌體（BIOS/UEFI），負責初始化硬體並從磁碟載入 OS 核心至記憶體。
2. **中斷與直接記憶體存取 (DMA)**：OS 本質為中斷驅動。DMA 允許週邊控制器直接在本地緩衝區與主記憶體間大批搬移資料塊，一個區塊僅產生一次中斷，大幅解放 CPU。
3. **雙重模式 (Dual-Mode Operation)**：硬體 Mode Bit（0 為 Kernel、1 為 User）。特權指令（如修改模式位元、停用中斷、直接 I/O、設定 Timer）僅限 Kernel Mode 執行；使用者透過觸發軟體陷阱（Trap / System Call）受控切入核心。
4. **行程記憶體四分區佈局**：Text（程式碼，唯讀）、Data（全域/靜態變數）、Heap（動態配置向高位址增長）、Stack（函式區域變數與返回位址，向低位址增長）。
5. **行程控制表 (PCB) 與內文切換 (Context Switch)**：PCB 記錄 PC、暫存器、狀態與排程資訊。Context Switch 是純系統開銷 (Pure Overhead)。
6. **`fork()` 與 Copy-on-Write (COW)**：`fork()` 父回傳子 PID、子回傳 0。透過 COW 延遲實體頁面複製，僅在寫入時分配新 Frame，大幅優化行程建立效能。
7. **排程最佳性與護航效應**：SJF/SRTF 具備最小平均等待時間；Convoy Effect 是 FCFS 中長 CPU-bound 行程卡在前端，導致短行程與 I/O 設備利用率暴跌。
8. **阿姆達爾定律 (Amdahl's Law)**：$\text{Speedup} \le \frac{1}{S + \frac{1 - S}{N}}$，極限加速比嚴格受限於必須循序執行的比例 $S$。
9. **死結四大必要條件 (Coffman Conditions)**：互斥、持有並等待、不可搶佔、循環等待。同時成立才會發生死結；打破任一條件即可預防死結。
10. **位址綁定與 MMU**：Execution-time 綁定允許行程在記憶體中動態移動；MMU 執行硬體動態對映 $\text{Physical} = \text{Logical} + \text{Base}$。
11. **碎裂問題與分頁**：連續配置與分段會產生外部碎裂（可透過 Compaction 整理）；分頁將實體與邏輯切為固定大小的 Frame 與 Page，徹底消除外部碎裂，僅在最後一頁留有平均半頁的內部碎裂。
12. **TLB 快取與 EAT**：$\text{EAT} = \alpha (\epsilon + t_m) + (1-\alpha)(\epsilon + 2t_m)$。
13. **Page Fault 處理**：存取 `invalid` 頁面觸發中斷，OS 經 6 大步驟從磁碟調入頁面並更新分頁表，最後重啟指令。
14. **頁面替換演算法**：FIFO 具有 Belady 異常（Frame 增加但 Fault 增加）；OPT 為理論最佳；LRU 為堆疊演算法（絕無 Belady 異常）；Clock 演算法利用 Reference Bit 提供高性價比的 LRU 近似。
15. **系統抖動 (Thrashing)**：當行程分配的 Frame 數小於當前 Working Set，系統將陷入頻繁換頁泥淖；需透過減少多元程式規劃度（掛起部分行程）降解。
16. **磁碟存取時間與排程**：$\text{Access Time} = \text{Seek Time} + \text{Rotational Latency} + \text{Transfer Time}$。SSTF 容易飢餓；SCAN 為電梯雙向走訪；C-LOOK 抵達該方向最後請求即折返，為實務最優解。
17. **RAID 容錯架構**：RAID 0 純條帶無容錯；RAID 1 鏡像備份；RAID 5 區塊條帶 + 分散式同位檢查（可壞 1 顆，利用率 $(N-1)/N$）；RAID 6 雙重校驗（可壞 2 顆）；RAID 10 可靠度遠高於 RAID 01。
