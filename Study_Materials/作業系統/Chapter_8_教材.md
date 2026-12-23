# Chapter 8: Mass-Storage Systems (大量儲存系統架構)

> 📚 **課程名稱**：作業系統 (Operating Systems)  
> 📖 **對應章節**：Silberschatz Chapter 10 / Lecture Chapter 8 Mass-Storage Systems  
> 👨‍🏫 **授課教師**：陳以錚 教授 (NCU IM)  
> 📄 **參考講義**：[OS-ch08.ppt](./../../Reference/NCU_Classes/作業系統/OS-ch08.ppt)（全 37 頁 / Slide 1 ~ 37）  
> 🔖 **先修觀念**：[Chapter 6 主記憶體管理](./Chapter_6_教材.md)、[Chapter 7 虛擬記憶體與需求分頁](./Chapter_7_教材.md)、I/O 匯流排架構與硬體中斷

---

## 🗺️ 知識架構總覽 (Tree Diagram)

```mermaid
flowchart LR
    Root(["Chapter 8: Mass-Storage Systems"])

    Root --> Sec1["1. 磁碟實體結構與存取時間<br>(Disk Physical Structure & Access Time)<br>📄 Slide 3 ~ 15"]
    Sec1 --> Sub1_1["磁碟幾何結構<br>(Platter / Track / Sector / Cylinder)"]
    Sec1 --> Sub1_2["存取時間組成四要素<br>(Seek Time / Rotational Latency / Transfer)"]
    Sec1 --> Sub1_3["固態硬碟與傳統磁碟<br>(SSD NAND Flash vs HDD Mechanical)"]

    Root --> Sec2["2. 磁碟排程演算法<br>(Disk Scheduling Algorithms)<br>📄 Slide 16 ~ 27"]
    Sec2 --> Sub2_1["FCFS 與 SSTF<br>(First-Come First-Served vs Shortest Seek Time)"]
    Sec2 --> Sub2_2["SCAN 與 C-SCAN<br>(Elevator Algorithm vs Circular SCAN)"]
    Sec2 --> Sub2_3["LOOK 與 C-LOOK<br>(Practical Edge-Optimized Scanning)"]

    Root --> Sec3["3. 磁碟管理與置換空間<br>(Disk Management & Swap Space)<br>📄 Slide 10~12, 36~37"]
    Sec3 --> Sub3_1["低階格式化與分割<br>(Low-level Format, Partition, Logical Format)"]
    Sec3 --> Sub3_2["開機區塊與壞軌處理<br>(Bootstrap Loader & Bad Block Sparing)"]
    Sec3 --> Sub3_3["Swap 空間管理<br>(Raw Partition vs Regular File)"]

    Root --> Sec4["4. RAID 容錯磁碟陣列架構<br>(RAID Storage Architecture)<br>📄 Slide 28 ~ 35"]
    Sec4 --> Sub4_1["條帶化與鏡像基礎<br>(Data Striping vs Disk Mirroring)"]
    Sec4 --> Sub4_2["RAID 0, 1, 4, 5, 6 演進<br>(Parity Disk vs Distributed Parity)"]
    Sec4 --> Sub4_3["複合陣列比較<br>(RAID 0+1 vs RAID 1+0 Reliability)"]

    click Sec1 href "#sec-1" "👉 點擊前往 1. 磁碟實體結構與存取時間"
    click Sec2 href "#sec-2" "👉 點擊前往 2. 磁碟排程演算法"
    click Sec3 href "#sec-3" "👉 點擊前往 3. 磁碟管理與置換空間"
    click Sec4 href "#sec-4" "👉 點擊前往 4. RAID 容錯磁碟陣列架構"
```

<a id="tree-diagram"></a>

### 🎯 本章學習進度檢核 (完成後打勾，建立成就反饋)

