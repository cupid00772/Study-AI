import os
import re

def update_file(path, replacements):
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    initial = content
    for old, new in replacements:
        if old not in content:
            print(f"[WARNING] In {path}, target string not found:\n{old[:100]}...")
        else:
            content = content.replace(old, new)
            
    if content != initial:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"[SUCCESS] Updated {path}")
    else:
        print(f"[NO CHANGE] {path}")

# =========================================================================
# 1. 作業系統 Chapter 6
# =========================================================================
os_ch6_replacements = [
    # Header
    (
        '> 📄 **參考講義**：[OS-ch06.ppt](./../../Reference/NCU_Classes/作業系統/OS-ch06.ppt)',
        '> 📄 **參考講義**：[OS-ch06.ppt](./../../Reference/NCU_Classes/作業系統/OS-ch06.ppt)（全 58 頁 / Slide 1 ~ 58）'
    ),
    # Tree Diagram
    (
        'Root --> Sec1["1. 背景與位址綁定<br>(Address Binding & MMU)"]',
        'Root --> Sec1["1. 背景與位址綁定<br>(Address Binding & MMU)<br>📄 Slide 3 ~ 16"]'
    ),
    (
        'Root --> Sec2["2. 連續記憶體配置與碎裂<br>(Contiguous Allocation & Fragmentation)"]',
        'Root --> Sec2["2. 連續記憶體配置與碎裂<br>(Contiguous Allocation & Fragmentation)<br>📄 Slide 17 ~ 23"]'
    ),
    (
        'Root --> Sec3["3. 分段機制<br>(Segmentation Architecture)"]',
        'Root --> Sec3["3. 分段機制<br>(Segmentation Architecture)<br>📄 Slide 24 ~ 30"]'
    ),
    (
        'Root --> Sec4["4. 基本分頁機制與 TLB<br>(Paging Architecture & Hardware Support)"]',
        'Root --> Sec4["4. 基本分頁機制與 TLB<br>(Paging Architecture & Hardware Support)<br>📄 Slide 31 ~ 47"]'
    ),
    (
        'Root --> Sec5["5. 分頁表結構設計<br>(Page Table Structures)"]',
        'Root --> Sec5["5. 分頁表結構設計<br>(Page Table Structures)<br>📄 Slide 48 ~ 58"]'
    ),
    # Checklist
    (
        '- [ ] [1. 背景與位址綁定 (Address Binding, MMU, Dynamic Linking)](#sec-1)',
        '- [ ] [1. 背景與位址綁定 (Address Binding, MMU, Dynamic Linking) 📄 (Slide 3 ~ 16)](#sec-1)'
    ),
    (
        '- [ ] [2. 連續記憶體配置與碎裂 (First/Best/Worst Fit, Internal vs External Fragmentation)](#sec-2)',
        '- [ ] [2. 連續記憶體配置與碎裂 (First/Best/Worst Fit, Internal vs External Fragmentation) 📄 (Slide 17 ~ 23)](#sec-2)'
    ),
    (
        '- [ ] [3. 分段機制 (Segmentation, Segment Table, Base/Limit)](#sec-3)',
        '- [ ] [3. 分段機制 (Segmentation, Segment Table, Base/Limit) 📄 (Slide 24 ~ 30)](#sec-3)'
    ),
    (
        '- [ ] [4. 基本分頁機制與 TLB (Paging, Page/Frame, TLB & EAT Calculation)](#sec-4)',
        '- [ ] [4. 基本分頁機制與 TLB (Paging, Page/Frame, TLB & EAT Calculation) 📄 (Slide 31 ~ 47)](#sec-4)'
    ),
    (
        '- [ ] [5. 分頁表結構設計 (Hierarchical Paging, Hashed Page Table, Inverted Page Table)](#sec-5)',
        '- [ ] [5. 分頁表結構設計 (Hierarchical Paging, Hashed Page Table, Inverted Page Table) 📄 (Slide 48 ~ 58)](#sec-5)'
    ),
    # Section Headings & Callouts
    (
        '### 1. 背景與位址綁定 (Address Binding & Memory Management Unit)\n\n#### 📌 核心概念',
        '### 1. 背景與位址綁定 (Address Binding & Memory Management Unit) 📄 [Slide 3 ~ 16]\n\n> 📍 **講義對應範圍**：[OS-ch06.ppt](./../../Reference/NCU_Classes/作業系統/OS-ch06.ppt) Slide 3 ~ 16\n\n#### 📌 核心概念'
    ),
    (
        '### 2. 連續記憶體配置與碎裂 (Contiguous Allocation & Fragmentation)\n\n#### 📌 核心概念',
        '### 2. 連續記憶體配置與碎裂 (Contiguous Allocation & Fragmentation) 📄 [Slide 17 ~ 23]\n\n> 📍 **講義對應範圍**：[OS-ch06.ppt](./../../Reference/NCU_Classes/作業系統/OS-ch06.ppt) Slide 17 ~ 23\n\n#### 📌 核心概念'
    ),
    (
        '### 3. 分段機制 (Segmentation Architecture)\n\n#### 📌 核心概念',
        '### 3. 分段機制 (Segmentation Architecture) 📄 [Slide 24 ~ 30]\n\n> 📍 **講義對應範圍**：[OS-ch06.ppt](./../../Reference/NCU_Classes/作業系統/OS-ch06.ppt) Slide 24 ~ 30\n\n#### 📌 核心概念'
    ),
    (
        '### 4. 基本分頁機制與 TLB (Paging Architecture & Hardware Support)\n\n#### 📌 核心概念',
        '### 4. 基本分頁機制與 TLB (Paging Architecture & Hardware Support) 📄 [Slide 31 ~ 47]\n\n> 📍 **講義對應範圍**：[OS-ch06.ppt](./../../Reference/NCU_Classes/作業系統/OS-ch06.ppt) Slide 31 ~ 47\n\n#### 📌 核心概念'
    ),
    (
        '### 5. 分頁表結構設計 (Page Table Structures)\n\n#### 📌 核心概念',
        '### 5. 分頁表結構設計 (Page Table Structures) 📄 [Slide 48 ~ 58]\n\n> 📍 **講義對應範圍**：[OS-ch06.ppt](./../../Reference/NCU_Classes/作業系統/OS-ch06.ppt) Slide 48 ~ 58\n\n#### 📌 核心概念'
    ),
    # Summary Table
    (
        '''## 📋 本章重點速記表

| # | 觀念 / 機制 | 一句話定義 | 核心公式 / 關鍵規則 |
| :-- | :--- | :--- | :--- |
| 1 | **位址綁定** | 將程式邏輯位址映射至實體記憶體位址的過程 | Execution-time 綁定才允許執行中動態移位（需 MMU） |
| 2 | **MMU** | 硬體記憶體管理單元，負責動態位址轉換 | $\\text{Physical} = \\text{Logical} + \\text{Base}$ |
| 3 | **First-Fit** | 挑選第一個大小充足的可用孔洞 | 配置速度最快，總體利用率最佳 |
| 4 | **Best-Fit** | 挑選滿足需求且剩餘最小的孔洞 | 容易產生大量極小、難以再利用的零碎外部孔洞 |
| 5 | **外部碎裂** | 總空閒量充足但因不連續而無法分配 | 採用分頁（Paging）或壓實（Compaction）解決 |
| 6 | **內部碎裂** | 配置區塊大於所需，多餘空間在塊內閒置 | 分頁機制每個行程最後一頁平均浪費半頁 |
| 7 | **分段機制** | 依邏輯模組（Code/Data/Stack）劃分的二維定址 | $\\langle s, d \\rangle$，先檢查 $d < \\text{Limit}$，再計算 $\\text{Base} + d$ |
| 8 | **分頁機制** | 將記憶體切為固定大小 Page 與 Frame 的一維定址 | 徹底消除外部碎裂；$\\langle p, d \\rangle \\to \\langle f, d \\rangle$ |
| 9 | **TLB 快取** | 存放高頻分頁表項目的關聯式硬體快取 | $\\text{EAT} = \\alpha (\\epsilon + t_m) + (1-\\alpha)(\\epsilon + 2t_m)$ |
| 10 | **倒置分頁表** | 以實體 Frame 為索引的全域單一分頁表 | 節省 RAM 空間，但查表慢且不易實作記憶體共享 |''',
        '''## 📋 本章重點速記表

| # | 觀念 / 機制 | 講義出處 | 一句話定義 | 核心公式 / 關鍵規則 |
| :-- | :--- | :---: | :--- | :--- |
| 1 | **位址綁定** | Slide 6~8 | 將程式邏輯位址映射至實體記憶體位址的過程 | Execution-time 綁定才允許執行中動態移位（需 MMU） |
| 2 | **MMU** | Slide 9~11 | 硬體記憶體管理單元，負責動態位址轉換 | $\\text{Physical} = \\text{Logical} + \\text{Base}$ |
| 3 | **First-Fit** | Slide 21 | 挑選第一個大小充足的可用孔洞 | 配置速度最快，總體利用率最佳 |
| 4 | **Best-Fit** | Slide 21 | 挑選滿足需求且剩餘最小的孔洞 | 容易產生大量極小、難以再利用的零碎外部孔洞 |
| 5 | **外部碎裂** | Slide 22~23 | 總空閒量充足但因不連續而無法分配 | 採用分頁（Paging）或壓實（Compaction）解決 |
| 6 | **內部碎裂** | Slide 37 | 配置區塊大於所需，多餘空間在塊內閒置 | 分頁機制每個行程最後一頁平均浪費半頁 |
| 7 | **分段機制** | Slide 24~30 | 依邏輯模組（Code/Data/Stack）劃分的二維定址 | $\\langle s, d \\rangle$，先檢查 $d < \\text{Limit}$，再計算 $\\text{Base} + d$ |
| 8 | **分頁機制** | Slide 31~38 | 將記憶體切為固定大小 Page 與 Frame 的一維定址 | 徹底消除外部碎裂；$\\langle p, d \\rangle \\to \\langle f, d \\rangle$ |
| 9 | **TLB 快取** | Slide 39~43 | 存放高頻分頁表項目的關聯式硬體快取 | $\\text{EAT} = \\alpha (\\epsilon + t_m) + (1-\\alpha)(\\epsilon + 2t_m)$ |
| 10 | **倒置分頁表** | Slide 57~58 | 以實體 Frame 為索引的全域單一分頁表 | 節省 RAM 空間，但查表慢且不易實作記憶體共享 |'''
    )
]

