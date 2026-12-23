# 資料結構 (Data Structures) — 教材總覽

> 📅 最新更新日期：2026-12-17  
> 📂 來源目錄：[Reference/NCU_Classes/資料結構/](./../../Reference/NCU_Classes/資料結構/)  
> 👨‍🏫 授課教師：蘇昆良 教授 (Kuen-Liang Sue, NCU IM)  
> 📄 包含 6 份官方講義章節（Ch1~Ch5, Ch7 全數對齊章節編號與 PPT/PDF 頁碼）＋ 1 份進階核心章節（樹狀結構 Trees）  

---

## 🎯 115-1 期末考範圍與 PPT 頁碼速查表

> 🗓️ **考試時間**：**2026-12-18 (五) 09:00**（地點依學號分 `I1-017` / `I1-006`；**不可帶計算機／字典、不可使用鉛筆作答**）

| 期末考章節範圍 | 官方講義檔案 | PPT 投影片頁碼 | PDF 檔案頁碼 | 教材快速跳轉 |
| :--- | :--- | :---: | :---: | :---: |
| **Ch3 (`3-4 ~ 3-6`)** ⭐ 範圍起點 | [DS_Ch3.pdf](./../../Reference/NCU_Classes/資料結構/DS_Ch3.pdf) | `Slide 68 ~ 115` | `PDF P.34 ~ P.58` | [開啟 Ch3 3-4~3-6](./Chapter_3_教材.md#sec-4) |
| **Ch4 (`4-1 ~ 4-5`)** 全章 | [DS_Ch4.pdf](./../../Reference/NCU_Classes/資料結構/DS_Ch4.pdf) | `Slide 1 ~ 84` | `PDF P.1 ~ P.42` | [開啟 Chapter 4 教材](./Chapter_4_教材.md) |
| **Ch5 (`5-1 ~ 5-4`)** 全章 | [DS_Ch5.pdf](./../../Reference/NCU_Classes/資料結構/DS_Ch5.pdf) | `Slide 1 ~ 80` | `PDF P.1 ~ P.40` | [開啟 Chapter 5 教材](./Chapter_5_教材.md) |
| **Ch6 (`Recursion`)** | [DS_Ch6.pdf](./../../Reference/NCU_Classes/資料結構/DS_Ch6.pdf) | `Slide 1 ~ 45` | `PDF P.1 ~ P.23` | **⛔ 不列入期末考範圍** |
| **Ch7 (`7-1 ~ 7-6`)** 全章 | [DS_Ch7.pdf](./../../Reference/NCU_Classes/資料結構/DS_Ch7.pdf) | `Slide 1 ~ 76` | `PDF P.1 ~ P.38` | [開啟 Chapter 7 教材](./Chapter_7_教材.md) |

---

## 🚀 最速精通學習路線 (Mastery Roadmap)

> 全 7 份核心單元預估 **~42 小時** 可從零到精通。按以下六階段順序學習：

```mermaid
graph LR
    P1["🔵 Phase 1: 理論根基<br>Ch1 (1-1~1-4) Slide 1~50<br>(~8hr)"]
    P2["🟡 Phase 2: 搜尋與雜湊<br>Ch2 (2-1~2-4) Slide 1~97<br>(~6hr)"]
    P3["🔴 Phase 3: 鏈結串列精通<br>Ch3 (期中3-1~3-3 / 期末3-4~3-6)<br>Slide 1~115 (~5hr)"]
    P4["🟣 Phase 4: 堆疊與經典應用<br>Ch4 (4-1~4-5) Slide 1~84<br>(~5hr)"]
    P5["🟠 Phase 5: 佇列與模擬應用<br>Ch5 (5-1~5-4) Slide 1~80<br>(~5hr)"]
    P6["🟢 Phase 6: 樹狀非線性結構<br>Ch7 (7-1~7-6) Slide 1~76 → Trees 進階<br>(~13hr)"]
    P1 --> P2
    P1 --> P3
    P3 --> P4
    P3 --> P5
    P4 --> P6
    P5 --> P6
    P2 -.->|Ch2 鏈結法需 Ch3| P3
```

| 階段 | 章節 | 考試階段 | 學習重點 | 里程碑 | 預估時間 |
| :--- | :--- | :---: | :--- | :--- | :---: |
| **Phase 1** | Ch1 (`1-1~1-4`, Slide 1~50 / P.1~25) | 期中考 | 虛擬碼標頭、ADT 封裝原則、Big-O 巢狀迴圈分析 | 能手動分析任意迴圈 Big-O | ~8 hr |
| **Phase 2** | Ch2 (Slide 1~97 / P.1~49) | 期中考 | 循序/哨兵/機率/二分搜尋 + 取模除法 + 碰撞解決 | 能手動模擬雜湊探測過程 | ~6 hr |
| **Phase 3** | Ch3 (`3-1~3-6`, Slide 1~115 / P.1~58) | 期中 (`3-1~3-3`) / **期末 (`3-4~3-6`)** | 先連後斷、Destroy (S67)；期末：`3-4` 整合與 4+4 測試、`3-5` Append/Array of Lists、`3-6` 環狀/雙向(Alg 3-22修正)/多重鏈結 | 能默寫雙向/環狀指標並完成 4+4 測試分析 | ~5 hr |
| **Phase 4** | **Ch4** (`4-1~4-5`, Slide 1~84 / P.1~42) | **期末考** | 堆疊 LIFO ADT、鏈結與陣列實作、中序轉後序、後序求值、括號檢查、迷宮/八皇后回溯、Call Stack | 能實作算式求值與回溯搜尋 | ~5 hr |
| **Phase 5** | **Ch5** (`5-1~5-4`, Slide 1~80 / P.1~40) | **期末考** | 佇列 FIFO ADT、Linked Queue 雙端設計 (`front/rear/count`)、單節點 `rear=null`、排隊理論、單伺服器模擬 (`start+svc-1`)、穩定分類 | 能追蹤鏈結指標、算出完成時刻與分類結果 | ~5 hr |
| **Phase 6** | **Ch7 (`7-1~7-6`, Slide 1~76 / P.1~38) → Trees** | **期末考 / 進階** | 官方 Ch7（樹術語、高度與平衡、Complete/Nearly Complete、DFS/BFS 走訪、運算式樹、LCRS 一般樹轉換、霍夫曼編碼）＋ 進階 Trees（引線二元樹、BST、AVL 旋轉） | 能手繪走訪、LCRS 轉換、霍夫曼樹與 AVL 旋轉 | ~13 hr |

> ⚡ **期末衝刺利器**：搭配 [📱 期末互動背誦表 (58 題)](./DS_期末背誦表.html) ｜ [📄 期末背誦表 Markdown](./DS_期末背誦表.md) 進行主動回憶訓練（期中版：[期中互動背誦表 (54 題)](./DS_期中背誦表.html)）  

---

## 📚 章節目錄與進度

| 章節 | 考試階段 | 來源檔案與頁碼 | 知識點核心 | 狀態 | 教材連結 |
| :--- | :---: | :--- | :--- | :---: | :---: |
| **Chapter 1** (`1-1~1-4`) | 期中考 | [DS_Ch1.pdf](./../../Reference/NCU_Classes/資料結構/DS_Ch1.pdf) (全 25 頁 / 50 投影片 / Slide 1~50) | 導論、虛擬碼規範、ADT 模型、演算法效率分析與 Big-O | ✅ 已完成 | [開啟 Chapter 1 教材](./Chapter_1_教材.md) |
| **Chapter 2** (`2-1~2-4`) | 期中考 | [DS_Ch2.pdf](./../../Reference/NCU_Classes/資料結構/DS_Ch2.pdf) (全 49 頁 / 97 投影片 / Slide 1~97) | 串列搜尋 (循序/哨兵/機率/二分)、雜湊方法與碰撞解決技術 | ✅ 已完成 | [開啟 Chapter 2 教材](./Chapter_2_教材.md) |
| **Chapter 3** (`3-1~3-6`) | 期中 (`3-1~3-3`) / **期末 (`3-4~3-6`)** | [DS_Ch3.pdf](./../../Reference/NCU_Classes/資料結構/DS_Ch3.pdf) (全 58 頁 / 115 投影片 / Slide 1~115；期末 S68~115) | 線性與單向鏈結串列 (`3-1~3-3`)、整合處理與 4+4 測試 (`3-4`)、Append 與串列陣列 (`3-5`)、環狀/雙向/多重串列 (`3-6`) | ✅ 已完成 | [開啟 Chapter 3 教材](./Chapter_3_教材.md) |
| ⚡ **期中速記** | 期中考 | **Ch1 ~ Ch3 (S1~67)** | 54 核心考點背誦表、互動卡片、遮答案主動回憶、背熟進度追蹤 | 🔥 已發布 | [📱 開啟互動背誦網頁](./DS_期中背誦表.html) / [📄 閱讀背誦表 Markdown](./DS_期中背誦表.md) |
| **Chapter 4** (`4-1~4-5`) | **期末考** | [DS_Ch4.pdf](./../../Reference/NCU_Classes/資料結構/DS_Ch4.pdf) (全 42 頁 / 84 投影片 / Slide 1~84) | 堆疊受限線性串列、LIFO 原理、鏈結與循序陣列實作、資料反轉、括號檢查、中序轉後序/後序求值、回溯與八皇后、Call Stack | ✅ 已完成 | [開啟 Chapter 4 教材](./Chapter_4_教材.md) |
| **Chapter 5** (`5-1~5-4`) | **期末考** | [DS_Ch5.pdf](./../../Reference/NCU_Classes/資料結構/DS_Ch5.pdf) (全 40 頁 / 80 投影片 / Slide 1~80) | 佇列 FIFO ADT、Enqueue/Dequeue/QueueFront/QueueRear、Linked Queue 頭節點設計、單節點 Dequeue `rear=null` 防懸空指標、Queuing Theory 回應時間、單伺服器模擬 (`startTime+svcTime-1`)、多佇列穩定資料分類 | ✅ 已完成 | [開啟 Chapter 5 教材](./Chapter_5_教材.md) |
| **Chapter 6** (`Recursion`) | **⛔ 期末不考** | [DS_Ch6.pdf](./../../Reference/NCU_Classes/資料結構/DS_Ch6.pdf) (全 23 頁 / 45 投影片 / Slide 1~45) | 遞迴原理、Factorial、Fibonacci 與河內塔 (Towers of Hanoi) — **115-1 期末考公告明確不列入範圍** | ⏸️ 免考略過 | [檢視原始講義](./../../Reference/NCU_Classes/資料結構/DS_Ch6.pdf) |
| **Chapter 7** (`7-1~7-6`) | **期末考** | [DS_Ch7.pdf](./../../Reference/NCU_Classes/資料結構/DS_Ch7.pdf) (全 38 頁 / 76 投影片 / Slide 1~76) | 樹導論 (Introduction to Trees)：樹術語與 Degree (`In+Out`)、二元樹高度上下界與平衡因子、講義版 Complete vs. Nearly Complete、DFS/BFS 走訪與序列還原、運算式樹與中序括號規則、一般樹 LCRS 左長子右兄弟轉換與 LIFO 插入、霍夫曼編碼與 WPL 計算 | ✅ 已完成 | [開啟 Chapter 7 教材](./Chapter_7_教材.md) |
| ⚡ **期末速記** | **期末考** | **Ch3 (3-4~3-6) · Ch4 · Ch5 · Ch7**（⛔不含 Ch6） | 58 核心考點背誦表、分級主動回憶、遮答案默背、章節篩選、背熟進度追蹤 | 🔥 已發布 | [📱 開啟期末互動背誦網頁](./DS_期末背誦表.html) / [📄 閱讀期末背誦表 Markdown](./DS_期末背誦表.md) |
| **Trees (進階)** | **期末考 / 進階** | 經典資料結構核心單元 (樹狀非線性結構延伸) | 樹術語與定義、二元樹結構與五大定理、四種走訪與序列還原、引線二元樹 (Threaded Tree)、二元搜尋樹 (BST) 動態增刪、AVL 平衡樹四種旋轉、森林與二元樹轉換、赫夫曼編碼 (Huffman Tree) | ✅ 已完成 | [開啟 Trees 教材](./Trees_教材.md) |

---

## 🗺️ 跨章節知識關聯圖

```mermaid
graph TD
    CH1["Chapter 1: 導論與效率分析<br>(虛擬碼規範、ADT 黑盒子模型、Big-O 階層)"] --> CH2["Chapter 2: 搜尋與雜湊技術<br>(循序與二分搜尋、Modulo 取模除法、開放定址法 vs. 鏈結法)"]
    CH1 --> CH3["Chapter 3: 線性串列與鏈結串列<br>(動態記憶體、先連後斷指標法則、單向/雙向/環狀/多重串列)"]
    CH3 -->|提供鏈結儲存基礎| CH2
    CH3 -->|提供鏈結堆疊與動態節點實作| CH4["Chapter 4: 堆疊與算式解析應用<br>(LIFO、陣列 vs 鏈結堆疊、中序轉後序、後序計算、括號配對、迷宮回溯)"]
    CH3 -->|提供 front/rear/count 鏈結佇列結構| CH5["Chapter 5: 佇列結構與模擬應用<br>(FIFO、Linked Queue、排隊理論、單伺服器離散模擬、穩定分類)"]
    CH3 -->|鏈結指標延伸為左右子樹| CH7["Chapter 7: 樹導論 (官方講義)<br>(術語/平衡/Complete/DFS&BFS/運算式樹/LCRS/霍夫曼)"]
    CH4 -->|遞迴走訪仰賴 Call Stack / 運算式樹解析| CH7
    CH5 -->|Level-order 廣度優先層序走訪仰賴 Queue| CH7
    CH7 -->|進階延伸| TREES["進階/期末單元: 樹狀非線性結構 (Trees)<br>(二元樹五大定理、BST、AVL 旋轉平衡、引線二元樹)"]

    %% 章節節點點擊跳轉事件
    click CH1 href "./Chapter_1_教材.md" "👉 開啟 Chapter 1 教材"
    click CH2 href "./Chapter_2_教材.md" "👉 開啟 Chapter 2 教材"
    click CH3 href "./Chapter_3_教材.md" "👉 開啟 Chapter 3 教材"
    click CH4 href "./Chapter_4_教材.md" "👉 開啟 Chapter 4 教材"
    click CH5 href "./Chapter_5_教材.md" "👉 開啟 Chapter 5 教材"
    click CH7 href "./Chapter_7_教材.md" "👉 開啟 Chapter 7 教材"
    click TREES href "./Trees_教材.md" "👉 開啟 Trees 教材"
```

---

## 🎯 全科考前必背精選清單

1. **結構化程式設計三大結構**：循序（Sequence）、選擇（Selection）、重複（Iteration / Loop）。任何演算法僅需此三種結構即可實作。
2. **ADT (抽象資料型態) 核心**：將資料宣告與有意義的操作打包封裝，隱藏實作細節。使用者只在乎「能做什麼」，不在乎「如何實作」。
3. **Big-O 漸進階層排序**：
   $$O(1) < O(\log n) < O(n) < O(n \log n) < O(n^2) < O(n^3) < O(2^n) < O(n!)$$
4. **哨兵搜尋 (Sentinel Search)**：在陣列結尾開闢額外空間放置目標值，省去每輪迴圈檢查「是否越界」的判斷條件，降低常數因子與分支預測開銷。
5. **二分搜尋 (Binary Search) 兩大前提**：必須「已排序」且必須「具備 $O(1)$ 隨機存取能力（陣列）」。鏈結串列即使排序亦無法做二分搜尋！
6. **雜湊取模除法 $h(k) = k \pmod m$ 質數原則**：除數 $m$ 必須選用質數以打破公因數週期性；若選 $2^p$ 相當於只擷取最低 $p$ 個二進位位元，會引發極度嚴重的碰撞。
7. **一次聚集 vs. 二次聚集**：
   - 一次聚集（線性探測引發）：碰撞元素在主表中連續相鄰堆疊成大區塊，造成探測步數暴增。
   - 二次聚集（二次探測引發）：同義詞走完全相同的探測序列。
   - 鍵值位移（雙重雜湊）：步長相依於鍵值本身，同時消除一次與二次聚集。
8. **鏈結串列插入黃金法則**：**先連後斷！**新節點必須先指向後續節點（`pNew->next = pPre->next`），再將前驅節點指向新節點（`pPre->next = pNew`），順序顛倒將造成後續整條鏈遺失與記憶體洩漏。
9. **單向環狀串列只保留 rear 指標的威力**：透過 `rear` 可以在 $O(1)$ 存取尾節點，透過 `rear->next` 可以在 $O(1)$ 存取首節點，同時支援雙端 $O(1)$ 插入與存取。
10. **堆疊（Stack）後進先出（LIFO）準則**：所有插入與刪除均受限在 Top 端執行。入棧元素合法出棧序列數符合卡特蘭數 $C_n = \frac{1}{n+1}\binom{2n}{n}$。
11. **Linked Stack vs. Array Stack**：
    - Linked Stack：以鏈首為 Top 端，Push/Pop 均為 $O(1)$，無固定容量上限（不會 Overflow）。
    - Array Stack：以索引為 Top，連續空間 CPU 快取友善，但受限於最大宣告容量。
12. **後序算式求值（RPN Evaluation）核心規則**：遇運算元壓棧，遇運算子彈出兩數計算回填。**先彈出者為右運算元 $B$，後彈出者為左運算元 $A$，計算 $A \ \theta \ B$**。
13. **中序轉後序運算子優先權比較**：當堆疊頂端運算子之棧內優先權（ISP）$\ge$ 當前運算子之進入優先權（ICP）時，彈出棧頂運算子輸出；左括號在棧外最高、棧內最低。
14. **活動紀錄（Stack Frame）與遞迴**：每次呼叫函式時系統動態在 Call Stack 分配包含參數、區域變數與返回位址的 Frame，返回時釋放；缺少 Base Case 的遞迴將導致 Stack Overflow。
15. **佇列（Queue）先進先出（FIFO）與雙端指標**：尾端 `rear` 插入（Enqueue）、前端 `front` 刪除（Dequeue）；Linked Queue 在刪除唯一節點（`count == 1`）時必須同步設定 `rear = null`，防止懸空指標（Dangling Pointer）。
16. **排隊理論與離散模擬關鍵公式**：$\text{Response Time} = \text{Wait Time} + \text{Service Time}$；離散分鐘模擬中，服務完成時刻為 `startTime + svcTime - 1`，且主迴圈必須檢查 `clock <= endTime OR moreCusts` 以服務完閉店前已入隊的顧客。
17. **蘇教授 Ch7 課本專用樹名詞**：`Complete Tree` 指滿二元樹（$N = 2^H - 1$），`Nearly Complete Tree` 指最後一層靠左填滿的完全二元樹；節點度數定義為 $\text{Degree} = \text{Indegree} + \text{Outdegree}$；二元樹高度邊界為 $H_{\min} = \lfloor \log_2 N \rfloor + 1 \le H \le N = H_{\max}$。
18. **運算式樹、LCRS 與霍夫曼樹 (Ch7)**：運算式樹中序輸出**必須補括號**；單一一般樹以左長子右兄弟（LCRS）轉成二元樹後，**根節點必無右子樹**（且原葉節點若有右兄弟在二元樹中將不再是葉節點）；$k$ 字元霍夫曼樹總節點數為 $2k - 1$，最小 WPL 唯一且等於所有內部節點權重總和。