- [ ] [1. 磁碟實體結構與存取時間 (Platter, Track, Cylinder, Seek Time, Latency Calculation) 📄 (Slide 3 ~ 15)](#sec-1)
- [ ] [2. 磁碟排程演算法 (FCFS, SSTF, SCAN, C-SCAN, LOOK, C-LOOK) 📄 (Slide 16 ~ 27)](#sec-2)
- [ ] [3. 磁碟管理與置換空間 (Low-level Formatting, Bad Blocks, Swap Management) 📄 (Slide 10~12, 36~37)](#sec-3)
- [ ] [4. RAID 容錯磁碟陣列架構 (RAID 0, 1, 5, 6, RAID 10 vs RAID 01) 📄 (Slide 28 ~ 35)](#sec-4)

---

## 📖 知識點教材

<a id="sec-1"></a>

### 1. 磁碟實體結構與存取時間 (Disk Physical Structure & Access Time) 📄 [Slide 3 ~ 15]

> 📍 **講義對應範圍**：[OS-ch08.ppt](./../../Reference/NCU_Classes/作業系統/OS-ch08.ppt) Slide 3 ~ 15

#### 📌 核心概念

傳統機械硬碟（HDD, Hard Disk Drive）提供了現代電腦系統絕大多數的次級非揮發性儲存空間（Secondary Storage）。
硬碟是由一至多片同軸高速旋轉的**圓形磁盤（Platters）**構成，每個盤面塗有磁性記錄材質。透過機械式**磁頭臂（Disk Arm）**帶動**讀寫磁頭（Read-Write Heads）**在盤面上空以奈米級高度浮動，達成資料之讀寫。

#### 📐 關鍵公式 / 定理

1. **磁碟實體幾何維度**：
   - **磁軌 (Tracks)**：盤面上同心圓狀的資料軌道。
   - **磁區 (Sectors)**：每條磁軌被等角或等密度切割成的弧形最小儲存單元（傳統為 512 Bytes，現代多為 4 KB Advanced Format）。
   - **磁柱 (Cylinders)**：所有盤面上半徑相同的一組磁軌集合。**所有磁頭固定在同一磁頭臂上同時移動，因此磁頭無須移臂即可同時存取同一個磁柱內的所有磁軌**！

2. **磁碟存取時間組成公式 (Access Time Formula, 必考計算題)**：
   一次完整的磁碟 I/O 存取時間由以下四個要素累加而成：
   $$\text{Total Access Time} = \text{Seek Time} + \text{Rotational Latency} + \text{Transfer Time} + \text{Controller Overhead}$$

   - **尋道時間 (Seek Time, $T_s$)**：啟動磁臂將讀寫磁頭從當前磁柱**橫向移動到目標磁柱**所需的時間。**機械硬碟最昂貴的時間瓶頸**（平均約 3 ~ 10 ms）。
   - **旋轉延遲 (Rotational Latency, $T_r$)**：磁頭停在目標磁柱後，等待**目標磁區旋轉至磁頭下方**的時間。
     - 若硬碟轉速為 $R\text{ RPM}$（每分鐘轉數，如 7200 RPM 或 15000 RPM）：
       - 轉一圈所需時間 $T_{\text{rev}} = \frac{60}{R} \text{ 秒}$。
       - **平均旋轉延遲（Average Latency）**為轉半圈時間：
         $$T_r = \frac{1}{2} \times T_{\text{rev}} = \frac{1}{2} \times \frac{60}{R} = \frac{30}{R} \text{ 秒}$$
   - **傳輸時間 (Transfer Time, $T_t$)**：磁區經過磁頭下方時，資料實際被讀取並透過匯流排傳輸的時間：
     $$T_t = \frac{\text{Data Size}}{\text{Transfer Rate}}$$

#### 💡 重要觀念提醒

- **磁頭撞擊 (Head Crash)**：讀寫磁頭非常貼近盤面。若震動或灰塵導致磁頭直接刮擦磁盤表面，將造成磁盤實體刮傷與永久資料損毀。
- **固態硬碟 (SSD, Solid-State Disk)**：由 NAND Flash 與控制器構成。
  - **優點**：完全無機械移動部件，**尋道時間與旋轉延遲皆為 0**！隨機讀取極快、抗震、省電。
  - **缺點與挑戰**：快閃記憶體無法直接覆寫（In-place update），必須以「Page」為單位讀寫、以「Block」為單位先抹除（Erase）再寫入。需仰賴 Flash Translation Layer (FTL) 與耗損平衡（Wear Leveling）演算法避免區塊提早老化磨損。

#### 📊 範例

**【題目】** 某 7200 RPM 的磁碟機，平均尋道時間為 $8\text{ ms}$，內部傳輸速率為 $100\text{ MB/s}$，控制器開銷為 $0.1\text{ ms}$。
若欲讀取一個大小為 $4\text{ KB}$ 的獨立磁區，求平均存取時間？

**【逐步解題】**

1. **計算平均旋轉延遲 $T_r$**：
   - 轉速 $R = 7200\text{ RPM} \implies T_{\text{rev}} = \frac{60}{7200} = \frac{1}{120}\text{ s} \approx 8.333\text{ ms}$。
   - 平均旋轉延遲 $T_r = \frac{8.333\text{ ms}}{2} \approx 4.167\text{ ms}$。
2. **計算資料傳輸時間 $T_t$**：
   - $T_t = \frac{4\text{ KB}}{100\text{ MB/s}} = \frac{4 \times 10^3\text{ Bytes}}{100 \times 10^6\text{ Bytes/s}} = 0.00004\text{ s} = 0.04\text{ ms}$。
3. **加總總存取時間**：
   $$\text{Total Time} = 8\text{ ms (Seek)} + 4.167\text{ ms (Latency)} + 0.04\text{ ms (Transfer)} + 0.1\text{ ms (Overhead)} \approx 12.307\text{ ms}$$
   *觀念洞察*：真正花在「傳輸資料」的時間只有 $0.04\text{ ms}$（不到總時間的 $0.3\%$），超過 $99\%$ 的時間全耗費在「機械尋道與旋轉」！因此**磁碟排程演算法**的優劣對系統效能具決定性影響。

<a id="q-sec-1"></a>

#### ✏️ 練習題

**Q1.** [Medium] 某企業伺服器採用 15000 RPM 的高速硬碟，其「平均旋轉延遲（Average Rotational Latency）」約為多少毫秒？
(A) $4.0\text{ ms}$  
(B) $2.0\text{ ms}$  
(C) $1.0\text{ ms}$  
(D) $0.5\text{ ms}$  

**Q2.** [Hard] 關於固態硬碟（SSD）與傳統機械硬碟（HDD）的比較，下列敘述何者**錯誤**？
(A) SSD 因為沒有磁頭臂與旋轉磁盤，因此其尋道時間與旋轉延遲皆可視為 0  
(B) SSD 在更新已經存有資料的 Page 時，可以直接覆寫（Overwrite），無須事先抹除  
(C) SSD 控制器通常內建 Wear Leveling 技術，將寫入操作均勻分散至各個 Block 以延長壽命  
(D) 磁碟排程演算法（如 SCAN / SSTF）對 SSD 的效能提升幅度遠小於 HDD  

👉 [查看本節練習題答案與詳細解析](#ans-sec-1)

---

<a id="sec-2"></a>

### 2. 磁碟排程演算法 (Disk Scheduling Algorithms) 📄 [Slide 16 ~ 27]

> 📍 **講義對應範圍**：[OS-ch08.ppt](./../../Reference/NCU_Classes/作業系統/OS-ch08.ppt) Slide 16 ~ 27

#### 📌 核心概念

作業系統維護著一個等待存取磁碟的 I/O 請求佇列（Disk Queue）。每個請求指定了欲存取的磁柱號碼（Cylinder Number）。
由於尋道時間正比於磁臂移動的磁柱距離，**磁碟排程演算法（Disk Scheduling）的核心目標是：重新排列請求的處理順序，使磁頭移動的總磁柱距離（Total Head Movement）最小化**！

#### 📐 關鍵公式 / 定理

1. **FCFS (First-Come, First-Served)**：
   - 依請求到達順序先到先做。
   - **評價**：公平、零飢餓，但磁臂在磁盤內外圈來回瘋狂擺動（Wild Swing），總移動距離極大，效能最差。

2. **SSTF (Shortest Seek Time First)**：
   - 每次挑選距離當前磁頭位置**最近（最小尋道距離）**的請求先服務。
   - **評價**：大幅縮短移動距離；但本質為貪婪法（Greedy），如果局部區域持續湧入新請求，**會導致遠端磁柱的請求發生嚴重的飢餓現象（Starvation）**！

3. **SCAN (電梯演算法 Elevator Algorithm)**：
   - 磁頭由當前位置朝某一特定方向（如向內圈）持續前進，沿途掃描並服務所有請求；**直到抵達該方向的最端點磁柱（如磁柱 0 或最大磁柱）**，隨後掉頭反向移動，繼續服務反方向的請求。
   - **評價**：杜絕了飢餓現象；但剛掉頭的區域請求密度最低，而另一端等待最久，服務均勻性不足。

4. **C-SCAN (Circular SCAN 環形掃描)**：
   - 專為提供**更均勻的等待時間（More Uniform Wait Time）**而設計。
   - 磁頭單向移動（如只在向外圈移動時服務請求）；當抵達磁碟最外端時，**立即不服務任何請求、全速將磁臂直接拉回最內端起點（磁柱 0）**，然後重新向外掃描服務。

5. **LOOK 與 C-LOOK (實用首選改良版)**：
   - SCAN 與 C-SCAN 必須呆板地走到實體磁碟的最邊界（0 或 Max）。
   - **LOOK / C-LOOK**：磁頭只需走到**該方向上「最後一個請求（Last Request）」所在的磁柱**，一旦確認該方向前方已無請求，**便立即折返**！
   - **地位**：在現代作業系統中，LOOK 與 C-LOOK 取代了標準的 SCAN/C-SCAN，成為實際實作時的標準典範。

#### 💡 重要觀念提醒

| 演算法 | 移動模式 | 是否保證無飢餓？ | 實務評價 |
| :--- | :--- | :---: | :--- |
| **FCFS** | 先來先做 | ✅ 無飢餓 | 效能低落，僅作基準對比 |
| **SSTF** | 挑最近的做 | **⚠️ 易引發飢餓** | 平均尋道距離短，但缺乏公平性 |
| **SCAN** | 來回雙向掃描至磁盤端點 | ✅ 無飢餓 | 電梯模型，實務常用 |
| **C-SCAN** | 單向服務，空車直奔起點 | ✅ 無飢餓 | 等待時間最均勻 |
| **LOOK / C-LOOK** | 掃描至該方向最後一個請求即折返 | ✅ 無飢餓 | **現代機械磁碟實務最優排程** |

#### 📊 範例

**【題目】** 某硬碟有 200 個磁柱（編號 0 ~ 199）。磁頭目前位於磁柱 **53**，前一次移動方向為「向磁柱增大方向（向右）」。
磁碟請求佇列如下：`98, 183, 37, 122, 14, 124, 65, 67`。
請分別計算 **SSTF**、**SCAN** 與 **C-LOOK** 的磁頭總移動磁柱距離（Total Head Movement）。

**【逐步解題】**

1. **SSTF 演算**：
   - 起點：`53`
   - 依序找最近：
     $53 \to 65$ (12) $\to 67$ (2) $\to 37$ (30) $\to 14$ (23) $\to 98$ (84) $\to 122$ (24) $\to 124$ (2) $\to 183$ (59)
   - 總移動距離 $= 12 + 2 + 30 + 23 + 84 + 24 + 2 + 59 = 236\text{ 磁柱}$。
2. **SCAN 演算（向右走到底 199，再向左）**：
   - 起點 `53`，向右順序：$65 \to 67 \to 98 \to 122 \to 124 \to 183 \to 199$（必須抵達端點 199！）。
   - 向右距離 $= 199 - 53 = 146$。
   - 掉頭向左順序：$37 \to 14$。
   - 向左距離 $= 199 - 14 = 185$。
   - 總移動距離 $= 146 + 185 = 331\text{ 磁柱}$（或 $(199-53) + (199-14) = 331$）。
3. **C-LOOK 演算（向右走到最大請求 183，飛回最小請求 14，再向右）**：
   - 起點 `53`，向右服務：$65 \to 67 \to 98 \to 122 \to 124 \to 183$。
     - 移動距離 $= 183 - 53 = 130$。
   - 飛回最小請求 `14`（不服務）：
     - 移動距離 $= 183 - 14 = 169$。
   - 從 14 向右服務至剩下請求 `37`：
     - 移動距離 $= 37 - 14 = 23$。
   - 總移動距離 $= 130 + 169 + 23 = 322\text{ 磁柱}$。

<a id="q-sec-2"></a>

#### ✏️ 練習題

**Q1.** [Medium] 關於磁碟排程演算法的特性，下列敘述何者正確？
(A) SSTF 演算法保證每個請求都能在有限時間內獲得服務，不會發生飢餓  
(B) C-SCAN 與 SCAN 相比，其主要優勢在於能提供比 SCAN 更均勻的等待時間（Uniform wait time）  
(C) LOOK 演算法與 SCAN 演算法完全相同，都必須走訪至實體磁碟的邊界軌道 0 與 Max  
(D) FCFS 演算法的磁頭總移動距離通常在所有排程演算法中是最小的  

**Q2.** [Hard] 某磁碟佇列如下：`10, 80, 30, 70, 20`，磁頭目前在 `45`，正在向磁柱編號減小方向（向左）移動。若使用 **LOOK** 演算法，磁頭服務請求的完整走訪順序為何？總移動距離為多少？
(A) $45 \to 30 \to 20 \to 10 \to 70 \to 80$；總距離 $= 105$  
(B) $45 \to 30 \to 20 \to 10 \to 0 \to 70 \to 80$；總距離 $= 125$  
(C) $45 \to 30 \to 20 \to 10 \to 80 \to 70$；總距離 $= 115$  
(D) $45 \to 70 \to 80 \to 30 \to 20 \to 10$；總距離 $= 105$  

👉 [查看本節練習題答案與詳細解析](#ans-sec-2)

---

<a id="sec-3"></a>

### 3. 磁碟管理與置換空間 (Disk Management & Swap-Space Management) 📄 [Slide 10 ~ 12, 36 ~ 37]

> 📍 **講義對應範圍**：[OS-ch08.ppt](./../../Reference/NCU_Classes/作業系統/OS-ch08.ppt) Slide 10 ~ 12, 36 ~ 37（含教科書 Ch12 分區與置換空間架構）

#### 📌 核心概念

一個全新的空白磁盤在能夠存放作業系統與檔案之前，必須歷經一系列嚴謹的低階與高階格式化工程。此外，當磁碟在長期運作中出現物理瑕疵（壞軌 Bad Blocks）時，硬體控制器與作業系統必須提供自動容錯替補機制。

#### 📐 關鍵公式 / 定理

1. **磁碟初始化的三個階段**：
   - **實體格式化 (Physical / Low-Level Formatting)**：在工廠端完成。在裸盤面上磁化刻劃出磁區（Sectors）的標頭結構（Header）、資料區（Data, 如 512B/4KB）、以及結尾的**錯誤更正碼（ECC, Error-Correcting Code）**。
   - **磁碟分割 (Partitioning)**：將磁碟劃分為一或多個獨立的磁柱群組（Partitions / Volumes）。作業系統將每個分割區視為獨立的邏輯磁碟。
   - **邏輯格式化 (Logical Formatting / Make Filesystem)**：在分割區內建立作業系統檔案系統結構（如 Inode table, File Allocation Table, Free-space list, Root directory）。

2. **開機區塊 (Boot Block & Bootstrap)**：
   - 電腦開機時，主機板 ROM / UEFI 中的小型韌體會被加載。
   - 韌體找到啟動磁碟的第一個磁區——**主開機紀錄 (MBR, Master Boot Record / Boot Block)**。
   - MBR 中的開機程式碼載入作業系統核心映像檔至記憶體中啟動。

3. **壞軌管理 (Bad Blocks Handling)**：
   - **磁區備用與轉發 (Sector Sparing / Forwarding)**：低階格式化時，控制器在每條磁軌預留若干備用磁區（Spare sectors）。當偵測到某個磁區損壞時，控制器自動在硬體內部將該邏輯磁區號碼重新映射（Remap）至備用磁區，作業系統對此完全無感。
   - **磁區滑動 (Sector Slipping)**：將損壞磁區之後的所有磁區依序向後滑移一位，維持連續讀取的最佳效能。

4. **置換空間管理 (Swap-Space Management)**：
   - 虛擬記憶體用來暫存被置換頁面的專用磁碟空間。
   - **存放形式**：
     - **一般檔案系統內的大檔案**：配置簡單，但每次存取皆需經過檔案系統目錄與 Inode 查找，速度慢。
     - **獨立原始分割區 (Raw Partition)**：**現代主流**。跳過任何檔案系統開銷，不使用目錄結構，直接以連續磁區高速寫入讀取，專為極致 I/O 吞吐最佳化。

#### 💡 重要觀念提醒

- **ECC 機制**：磁碟每次寫入時，控制器會根據資料計算出 ECC 值寫在磁區末尾。讀取時重新計算；若有微小位元翻轉（1~2 bits），ECC 能在硬體端**自動修正**；若毀損嚴重超出修正能力，則回報 Unrecoverable Read Error，觸發壞軌替換。

<a id="q-sec-3"></a>

#### ✏️ 練習題

**Q1.** [Medium] 關於磁碟壞軌（Bad Block）的處理機制，下列敘述何者正確？
(A) 磁區備用（Sector Sparing）是讓作業系統主動在檔案系統的目錄中將該檔案刪除  
(B) 磁碟控制器透過硬體層級的重映射（Remapping），將損壞磁區的邏輯編號轉發給預留的備用磁區  
(C) 磁區滑動（Sector Slipping）會使原本連續的磁區變成非連續，大幅增加尋道時間  
(D) 低階格式化（Low-level format）是在作業系統安裝時由使用者在終端機執行的指令  

👉 [查看本節練習題答案與詳細解析](#ans-sec-3)

---

<a id="sec-4"></a>

### 4. RAID 容錯磁碟陣列架構 (RAID Storage Architecture) 📄 [Slide 28 ~ 35]

> 📍 **講義對應範圍**：[OS-ch08.ppt](./../../Reference/NCU_Classes/作業系統/OS-ch08.ppt) Slide 28 ~ 35

#### 📌 核心概念

隨著 CPU 與記憶體效能暴增，單一機械硬碟的傳輸速率與可靠度成為現代系統的最大短板。
加州大學柏克萊分校於 1988 年提出 **RAID (Redundant Array of Independent Disks, 獨立磁碟容錯陣列)** 技術：透過將多顆便宜的小硬碟組織成單一邏輯大硬碟，達成兩大核心目標：

1. **提升效能 (Performance Enhancement)**：利用多磁碟平行 I/O（資料條帶化 Data Striping）。
2. **提升可靠度 (Reliability Improvement)**：利用冗餘資料（鏡像 Mirroring 或同位元 Parity）達成單顆或多顆硬碟損壞時資料零遺失！

#### 📐 關鍵公式 / 定理

1. **RAID 0 (無冗餘條帶化 Non-redundant Striping)**：
   - 將資料切分為區塊（Blocks），交錯分散寫入各顆磁碟（Striping）。
   - **容量利用率**：$100\%$。
   - **可靠度**：**極低（甚至比單一硬碟更危險）**！任一顆硬碟損壞，全體資料灰飛煙滅。純追求讀寫吞吐量（如影片剪輯快取）。

2. **RAID 1 (磁碟鏡像 Disk Mirroring)**：
   - 每份資料在另一顆實體硬碟上保存一模一樣的完整副本（1:1 Mirror）。
   - **容量利用率**：$\frac{1}{2} = 50\%$（成本最高）。
   - **優點**：讀取可平行分流，可靠度極高；任一硬碟損壞另一顆無縫接軌。

3. **RAID 4 (專用同位元檢查碟 Dedicated Parity Disk)**：
   - 區塊級條帶化，額外配置一顆專屬的硬碟存放同位檢查碼（Parity，由其他資料磁碟做 XOR 運算求得：$P = D_1 \oplus D_2 \oplus \dots \oplus D_n$）。
   - **容錯力**：允許任意 1 顆磁碟損壞。
   - **致命弱點**：**同位元磁碟瓶頸（Parity Disk Bottleneck）**！任何資料磁碟發生小寫入時，專用同位碟都必須被讀寫更新，導致同位碟負載過載成為全系統塞車源頭。

4. **RAID 5 (區塊交錯分散式同位檢查 Block-Interleaved Distributed Parity)**：
   - **現代最普及的企業儲存架構**。
   - 將同位元檢查區塊（Parity Blocks）**均勻分散輪流存放在所有磁碟中**，徹底消除了 RAID 4 的單一寫入瓶頸！
   - 設陣列共有 $N$ 顆硬碟：
     $$\text{Effective Storage Capacity} = (N - 1) \times \text{Single Disk Capacity}$$
     $$\text{Storage Efficiency} = \frac{N - 1}{N}$$
   - **容錯力**：允許**任意 1 顆硬碟故障**而資料不遺失（損壞時由其餘硬碟透過 XOR 反向推導還原）。

5. **RAID 6 (雙重分散同位元檢查 $P+Q$ Redundancy)**：
   - 針對巨量資料儲存。每個資料條帶計算兩組相異的同位元校驗碼（$P$ 與 $Q$，通常利用 Reed-Solomon 演算法）。
   - **容量利用率**：$\frac{N - 2}{N}$。
   - **容錯力**：**可容忍任意 2 顆硬碟同時損壞**！

6. **嵌套複合 RAID：RAID 0+1 vs RAID 1+0 (必考辨析)**：
   - **RAID 0+1 (Striped Mirrors)**：先做兩組 RAID 0 條帶化，再把這兩組做 RAID 1 鏡像。
   - **RAID 1+0 / RAID 10 (Mirrored Stripes)**：先兩兩做 RAID 1 鏡像，再將鏡像組做 RAID 0 條帶化。
   - **可靠度大對比**：**RAID 10 的容錯可靠度遠高於 RAID 01**！
     - 在 RAID 01 中，只要兩組 RAID 0 中各有 1 顆損壞（共損壞 2 顆），整個陣列立即崩潰。
     - 在 RAID 10 中，只要損壞的 2 顆硬碟不在同一個鏡像對（Mirror Pair）內，系統依然完好如初！

#### 💡 重要觀念提醒

| RAID 級別 | 最小硬碟數 | 容量利用率 | 容許損壞硬碟數 | 核心應用場景 |
| :--- | :---: | :---: | :---: | :--- |
| **RAID 0** | 2 | $100\%$ | **0** | 純高速非關鍵運算 |
| **RAID 1** | 2 | $50\%$ | 1 (在 2 顆配置下) | 系統開機碟、金融交易日誌 |
| **RAID 5** | 3 | $\frac{N-1}{N}$ | **1** | 通用伺服器、檔案儲存 |
| **RAID 6** | 4 | $\frac{N-2}{N}$ | **2** | 超大容量硬碟陣列防二度損壞 |
| **RAID 10** | 4 | $50\%$ | **至少 1，最多 $N/2$** | 高效能交易資料庫首選 |

#### 📊 範例

**【題目】** 某公司採購了 6 顆容量皆為 4 TB 的相同硬碟。
(1) 若組建成 RAID 5 陣列，其可用容量為多少 TB？容許幾顆硬碟同時損壞？
(2) 若組建成 RAID 6 陣列，其可用容量為多少 TB？
(3) 若組建成 RAID 10 陣列，其可用容量為多少 TB？在此架構下，若第一顆損壞的硬碟是 Disk 0（與 Disk 1 組成鏡像對），則下一顆損壞哪一顆硬碟會導致全體資料遺失？

**【逐步解題】**

1. **RAID 5**：
   - 總顆數 $N = 6$。
   - 可用容量 $= (N - 1) \times 4\text{ TB} = (6 - 1) \times 4 = 20\text{ TB}$。
   - 容許損壞硬碟數 $= 1\text{ 顆}$。
2. **RAID 6**：
   - 可用容量 $= (N - 2) \times 4\text{ TB} = (6 - 2) \times 4 = 16\text{ TB}$。
   - 容許損壞硬碟數 $= 2\text{ 顆}$。
3. **RAID 10**：
   - 可用容量 $= \frac{N}{2} \times 4\text{ TB} = 3 \times 4 = 12\text{ TB}$。
   - Disk 0 與 Disk 1 為同一個 Mirror Pair。若 Disk 0 損壞，只要 **Disk 1** 也緊接著損壞，該鏡像對兩份副本皆毀滅，整個 RAID 10 陣列將立即遺失資料！

<a id="q-sec-4"></a>

#### ✏️ 練習題

**Q1.** [Medium] 關於 RAID 4 與 RAID 5 的機制對比，下列何者是 RAID 5 能徹底取代 RAID 4 的最核心原因？
(A) RAID 5 的硬碟空間利用率比 RAID 4 提高了一倍  
(B) RAID 5 將 Parity 區塊分散在所有硬碟上，消除了 RAID 4 單一 Parity 碟的寫入效能瓶頸  
(C) RAID 5 能夠容忍兩顆硬碟同時損壞，而 RAID 4 只能容忍一顆  
(D) RAID 5 不需要執行 XOR 運算，因此 CPU 負擔遠低於 RAID 4  

**Q2.** [Hard] 關於 RAID 0+1 與 RAID 1+0 的可靠度與架構比較，下列敘述何者正確？
(A) RAID 0+1 是先做鏡像再做條帶化  
(B) RAID 1+0 的儲存空間利用率比 RAID 0+1 低  
(C) 在 4 顆硬碟的配置下，若隨機損壞 2 顆硬碟，RAID 1+0 存活（不遺失資料）的機率高於 RAID 0+1  
(D) 當陣列中有一顆硬碟損壞並抽換新碟重建時，RAID 0+1 只需要複製單一鏡像碟，重建時間更短  

👉 [查看本節練習題答案與詳細解析](#ans-sec-4)

---

## 📋 本章重點速記表

| # | 觀念 / 機制 | 講義出處 | 一句話定義 | 核心公式 / 關鍵規則 |
| :-- | :--- | :---: | :--- | :--- |
| 1 | **尋道時間 (Seek)** | Slide 6 | 磁臂移動至目標磁柱所需時間 | 機械硬碟最主要的延遲來源（佔 80% 以上） |
| 2 | **旋轉延遲 (Latency)** | Slide 6 | 目標磁區旋轉至磁頭下方的時間 | 平均延遲 $= \frac{30}{R} \text{ 秒}$（轉半圈） |
| 3 | **SSTF 排程** | Slide 19~20 | 每次挑尋道距離最近的請求先服務 | 貪婪演算法，容易導致遠端請求飢餓 |
| 4 | **SCAN 排程** | Slide 21~22 | 電梯模型，單向掃描至磁盤端點再折返 | 消除飢餓，但兩端與中央等待時間不均 |
| 5 | **C-SCAN 排程** | Slide 23~24 | 單向服務至端點後全速空車拉回起點 | 提供最均勻的服務等待時間 |
| 6 | **LOOK / C-LOOK** | Slide 25~27 | 抵達該方向「最後一個請求」即折返 | 現代磁碟排程標準實作典範 |
| 7 | **Sector Sparing** | Slide 10, 12 | 控制器硬體自動將壞軌重新映射至備用磁區 | 壞軌容錯，作業系統無感 |
| 8 | **RAID 0** | Slide 28~30 | 區塊資料條帶化，無備份 | 空間 100%，效能高，可靠度最差 |
| 9 | **RAID 1** | Slide 29~30 | 完整鏡像備份（Mirroring） | 空間 50%，可靠度高，成本高 |
| 10 | **RAID 5** | Slide 29~30 | 區塊條帶化 + 分散式同位檢查 | 空間 $\frac{N-1}{N}$，容許壞 1 顆，無單點瓶頸 |
| 11 | **RAID 6** | Slide 29~30 | 雙重同位元檢查 ($P+Q$) | 空間 $\frac{N-2}{N}$，容許任壞 2 顆硬碟 |
| 12 | **RAID 10** | Slide 31 | 先鏡像再條帶化（Mirrored Stripes） | 可靠度與重建安全性遠優於 RAID 01 |

---

## 🃏 考前速查卡片

| 正面 (問題) | 背面 (答案) |
| :--- | :--- |
| 為什麼磁碟格式化要區分 Low-level 與 Logical formatting？ | 低階格式化是劃分實體磁軌、Sector 與寫入 ECC；邏輯格式化是在分割區內建立 OS 的檔案系統結構（如 Inodes/FAT）。 |
| 為什麼現代 OS 的 Swap 空間偏好使用 Raw Partition 而非檔案？ | Raw Partition 繞過了整個檔案系統目錄查詢與 Inode 間接區塊指標的開銷，能直接連續對磁區進行極速讀寫。 |
| 為什麼 RAID 5 稱為「分散式同位元（Distributed Parity）」？ | 若同位元全放在單一磁碟（RAID 4），每次修改任何資料都要寫入該碟；分散存放讓所有硬碟輪流分攤寫入負載。 |
| 固態硬碟（SSD）為什麼不需要磁碟排程演算法？ | SSD 是電子式隨機存取晶片，沒有機械移動磁臂，不同位置的存取時間均勻相等，排程反而增加 CPU 運算負擔。 |

---

## ⚠️ 本章常見考試陷阱

1. **旋轉延遲的轉速單位換算**：
   - 陷阱：轉速給予 RPM（Revolutions Per Minute），換算為每秒轉數時忘記除以 60。
   - 正確公式：平均旋轉延遲為轉半圈時間：$T_r = \frac{1}{2 \times (R / 60)} = \frac{30}{R} \text{ 秒}$。
2. **SCAN 與 LOOK 的折返點差異**：
   - 陷阱：計算 LOOK 時誤把磁頭算到軌道邊界 0 或 199。
   - 正確觀念：LOOK 只需要到達該方向的**最大或最小請求磁柱**即立即折返，絕不會多跑到磁碟邊緣。
3. **RAID 01 與 RAID 10 的括號讀法**：
   - 陷阱：混淆兩者的層級結構。
   - 正確觀念：RAID 10 是 $1+0$（先 1 再 0，先鏡像再條帶）；RAID 01 是 $0+1$（先 0 再 1，先條帶再鏡像）。RAID 10 可靠度遠高！

---

## 📊 本章練習題統計

| 難度 | 題數 |
| :--- | :---: |
| Easy | 0 |
| Medium | 4 |
| Hard | 2 |
| **合計** | **6** |

---

<a id="ans-sec-1"></a>

## 🔑 本章練習題答案與詳細解析 (Answer Key)

### Section 1 練習題解析

**Q1 答案：(B)**  

- **詳細解析**：
  - 轉速 $R = 15000\text{ RPM}$。
  - 轉一圈時間 $T_{\text{rev}} = \frac{60}{15000} = \frac{1}{250}\text{ s} = 0.004\text{ s} = 4.0\text{ ms}$。
  - 平均旋轉延遲（轉半圈）$= \frac{4.0\text{ ms}}{2} = 2.0\text{ ms}$。故選 (B)。
- ↩️ [返回 Section 1 題目](#q-sec-1)

**Q2 答案：(B)**  

- **詳細解析**：
  - (A) 正確：SSD 純電子運作，無機械延遲。
  - (B) 錯誤：NAND Flash 的物理特性決定了其**無法直接覆寫（Cannot overwrite in-place）**，必須先將整個 Block 抹除（Erase）歸 1，才能對 Page 寫入 0。
  - (C) 正確：Wear Leveling 能防止特定熱點區塊提早損毀。
  - (D) 正確：SSD 隨機存取極快，排程演算法對其效益微乎其微。
- ↩️ [返回 Section 1 題目](#q-sec-1)

---

<a id="ans-sec-2"></a>

### Section 2 練習題解析

**Q1 答案：(B)**  

- **詳細解析**：
  - (A) 錯誤：SSTF 是貪婪法，持續就近服務會使遠處磁柱永遠無法被存取，造成飢餓。
  - (B) 正確：C-SCAN 單向服務後快速返回起點，避免了剛折返區域與遠端區域等待時間的不均勻。
  - (C) 錯誤：LOOK 演算法只需走訪至該方向的最後一個請求，無須抵達 0 與 Max 邊界。
  - (D) 錯誤：FCFS 來回擺動，總移動距離通常最大。
- ↩️ [返回 Section 2 題目](#q-sec-2)

**Q2 答案：(A)**  

- **詳細解析**：
  - 磁頭位於 `45`，向左（減小方向）移動。
  - 請求小於 45 的依序為：30, 20, 10。
  - 磁頭向左服務：$45 \to 30 \to 20 \to 10$。
  - 抵達向左的最後一個請求 `10`，**LOOK 演算法不觸碰邊界 0，立即折返向右**！
  - 向右依序服務剩餘請求：$10 \to 70 \to 80$。
  - 總走訪路徑：$45 \to 30 \to 20 \to 10 \to 70 \to 80$。
  - 總移動距離：$(45 - 10) + (80 - 10) = 35 + 70 = 105\text{ 磁柱}$。故選 (A)。
- ↩️ [返回 Section 2 題目](#q-sec-2)

---

<a id="ans-sec-3"></a>

### Section 3 練習題解析

**Q1 答案：(B)**  

- **詳細解析**：
  - (A) 錯誤：壞軌由磁碟底層控制器自動映射，無須作業系統介入刪除檔案。
  - (B) 正確：Sector Sparing 由磁碟控制器硬體直接將壞軌重定向至備用磁區。
  - (C) 錯誤：Sector Slipping 透過將整段磁區向後滑動一位，維持了邏輯磁區的連續性。
  - (D) 錯誤：低階格式化在出廠前即由製造商完成，使用者安裝作業系統執行的是高階邏輯格式化。
- ↩️ [返回 Section 3 題目](#q-sec-3)

---

<a id="ans-sec-4"></a>

### Section 4 練習題解析

**Q1 答案：(B)**  

- **詳細解析**：RAID 4 將所有同位檢查碼集中在一顆專屬的 Parity Disk，造成任何磁碟寫入都必須排隊存取該碟，形成巨大效能瓶頸。RAID 5 將 Parity 分散至所有磁碟中，徹底移除了單一寫入熱點。故選 (B)。  
- ↩️ [返回 Section 4 題目](#q-sec-4)

**Q2 答案：(C)**  

- **詳細解析**：
  - 設 4 顆硬碟編號為 0, 1, 2, 3。
  - **在 RAID 01 中**：先做兩組條帶 $G_1 = (0, 1)$、$G_2 = (2, 3)$，再把 $G_1, G_2$ 互為鏡像。
    - 若壞 2 顆硬碟，只有當壞在同一組（如壞 0, 1 或壞 2, 3）時系統才能存活；一旦兩組各壞 1 顆（如壞 0 和 2），兩組皆殘缺，系統崩潰！存活機率僅為 $\frac{2}{\binom{4}{2}} = \frac{2}{6} = \frac{1}{3} \approx 33.3\%$。
  - **在 RAID 10 中**：先做兩組鏡像 $M_1 = (0, 1)$、$M_2 = (2, 3)$，再條帶化。
    - 若壞 2 顆硬碟，只有當壞在同一個鏡像對（壞 0, 1 或壞 2, 3）才會崩潰；只要各壞 1 顆（如壞 0 和 2），每個鏡像對都還剩 1 顆健康硬碟，系統完全正常存活！存活機率高達 $\frac{4}{6} = \frac{2}{3} \approx 66.7\%$！
  - 故在隨機損壞 2 顆情況下，RAID 10 的存活率是 RAID 01 的兩倍！選 (C)。
- ↩️ [返回 Section 4 題目](#q-sec-4)