# =========================================================================
# 2. 作業系統 Chapter 7
# =========================================================================
os_ch7_replacements = [
    # Header
    (
        '> 📄 **參考講義**：[OS-ch07.ppt](./../../Reference/NCU_Classes/作業系統/OS-ch07.ppt)',
        '> 📄 **參考講義**：[OS-ch07.ppt](./../../Reference/NCU_Classes/作業系統/OS-ch07.ppt)（全 65 頁 / Slide 1 ~ 65）'
    ),
    # Tree Diagram
    (
        'Root --> Sec1["1. 虛擬記憶體與需求分頁<br>(Virtual Memory & Demand Paging)"]',
        'Root --> Sec1["1. 虛擬記憶體與需求分頁<br>(Virtual Memory & Demand Paging)<br>📄 Slide 3 ~ 19"]'
    ),
    (
        'Root --> Sec2["2. 寫入時複製技術<br>(Copy-on-Write, COW)"]',
        'Root --> Sec2["2. 寫入時複製技術<br>(Copy-on-Write, COW)<br>📄 Slide 20 ~ 22"]'
    ),
    (
        'Root --> Sec3["3. 頁面替換演算法<br>(Page Replacement Algorithms)"]',
        'Root --> Sec3["3. 頁面替換演算法<br>(Page Replacement Algorithms)<br>📄 Slide 23 ~ 42"]'
    ),
    (
        'Root --> Sec4["4. 分框配置與系統抖動<br>(Frame Allocation & Thrashing)"]',
        'Root --> Sec4["4. 分框配置與系統抖動<br>(Frame Allocation & Thrashing)<br>📄 Slide 43 ~ 55"]'
    ),
    (
        'Root --> Sec5["5. 核心記憶體配置機制<br>(Kernel Memory Allocation)"]',
        'Root --> Sec5["5. 核心記憶體配置機制<br>(Kernel Memory Allocation)<br>📄 Slide 56 ~ 65"]'
    ),
    # Checklist
    (
        '- [ ] [1. 虛擬記憶體與需求分頁 (Demand Paging, 6 Steps of Page Fault, EAT with Page Fault)](#sec-1)',
        '- [ ] [1. 虛擬記憶體與需求分頁 (Demand Paging, 6 Steps of Page Fault, EAT with Page Fault) 📄 (Slide 3 ~ 19)](#sec-1)'
    ),
    (
        '- [ ] [2. 寫入時複製技術 (Copy-on-Write, fork vs vfork)](#sec-2)',
        '- [ ] [2. 寫入時複製技術 (Copy-on-Write, fork vs vfork) 📄 (Slide 20 ~ 22)](#sec-2)'
    ),
    (
        '- [ ] [3. 頁面替換演算法 (FIFO & Belady\'s Anomaly, OPT, LRU, Second-Chance / Clock)](#sec-3)',
        '- [ ] [3. 頁面替換演算法 (FIFO & Belady\'s Anomaly, OPT, LRU, Second-Chance / Clock) 📄 (Slide 23 ~ 42)](#sec-3)'
    ),
    (
        '- [ ] [4. 分框配置與系統抖動 (Frame Allocation, Thrashing, Working-Set Model, PFF)](#sec-4)',
        '- [ ] [4. 分框配置與系統抖動 (Frame Allocation, Thrashing, Working-Set Model, PFF) 📄 (Slide 43 ~ 55)](#sec-4)'
    ),
    (
        '- [ ] [5. 核心記憶體配置機制 (Buddy System, Slab Allocation)](#sec-5)',
        '- [ ] [5. 核心記憶體配置機制 (Buddy System, Slab Allocation) 📄 (Slide 56 ~ 65)](#sec-5)'
    ),
    # Section Headings & Callouts
    (
        '### 1. 虛擬記憶體與需求分頁 (Virtual Memory & Demand Paging)\n\n#### 📌 核心概念',
        '### 1. 虛擬記憶體與需求分頁 (Virtual Memory & Demand Paging) 📄 [Slide 3 ~ 19]\n\n> 📍 **講義對應範圍**：[OS-ch07.ppt](./../../Reference/NCU_Classes/作業系統/OS-ch07.ppt) Slide 3 ~ 19\n\n#### 📌 核心概念'
    ),
    (
        '### 2. 寫入時複製技術 (Copy-on-Write, COW)\n\n#### 📌 核心概念',
        '### 2. 寫入時複製技術 (Copy-on-Write, COW) 📄 [Slide 20 ~ 22]\n\n> 📍 **講義對應範圍**：[OS-ch07.ppt](./../../Reference/NCU_Classes/作業系統/OS-ch07.ppt) Slide 20 ~ 22\n\n#### 📌 核心概念'
    ),
    (
        '### 3. 頁面替換演算法 (Page Replacement Algorithms)\n\n#### 📌 核心概念',
        '### 3. 頁面替換演算法 (Page Replacement Algorithms) 📄 [Slide 23 ~ 42]\n\n> 📍 **講義對應範圍**：[OS-ch07.ppt](./../../Reference/NCU_Classes/作業系統/OS-ch07.ppt) Slide 23 ~ 42\n\n#### 📌 核心概念'
    ),
    (
        '### 4. 分框配置與系統抖動 (Frame Allocation & Thrashing)\n\n#### 📌 核心概念',
        '### 4. 分框配置與系統抖動 (Frame Allocation & Thrashing) 📄 [Slide 43 ~ 55]\n\n> 📍 **講義對應範圍**：[OS-ch07.ppt](./../../Reference/NCU_Classes/作業系統/OS-ch07.ppt) Slide 43 ~ 55\n\n#### 📌 核心概念'
    ),
    (
        '### 5. 核心記憶體配置機制 (Allocating Kernel Memory)\n\n#### 📌 核心概念',
        '### 5. 核心記憶體配置機制 (Allocating Kernel Memory) 📄 [Slide 56 ~ 65]\n\n> 📍 **講義對應範圍**：[OS-ch07.ppt](./../../Reference/NCU_Classes/作業系統/OS-ch07.ppt) Slide 56 ~ 65\n\n#### 📌 核心概念'
    ),
    # Summary Table
    (
        '''## 📋 本章重點速記表

| # | 觀念 / 機制 | 一句話定義 | 核心公式 / 關鍵規則 |
| :-- | :--- | :--- | :--- |
| 1 | **虛擬記憶體** | 邏輯與實體解耦，程式部分載入即可執行 | 突破實體 RAM 限制，提升多元程式規劃度 |
| 2 | **Page Fault** | CPU 存取未進駐實體記憶體的分頁所引發的中斷 | 經由 OS 走 6 大步驟從磁碟 Swap 調入 |
| 3 | **Demand Paging EAT** | 包含 Page Fault 嚴重懲罰時間的平均存取時間 | $\\text{EAT} = (1-p)t_m + p \\cdot t_{pf}$ |
| 4 | **Copy-on-Write** | fork 時共享唯讀 Frame，待寫入修改時才複製 | 大幅降低行程建立開銷 |
| 5 | **Belady 異常** | 分配更多 Frame，Page Fault 次數反而增加 | FIFO 會產生；Stack 演算法（OPT, LRU）絕不會產生 |
| 6 | **OPT 最佳演算法** | 淘汰未來最長時間不被使用的頁面 | 理論最佳標竿，無法實作 |
| 7 | **LRU 演算法** | 淘汰過去最久未被使用的頁面 | 效果接近 OPT，以計數器或堆疊實作 |
| 8 | **Clock 演算法** | 利用 Reference Bit 給予二次機會的時鐘走訪 | 現代 OS 最普遍採用的 LRU 近似解法 |
| 9 | **Thrashing** | 系統耗損所有時間在做 Page Swapping 的癱瘓現象 | 發生主因：分配框數小於當前 Working Set |
| 10 | **Working-Set** | 行程在最近 $\\Delta$ 時間內所存取的相異頁面集合 | 當 $\\sum WSS_i > m$ 時必發生 Thrashing，需掛起行程 |
| 11 | **Slab Allocator** | 專為核心微型結構設計的預配置物件池快取 | 零內部碎裂，極速分配核心記憶體 |''',
        '''## 📋 本章重點速記表

| # | 觀念 / 機制 | 講義出處 | 一句話定義 | 核心公式 / 關鍵規則 |
| :-- | :--- | :---: | :--- | :--- |
| 1 | **虛擬記憶體** | Slide 3~8 | 邏輯與實體解耦，程式部分載入即可執行 | 突破實體 RAM 限制，提升多元程式規劃度 |
| 2 | **Page Fault** | Slide 11~15 | CPU 存取未進駐實體記憶體的分頁所引發的中斷 | 經由 OS 走 6 大步驟從磁碟 Swap 調入 |
| 3 | **Demand Paging EAT** | Slide 16~18 | 包含 Page Fault 嚴重懲罰時間的平均存取時間 | $\\text{EAT} = (1-p)t_m + p \\cdot t_{pf}$ |
| 4 | **Copy-on-Write** | Slide 20~22 | fork 時共享唯讀 Frame，待寫入修改時才複製 | 大幅降低行程建立開銷 |
| 5 | **Belady 異常** | Slide 30~32 | 分配更多 Frame，Page Fault 次數反而增加 | FIFO 會產生；Stack 演算法（OPT, LRU）絕不會產生 |
| 6 | **OPT 最佳演算法** | Slide 33~34 | 淘汰未來最長時間不被使用的頁面 | 理論最佳標竿，無法實作 |
| 7 | **LRU 演算法** | Slide 35~37 | 淘汰過去最久未被使用的頁面 | 效果接近 OPT，以計數器或堆疊實作 |
| 8 | **Clock 演算法** | Slide 38~40 | 利用 Reference Bit 給予二次機會的時鐘走訪 | 現代 OS 最普遍採用的 LRU 近似解法 |
| 9 | **Thrashing** | Slide 47~50 | 系統耗損所有時間在做 Page Swapping 的癱瘓現象 | 發生主因：分配框數小於當前 Working Set |
| 10 | **Working-Set** | Slide 51~55 | 行程在最近 $\\Delta$ 時間內所存取的相異頁面集合 | 當 $\\sum WSS_i > m$ 時必發生 Thrashing，需掛起行程 |
| 11 | **Slab Allocator** | Slide 59~60 | 專為核心微型結構設計的預配置物件池快取 | 零內部碎裂，極速分配核心記憶體 |'''
    )
]

