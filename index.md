# 🎯 國立中央大學 115-1 期中考範圍與複習索引

> **最後更新日期**：2026-11-17  
> **系統狀態**：學業講義已全數同步至 `./Reference/NCU_Classes/`，背誦導航可開啟 [`index.html`](./index.html)。

---

## 📌 期中考各科考試範圍 (Midterm Exam Scope)

| 科目名稱 | 授課教師 | 學分 / 必選修 | 期中考範圍 | 本地講義與教材連結 | 隨身背誦 / 題解 |
| :--- | :--- | :---: | :--- | :--- | :--- |
| **作業系統**<br>`IM2046` | 許志宇 | 3 學分<br>系訂必修 | **Ch1 ～ Ch5**<br>• Ch1: Introduction<br>• Ch2: Operating-System Structures<br>• Ch3: Processes<br>• Ch4: Threads<br>• Ch5: CPU Scheduling | 📂 [作業系統講義目錄](./Reference/NCU_Classes/作業系統/)<br>• `OS-ch01.ppt` ～ `OS-ch05.ppt`<br>📂 [作業系統教材筆記](./Study_Materials/作業系統/) | 📝 [作業系統背誦筆記](./Study_Materials/作業系統/) |
| **經濟學**<br>`MT1011-E` | 張李治華 | 3 學分<br>院訂必修 | **Ch1 ～ Ch9**<br>• 供需模型與彈性計算<br>• 效率、剩餘與租稅無謂損失<br>• 國際貿易與外部性<br>• 公共財與共有資源<br>• 生產成本與市場結構 | 📂 [經濟學講義目錄](./Reference/NCU_Classes/經濟學/)<br>• `CH1.pdf` ～ `CH9.pdf`<br>• `CH2` ～ `CH9 題解.pdf`<br>• `作業(CH1~CH2).pdf` | ⚡ [ECON 期中背誦表 (HTML)](./Study_Materials/經濟學/ECON_期中背誦表.html)<br>📖 [CH1~CH9 詳解題庫](./Reference/NCU_Classes/經濟學/ECON_CH1_CH9_Master_Solution.md) |
| **統計學**<br>`MT2041-E` | 黃滋羚 | 3 學分<br>院訂必修 | **Ch1 ～ Ch4**<br>• Ch1: Introduction & Descriptive Stats<br>• Ch2: Probability & Bayes' Theorem<br>• Ch3: Discrete Random Variables<br>• Ch4: Continuous Random Variables | 📂 [統計學講義目錄](./Reference/NCU_Classes/統計學/上學期/)<br>• `Chapter 1.pdf` ～ `Chapter 4.pdf`<br>• `Course Introduction.pdf` | 📊 [統計學教材庫](./Study_Materials/統計學/) |
| **資料與檔案結構**<br>`IM2011` | 蘇昆良 | 3 學分<br>系訂必修 | **Ch1 ～ Ch3 的 P.67 前**<br>• Ch1: Basic Concepts & Big-O<br>• Ch2: Arrays & Representations<br>• Ch3: Stacks & Queues（至 **P.67 前**） | 📂 [資料結構講義目錄](./Reference/NCU_Classes/資料結構/)<br>• `DS_Ch1.pdf`<br>• `DS_Ch2.pdf`<br>• `DS_Ch3.pdf` | ⚡ [DS 期中 54 核心考點速記卡 (HTML)](./Study_Materials/資料結構/DS_期中背誦表.html)<br>📝 [DS 期中考背誦指南 (MD)](./Study_Materials/資料結構/DS_期中背誦表.md) |

---

## 📋 各科核心複習重點清單

### 1. 作業系統 (Operating Systems) — `Ch1 ~ Ch5`

- [ ] **Ch1 Overview**：OS 目的、Kernel 模式 vs User 模式、Dual Mode 操作、Timer 中斷機制、DMA 架構。
- [ ] **Ch2 OS Structures**：System Calls 流程、參數傳遞三種方式、OS 核心架構（Monolithic vs Microkernel vs Layered）。
- [ ] **Ch3 Processes**：Process State 轉換圖、PCB 組成、Context Switch 開銷、IPC 機制（Shared Memory vs Message Passing）、`fork()` 與行程樹。
- [ ] **Ch4 Threads**：User Threads vs Kernel Threads（1:1、M:1、M:N 模型）、Multithreading Models、Implicit Threading、Thread Pools。
- [ ] **Ch5 CPU Scheduling**：排程準則（Throughput, Turnaround, Waiting, Response Time）、FCFS、SJF / SRTF、Priority Scheduling、Round Robin (RR) 時間片挑選、Multilevel Queue。