# =========================================================================
# 3. 作業系統 Chapter 8
# =========================================================================
os_ch8_replacements = [
    # Header
    (
        '> 📄 **參考講義**：[OS-ch08.ppt](./../../Reference/NCU_Classes/作業系統/OS-ch08.ppt)',
        '> 📄 **參考講義**：[OS-ch08.ppt](./../../Reference/NCU_Classes/作業系統/OS-ch08.ppt)（全 37 頁 / Slide 1 ~ 37）'
    ),
    # Tree Diagram
    (
        'Root --> Sec1["1. 磁碟實體結構與存取時間<br>(Disk Physical Structure & Access Time)"]',
        'Root --> Sec1["1. 磁碟實體結構與存取時間<br>(Disk Physical Structure & Access Time)<br>📄 Slide 3 ~ 15"]'
    ),
    (
        'Root --> Sec2["2. 磁碟排程演算法<br>(Disk Scheduling Algorithms)"]',
        'Root --> Sec2["2. 磁碟排程演算法<br>(Disk Scheduling Algorithms)<br>📄 Slide 16 ~ 27"]'
    ),
    (
        'Root --> Sec3["3. 磁碟管理與置換空間<br>(Disk Management & Swap Space)"]',
        'Root --> Sec3["3. 磁碟管理與置換空間<br>(Disk Management & Swap Space)<br>📄 Slide 10~12, 36~37"]'
    ),
    (
        'Root --> Sec4["4. RAID 容錯磁碟陣列架構<br>(RAID Storage Architecture)"]',
        'Root --> Sec4["4. RAID 容錯磁碟陣列架構<br>(RAID Storage Architecture)<br>📄 Slide 28 ~ 35"]'
    ),
    # Checklist
    (
        '- [ ] [1. 磁碟實體結構與存取時間 (Platter, Track, Cylinder, Seek Time, Latency Calculation)](#sec-1)',
        '- [ ] [1. 磁碟實體結構與存取時間 (Platter, Track, Cylinder, Seek Time, Latency Calculation) 📄 (Slide 3 ~ 15)](#sec-1)'
    ),
    (
        '- [ ] [2. 磁碟排程演算法 (FCFS, SSTF, SCAN, C-SCAN, LOOK, C-LOOK)](#sec-2)',
        '- [ ] [2. 磁碟排程演算法 (FCFS, SSTF, SCAN, C-SCAN, LOOK, C-LOOK) 📄 (Slide 16 ~ 27)](#sec-2)'
    ),
    (
        '- [ ] [3. 磁碟管理與置換空間 (Low-level Formatting, Bad Blocks, Swap Management)](#sec-3)',
        '- [ ] [3. 磁碟管理與置換空間 (Low-level Formatting, Bad Blocks, Swap Management) 📄 (Slide 10~12, 36~37)](#sec-3)'
    ),
    (
        '- [ ] [4. RAID 容錯磁碟陣列架構 (RAID 0, 1, 5, 6, RAID 10 vs RAID 01)](#sec-4)',
        '- [ ] [4. RAID 容錯磁碟陣列架構 (RAID 0, 1, 5, 6, RAID 10 vs RAID 01) 📄 (Slide 28 ~ 35)](#sec-4)'
    ),
    # Section Headings & Callouts
    (
        '### 1. 磁碟實體結構與存取時間 (Disk Physical Structure & Access Time)\n\n#### 📌 核心概念',
        '### 1. 磁碟實體結構與存取時間 (Disk Physical Structure & Access Time) 📄 [Slide 3 ~ 15]\n\n> 📍 **講義對應範圍**：[OS-ch08.ppt](./../../Reference/NCU_Classes/作業系統/OS-ch08.ppt) Slide 3 ~ 15\n\n#### 📌 核心概念'
    ),
    (
        '### 2. 磁碟排程演算法 (Disk Scheduling Algorithms)\n\n#### 📌 核心概念',
        '### 2. 磁碟排程演算法 (Disk Scheduling Algorithms) 📄 [Slide 16 ~ 27]\n\n> 📍 **講義對應範圍**：[OS-ch08.ppt](./../../Reference/NCU_Classes/作業系統/OS-ch08.ppt) Slide 16 ~ 27\n\n#### 📌 核心概念'
    ),
    (
        '### 3. 磁碟管理與置換空間 (Disk Management & Swap-Space Management)\n\n#### 📌 核心概念',
        '### 3. 磁碟管理與置換空間 (Disk Management & Swap-Space Management) 📄 [Slide 10 ~ 12, 36 ~ 37]\n\n> 📍 **講義對應範圍**：[OS-ch08.ppt](./../../Reference/NCU_Classes/作業系統/OS-ch08.ppt) Slide 10 ~ 12, 36 ~ 37（含教科書 Ch12 分區與置換空間架構）\n\n#### 📌 核心概念'
    ),
    (
        '### 4. RAID 容錯磁碟陣列架構 (RAID Storage Architecture)\n\n#### 📌 核心概念',
        '### 4. RAID 容錯磁碟陣列架構 (RAID Storage Architecture) 📄 [Slide 28 ~ 35]\n\n> 📍 **講義對應範圍**：[OS-ch08.ppt](./../../Reference/NCU_Classes/作業系統/OS-ch08.ppt) Slide 28 ~ 35\n\n#### 📌 核心概念'
    ),
    # Summary Table
    (
        '''## 📋 本章重點速記表

| # | 觀念 / 機制 | 一句話定義 | 核心公式 / 關鍵規則 |
| :-- | :--- | :--- | :--- |
| 1 | **尋道時間 (Seek)** | 磁臂移動至目標磁柱所需時間 | 機械硬碟最主要的延遲來源（佔 80% 以上） |
| 2 | **旋轉延遲 (Latency)** | 目標磁區旋轉至磁頭下方的時間 | 平均延遲 $= \\frac{30}{R} \\text{ 秒}$（轉半圈） |
| 3 | **SSTF 排程** | 每次挑尋道距離最近的請求先服務 | 貪婪演算法，容易導致遠端請求飢餓 |
| 4 | **SCAN 排程** | 電梯模型，單向掃描至磁盤端點再折返 | 消除飢餓，但兩端與中央等待時間不均 |
| 5 | **C-SCAN 排程** | 單向服務至端點後全速空車拉回起點 | 提供最均勻的服務等待時間 |
| 6 | **LOOK / C-LOOK** | 抵達該方向「最後一個請求」即折返 | 現代磁碟排程標準實作典範 |
| 7 | **Sector Sparing** | 控制器硬體自動將壞軌重新映射至備用磁區 | 壞軌容錯，作業系統無感 |
| 8 | **RAID 0** | 區塊資料條帶化，無備份 | 空間 100%，效能高，可靠度最差 |
| 9 | **RAID 1** | 完整鏡像備份（Mirroring） | 空間 50%，可靠度高，成本高 |
| 10 | **RAID 5** | 區塊條帶化 + 分散式同位檢查 | 空間 $\\frac{N-1}{N}$，容許壞 1 顆，無單點瓶頸 |
| 11 | **RAID 6** | 雙重同位元檢查 ($P+Q$) | 空間 $\\frac{N-2}{N}$，容許任壞 2 顆硬碟 |
| 12 | **RAID 10** | 先鏡像再條帶化（Mirrored Stripes） | 可靠度與重建安全性遠優於 RAID 01 |''',
        '''## 📋 本章重點速記表

| # | 觀念 / 機制 | 講義出處 | 一句話定義 | 核心公式 / 關鍵規則 |
| :-- | :--- | :---: | :--- | :--- |
| 1 | **尋道時間 (Seek)** | Slide 6 | 磁臂移動至目標磁柱所需時間 | 機械硬碟最主要的延遲來源（佔 80% 以上） |
| 2 | **旋轉延遲 (Latency)** | Slide 6 | 目標磁區旋轉至磁頭下方的時間 | 平均延遲 $= \\frac{30}{R} \\text{ 秒}$（轉半圈） |
| 3 | **SSTF 排程** | Slide 19~20 | 每次挑尋道距離最近的請求先服務 | 貪婪演算法，容易導致遠端請求飢餓 |
| 4 | **SCAN 排程** | Slide 21~22 | 電梯模型，單向掃描至磁盤端點再折返 | 消除飢餓，但兩端與中央等待時間不均 |
| 5 | **C-SCAN 排程** | Slide 23~24 | 單向服務至端點後全速空車拉回起點 | 提供最均勻的服務等待時間 |
| 6 | **LOOK / C-LOOK** | Slide 25~27 | 抵達該方向「最後一個請求」即折返 | 現代磁碟排程標準實作典範 |
| 7 | **Sector Sparing** | Slide 10, 12 | 控制器硬體自動將壞軌重新映射至備用磁區 | 壞軌容錯，作業系統無感 |
| 8 | **RAID 0** | Slide 28~30 | 區塊資料條帶化，無備份 | 空間 100%，效能高，可靠度最差 |
| 9 | **RAID 1** | Slide 29~30 | 完整鏡像備份（Mirroring） | 空間 50%，可靠度高，成本高 |
| 10 | **RAID 5** | Slide 29~30 | 區塊條帶化 + 分散式同位檢查 | 空間 $\\frac{N-1}{N}$，容許壞 1 顆，無單點瓶頸 |
| 11 | **RAID 6** | Slide 29~30 | 雙重同位元檢查 ($P+Q$) | 空間 $\\frac{N-2}{N}$，容許任壞 2 顆硬碟 |
| 12 | **RAID 10** | Slide 31 | 先鏡像再條帶化（Mirrored Stripes） | 可靠度與重建安全性遠優於 RAID 01 |'''
    )
]

# =========================================================================
# 4. 統計學 Chapter 5
# =========================================================================
stats_ch5_replacements = [
    # Header
    (
        '> 📄 來源檔案：Chapter 5.pdf (Statistics for Business and Economics, 14e Metric Version)',
        '> 📄 來源檔案：[Chapter 5.pdf](./../../Reference/NCU_Classes/統計學/上學期/Chapter%205.pdf)（全 70 頁 / P.1 ~ P.70） (Statistics for Business and Economics, 14e Metric Version)'
    ),
    (
        '> 🎯 適用考試：期中/期末考核心考點精華教材',
        '> 🎯 適用考試：中央大學統計學課程期末考核心考點精華教材'
    ),
    # Tree Diagram
    (
        'Root --> Sec1["1. 隨機變數本質 (Random Variables)"]',
        'Root --> Sec1["1. 隨機變數本質 (Random Variables)<br>📄 P.5 ~ P.10"]'
    ),
    (
        'Root --> Sec2["2. 離散機率分配與均勻分配 (Distributions & Uniform)"]',
        'Root --> Sec2["2. 離散機率分配與均勻分配 (Distributions & Uniform)<br>📄 P.11 ~ P.18"]'
    ),
    (
        'Root --> Sec3["3. 期望值、變異數與標準差 (Expected Value & Variance)"]',
        'Root --> Sec3["3. 期望值、變異數與標準差 (Expected Value & Variance)<br>📄 P.19 ~ P.24"]'
    ),
    (
        'Root --> Sec4["4. 二元分配、共變異數與資產組合 (Bivariate & Portfolios)"]',
        'Root --> Sec4["4. 二元分配、共變異數與資產組合 (Bivariate & Portfolios)<br>📄 P.25 ~ P.36"]'
    ),
    (
        'Root --> Sec5["5. 二項機率分配 (Binomial Distribution)"]',
        'Root --> Sec5["5. 二項機率分配 (Binomial Distribution)<br>📄 P.37 ~ P.53"]'
    ),
    (
        'Root --> Sec6["6. 卜瓦松機率分配 (Poisson Distribution)"]',
        'Root --> Sec6["6. 卜瓦松機率分配 (Poisson Distribution)<br>📄 P.54 ~ P.62"]'
    ),
    (
        'Root --> Sec7["7. 超幾何機率分配與二項逼近 (Hypergeometric & Approximation)"]',
        'Root --> Sec7["7. 超幾何機率分配與二項逼近 (Hypergeometric & Approximation)<br>📄 P.63 ~ P.70"]'
    ),
    # Checklist
    (
        '- [ ] [1. 隨機變數本質 (Random Variables)](#sec-1)',
        '- [ ] [1. 隨機變數本質 (Random Variables) 📄 (P.5 ~ P.10)](#sec-1)'
    ),
    (
        '- [ ] [2. 離散機率分配與均勻分配 (Distributions & Uniform)](#sec-2)',
        '- [ ] [2. 離散機率分配與均勻分配 (Distributions & Uniform) 📄 (P.11 ~ P.18)](#sec-2)'
    ),
    (
        '- [ ] [3. 期望值、變異數與標準差 (Expected Value & Variance)](#sec-3)',
        '- [ ] [3. 期望值、變異數與標準差 (Expected Value & Variance) 📄 (P.19 ~ P.24)](#sec-3)'
    ),
    (
        '- [ ] [4. 二元分配、共變異數與資產組合 (Bivariate & Portfolios)](#sec-4)',
        '- [ ] [4. 二元分配、共變異數與資產組合 (Bivariate & Portfolios) 📄 (P.25 ~ P.36)](#sec-4)'
    ),
    (
        '- [ ] [5. 二項機率分配 (Binomial Distribution)](#sec-5)',
        '- [ ] [5. 二項機率分配 (Binomial Distribution) 📄 (P.37 ~ P.53)](#sec-5)'
    ),
    (
        '- [ ] [6. 卜瓦松機率分配 (Poisson Distribution)](#sec-6)',
        '- [ ] [6. 卜瓦松機率分配 (Poisson Distribution) 📄 (P.54 ~ P.62)](#sec-6)'
    ),
    (
        '- [ ] [7. 超幾何機率分配與二項逼近 (Hypergeometric & Approximation)](#sec-7)',
        '- [ ] [7. 超幾何機率分配與二項逼近 (Hypergeometric & Approximation) 📄 (P.63 ~ P.70)](#sec-7)'
    ),
    # Section Headings & Callouts
    (
        '### 5.1 隨機變數本質 (Random Variables: Discrete vs. Continuous)\n\n#### 📌 核心概念',
        '### 5.1 隨機變數本質 (Random Variables: Discrete vs. Continuous) 📄 [P.5 ~ P.10]\n\n> 📍 **講義對應範圍**：[Chapter 5.pdf](./../../Reference/NCU_Classes/統計學/上學期/Chapter%205.pdf) P.5 ~ P.10 (Slide 5 ~ 10)\n\n#### 📌 核心概念'
    ),
    (
        '### 5.2 離散機率分配與離散均勻分配 (Discrete Probability Distributions & Uniform Distribution)\n\n#### 📌 核心概念',
        '### 5.2 離散機率分配與離散均勻分配 (Discrete Probability Distributions & Uniform Distribution) 📄 [P.11 ~ P.18]\n\n> 📍 **講義對應範圍**：[Chapter 5.pdf](./../../Reference/NCU_Classes/統計學/上學期/Chapter%205.pdf) P.11 ~ P.18 (Slide 11 ~ 18)\n\n#### 📌 核心概念'
    ),
    (
        '### 5.3 期望值、變異數與標準差 (Expected Value, Variance & Standard Deviation)\n\n#### 📌 核心概念',
        '### 5.3 期望值、變異數與標準差 (Expected Value, Variance & Standard Deviation) 📄 [P.19 ~ P.24]\n\n> 📍 **講義對應範圍**：[Chapter 5.pdf](./../../Reference/NCU_Classes/統計學/上學期/Chapter%205.pdf) P.19 ~ P.24 (Slide 19 ~ 24)\n\n#### 📌 核心概念'
    ),
    (
        '### 5.4 二元機率分配、共變異數與財務資產組合 (Bivariate Distributions, Covariance & Portfolios)\n\n#### 📌 核心概念',
        '### 5.4 二元機率分配、共變異數與財務資產組合 (Bivariate Distributions, Covariance & Portfolios) 📄 [P.25 ~ P.36]\n\n> 📍 **講義對應範圍**：[Chapter 5.pdf](./../../Reference/NCU_Classes/統計學/上學期/Chapter%205.pdf) P.25 ~ P.36 (Slide 25 ~ 36)\n\n#### 📌 核心概念'
    ),
    (
        '### 5.5 二項機率分配 (Binomial Probability Distribution)\n\n#### 📌 核心概念',
        '### 5.5 二項機率分配 (Binomial Probability Distribution) 📄 [P.37 ~ P.53]\n\n> 📍 **講義對應範圍**：[Chapter 5.pdf](./../../Reference/NCU_Classes/統計學/上學期/Chapter%205.pdf) P.37 ~ P.53 (Slide 37 ~ 53)\n\n#### 📌 核心概念'
    ),
    (
        '### 5.6 卜瓦松機率分配 (Poisson Probability Distribution)\n\n#### 📌 核心概念',
        '### 5.6 卜瓦松機率分配 (Poisson Probability Distribution) 📄 [P.54 ~ P.62]\n\n> 📍 **講義對應範圍**：[Chapter 5.pdf](./../../Reference/NCU_Classes/統計學/上學期/Chapter%205.pdf) P.54 ~ P.62 (Slide 54 ~ 62)\n\n#### 📌 核心概念'
    ),
    (
        '### 5.7 超幾何機率分配與二項逼近 (Hypergeometric Probability Distribution & Binomial Approximation)\n\n#### 📌 核心概念',
        '### 5.7 超幾何機率分配與二項逼近 (Hypergeometric Probability Distribution & Binomial Approximation) 📄 [P.63 ~ P.70]\n\n> 📍 **講義對應範圍**：[Chapter 5.pdf](./../../Reference/NCU_Classes/統計學/上學期/Chapter%205.pdf) P.63 ~ P.70 (Slide 63 ~ 70)\n\n#### 📌 核心概念'
    ),
    # Summary Table
    (
        '''## 📋 本章重點速記表

| # | 觀念 / 分配 | 核心公式 / 判別條件 | 必考重點提醒 |
|:--|:---|:---|:---|
| 1 | **離散機率公理** | $f(x) \\ge 0, \\sum f(x) = 1$ | 檢查合法性與解未知常數 $k$ |
| 2 | **離散均勻分配** | $f(x) = \\frac{1}{n}$ | 各可能值出現機會完全均等 |
| 3 | **期望值** | $E(X) = \\mu = \\sum x f(x)$ | 機率加權平均，不一定是可能值 |
| 4 | **變異數** | $\\text{Var}(X) = \\sum x^2 f(x) - \\mu^2$ | 善用快速簡化式，標準差 $\\sigma \\ge 0$ |
| 5 | **線性轉換** | $E(aX+b) = aE(X)+b, \\text{Var}(aX+b) = a^2\\text{Var}(X)$ | 常數 $b$ 不影響變異數，$a$ 需平方 |
| 6 | **線性組合期望值** | $E(aX + bY) = aE(X) + bE(Y)$ | **永遠成立**（無論獨立與否皆可直接拆解） |
| 7 | **共變異數** | $\\text{Cov}(X, Y) = E(XY) - E(X)E(Y)$ | 獨立時必定為 0；但為 0 不保證獨立 |
| 8 | **資產組合風險** | $\\sigma_p^2 = w_1^2 \\sigma_1^2 + w_2^2 \\sigma_2^2 + 2w_1 w_2 \\sigma_{12}$ | 只要 $\\rho < 1$ 即可產生分散風險效益 |
| 9 | **二項分配** | $f(x) = \\binom{n}{x} p^x (1-p)^{n-x}$ | 4 大條件：固定 $n$、二分結果、固定 $p$、獨立試驗 |
| 10 | **卜瓦松分配** | $f(x) = \\frac{\\mu^x e^{-\\mu}}{x!}$ | 稀有事件計數，**平均數等於變異數**（$E(X)=\\text{Var}(X)=\\mu$） |
| 11 | **超幾何分配** | $f(x) = \\frac{\\binom{r}{x}\\binom{N-r}{n-x}}{\\binom{N}{n}}$ | 有限母體無放回，$\\text{Var}(X) = np(1-p)\\left(\\frac{N-n}{N-1}\\right)$ |''',
        '''## 📋 本章重點速記表

| # | 觀念 / 分配 | 講義頁碼 | 核心公式 / 判別條件 | 必考重點提醒 |
|:--|:---|:---:|:---|:---|
| 1 | **離散機率公理** | P.11~14 | $f(x) \\ge 0, \\sum f(x) = 1$ | 檢查合法性與解未知常數 $k$ |
| 2 | **離散均勻分配** | P.16~18 | $f(x) = \\frac{1}{n}$ | 各可能值出現機會完全均等 |
| 3 | **期望值** | P.19~21 | $E(X) = \\mu = \\sum x f(x)$ | 機率加權平均，不一定是可能值 |
| 4 | **變異數** | P.22~24 | $\\text{Var}(X) = \\sum x^2 f(x) - \\mu^2$ | 善用快速簡化式，標準差 $\\sigma \\ge 0$ |
| 5 | **線性轉換** | P.23 | $E(aX+b) = aE(X)+b, \\text{Var}(aX+b) = a^2\\text{Var}(X)$ | 常數 $b$ 不影響變異數，$a$ 需平方 |
| 6 | **線性組合期望值** | P.33~34 | $E(aX + bY) = aE(X) + bE(Y)$ | **永遠成立**（無論獨立與否皆可直接拆解） |
| 7 | **共變異數** | P.33~34 | $\\text{Cov}(X, Y) = E(XY) - E(X)E(Y)$ | 獨立時必定為 0；但為 0 不保證獨立 |
| 8 | **資產組合風險** | P.35~36 | $\\sigma_p^2 = w_1^2 \\sigma_1^2 + w_2^2 \\sigma_2^2 + 2w_1 w_2 \\sigma_{12}$ | 只要 $\\rho < 1$ 即可產生分散風險效益 |
| 9 | **二項分配** | P.37~53 | $f(x) = \\binom{n}{x} p^x (1-p)^{n-x}$ | 4 大條件：固定 $n$、二分結果、固定 $p$、獨立試驗 |
| 10 | **卜瓦松分配** | P.54~62 | $f(x) = \\frac{\\mu^x e^{-\\mu}}{x!}$ | 稀有事件計數，**平均數等於變異數**（$E(X)=\\text{Var}(X)=\\mu$） |
| 11 | **超幾何分配** | P.63~70 | $f(x) = \\frac{\\binom{r}{x}\\binom{N-r}{n-x}}{\\binom{N}{n}}$ | 有限母體無放回，$\\text{Var}(X) = np(1-p)\\left(\\frac{N-n}{N-1}\\right)$ |'''
    )
]