---

### 2. 經濟學 (Economics) — `Ch1 ~ Ch9`

- [ ] **Ch1~Ch3 基礎與供需**：機會成本、生產可能曲線 (PPF)、比較利益原理、供需曲線移動 vs 線上移動。
- [ ] **Ch4~Ch5 彈性與應用**：需求價格彈性（中點法公式）、總收益與彈性關係、供給彈性、所得彈性與交叉彈性。
- [ ] **Ch6 政府政策**：價格上限 (Price Ceiling) 與價格下限 (Price Floor) 的短缺/過剩效應、從量稅對消費者與生產者負擔之歸宿。
- [ ] **Ch7~Ch8 福利經濟學與課稅**：消費者剩餘 (CS)、生產者剩餘 (PS)、社會總剩餘極大化、課稅無謂損失 (Deadweight Loss, DWL) 幾何圖形分析。
- [ ] **Ch9 國際貿易**：世界價格 vs 國內價格、出口國與進口國福利變動、關稅 (Tariff) 與進口配額 (Quota) 對福利與 DWL 之衝擊。

---

### 3. 統計學 (Statistics) — `Ch1 ~ Ch4`

- [ ] **Ch1 敘述統計**：母體 vs 樣本、平均數、中位數、眾數、變異數、標準差、Z-Score、柴比雪夫定理 (Chebyshev's Theorem)、經驗法則。
- [ ] **Ch2 機率論基礎**：樣本空間與事件、互斥與獨立事件、條件機率公式 $P(A|B) = \frac{P(A \cap B)}{P(B)}$、全機率定理、貝氏定理 (Bayes' Rule)。
- [ ] **Ch3 離散隨機變數**：機率質量函數 (PMF)、累積分配函數 (CDF)、期望值 $E(X)$ 與變異數 $Var(X)$ 性質、二項分配 (Binomial)、卜瓦松分配 (Poisson)、超幾何分配。
- [ ] **Ch4 連續隨機變數**：機率密度函數 (PDF) 性質、均勻分配 (Uniform)、常態分配 (Normal) 查表與標準化 $Z = \frac{X-\mu}{\sigma}$、指數分配 (Exponential)。

---

### 4. 資料結構 (Data Structures) — `Ch1 ~ Ch3 (P.67 前)`

- [ ] **Ch1 基本觀念與複雜度**：漸近符號（Big-$O$, $\Omega$, $\Theta$）、遞迴時間複雜度推導（Master Theorem / 遞迴樹）、費氏數列與河內塔複雜度。
- [ ] **Ch2 陣列與表示法**：列優先 (Row-major) 與行優先 (Column-major) 定址計算公式、稀疏矩陣 (Sparse Matrix) 三元組表示法與轉置演算法。
- [ ] **Ch3 堆疊與佇列 (至 P.67 前)**：
  - **Stack**：LIFO 原理、Push/Pop 邊界條件、括號對稱性檢查、中序 (Infix) 轉後序 (Postfix) 運算式轉換與求值。
  - **Queue**：FIFO 原理、環狀佇列 (Circular Queue) 繞回指標公式 `(rear + 1) % MAX`、空滿狀態判定判準。
  - *(注意：P.67 之後之內容不納入本次期中範圍)*

---

## 🧭 快速複習導航

- 📲 **手機/離線隨身背誦導航**：[`index.html`](./index.html)
- 📝 **個人學期待辦與目標**：[`Todo.md`](./Todo.md)
- 📊 **學業進度追蹤庫**：[`academic_tracker.json`](./academic_tracker.json)
- 📚 **完整課程講義庫**：[`Reference/NCU_Classes/`](./Reference/NCU_Classes/)
- 🧠 **AI 核心教材庫**：[`Study_Materials/`](./Study_Materials/)
- 🎯 **模擬試題與歷屆題庫**：[`Test_Bank/`](./Test_Bank/)