# =========================================================================
# 5. 經濟學 Chapter 19
# =========================================================================
econ_ch19_replacements = [
    # Header
    (
        '> 📄 來源檔案：[Reference/NCU_Classes/經濟學/CH19.pdf](./../../Reference/NCU_Classes/經濟學/CH19.pdf)',
        '> 📄 來源檔案：[CH19.pdf](./../../Reference/NCU_Classes/經濟學/CH19.pdf)（全 47 頁 / P.1 ~ P.47）'
    ),
    # Tree Diagram
    (
        'Root --> Sec1["1. 均衡工資決定與補償性差異<br>(Equilibrium Wages & Compensating Differentials)"]',
        'Root --> Sec1["1. 均衡工資決定與補償性差異<br>(Equilibrium Wages & Compensating Differentials)<br>📄 P.3 ~ P.12"]'
    ),
    (
        'Root --> Sec2["2. 人力資本與信號理論之爭<br>(Human Capital vs Signaling Theory)"]',
        'Root --> Sec2["2. 人力資本與信號理論之爭<br>(Human Capital vs Signaling Theory)<br>📄 P.16 ~ P.22"]'
    ),
    (
        'Root --> Sec3["3. 超級巨星現象與高於均衡之工資<br>(Superstar Phenomenon & Above-Equilibrium Wages)"]',
        'Root --> Sec3["3. 超級巨星現象與高於均衡之工資<br>(Superstar Phenomenon & Above-Equilibrium Wages)<br>📄 P.13~15, P.23~27"]'
    ),
    (
        'Root --> Sec4["4. 歧視經濟學與市場競爭機制<br>(Economics of Discrimination & Market Forces)"]',
        'Root --> Sec4["4. 歧視經濟學與市場競爭機制<br>(Economics of Discrimination & Market Forces)<br>📄 P.28 ~ P.47"]'
    ),
    # Checklist
    (
        '- [ ] [1. 均衡工資決定與補償性差異 (Competitive Wages = VMPL, Compensating Differentials)](#sec-1)',
        '- [ ] [1. 均衡工資決定與補償性差異 (Competitive Wages = VMPL, Compensating Differentials) 📄 (P.3 ~ P.12)](#sec-1)'
    ),
    (
        '- [ ] [2. 人力資本與信號理論之爭 (Human Capital vs Signaling, Policy Differences)](#sec-2)',
        '- [ ] [2. 人力資本與信號理論之爭 (Human Capital vs Signaling, Policy Differences) 📄 (P.16 ~ P.22)](#sec-2)'
    ),
    (
        '- [ ] [3. 超級巨星現象與高於均衡之工資 (Superstar Phenomenon, Minimum Wage, Unions, Efficiency Wages)](#sec-3)',
        '- [ ] [3. 超級巨星現象與高於均衡之工資 (Superstar Phenomenon, Minimum Wage, Unions, Efficiency Wages) 📄 (P.13~15, P.23~27)](#sec-3)'
    ),
    (
        '- [ ] [4. 歧視經濟學與市場競爭機制 (Measuring Discrimination, Employer vs Customer/Government Bias)](#sec-4)',
        '- [ ] [4. 歧視經濟學與市場競爭機制 (Measuring Discrimination, Employer vs Customer/Government Bias) 📄 (P.28 ~ P.47)](#sec-4)'
    ),
    # Section Headings & Callouts
    (
        '### 1. 均衡工資決定與補償性差異 (Equilibrium Wages & Compensating Differentials)\n\n#### 📌 核心概念',
        '### 1. 均衡工資決定與補償性差異 (Equilibrium Wages & Compensating Differentials) 📄 [P.3 ~ P.12]\n\n> 📍 **講義對應範圍**：[CH19.pdf](./../../Reference/NCU_Classes/經濟學/CH19.pdf) P.3 ~ P.12\n\n#### 📌 核心概念'
    ),
    (
        '### 2. 人力資本與信號理論之爭 (Human Capital vs Signaling Theory)\n\n#### 📌 核心概念',
        '### 2. 人力資本與信號理論之爭 (Human Capital vs Signaling Theory) 📄 [P.16 ~ P.22]\n\n> 📍 **講義對應範圍**：[CH19.pdf](./../../Reference/NCU_Classes/經濟學/CH19.pdf) P.16 ~ P.22\n\n#### 📌 核心概念'
    ),
    (
        '### 3. 超級巨星現象與高於均衡之工資 (Superstar Phenomenon & Above-Equilibrium Wages)\n\n#### 📌 核心概念',
        '### 3. 超級巨星現象與高於均衡之工資 (Superstar Phenomenon & Above-Equilibrium Wages) 📄 [P.13 ~ P.15, P.23 ~ P.27]\n\n> 📍 **講義對應範圍**：[CH19.pdf](./../../Reference/NCU_Classes/經濟學/CH19.pdf) P.13 ~ P.15, P.23 ~ P.27\n\n#### 📌 核心概念'
    ),
    (
        '### 4. 歧視經濟學與市場競爭機制 (Economics of Discrimination & Market Forces)\n\n#### 📌 核心概念',
        '### 4. 歧視經濟學與市場競爭機制 (Economics of Discrimination & Market Forces) 📄 [P.28 ~ P.47]\n\n> 📍 **講義對應範圍**：[CH19.pdf](./../../Reference/NCU_Classes/經濟學/CH19.pdf) P.28 ~ P.47\n\n#### 📌 核心概念'
    ),
    # Summary Table
    (
        '''## 📋 本章重點速記表

| # | 觀念 / 機制                | 一句話定義                                     | 核心公式 / 關鍵規則                                                  |
| :- | :------------------------- | :--------------------------------------------- | :------------------------------------------------------------------- |
| 1 | **均衡工資**         | 完全競爭市場中工資等於勞動邊際產值             | $W = \\text{VMPL} = P \\times \\text{MPL}$                            |
| 2 | **補償性工資差異**   | 補償工作非金錢負面特性（風險、大夜）的薪資差額 | 危險/惡劣環境工資較高；舒適/高名望工作工資較低                       |
| 3 | **人力資本理論**     | 受教育與培訓實質提高勞工生產力                 | 教育投入 $\\implies$ 生產力 $\\uparrow \\implies$ 工資 $\\uparrow$ |
| 4 | **信號理論**         | 教育文憑是天生高能力者的低成本篩選信號         | 教育不增加生產力，僅作為天賦證明（文憑通膨）                         |
| 5 | **超級巨星現象**     | 頂尖少數賺取天價所得之現象                     | 兩大前提：顧客強烈偏好最好者＋現代技術以零邊際成本傳播全市場         |
| 6 | **效率工資理論**     | 廠商自願支付高於均衡之工資以提高生產力         | 四大動機：健康、留才（減少流動率）、激勵（防偷懶）、吸引素質優良者   |
| 7 | **雇主歧視自我淘汰** | 完全競爭市場中偏見雇主將遭逐出市場             | 無偏見廠商聘用物美價廉之受歧視族群，成本更低獲利更高                 |
| 8 | **非雇主歧視**       | 顧客偏見或政府法令導致歧視長期僵固存在         | 顧客願意支付溢價或政府強制隔離，使市場競爭機能失效                   |''',
        '''## 📋 本章重點速記表

| # | 觀念 / 機制 | 講義出處 | 一句話定義 | 核心公式 / 關鍵規則 |
| :- | :------------------------- | :---: | :--------------------------------------------- | :------------------------------------------------------------------- |
| 1 | **均衡工資** | P.3~4 | 完全競爭市場中工資等於勞動邊際產值 | $W = \\text{VMPL} = P \\times \\text{MPL}$ |
| 2 | **補償性工資差異** | P.5 | 補償工作非金錢負面特性（風險、大夜）的薪資差額 | 危險/惡劣環境工資較高；舒適/高名望工作工資較低 |
| 3 | **人力資本理論** | P.17~20 | 受教育與培訓實質提高勞工生產力 | 教育投入 $\\implies$ 生產力 $\\uparrow \\implies$ 工資 $\\uparrow$ |
| 4 | **信號理論** | P.21~22 | 教育文憑是天生高能力者的低成本篩選信號 | 教育不增加生產力，僅作為天賦證明（文憑通膨） |
| 5 | **超級巨星現象** | P.13~15 | 頂尖少數賺取天價所得之現象 | 兩大前提：顧客強烈偏好最好者＋現代技術以零邊際成本傳播全市場 |
| 6 | **效率工資理論** | P.24 | 廠商自願支付高於均衡之工資以提高生產力 | 四大動機：健康、留才（減少流動率）、激勵（防偷懶）、吸引素質優良者 |
| 7 | **雇主歧視自我淘汰** | P.38~39 | 完全競爭市場中偏見雇主將遭逐出市場 | 無偏見廠商聘用物美價廉之受歧視族群，成本更低獲利更高 |
| 8 | **非雇主歧視** | P.40~41 | 顧客偏見或政府法令導致歧視長期僵固存在 | 顧客願意支付溢價或政府強制隔離，使市場競爭機能失效 |'''
    )
]

# =========================================================================
# 6. 經濟學 Chapter 20
# =========================================================================
econ_ch20_replacements = [
    # Header
    (
        '> 📄 來源檔案：[Reference/NCU_Classes/經濟學/CH20.pdf](./../../Reference/NCU_Classes/經濟學/CH20.pdf)',
        '> 📄 來源檔案：[CH20.pdf](./../../Reference/NCU_Classes/經濟學/CH20.pdf)（全 47 頁 / P.1 ~ P.47）'
    ),
    # Tree Diagram
    (
        'Root --> Sec1["1. 所得不均與貧窮的衡量<br>(Measuring Inequality & Poverty)"]',
        'Root --> Sec1["1. 所得不均與貧窮的衡量<br>(Measuring Inequality & Poverty)<br>📄 P.3 ~ P.18"]'
    ),
    (
        'Root --> Sec2["2. 所得重分配三大政治哲學<br>(Political Philosophies of Redistribution)"]',
        'Root --> Sec2["2. 所得重分配三大政治哲學<br>(Political Philosophies of Redistribution)<br>📄 P.19 ~ P.24"]'
    ),
    (
        'Root --> Sec3["3. 反貧窮政策工具評析<br>(Policies to Reduce Poverty)"]',
        'Root --> Sec3["3. 反貧窮政策工具評析<br>(Policies to Reduce Poverty)<br>📄 P.25 ~ P.35"]'
    ),
    (
        'Root --> Sec4["4. 貧窮陷阱與工作誘因<br>(Poverty Trap & Work Incentives)"]',
        'Root --> Sec4["4. 貧窮陷阱與工作誘因<br>(Poverty Trap & Work Incentives)<br>📄 P.36 ~ P.47"]'
    ),
    # Checklist
    (
        '- [ ] [1. 所得不均與貧窮的衡量 (Income Quintiles, Poverty Line, Measurement Blindspots)](#sec-1)',
        '- [ ] [1. 所得不均與貧窮的衡量 (Income Quintiles, Poverty Line, Measurement Blindspots) 📄 (P.3 ~ P.18)](#sec-1)'
    ),
    (
        '- [ ] [2. 所得重分配三大政治哲學 (Bentham\'s Utility, Rawls\' Maximin, Nozick\'s Rights)](#sec-2)',
        '- [ ] [2. 所得重分配三大政治哲學 (Bentham\'s Utility, Rawls\' Maximin, Nozick\'s Rights) 📄 (P.19 ~ P.24)](#sec-2)'
    ),
    (
        '- [ ] [3. 反貧窮政策工具評析 (Minimum Wage, Welfare, Negative Income Tax, In-kind)](#sec-3)',
        '- [ ] [3. 反貧窮政策工具評析 (Minimum Wage, Welfare, Negative Income Tax, In-kind) 📄 (P.25 ~ P.35)](#sec-3)'
    ),
    (
        '- [ ] [4. 貧窮陷阱與工作誘因 (Poverty Trap, High Marginal Tax Rate, Work Incentives)](#sec-4)',
        '- [ ] [4. 貧窮陷阱與工作誘因 (Poverty Trap, High Marginal Tax Rate, Work Incentives) 📄 (P.36 ~ P.47)](#sec-4)'
    ),
    # Section Headings & Callouts
    (
        '### 1. 所得不均與貧窮的衡量 (Measuring Inequality & Poverty)\n\n#### 📌 核心概念',
        '### 1. 所得不均與貧窮的衡量 (Measuring Inequality & Poverty) 📄 [P.3 ~ P.18]\n\n> 📍 **講義對應範圍**：[CH20.pdf](./../../Reference/NCU_Classes/經濟學/CH20.pdf) P.3 ~ P.18\n\n#### 📌 核心概念'
    ),
    (
        '### 2. 所得重分配三大政治哲學 (Political Philosophies of Redistribution)\n\n#### 📌 核心概念',
        '### 2. 所得重分配三大政治哲學 (Political Philosophies of Redistribution) 📄 [P.19 ~ P.24]\n\n> 📍 **講義對應範圍**：[CH20.pdf](./../../Reference/NCU_Classes/經濟學/CH20.pdf) P.19 ~ P.24\n\n#### 📌 核心概念'
    ),
    (
        '### 3. 反貧窮政策工具評析 (Policies to Reduce Poverty)\n\n#### 📌 核心概念',
        '### 3. 反貧窮政策工具評析 (Policies to Reduce Poverty) 📄 [P.25 ~ P.35]\n\n> 📍 **講義對應範圍**：[CH20.pdf](./../../Reference/NCU_Classes/經濟學/CH20.pdf) P.25 ~ P.35\n\n#### 📌 核心概念'
    ),
    (
        '### 4. 貧窮陷阱與工作誘因 (Poverty Trap & Work Incentives)\n\n#### 📌 核心概念',
        '### 4. 貧窮陷阱與工作誘因 (Poverty Trap & Work Incentives) 📄 [P.36 ~ P.47]\n\n> 📍 **講義對應範圍**：[CH20.pdf](./../../Reference/NCU_Classes/經濟學/CH20.pdf) P.36 ~ P.47\n\n#### 📌 核心概念'
    ),
    # Summary Table
    (
        '''## 📋 本章重點速記表

| # | 觀念 / 機制 | 一句話定義 | 核心公式 / 關鍵規則 |
| :-- | :--- | :--- | :--- |
| 1 | **所得五等分** | 全體人口按所得均分五等分追蹤比例 | 衡量所得分配不均的基礎統計法 |
| 2 | **貧窮線** | 滿足基本足夠營養生活所需的三倍所得門檻 | 絕對貧窮水準指標，隨通膨調整 |
| 3 | **統計偏差** | 官方所得低估窮人生活水準的三大主因 | 忽略實物給付、忽略生命週期、忽略永久所得平滑 |
| 4 | **效益主義** | 追求全體成員總效用極大化 | 貨幣邊際效用遞減；受限於漏桶無謂損失 |
| 5 | **無知之幕** | 羅爾斯假設在不知自己出身的原初狀態下簽訂契約 | 推導出極大化社會最弱勢福利之準則 |
| 6 | **極大化極小** | 追求社會最不幸成員福利最大化（Maximin） | 將所得重分配視為全民「社會保險」 |
| 7 | **自由意志主義** | 強調程序正義，反對強迫性所得重分配 | 諾齊克：保障機會均等而非結果均等 |
| 8 | **負所得稅** | 稅率結合基本底薪補助的自動調節稅制 | $\\text{Tax} = t \\times Y - \\text{Subsidy}$ |
| 9 | **EITC** | 勞動所得稅額扣抵，有工作才能退稅 | 史上最強兼具扶貧與鼓勵就業之政策 |
| 10 | **貧窮陷阱** | 多賺工資導致福利遭全額沒收之逆向誘因 | 有效邊際稅率達 100%，使窮人放棄工作 |''',
        '''## 📋 本章重點速記表

| # | 觀念 / 機制 | 講義出處 | 一句話定義 | 核心公式 / 關鍵規則 |
| :-- | :--- | :---: | :--- | :--- |
| 1 | **所得五等分** | P.4~6 | 全體人口按所得均分五等分追蹤比例 | 衡量所得分配不均的基礎統計法 |
| 2 | **貧窮線** | P.9~12 | 滿足基本足夠營養生活所需的三倍所得門檻 | 絕對貧窮水準指標，隨通膨調整 |
| 3 | **統計偏差** | P.13~15 | 官方所得低估窮人生活水準的三大主因 | 忽略實物給付、忽略生命週期、忽略永久所得平滑 |
| 4 | **效益主義** | P.20~21 | 追求全體成員總效用極大化 | 貨幣邊際效用遞減；受限於漏桶無謂損失 |
| 5 | **無知之幕** | P.22 | 羅爾斯假設在不知自己出身的原初狀態下簽訂契約 | 推導出極大化社會最弱勢福利之準則 |
| 6 | **極大化極小** | P.23 | 追求社會最不幸成員福利最大化（Maximin） | 將所得重分配視為全民「社會保險」 |
| 7 | **自由意志主義** | P.24 | 強調程序正義，反對強迫性所得重分配 | 諾齊克：保障機會均等而非結果均等 |
| 8 | **負所得稅** | P.31~32 | 稅率結合基本底薪補助的自動調節稅制 | $\\text{Tax} = t \\times Y - \\text{Subsidy}$ |
| 9 | **EITC** | P.33~34 | 勞動所得稅額扣抵，有工作才能退稅 | 史上最強兼具扶貧與鼓勵就業之政策 |
| 10 | **貧窮陷阱** | P.36~37 | 多賺工資導致福利遭全額沒收之逆向誘因 | 有效邊際稅率達 100%，使窮人放棄工作 |'''
    )
]

# =========================================================================
# 7. 經濟學 Chapter 28
# =========================================================================
econ_ch28_replacements = [
    # Header
    (
        '> 📄 來源檔案：[Reference/NCU_Classes/經濟學/CH28.pdf](./../../Reference/NCU_Classes/經濟學/CH28.pdf)',
        '> 📄 來源檔案：[CH28.pdf](./../../Reference/NCU_Classes/經濟學/CH28.pdf)（全 71 頁 / P.1 ~ P.71）'
    ),
    # Tree Diagram
    (
        'Root --> Sec1["1. 勞動力統計與指標計算<br>(Labor Force Statistics & Measurement)"]',
        'Root --> Sec1["1. 勞動力統計與指標計算<br>(Labor Force Statistics & Measurement)<br>📄 P.3 ~ P.24"]'
    ),
    (
        'Root --> Sec2["2. 自然失業率 vs 循環性失業<br>(Natural Rate vs Cyclical Unemployment)"]',
        'Root --> Sec2["2. 自然失業率 vs 循環性失業<br>(Natural Rate vs Cyclical Unemployment)<br>📄 P.25 ~ P.33"]'
    ),
    (
        'Root --> Sec3["3. 摩擦性失業與工作搜尋<br>(Frictional Unemployment & Job Search)"]',
        'Root --> Sec3["3. 摩擦性失業與工作搜尋<br>(Frictional Unemployment & Job Search)<br>📄 P.34 ~ P.42"]'
    ),
    (
        'Root --> Sec4["4. 結構性失業與高於均衡之工資<br>(Structural Unemployment & Wage Rigidities)"]',
        'Root --> Sec4["4. 結構性失業與高於均衡之工資<br>(Structural Unemployment & Wage Rigidities)<br>📄 P.43 ~ P.71"]'
    ),
    # Checklist
    (
        '- [ ] [1. 勞動力統計與指標計算 (Employed, Unemployed, u-rate, LFPR, Discouraged Workers)](#sec-1)',
        '- [ ] [1. 勞動力統計與指標計算 (Employed, Unemployed, u-rate, LFPR, Discouraged Workers) 📄 (P.3 ~ P.24)](#sec-1)'
    ),
    (
        '- [ ] [2. 自然失業率 vs 循環性失業 (Natural Rate vs Cyclical, Duration Paradox)](#sec-2)',
        '- [ ] [2. 自然失業率 vs 循環性失業 (Natural Rate vs Cyclical, Duration Paradox) 📄 (P.25 ~ P.33)](#sec-2)'
    ),
    (
        '- [ ] [3. 摩擦性失業與工作搜尋 (Job Search, Sectoral Shifts, Unemployment Insurance)](#sec-3)',
        '- [ ] [3. 摩擦性失業與工作搜尋 (Job Search, Sectoral Shifts, Unemployment Insurance) 📄 (P.34 ~ P.42)](#sec-3)'
    ),
    (
        '- [ ] [4. 結構性失業與高於均衡之工資 (Minimum Wage, Unions, Efficiency Wages)](#sec-4)',
        '- [ ] [4. 結構性失業與高於均衡之工資 (Minimum Wage, Unions, Efficiency Wages) 📄 (P.43 ~ P.71)](#sec-4)'
    ),
    # Section Headings & Callouts
    (
        '### 1. 勞動力統計與指標計算 (Labor Force Statistics & Measurement)\n\n#### 📌 核心概念',
        '### 1. 勞動力統計與指標計算 (Labor Force Statistics & Measurement) 📄 [P.3 ~ P.24]\n\n> 📍 **講義對應範圍**：[CH28.pdf](./../../Reference/NCU_Classes/經濟學/CH28.pdf) P.3 ~ P.24\n\n#### 📌 核心概念'
    ),
    (
        '### 2. 自然失業率 vs 循環性失業 (Natural Rate vs Cyclical Unemployment)\n\n#### 📌 核心概念',
        '### 2. 自然失業率 vs 循環性失業 (Natural Rate vs Cyclical Unemployment) 📄 [P.25 ~ P.33]\n\n> 📍 **講義對應範圍**：[CH28.pdf](./../../Reference/NCU_Classes/經濟學/CH28.pdf) P.25 ~ P.33\n\n#### 📌 核心概念'
    ),
    (
        '### 3. 摩擦性失業與工作搜尋 (Frictional Unemployment & Job Search)\n\n#### 📌 核心概念',
        '### 3. 摩擦性失業與工作搜尋 (Frictional Unemployment & Job Search) 📄 [P.34 ~ P.42]\n\n> 📍 **講義對應範圍**：[CH28.pdf](./../../Reference/NCU_Classes/經濟學/CH28.pdf) P.34 ~ P.42\n\n#### 📌 核心概念'
    ),
    (
        '### 4. 結構性失業與高於均衡之工資 (Structural Unemployment & Wage Rigidities)\n\n#### 📌 核心概念',
        '### 4. 結構性失業與高於均衡之工資 (Structural Unemployment & Wage Rigidities) 📄 [P.43 ~ P.71]\n\n> 📍 **講義對應範圍**：[CH28.pdf](./../../Reference/NCU_Classes/經濟學/CH28.pdf) P.43 ~ P.71\n\n#### 📌 核心概念'
    ),
    # Summary Table
    (
        '''## 📋 本章重點速記表

| # | 觀念 / 機制 | 一句話定義 | 核心公式 / 關鍵規則 |
| :-- | :--- | :--- | :--- |
| 1 | **勞動力** | 包含「就業者」與「積極尋職之失業者」總和 | $\\text{Labor Force} = \\text{Employed} + \\text{Unemployed}$ |
| 2 | **失業率** | 失業人數佔勞動力總數的百分比 | $u = \\frac{\\text{Unemployed}}{\\text{Labor Force}} \\times 100\\%$ |
| 3 | **勞動參與率** | 勞動力佔成年人口總數的百分比 | $\\text{LFPR} = \\frac{\\text{Labor Force}}{\\text{Adult Population}} \\times 100\\%$ |
| 4 | **怯志工作者** | 想工作但因灰心停止找工作者，歸入非勞動力 | 導致官方失業率在不景氣時低估實情 |
| 5 | **自然失業率** | 經濟體長期圍繞波動的基準失業率常數 | 由摩擦性失業與結構性失業構成（約 4%~5%） |
| 6 | **循環性失業** | 實際失業率偏離自然失業率的短期景氣波動 | 繁榮時為負，蕭條時為正（總需求不足） |
| 7 | **摩擦性失業** | 勞工轉換工作配對搜尋所需時間引起的失業 | 由工作搜尋與產業部門移轉引起 |
| 8 | **失業保險** | 政府為非自願失業者提供的所得安全網 | 提供生活緩衝，但誘發道德風險拉長失業時間 |
| 9 | **結構性失業** | 工資因制度因素高於均衡水準引起的持續失業 | 出現勞動供給過剩（勞動剩餘）無法出清 |
| 10 | **最低工資法** | 政府強制規定勞動薪資下限 | 主要衝擊缺乏經驗與技術之青少年勞工 |
| 11 | **工會組織** | 勞工透過集體協商爭取高薪的工會組織 | 造成內部人（Insiders）獲利，外部人失業轉入非工會區 |
| 12 | **效率工資** | 廠商自願支付高薪以提升勞工實質生產力 | 高薪使勞工珍惜工作、降低流動率、吸引高素質人才 |''',
        '''## 📋 本章重點速記表

| # | 觀念 / 機制 | 講義出處 | 一句話定義 | 核心公式 / 關鍵規則 |
| :-- | :--- | :---: | :--- | :--- |
| 1 | **勞動力** | P.4 | 包含「就業者」與「積極尋職之失業者」總和 | $\\text{Labor Force} = \\text{Employed} + \\text{Unemployed}$ |
| 2 | **失業率** | P.5~7 | 失業人數佔勞動力總數的百分比 | $u = \\frac{\\text{Unemployed}}{\\text{Labor Force}} \\times 100\\%$ |
| 3 | **勞動參與率** | P.5~7 | 勞動力佔成年人口總數的百分比 | $\\text{LFPR} = \\frac{\\text{Labor Force}}{\\text{Adult Population}} \\times 100\\%$ |
| 4 | **怯志工作者** | P.15~18 | 想工作但因灰心停止找工作者，歸入非勞動力 | 導致官方失業率在不景氣時低估實情 |
| 5 | **自然失業率** | P.25~26, 31~33 | 經濟體長期圍繞波動的基準失業率常數 | 由摩擦性失業與結構性失業構成（約 4%~5%） |
| 6 | **循環性失業** | P.31~32 | 實際失業率偏離自然失業率的短期景氣波動 | 繁榮時為負，蕭條時為正（總需求不足） |
| 7 | **摩擦性失業** | P.34~35 | 勞工轉換工作配對搜尋所需時間引起的失業 | 由工作搜尋與產業部門移轉引起 |
| 8 | **失業保險** | P.40~42 | 政府為非自願失業者提供的所得安全網 | 提供生活緩衝，但誘發道德風險拉長失業時間 |
| 9 | **結構性失業** | P.43 | 工資因制度因素高於均衡水準引起的持續失業 | 出現勞動供給過剩（勞動剩餘）無法出清 |
| 10 | **最低工資法** | P.44 | 政府強制規定勞動薪資下限 | 主要衝擊缺乏經驗與技術之青少年勞工 |
| 11 | **工會組織** | P.45~49 | 勞工透過集體協商爭取高薪的工會組織 | 造成內部人（Insiders）獲利，外部人失業轉入非工會區 |
| 12 | **效率工資** | P.50~53 | 廠商自願支付高薪以提升勞工實質生產力 | 高薪使勞工珍惜工作、降低流動率、吸引高素質人才 |'''
    )
]

# =========================================================================
# 8. 資料結構 Chapter 4
# =========================================================================
ds_ch4_replacements = [
    # Header
    (
        '> 📄 **參考講義**：[DS_Ch4.pdf](./../../Reference/NCU_Classes/資料結構/DS_Ch4.pdf)',
        '> 📄 **參考講義**：[DS_Ch4.pdf](./../../Reference/NCU_Classes/資料結構/DS_Ch4.pdf)（全 42 頁 / 84 投影片 / Slide 1 ~ 84）'
    ),
    # Tree Diagram
    (
        'Root --> Sec1["1. 堆疊抽象資料型態與基本操作<br>(Stack ADT & Operations)"]',
        'Root --> Sec1["1. 堆疊抽象資料型態與基本操作<br>(Stack ADT & Operations)<br>📄 Slide 3 ~ 14 (P.2 ~ P.7)"]'
    ),
    (
        'Root --> Sec2["2. 堆疊之鏈結串列與陣列實作<br>(Implementations: Linked List vs Array)"]',
        'Root --> Sec2["2. 堆疊之鏈結串列與陣列實作<br>(Implementations: Linked List vs Array)<br>📄 Slide 15~38, 79~84 (P.8~19, P.40~42)"]'
    ),
    (
        'Root --> Sec3["3. 經典應用：算式解析與轉換<br>(Expression Evaluation & Conversion)"]',
        'Root --> Sec3["3. 經典應用：算式解析與轉換<br>(Expression Evaluation & Conversion)<br>📄 Slide 41 ~ 66 (P.21 ~ P.33)"]'
    ),
    (
        'Root --> Sec4["4. 經典應用：括號對稱與回溯搜尋<br>(Delimiter Matching, Backtracking & Call Stack)"]',
        'Root --> Sec4["4. 經典應用：括號對稱與回溯搜尋<br>(Delimiter Matching, Backtracking & Call Stack)<br>📄 Slide 45~48, 67~78 (P.23~24, P.34~39)"]'
    ),
    # Checklist
    (
        '- [ ] [1. 堆疊抽象資料型態與基本操作 (LIFO, Push, Pop, StackTop, IsEmpty, IsFull)](#sec-1)',
        '- [ ] [1. 堆疊抽象資料型態與基本操作 (LIFO, Push, Pop, StackTop, IsEmpty, IsFull) 📄 (Slide 3 ~ 14 / P.2 ~ P.7)](#sec-1)'
    ),
    (
        '- [ ] [2. 堆疊之鏈結串列與陣列實作 (Linked Stack vs Array Stack, Memory & Overflow)](#sec-2)',
        '- [ ] [2. 堆疊之鏈結串列與陣列實作 (Linked Stack vs Array Stack, Memory & Overflow) 📄 (Slide 15 ~ 38, 79 ~ 84 / P.8 ~ P.19, P.40 ~ P.42)](#sec-2)'
    ),
    (
        '- [ ] [3. 經典應用：算式解析與轉換 (Postfix Evaluation, Infix-to-Postfix, Precedence ICP/ISP)](#sec-3)',
        '- [ ] [3. 經典應用：算式解析與轉換 (Postfix Evaluation, Infix-to-Postfix, Precedence ICP/ISP) 📄 (Slide 41 ~ 66 / P.21 ~ P.33)](#sec-3)'
    ),
    (
        '- [ ] [4. 經典應用：括號對稱與回溯搜尋 (Balanced Delimiters, Maze Backtracking, Activation Records)](#sec-4)',
        '- [ ] [4. 經典應用：括號對稱與回溯搜尋 (Balanced Delimiters, Maze Backtracking, Activation Records) 📄 (Slide 45 ~ 48, 67 ~ 78 / P.23 ~ P.24, P.34 ~ P.39)](#sec-4)'
    ),
    # Section Headings & Callouts
    (
        '### 1. 堆疊抽象資料型態與基本操作 (Stack ADT & Operations)\n\n#### 📌 核心概念',
        '### 1. 堆疊抽象資料型態與基本操作 (Stack ADT & Operations) 📄 [Slide 3 ~ 14 / PDF P.2 ~ P.7]\n\n> 📍 **講義對應範圍**：[DS_Ch4.pdf](./../../Reference/NCU_Classes/資料結構/DS_Ch4.pdf) Slide 3 ~ 14 (PDF P.2 ~ P.7)\n\n#### 📌 核心概念'
    ),
    (
        '### 2. 堆疊之鏈結串列與陣列實作 (Linked List vs Array Implementations)\n\n#### 📌 核心概念',
        '### 2. 堆疊之鏈結串列與陣列實作 (Linked List vs Array Implementations) 📄 [Slide 15 ~ 38, 79 ~ 84 / PDF P.8 ~ P.19, P.40 ~ P.42]\n\n> 📍 **講義對應範圍**：[DS_Ch4.pdf](./../../Reference/NCU_Classes/資料結構/DS_Ch4.pdf) Slide 15 ~ 38 (鏈結實作) & Slide 79 ~ 84 (陣列實作與 ADT)\n\n#### 📌 核心概念'
    ),
    (
        '### 3. 經典應用：算式解析與轉換 (Expression Evaluation & Conversion)\n\n#### 📌 核心概念',
        '### 3. 經典應用：算式解析與轉換 (Expression Evaluation & Conversion) 📄 [Slide 41 ~ 66 / PDF P.21 ~ P.33]\n\n> 📍 **講義對應範圍**：[DS_Ch4.pdf](./../../Reference/NCU_Classes/資料結構/DS_Ch4.pdf) Slide 41 ~ 66 (PDF P.21 ~ P.33)\n\n#### 📌 核心概念'
    ),
    (
        '### 4. 經典應用：括號對稱與回溯搜尋 (Delimiter Matching, Backtracking & Call Stack)\n\n#### 📌 核心概念',
        '### 4. 經典應用：括號對稱與回溯搜尋 (Delimiter Matching, Backtracking & Call Stack) 📄 [Slide 45 ~ 48, 67 ~ 78 / PDF P.23 ~ P.24, P.34 ~ P.39]\n\n> 📍 **講義對應範圍**：[DS_Ch4.pdf](./../../Reference/NCU_Classes/資料結構/DS_Ch4.pdf) Slide 45 ~ 48 (符號對稱) & Slide 67 ~ 78 (回溯與八皇后)\n\n#### 📌 核心概念'
    ),
    # Summary Table
    (
        '''## 📋 本章重點速記表

| # | 觀念 / 機制 | 一句話定義 | 核心公式 / 關鍵規則 |
| :-- | :--- | :--- | :--- |
| 1 | **Stack 核心準則** | 後進先出（Last-In First-Out, LIFO） | 限制所有操作僅能在頂端（Top）進行 |
| 2 | **Catalan 數** | $n$ 個相異元素合法出棧序列排列總數 | $C_n = \\frac{1}{n+1}\\binom{2n}{n}$ |
| 3 | **Linked Stack** | 以鏈結串列實現的堆疊，頭端即 Top 端 | Push/Pop 皆為 $O(1)$，無固定容量上限 |
| 4 | **Array Stack** | 以循序陣列實現的堆疊，維持 top 索引 | Cache 友善度高，但有溢位（Overflow）風險 |
| 5 | **後序求值** | 遇運算元入棧，遇運算子彈出兩數計算回填 | **先彈出者為右運算元，後彈出者為左運算元** |
| 6 | **中序轉後序** | 運算子棧暫存，棧頂優先權大於等於當前則彈出 | 括號保證計算優先級，轉換後括號完全消失 |
| 7 | **括號檢查** | 遇左括號入棧，遇右括號比對彈出 | 結束時堆疊為空代表合法配對 |
| 8 | **活動紀錄 (Frame)** | 函式呼叫時分配的記憶體塊（參數/區域變數/返回位址） | 支援遞迴與巢狀呼叫，返回時即時銷毀 |''',
        '''## 📋 本章重點速記表

| # | 觀念 / 機制 | 講義出處 | 一句話定義 | 核心公式 / 關鍵規則 |
| :-- | :--- | :---: | :--- | :--- |
| 1 | **Stack 核心準則** | Slide 3~6 (P.2~3) | 後進先出（Last-In First-Out, LIFO） | 限制所有操作僅能在頂端（Top）進行 |
| 2 | **Catalan 數** | 理論推導 | $n$ 個相異元素合法出棧序列排列總數 | $C_n = \\frac{1}{n+1}\\binom{2n}{n}$ |
| 3 | **Linked Stack** | Slide 15~38 (P.8~19) | 以鏈結串列實現的堆疊，頭端即 Top 端 | Push/Pop 皆為 $O(1)$，無固定容量上限 |
| 4 | **Array Stack** | Slide 81~84 (P.41~42) | 以循序陣列實現的堆疊，維持 top 索引 | Cache 友善度高，但有溢位（Overflow）風險 |
| 5 | **後序求值** | Slide 63~66 (P.32~33) | 遇運算元入棧，遇運算子彈出兩數計算回填 | **先彈出者為右運算元，後彈出者為左運算元** |
| 6 | **中序轉後序** | Slide 51~62 (P.26~31) | 運算子棧暫存，棧頂優先權大於等於當前則彈出 | 括號保證計算優先級，轉換後括號完全消失 |
| 7 | **括號檢查** | Slide 47~48 (P.24) | 遇左括號入棧，遇右括號比對彈出 | 結束時堆疊為空代表合法配對 |
| 8 | **活動紀錄 (Frame)** | 理論延伸 (P.35~39) | 函式呼叫時分配的記憶體塊（參數/區域變數/返回位址） | 支援遞迴與巢狀呼叫，返回時即時銷毀 |'''
    )
]

# =========================================================================
# 9. _INDEX.md files
# =========================================================================
os_index_replacements = [
    (
        '| **Chapter 6** | **期末考** | [OS-ch06.ppt](./../../Reference/NCU_Classes/作業系統/OS-ch06.ppt) | 位址綁定三階段、MMU 重定位、動態載入/連結、連續記憶體配置 (First/Best/Worst Fit)、內部與外部碎裂、分段架構、基本分頁與 TLB、多層/雜湊/倒置分頁表 | ✅ **全新完成** | [開啟 Chapter 6 教材](./Chapter_6_教材.md) |',
        '| **Chapter 6** | **期末考** | [OS-ch06.ppt](./../../Reference/NCU_Classes/作業系統/OS-ch06.ppt) (全 58 頁 / Slide 1~58) | 位址綁定三階段、MMU 重定位、動態載入/連結、連續記憶體配置 (First/Best/Worst Fit)、內部與外部碎裂、分段架構、基本分頁與 TLB、多層/雜湊/倒置分頁表 | ✅ **全新完成** | [開啟 Chapter 6 教材](./Chapter_6_教材.md) |'
    ),
    (
        '| **Chapter 7** | **期末考** | [OS-ch07.ppt](./../../Reference/NCU_Classes/作業系統/OS-ch07.ppt) | 需求分頁 (Demand Paging)、Page Fault 6 步驟、EAT 公式、Copy-on-Write (fork/vfork)、頁面替換 (FIFO Belady 異常、OPT、LRU、Clock 演算法)、分框配置、Thrashing 與 Working Set Model、核心記憶體 (Buddy System, Slab Allocator) | ✅ **全新完成** | [開啟 Chapter 7 教材](./Chapter_7_教材.md) |',
        '| **Chapter 7** | **期末考** | [OS-ch07.ppt](./../../Reference/NCU_Classes/作業系統/OS-ch07.ppt) (全 65 頁 / Slide 1~65) | 需求分頁 (Demand Paging)、Page Fault 6 步驟、EAT 公式、Copy-on-Write (fork/vfork)、頁面替換 (FIFO Belady 異常、OPT、LRU、Clock 演算法)、分框配置、Thrashing 與 Working Set Model、核心記憶體 (Buddy System, Slab Allocator) | ✅ **全新完成** | [開啟 Chapter 7 教材](./Chapter_7_教材.md) |'
    ),
    (
        '| **Chapter 8** | **期末考** | [OS-ch08.ppt](./../../Reference/NCU_Classes/作業系統/OS-ch08.ppt) | 磁盤實體結構 (Platter, Track, Sector, Cylinder)、存取時間 (Seek Time, Rotational Latency, Transfer)、磁碟排程演算法 (FCFS, SSTF, SCAN, C-SCAN, LOOK, C-LOOK)、低階格式化、壞軌處理、Swap 空間管理、RAID 架構 (RAID 0, 1, 4, 5, 6, RAID 10 vs 01) | ✅ **全新完成** | [開啟 Chapter 8 教材](./Chapter_8_教材.md) |',
        '| **Chapter 8** | **期末考** | [OS-ch08.ppt](./../../Reference/NCU_Classes/作業系統/OS-ch08.ppt) (全 37 頁 / Slide 1~37) | 磁盤實體結構 (Platter, Track, Sector, Cylinder)、存取時間 (Seek Time, Rotational Latency, Transfer)、磁碟排程演算法 (FCFS, SSTF, SCAN, C-SCAN, LOOK, C-LOOK)、低階格式化、壞軌處理、Swap 空間管理、RAID 架構 (RAID 0, 1, 4, 5, 6, RAID 10 vs 01) | ✅ **全新完成** | [開啟 Chapter 8 教材](./Chapter_8_教材.md) |'
    )
]

econ_index_replacements = [
    (
        '| **Chapter 19** | **期末考** | [CH19.pdf](./../../Reference/NCU_Classes/經濟學/CH19.pdf) | 所得與歧視 (Earnings & Discrimination)：補償性工資差異、人力資本 vs 信號理論、超級巨星現象、效率工資、雇主歧視與市場自我修正 | ✅ **全新完成** | [開啟 Chapter 19 教材](./Chapter_19_教材.md) |',
        '| **Chapter 19** | **期末考** | [CH19.pdf](./../../Reference/NCU_Classes/經濟學/CH19.pdf) (全 47 頁 / P.1~P.47) | 所得與歧視 (Earnings & Discrimination)：補償性工資差異、人力資本 vs 信號理論、超級巨星現象、效率工資、雇主歧視與市場自我修正 | ✅ **全新完成** | [開啟 Chapter 19 教材](./Chapter_19_教材.md) |'
    ),
    (
        '| **Chapter 20** | **期末考** | [CH20.pdf](./../../Reference/NCU_Classes/經濟學/CH20.pdf) | 所得不均與貧窮 (Income Inequality & Poverty)：五等分位法、貧窮線、衡量三大盲點、重分配三大政治哲學 (效益主義、羅爾斯無知之幕、諾齊克自由意志)、負所得稅與 EITC、貧窮陷阱 | ✅ **全新完成** | [開啟 Chapter 20 教材](./Chapter_20_教材.md) |',
        '| **Chapter 20** | **期末考** | [CH20.pdf](./../../Reference/NCU_Classes/經濟學/CH20.pdf) (全 47 頁 / P.1~P.47) | 所得不均與貧窮 (Income Inequality & Poverty)：五等分位法、貧窮線、衡量三大盲點、重分配三大政治哲學 (效益主義、羅爾斯無知之幕、諾齊克自由意志)、負所得稅與 EITC、貧窮陷阱 | ✅ **全新完成** | [開啟 Chapter 20 教材](./Chapter_20_教材.md) |'
    ),
    (
        '| **Chapter 28** | **期末考** | [CH28.pdf](./../../Reference/NCU_Classes/經濟學/CH28.pdf) | 失業與勞動市場 (Unemployment)：勞動力統計指標 (失業率、勞參率)、怯志工作者、自然失業率 vs 循環性失業、摩擦性失業與失業保險、結構性失業三大成因 (最低工資、工會、效率工資) | ✅ **全新完成** | [開啟 Chapter 28 教材](./Chapter_28_教材.md) |',
        '| **Chapter 28** | **期末考** | [CH28.pdf](./../../Reference/NCU_Classes/經濟學/CH28.pdf) (全 71 頁 / P.1~P.71) | 失業與勞動市場 (Unemployment)：勞動力統計指標 (失業率、勞參率)、怯志工作者、自然失業率 vs 循環性失業、摩擦性失業與失業保險、結構性失業三大成因 (最低工資、工會、效率工資) | ✅ **全新完成** | [開啟 Chapter 28 教材](./Chapter_28_教材.md) |'
    )
]

ds_index_replacements = [
    (
        '| **Chapter 4** | **期末考** | [DS_Ch4.pdf](./../../Reference/NCU_Classes/資料結構/DS_Ch4.pdf) | 堆疊受限線性串列、LIFO 原理、鏈結與循序陣列實作、後序算式求值、中序轉後序 (ICP/ISP 優先權)、括號平衡對稱性檢查、迷宮回溯搜尋、函式呼叫堆疊 (Stack Frame) | ✅ **全新完成** | [開啟 Chapter 4 教材](./Chapter_4_教材.md) |',
        '| **Chapter 4** | **期末考** | [DS_Ch4.pdf](./../../Reference/NCU_Classes/資料結構/DS_Ch4.pdf) (全 42 頁 / 84 投影片 / Slide 1~84) | 堆疊受限線性串列、LIFO 原理、鏈結與循序陣列實作、後序算式求值、中序轉後序 (ICP/ISP 優先權)、括號平衡對稱性檢查、迷宮回溯搜尋、函式呼叫堆疊 (Stack Frame) | ✅ **全新完成** | [開啟 Chapter 4 教材](./Chapter_4_教材.md) |'
    )
]

stats_index_replacements = [
    (
        '| **Chapter 5** | **離散機率分配 (Discrete Probability Distributions)** | 7 個 | 13 題 | [開啟 Chapter 5 教材](./Chapter_5_教材.md) |',
        '| **Chapter 5** | **離散機率分配 (Discrete Probability Distributions)** <br> *(期末考範圍 · [Chapter 5.pdf](./../../Reference/NCU_Classes/統計學/上學期/Chapter%205.pdf) 全 70 頁 / P.1~P.70)* | 7 個 | 13 題 | [開啟 Chapter 5 教材](./Chapter_5_教材.md) |'
    )
]

if __name__ == '__main__':
    update_file('Study_Materials/作業系統/Chapter_6_教材.md', os_ch6_replacements)
    update_file('Study_Materials/作業系統/Chapter_7_教材.md', os_ch7_replacements)
    update_file('Study_Materials/作業系統/Chapter_8_教材.md', os_ch8_replacements)
    update_file('Study_Materials/統計學/Chapter_5_教材.md', stats_ch5_replacements)
    update_file('Study_Materials/經濟學/Chapter_19_教材.md', econ_ch19_replacements)
    update_file('Study_Materials/經濟學/Chapter_20_教材.md', econ_ch20_replacements)
    update_file('Study_Materials/經濟學/Chapter_28_教材.md', econ_ch28_replacements)
    update_file('Study_Materials/資料結構/Chapter_4_教材.md', ds_ch4_replacements)
    
    update_file('Study_Materials/作業系統/_INDEX.md', os_index_replacements)
    update_file('Study_Materials/經濟學/_INDEX.md', econ_index_replacements)
    update_file('Study_Materials/資料結構/_INDEX.md', ds_index_replacements)
    update_file('Study_Materials/統計學/_INDEX.md', stats_index_replacements)
