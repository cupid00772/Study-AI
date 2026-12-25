# Chapter 5: 資料結構 (Data Structures)

> 📅 生成日期：2026-12-24
> 🎯 目標考科：**116 台聯大 A4 清大資工（90–95+ 頂標衝刺）**
> 📄 來源檔案：[Notability_CS_Question_Bank.md](./../../Reference/Transfer/Notability_PDF_計概/Notability_CS_Question_Bank.md)（`NB-CS-CON-138`–`180`、`NB-CS-184`–`242`、`NB-CS-ERR-048`–`167`）｜[歷屆計算機概論_OCR_cache.md](./../../Reference/Transfer/台聯大考古題/計算機概論/歷屆計算機概論_OCR_cache.md)（105–115 台聯大 A4）｜[Learning_Status.md](./../../Test_Bank/Exam_paper/Transfer/計算機概論/Learning_Status.md)
>
> [!CAUTION]
> **115 實考個人失誤紅燈章節（狀態：🔴 優先修補｜半衰期 5 天）**
> 本章在 115 台聯大 A4 實戰連失兩題（皆屬「看太快 + 觀念邊界混淆」而非不會）：
> 1. **115 Q8**：Linked List 插入誤看 `newNode = p->next`（漏看欄位 `->next`），正確必須是 `newNode->next = p->next; p->next = newNode;` → 詳見 [第 2 節急救區](#sec-2)。
> 2. **115 Q11**：BST 刪除雙子節點 `20` 時，誤把 **Inorder Successor（右子樹最小，`25`）** 當成 **Inorder Predecessor（左子樹最大，`10`）** → 詳見 [第 6 節急救區](#sec-6)。

---

## 🗺️ 知識架構總覽 (Tree Diagram)

```mermaid
flowchart LR
    Root(["Chapter 5: 資料結構 Data Structures"])

    Root --> Sec1["1. ADT 與陣列定址"]
    Sec1 --> S1A["ADT 規範 vs 實作"]
    Sec1 --> S1B["Static/Dynamic 與 Random/Sequential"]
    Sec1 --> S1C["1D/2D Row & Col-Major 反推維度"]
    Sec1 --> S1D["稀疏多項式表示"]

    Root --> Sec2["2. 鏈結串列 Linked Lists"]
    Sec2 --> S2A["Array vs Linked List"]
    Sec2 --> S2B["先連後斷法則 (115 Q8 急救)"]
    Sec2 --> S2C["刪除 == vs = 與 Av 回收"]
    Sec2 --> S2D["雙向插入與環狀 O(1) 合併"]

    Root --> Sec3["3. 堆疊 Stack 與運算式"]
    Sec3 --> S3A["LIFO 與 Array/Linked 實作"]
    Sec3 --> S3B["卡塔蘭數 Catalan Number"]
    Sec3 --> S3C["中序/前序/後序轉換與求值"]
    Sec3 --> S3D["Call Stack 與遞迴"]

    Root --> Sec4["4. 佇列 Queue 與環狀佇列"]
    Sec4 --> S4A["FIFO 與線性假溢位"]
    Sec4 --> S4B["Circular Queue 浪費一格/flag 版"]
    Sec4 --> S4C["Linked Queue 與 Deque"]

    Root --> Sec5["5. 樹與二元樹走訪還原"]
    Sec5 --> S5A["指標浪費率與三大定理"]
    Sec5 --> S5B["n-ary 上下界與 Full/Complete/Perfect"]
    Sec5 --> S5C["Pre/In/Post/BFS 與唯一還原"]
    Sec5 --> S5D["運算式樹/Threaded BT/LCRS"]

    Root --> Sec6["6. 二元搜尋樹 BST"]
    Sec6 --> S6A["嚴格遞增 Inorder 與建樹深度"]
    Sec6 --> S6B["刪除三情況 (115 Q11 急救)"]

    Root --> Sec7["7. 堆積與優先佇列 Heap"]
    Sec7 --> S7A["Max/Min-Heap 與 Ternary Heap"]
    Sec7 --> S7B["0-indexed vs 1-indexed 父子公式"]
    Sec7 --> S7C["Sift-up/down 與 O(n) BuildHeap"]

    Root --> Sec8["8. 圖形基礎與走訪 DFS/BFS"]
    Sec8 --> S8A["有向/無向、K_N 與握手定理"]
    Sec8 --> S8B["Tree 定義與 SCC"]
    Sec8 --> S8C["相鄰矩陣 vs 串列、DFS/BFS"]

    Root --> Sec9["9. 雜湊法 Hashing"]
    Sec9 --> S9A["Bucket/Slot/Prime Area/Synonym"]
    Sec9 --> S9B["Collision vs Overflow"]
    Sec9 --> S9C["Linear/Quadratic/Chaining/Double"]
    Sec9 --> S9D["Load Factor 與期望探測數"]

    Root --> Sec10["10. 進階樹 AVL/Huffman/B-Tree"]
    Sec10 --> S10A["AVL BF 與 LL/RR/LR/RL 旋轉"]
    Sec10 --> S10B["Huffman Code 與 MWEPL"]
    Sec10 --> S10C["m-way B-Tree 高度與分裂"]

    click Sec1 href "#sec-1" "👉 點擊前往 1. ADT 與陣列定址"
    click Sec2 href "#sec-2" "👉 點擊前往 2. 鏈結串列 Linked Lists"
    click Sec3 href "#sec-3" "👉 點擊前往 3. 堆疊 Stack 與運算式"
    click Sec4 href "#sec-4" "👉 點擊前往 4. 佇列 Queue 與環狀佇列"
    click Sec5 href "#sec-5" "👉 點擊前往 5. 樹與二元樹走訪還原"
    click Sec6 href "#sec-6" "👉 點擊前往 6. 二元搜尋樹 BST"
    click Sec7 href "#sec-7" "👉 點擊前往 7. 堆積與優先佇列 Heap"
    click Sec8 href "#sec-8" "👉 點擊前往 8. 圖形基礎與走訪 DFS/BFS"
    click Sec9 href "#sec-9" "👉 點擊前往 9. 雜湊法 Hashing"
    click Sec10 href "#sec-10" "👉 點擊前往 10. 進階樹 AVL/Huffman/B-Tree"
```

<a id="tree-diagram"></a>

### 🎯 本章學習進度檢核 (完成後打勾，建立成就反饋)

- [ ] [1. ADT、靜態/動態結構與陣列定址 (ADT & Arrays: Row/Column-Major)](#sec-1)
- [ ] [2. 鏈結串列：單向、環狀、雙向與插入刪除鐵則 (Linked Lists)](#sec-2)
- [ ] [3. 堆疊 (Stack)、卡塔蘭數與運算式轉換 (Stack, Catalan & Expressions)](#sec-3)
- [ ] [4. 佇列 (Queue)、環狀佇列與雙端佇列 (Queue, Circular Queue & Deque)](#sec-4)
- [ ] [5. 樹與二元樹：定理、特殊樹與走訪還原 (Trees, Binary Trees & Traversals)](#sec-5)
- [ ] [6. 二元搜尋樹 (BST)：建樹、深度與刪除 (BST Operations & Successor Trap)](#sec-6)
- [ ] [7. 堆積與優先佇列 (Binary Heap, Ternary Heap & BuildHeap)](#sec-7)
- [ ] [8. 圖形基礎表示與走訪 (Graphs, Representations & DFS/BFS)](#sec-8)
- [ ] [9. 雜湊法與碰撞解決 (Hashing & Collision Resolution)](#sec-9)
- [ ] [10. 進階樹：AVL Tree、Huffman Tree 與 B-Tree (Advanced Trees)](#sec-10)

---

## 📖 知識點教材

<a id="sec-1"></a>
### 1. ADT、靜態/動態結構與陣列定址 (ADT & Arrays: Row/Column-Major)

#### 📌 核心概念
> **抽象資料型別（Abstract Data Type, ADT）** 將「資料的邏輯集合」與「在其上可執行的有意義操作（Operations）」封裝在一起（105 Q30），其 **Specification（規範）** 只定義「做什麼（What）」——介面與行為契約，**不暴露**底層如何實作（How）（`NB-CS-CON-148`）。
>
> **資料結構的階層與分類**（`NB-CS-CON-146`、109 Q8/Q14、113 Q22）：
> - **靜態資料結構（Static Data Structure）**：建立時須事先宣告固定大小，記憶體配置連續且生命週期固定（如傳統 **Array**），優點是管理較簡單（113 Q22）且支援 $O(1)$ 位址計算；缺點是無法在執行期彈性擴縮。
> - **動態資料結構（Dynamic Data Structure）**：可在執行期依需求動態配置/釋放節點空間（如 Linked List，以及一般以動態觀點歸類的 Stack、Queue、Binary Tree — 註：109 Q14 明確將 `Array` 選為唯一非動態結構）。
> - **隨機存取（Random Access）vs 循序存取（Sequential Access）**：只要能透過公式於 $O(1)$ 時間直接定位第 $i$ 個元素者為 Random Access（`Array`、`Sequential List`）；必須從頭沿指標或依端點逐一拜訪者為 Sequential Access（`Linked List`、`Stack`、`Queue`）。
>
> **陣列（Array）** 要求所有元素**型態相同（Homogeneous）**、佔用**連續記憶體空間（Contiguous Memory）**（`NB-CS-CON-138`；107 Q27 錯項「Array 可含不同型態」與 105 Q29 混淆 Record/Array 皆常考）。邏輯上二維陣列是表格，但**實體記憶體是一維線性排列**（106 Q22 問「二維陣列在單一方向線性組織」須區分邏輯 2D vs 實體 1D 扁平化！），主要有 **Row-Major（以列為主，C/C++/Java/Python NumPy 預設）** 與 **Column-Major（以行為主，Fortran/MATLAB/R 預設）** 兩種映射方式。
>
> **多項式表示法（Polynomial Representation）**（`NB-CS-CON-141`）：稠密多項式可直接依降冪存全部係數（如 $x^5+4x^3+3x^2+2x+7 \to [5 \mid 1,0,4,3,2,7]$）；但對於**稀疏多項式（Sparse Polynomial）**（如 $4x^{50}+1$），存滿 49 個 `0` 極度浪費空間，應改存非零項 `(係數, 指數)` 配對（如 $[2 \mid 4,50,1,0]$）或改用 Linked List（見 [第 2 節](#sec-2)）。

#### 📐 關鍵公式 / 定理
> - **一維陣列任意下界位址公式**（設宣告為 $A[l..u]$，初始位址 $l_0 = \text{Addr}(A[l])$，每元素佔 $d$ bytes）：
>   $$\text{Addr}(A[i]) = l_0 + (i - l) \cdot d$$
> - **二維陣列一般化位址公式**（宣告為 $A[l_1..u_1,\, l_2..u_2]$）：
>   - 先算各維度元素個數：**列數（Rows）** $m = u_1 - l_1 + 1$，**行數（Cols）** $n = u_2 - l_2 + 1$（**切記 $+1$！**）
>   - **Row-Major（以列為主）**：跨一列需跳過一整列的 $n$ 個元素：
>     $$\text{Addr}(A[i,j]) = l_0 + \big[(i - l_1)\cdot n + (j - l_2)\big] \cdot d$$
>   - **Column-Major（以行為主）**：跨一行需跳過一整行的 $m$ 個元素：
>     $$\text{Addr}(A[i,j]) = l_0 + \big[(i - l_1) + (j - l_2)\cdot m\big] \cdot d$$
> - **兩點反推排列方向與維度大小**（通用相對位移式，`NB-CS-CON-140`）：
>   $$\Delta \equiv \frac{\text{Addr}(A[i_2,j_2]) - \text{Addr}(A[i_1,j_1])}{d} = \begin{cases} (i_2 - i_1)\cdot n + (j_2 - j_1) & \text{(Row-Major)} \\ (i_2 - i_1) + (j_2 - j_1)\cdot m & \text{(Column-Major)} \end{cases}$$
>   判斷策略：分別代入兩式，**$m$ 或 $n$ 必為正整數**，且須大於等於已知索引跨距的最小值（如出現索引 $1$ 與 $6$，維度大小至少 $\ge 6$）。若 $d$ 未知，利用同行相鄰列或同列相鄰行之差值可直接讀出 $d$（`NB-CS-189`）。

#### 💡 重要觀念提醒
> | 易混淆概念 | 定義 / 正確理解 | 常見誤解與考場陷阱 |
> | :--- | :--- | :--- |
> | **ADT vs Data Structure** | ADT = 介面與行為規範（What）；Data Structure = 具體儲存與實作（How） | 105 Q6/Q30 強調：語言不必然內建某 ADT，可實作後放入函式庫；勿把 Stack（LIFO）與 Queue（FIFO）操作端搞反（106 Q21） |
> | **Sequential List vs Linked List** | **Sequential List** 是以連續記憶體（陣列）實作的線性表，屬 **Random Access** | 109 Q8：看到 "Sequential" 就誤選它是循序存取！真正非 Random Access 的是 **Linked List** |
> | **Array vs Record (Struct)** | Array 存**相同型態**；Record 存**不同型態**相關欄位，不含下一個節點指標 | 105 Q29、106 Q22、107 Q27 常把 Linked List 定義套在 Record 或 Array 上張冠李戴 |
> | **Row-Major 乘 $n$ vs Col-Major 乘 $m$** | 「以誰為主，就**不乘**誰的長度」：Row-Major 列索引乘**行數 $n$**；Col-Major 行索引乘**列數 $m$** | 原筆記 **`NB-CS-ERR-048`**：Row-Major 誤乘 $m=12$ 且把 $8-(-5)=13$ 算成 `12`！正確為 $100 + 2[6\times 20 + 13] = 366$ |
> | **兩點位移差順序與算術** | $(i_2 - i_1)$ 與 $(j_2 - j_1)$ 符號方向必須一致，且多位數乘法要二次驗算 | 原筆記 **`NB-CS-ERR-049`**：索引差寫反成 $(4-2)$ 對 $(2-3)$；**`NB-CS-ERR-050`**：把 $6\times 35$ 錯算為 `150`（應為 `210`，答案 `332` 而非 `27`） |
>
> - **記憶口訣**：「**列主乘行寬 $n$，行主乘列高 $m$；區間頭尾必加 $1$，STL 屬 C++ 非 Java**」（113 Q22 錯項：STL 在 Java — 錯！Java 是 Collections Framework）。
> - 🔗 **關聯**：Chapter 2 — 2D Array 空間局部性與 Cache Miss Rate（Row-Major 陣列若按行迴圈走訪會引發大量 Cache Miss，參考 114 計組/計概考法）；Chapter 4 — C/C++ 指標算術 `*(a + i)` 等價於位址位移公式。

#### 📊 範例
> **題目（反推排列方向與維度）**：某二維陣列 `A` 每個元素佔 `d = 4` bytes，已知 `A[2, 5] = 1040`、`A[4, 3] = 1112`（未告知排列方式與維度上下界）。試判斷此陣列採 Row-Major 或 Column-Major，並求 `A[5, 8]` 的位址。
>
> **逐步解題**：
> 1. 計算兩點位址偏移的元素個數：
>    $$\Delta = \frac{1112 - 1040}{4} = \frac{72}{4} = 18$$
> 2. 列出索引差：$i_2 - i_1 = 4 - 2 = +2$，$j_2 - j_1 = 3 - 5 = -2$。
> 3. 分別檢驗兩種排列方式：
>    - 若為 **Row-Major**：$2n + (-2) = 18 \implies 2n = 20 \implies n = 10$（**正整數，合法！**）。
>    - 若為 **Column-Major**：$2 + (-2)m = 18 \implies -2m = 16 \implies m = -8$（**負數，不合法！**）。
>    故必為 **Row-Major**，且每列有 $n = 10$ 個元素（不需知道 $l_1, l_2$，因相對位移抵消下界！）。
> 4. 由 `A[2, 5]` 推算 `A[5, 8]`：
>    $$\text{Addr}(A[5,8]) = 1040 + 4 \times \big[(5 - 2)\times 10 + (8 - 5)\big] = 1040 + 4 \times (30 + 3) = 1040 + 132 = \mathbf{1172}$$
>
> **最終答案**：採 **Row-Major**（$n = 10$），`A[5, 8] = 1172`。

<a id="q-sec-1"></a>
#### ✏️ 練習題

**Q1.** 某靜態二維陣列的元素大小為 `d = 4` bytes，已知 $\text{Addr}(A[1,5]) = 1068$、$\text{Addr}(A[-1,6]) = 1088$。假設未告知排列方式與總列/行數，請問此陣列採用何種排列方式、對應的維度大小為何？並求 $\text{Addr}(A[3,7])$。 `[Hard]`
(A) Row-Major，$n = 7$，位址 `1124`
(B) Column-Major，$m = 7$，位址 `1132`
(C) Column-Major，$m = 6$，位址 `1124`
(D) Row-Major，$n = 2$，位址 `1100`
(E) 無法唯一判斷排列方式

**Q2.** 某二維陣列宣告為 `A[-4..3, -2..7]`，初始位址 $l_0 = 2000$，每個元素佔 `d = 8` bytes。分別以 Row-Major 與 Column-Major 儲存時，求 `A[1, 4]` 的位址差值（$\text{Addr}_{\text{Col}}(A[1,4]) - \text{Addr}_{\text{Row}}(A[1,4])$）為何？ `[Medium]`
(A) `-24`
(B) `+24`
(C) `-32`
(D) `-8`
(E) `0`

**Q3.** 下列關於資料結構與 ADT 的敘述，何者**正確**？ `[Medium]`
(A) A sequential list is a sequential-access structure, so accessing its $k$-th element requires $O(k)$ time.
(B) A record (struct) stores a collection of homogeneous elements where each element implicitly contains the pointer to the next element.
(C) An ADT specification describes the concrete memory layout and implementation details of an object so that users can optimize pointer arithmetic.
(D) Static data structures are generally easier to manage than dynamic ones, and C++ provides the STL (Standard Template Library) for common data structures.
(E) A stack is a linear list where insertions occur only at the rear and deletions occur only at the front, supporting $O(1)$ random access.

👉 [查看本節練習題答案與詳細解析](#ans-sec-1)

---

<a id="sec-2"></a>
### 2. 鏈結串列：單向、環狀、雙向與插入刪除鐵則 (Linked Lists)

#### 📌 核心概念
> **鏈結串列（Linked List）** 由分散配置於記憶體的 **節點（Node）** 組成，每個節點含資料欄（`data` / `info`）與指標欄（`link` / `next`，雙向串列另有前驅指標 `Llink` / `prev`），尾節點指標設為 `NULL`（`nullptr`）（106 Q22）。三大基本型態為：**單向（Singly Linked List）**、**環狀（Circular Linked List）**、**雙向（Doubly Linked List）**（`NB-CS-CON-143`）。
>
> **三大核心操作鐵則**：
> 1. **插入（Insertion）——「先連後斷」黃金法則**：新節點必須**先**接上原本的後繼節點，**再**把前驅節點的指標改指向新節點；若順序顛倒，後繼節點位址立即遺失（斷鏈 / Memory Leak）。
> 2. **刪除（Deletion）與 Available List（`Av` List）回收機制**：刪除單向節點 `X`（已知前驅 `y`）須分兩案：（Case 1）`y == NULL`（`X` 為首節點）則 `head = X->link`；（Case 2）`y != NULL` 則 `y->link = X->link`，最後將 `X` 回收至系統可用空間串列 `Av`（`ret(X)`）（`NB-CS-192`、106 Q22）。
> 3. **走訪終止條件**（`NB-CS-CON-145`）：單向串列用 `while (p != NULL)`；環狀串列起點 `p` 一開始即等於 `C`，**不可直接用 `while (p != C)`**（會一次都不執行回傳 `0`），必須先防呆 `if (C != NULL)`，再用 `do { count++; p = p->link; } while (p != C);`！

> [!CAUTION]
> **🚨 115 Q8 個人實戰失誤急救卡：看清 `p`（指標本身）vs `p->next`（指標欄位）！**
> 題目情境：`A -> B -> D -> NULL`，`p` 指向 `B`，`newNode` 指向 `C`。要在 `B` 與 `D` 之間插入 `C`：
> - ✅ **正確寫法（先連後斷）**：`newNode->next = p->next;  p->next = newNode;`
>   - 第 1 步：改寫 **`C` 節點的 `next` 欄位**，指向 `D`（`B->next`）。
>   - 第 2 步：改寫 **`B` 節點的 `next` 欄位**，指向 `C`（`newNode`）。
> - ❌ **115 實考誤看選項 (D)**：`newNode = p->next;  p->next = newNode;`
>   - 第 1 步漏看 `->next`！它改的是**區域指標變數 `newNode` 本身**，讓 `newNode` 也改指向 `D`（從此**弄丟節點 `C`**！）；第 2 步只是把 `B->next` 重新指回 `D`，串列根本沒變（`A -> B -> D -> NULL`）！
> - ❌ **常見斷鏈選項 (B)**：`p->next = newNode;  newNode->next = p->next;`
>   - 第 1 步先蓋掉 `p->next`（從此**弄丟節點 `D`**）；第 2 步把 `C->next` 指向 `newNode`（即 `C` 自己），形成 **Self-loop 無窮迴圈**！
> - **考場強制檢查法**：用筆圈出每行 `=` **左邊**的最後一個 token，確認寫的是 **`->next`（改節點連線）** 還是**變數名本身（搬動指標箭頭）**！

#### 📐 關鍵公式 / 定理
> - **時間複雜度對比（假設串列長度為 $n$）**：
>   - 單向串列查詢第 $k$ 個節點 / 搜尋某值：$O(n)$（僅支援 Sequential Access）；在**已知前驅指標 `p`** 下插入/刪除：$O(1)$；若須先搜尋再刪：$O(n)$。
>   - **指標追蹤運算式**（109 Q17 考法）：若 `listData` 指向第 1 個節點，`listData->next->next->info` 代表沿 `next` 跳 **2 條邊**到達第 **3 個節點**並讀取其資料欄。
> - **三指標反轉單向串列**（`NB-CS-196`，初始 `q = NULL; p = S;`）：
>   ```c
>   while (p != NULL) {
>       r = q;          // 1. 保存前驅
>       q = p;          // 2. 鎖定當前反轉目標
>       p = p->link;    // 3. 先推進 p（防斷鏈！）
>       q->link = r;    // 4. 才反轉當前指標
>   }
>   return q;           // 新頭指標（或改用傳參考 Node*& S）
>   ```
> - **雙向串列在 `X` 後方插入 `t`（4 條指標）**（假設 `X` 非尾節點或為環狀雙向）：
>   ```c
>   t->Rlink = X->Rlink;          // 1. t 右手抓右鄰
>   (X->Rlink)->Llink = t;        // 2. 右鄰左手抓 t
>   t->Llink = X;                 // 3. t 左手抓 X
>   X->Rlink = t;                 // 4. X 右手抓 t（最後才斷原右線！）
>   ```
>   刪除中間節點 `X`：`(X->Llink)->Rlink = X->Rlink;  (X->Rlink)->Llink = X->Llink;  ret(X);`
> - **環狀串列尾指標 $O(1)$ 合併與回收**（`A`, `B`, `L` 均指向**尾節點**，則 `A->link` 即首節點）：
>   - 回收整個環狀串列至 `Av`（$O(1)$，單向則需走到尾端 $O(n)$）：
>     `if (L != NULL) { Node* X = L->link; L->link = Av; Av = X; L = NULL; }`
>   - 合併兩個環狀串列 `A`, `B` 為 `C`（$O(1)$，回傳新尾指標 `C`）：
>     `if (A == NULL && B == NULL) return NULL; else if (A == NULL) return B; else if (B == NULL) return A; else { Node* p = A->link; A->link = B->link; B->link = p; return B; }`

#### 💡 重要觀念提醒
> | 比較項目 | Array（陣列） | Singly Linked List（單向串列） | Circular（尾指標維護） |
> | :--- | :--- | :--- | :--- |
> | **記憶體配置** | 連續、固定大小 | 分散、動態配置 | 分散、動態配置 |
> | **額外空間開銷** | 無（0 個指標） | 每節點 1 個指標 | 每節點 1 個指標 |
> | **Random Access** | ✅ $O(1)$ | ❌ $O(n)$ | ❌ $O(n)$ |
> | **頭/尾插入** | 頭 $O(n)$ / 尾 $O(1)$（未滿） | 頭 $O(1)$ / 尾 $O(n)$（無 tail） | 頭 $O(1)$ / 尾 $O(1)$ |
> | **整串回收至 `Av`** | — | $O(n)$（`while (p->link != NULL)`） | **$O(1)$** |
> | **兩串合併** | $O(n+m)$ | $O(n)$（找 `A` 尾） | **$O(1)$** |
>
> - **原筆記四大高風險勘誤必防**：
>   - **`NB-CS-ERR-063`**：刪除節點誤寫 `if (y = null)`（單等號 `=` 為**指派**，會永遠把 `y` 清成 `NULL` 且條件恆假！必用 `==`）；且口語 `y -> X -> A` 中 `y` 在 `X` 的**前面**，非後面。
>   - **`NB-CS-ERR-064`**：環狀串列回收 `ret(L)` 未檢查 `if (L != NULL)`，傳入空串列直接存取 `L->link` 會 Segfault 當機！
>   - **`NB-CS-ERR-065`**：雙向插入誤寫 `t->link = X->Rlink;` 與 `(X->Llink)->link = t;`——應修正為 `t->Rlink = X->Rlink;` 與 **`(X->Rlink)->Llink = t;`**（動到 `X->Llink` 會破壞左鄰節點！）。
>   - **`NB-CS-ERR-066`**：合併函式 `void Con(Node* A, Node* B, Node* C)` 犯三錯：① 傳值指標 `C` 在函式內改值不會傳回呼叫端（須用 `Node*& C` 或回傳 `Node*`）；② 三個條件全誤寫成 `A == NULL && B == NULL`；③ **圖示畫非環狀單向串列，程式卻做環狀 $O(1)$ 互換**（非環狀單向串列無法僅靠 `A->link` 取得首節點做 $O(1)$ 合併！）。
> - 🔗 **關聯**：Chapter 4 — C/C++ 指標、傳值（Call by Value）vs 傳參考（Call by Reference）與 Dangling Pointer；[第 3 節](#sec-3)/[第 4 節](#sec-4) Linked Stack / Linked Queue。

#### 📊 範例
> **題目（雙向環狀串列插入 + 單向反轉與刪除綜合）**：有一帶頭指標之單向串列 `S = [11] -> [22] -> [33] -> NULL`，另有一雙向串列區段 `P <-> R`（`P->Rlink = R`, `R->Llink = P`）。
> (1) 說明若用 `void invert(Node* S)`（傳值）反轉 `S` 並於末尾寫 `S = q;`，呼叫端印出 `S` 會得到什麼？如何修正？
> (2) 寫出在 `P` 與 `R` 間插入新節點 `Q` 的 4 行標準指令（假設最後才改 `P->Rlink`），並追蹤錯誤寫法 `(P->Llink)->Rlink = Q` 的後果。
>
> **逐步解題**：
> 1. 函式內執行三指標反轉迴圈後：
>    - 初始：`r=未定, q=NULL, p=11`
>    - 第 1 輪：`r=NULL, q=11, p=22, 11->link=NULL`
>    - 第 2 輪：`r=11, q=22, p=33, 22->link=11`
>    - 第 3 輪：`r=22, q=33, p=NULL, 33->link=22`
>    節點連線本身已被反轉成 `NULL <- [11] <- [22] <- [33]`，但因參數 `S` 為**傳值指標**，`S = q` 只修改區域複本；呼叫端的 `S` 仍指向 `[11]`，且 `[11]->link` 已變 `NULL`，故呼叫端從 `S` 走訪**只會印出 `11`**！修正方法：改為 `void invert(Node*& S)`（C++ 傳參考）、`void invert(Node** S)`（C 雙指標）或回傳 `Node*`。
> 2. 正確插入 `Q` 於 `P` 後方：
>    ```c
>    Q->Rlink = P->Rlink;    // Q 右連 R
>    (P->Rlink)->Llink = Q;  // R 左連 Q
>    Q->Llink = P;           // Q 左連 P
>    P->Rlink = Q;           // P 右連 Q
>    ```
>    若誤寫 `(P->Llink)->Rlink = Q`，會把 **`P` 的前驅節點**的右指標直接跨過 `P` 指向 `Q`，使 `P` 從正向鏈結中失聯，且 `R->Llink` 依然指向 `P`，造成雙向鏈結不一致（資料結構毀損）。

<a id="q-sec-2"></a>
#### ✏️ 練習題

**Q4.** 現有一單向鏈結串列 `10 -> 20 -> 40 -> 50 -> NULL`，指標 `p` 指向 `20`，指標 `newNode` 指向新配置的節點 `30`（`newNode->next = NULL`）。比較下列四段程式執行後的結果，哪一段敘述**完全正確**？ `[Medium]`
- I. `newNode = p->next; p->next = newNode;`
- II. `p->next = newNode; newNode->next = p->next;`
- III. `newNode->next = p->next; p->next = newNode;`
- IV. `p = newNode; newNode->next = p->next;`

(A) III 成功插入 `30`；I 串列維持 `10->20->40->50->NULL` 且遺失 `30`；II 造成 `30` 指向自己且遺失 `40, 50`
(B) III 成功插入 `30`；I 會造成 `30` 指向自己；II 串列維持 `10->20->40->50->NULL`
(C) I 與 III 皆可成功插入 `30`，只是寫法順序不同
(D) IV 成功插入 `30`；II 會造成 `20` 指向自己
(E) III 成功插入 `30`；IV 會讓 `p` 指向 `30`，但 `30->next` 指向 `40`

**Q5.** 欲在**非環狀雙向鏈結串列**中，將新節點 `t` 插入節點 `X` 的後方（`X` 可能為尾節點，即 `X->Rlink == NULL`），並在另一函式刪除指定節點 `D`（已知其前驅指標 `prev`）。下列實作敘述何者**最完整且無錯誤**？ `[Hard]`
(A) 插入只需執行 `t->Rlink = X->Rlink; (X->Rlink)->Llink = t; t->Llink = X; X->Rlink = t;` 即可安全處理所有節點位置
(B) 插入時若 `X->Rlink != NULL` 才執行 `X->Rlink->Llink = t;`，並確保在 `X->Rlink = t;` 之前先完成 `t->Rlink = X->Rlink;`；單向刪除判斷首節點須寫 `if (prev == NULL)` 而非 `if (prev = NULL)`
(C) 插入時可先寫 `t->link = X->Rlink; (X->Llink)->Llink = t;` 以節省暫存指標
(D) 刪除雙向串列中間節點 `D` 時只需 `(D->Llink)->Rlink = D->Rlink; delete D;`，`Llink` 不需更新
(E) 判斷非空單向串列尾節點之迴圈條件為 `while (p != NULL) { ... } p->link = Av;`

**Q6.** 已知兩個**環狀單向鏈結串列** `A`、`B`，指標 `A` 與 `B` 分別指向各自串列的**最後一個節點**（Tail Pointer），`A` 含 `[1] -> [2] -> [3]`（`A` 指 `3`，`3->link` 指 `1`），`B` 含 `[4] -> [5]`（`B` 指 `5`，`5->link` 指 `4`）。欲撰寫 `Node* concat(Node* A, Node* B)` 在 $O(1)$ 時間內合併兩串列並回傳新串列的**尾指標**，且另一函式 `int clen(Node* C)` 計算環狀串列長度。下列何者**正確**？ `[Hard]`
(A) `else` 區塊寫 `Node* p = A->link; A->link = B->link; B->link = p; return A;`；`clen` 用 `while (p != C)`
(B) `else` 區塊寫 `Node* p = A->link; A->link = B->link; B->link = p; return B;`；`clen` 先檢查 `if (C == NULL) return 0;` 再用 `do { cnt++; p = p->link; } while (p != C);`
(C) 若改為兩個以 `NULL` 結尾的單向串列（`A`、`B` 仍指尾節點），相同程式碼依然能在 $O(1)$ 完成合併
(D) 回收環狀串列 `L` 至 `Av` 必須從 `L` 繞一圈找出尾節點，故時間複雜度為 $O(n)$
(E) 當 `A == NULL && B != NULL` 時，`concat` 應回傳 `NULL`

👉 [查看本節練習題答案與詳細解析](#ans-sec-2)

---

<a id="sec-3"></a>
### 3. 堆疊 (Stack)、卡塔蘭數與運算式轉換 (Stack, Catalan & Expressions)

#### 📌 核心概念
> **堆疊（Stack）** 是一種受限的有序線性串列，遵循 **後進先出（Last In First Out, LIFO / FILO）** 原則（`NB-CS-CON-147`、105 Q6/Q30、106 Q21）。所有的加入（`push`）與移除（`pop`）皆在同一端——**堆疊頂端（Top）**——進行；對空堆疊執行 `pop()` 會發生 **Underflow（下溢）**（107 Q27），對已滿的固定陣列堆疊執行 `push()` 則會發生 **Overflow（上溢）**。
>
> **典型應用**（`NB-CS-CON-180`、108 Q18）：
> - **函式呼叫與遞迴（Call Stack / Activation Record）**：追蹤副程式呼叫順序與返回位址（108 Q18）。
> - **DFS（深度優先搜尋）**、二元樹的前/中/後序走訪、括號配對檢查、**運算式轉換與求值**、反轉字串/瀏覽器上一頁。
>
> **卡塔蘭數（Catalan Number）**（`NB-CS-CON-148`、`180`）：$n$ 個相異元素依序 `1, 2, ..., n` 執行 `push`，期間可任意穿插 `pop`，所得的**合法出棧排列總數**恰為第 $n$ 個卡塔蘭數 $C_n$；同時它也是 $n$ 個節點可構成的不同形狀二元樹總數、$n$ 對合法括號配對數。
>
> **合法出棧序列判定口訣**：若序列中某元素 $k$ 已經先出棧，則所有比 $k$ 小（較早進棧）且尚未出棧的元素，之後必須以**嚴格遞減**順序出棧（即不能出現 `k ... a ... b` 且 `a < b < k` 的 **312 禁用模式**！）。
>
> **中序（Infix）/ 前序（Prefix）/ 後序（Postfix）轉換**（`NB-CS-CON-151`、105 Q23、106 Q17、112 Q14）：
> - **優先權高→低**：`()` > `^`（次方，**右結合 Right-associative**！） > `*`, `/`（左結合） > `+`, `-`（左結合）。
> - **括號法（最不易出錯）**：① 依優先權與結合性完全加括號；② **轉後序**：每個運算子移到其配對**右括號**旁再刪全部括號；**轉前序**：移到配對**左括號**旁再刪全部括號。
> - **Stack 掃描法**：中序→後序由**左到右（L→R）**掃描，遇到同級運算子時（左結合）先 pop 再 push，遇到右結合 `^` 則直接 push；中序→前序由**右到左（R→L）**掃描（反轉括號角色），左結合遇同級直接 push、右結合遇同級先 pop，**最後將輸出反轉**。

#### 📐 關鍵公式 / 定理
> - **卡塔蘭數（Catalan Number）**：
>   $$C_n = \frac{1}{n+1}\binom{2n}{n} = \frac{(2n)!}{(n+1)!\, n!}$$
>   **必背前 6 項**：$C_1 = 1,\; C_2 = 2,\; C_3 = 5,\; C_4 = 14,\; C_5 = 42,\; C_6 = 132$（另 $C_0 = 1$）。
> - **合法二元運算子後序式檢驗條件**（`NB-CS-203`）：
>   令每個運算元計 `+1`、每個二元運算子計 `-1`（等價於 `stack_size`）：**由左至右掃描過程中，深度恆 $\ge 1$（每個運算子執行前深度必 $\ge 2$），且結尾總和必恰等於 `1`**（即 `運算元個數 = 運算子個數 + 1`）。
> - **後序求值 vs 前序求值（注意非交換律 `-`, `/`, `^`！）**：
>   - 後序（L→R 掃描）：遇運算子時先 `b = pop()`（**右運算元**），再 `a = pop()`（**左運算元**），算 `a op b` 後 push！
>   - 前序（R→L 掃描）：遇運算子時先 `a = pop()`（**左運算元**），再 `b = pop()`（**右運算元**），算 `a op b` 後 push！
> - **Array 實作 Stack（容量 `n`，初始 `top = -1`）**：
>   - `isEmpty()`: `top == -1`｜`isFull()`: `top == n - 1`
>   - `push(x)`: `stack[++top] = x;`｜`pop(x)`: `x = stack[top--];`
> - **Linked List 實作 Stack（以串列頭當 `top`，初始 `top = NULL`）**：
>   - `push(x)`: `Node* t = new Node{x, top}; top = t;`（$O(1)$）
>   - `pop(x)`: `if (top == NULL) return false; Node* t = top; x = t->data; top = t->link; delete t; return true;`（$O(1)$）

#### 💡 重要觀念提醒
> | 轉換 / 實作 | 正確做法 | 原筆記勘誤與高頻陷阱 |
> | :--- | :--- | :--- |
> | **C++ 動態陣列配置** | `stack = new int[n];`（中括號） | **`NB-CS-ERR-079`**：誤寫 `new int(n)`（小括號）只配置 **1 個初值為 `n` 的整數**，存取 `stack[top]` 必越界！ |
> | **Linked Stack `pop`** | 判空 `top == NULL` 且 `return`；更新 `top = t->link;` | **`NB-CS-ERR-080`**：誤寫 `top == -1` 且無 return；更致命誤寫 `t->link = top;`（自環 + 懸空指標）！ |
> | **括號法看清題幹** | 有括號 `A / (B - C * D) + E` → `ABCD*-/E+` | **`NB-CS-ERR-081`**：若**無括號** `A / B - C * D + E`，則為 `(((A/B)-(C*D))+E)` → 後序 `AB/CD*-E+`、前序 `+-/AB*CDE`！ |
> | **組合數分母** | $\binom{n}{k} = \frac{n(n-1)\cdots(n-k+1)}{k!} = \frac{n!}{k!(n-k)!}$ | **`NB-CS-ERR-167`**：原筆記分母誤寫 `(n-k)!` 與 `n!(n-k)!`（因 $C(6,3)$ 時 $k=n-k=3$ 碰巧算對）！ |
> | **Top 位置方向** | 務必讀清題目寫「top 在左 / 由上而下」還是「top 在右」 | 109 Q15 明確指定 **top on the left**，最終得 `10, 5`（非 `5, 10`）！ |
> | **次方 `^` 結合性** | `2^3^2 = 2^(3^2) = 512`（**右結合**） | 若誤當左結合會算成 `(2^3)^2 = 64`！ |
>
> - 🔗 **關聯**：[第 5 節](#sec-5) — Expression Tree 的 Preorder / Inorder / Postorder 即對應 Prefix / Infix / Postfix；Chapter 4 — 遞迴 Call Stack 溢位（Stack Overflow）與區域變數配置。

#### 📊 範例
> **題目（運算式轉換、求值與卡塔蘭數）**：
> (1) 將中序運算式 `(2 + 3 * 4) - 12 / 2 ^ 2` 分別轉為後序（Postfix）與前序（Prefix），並用 Stack 求值。
> (2) 計算 4 個元素依序 push（可穿插 pop）的合法出棧總數，並判斷 `3, 1, 4, 2` 是否合法。
>
> **逐步解題**：
> 1. 依優先權完全加括號：`((2 + (3 * 4)) - (12 / (2 ^ 2)))`。
>    - **Postfix**（移至右括號）：`2 3 4 * + 12 2 2 ^ / -`
>    - **Prefix**（移至左括號）：`- + 2 * 3 4 / 12 ^ 2 2`
>    - **後序 Stack 求值（L→R）**：
>      - `2, 3, 4` push → `[2, 3, 4]`
>      - `*` pop `b=4, a=3` → `12` → `[2, 12]`
>      - `+` pop `b=12, a=2` → `14` → `[14]`
>      - `12, 2, 2` push → `[14, 12, 2, 2]`
>      - `^` pop `b=2, a=2` → `4` → `[14, 12, 4]`
>      - `/` pop `b=4, a=12` → `3` → `[14, 3]`
>      - `-` pop `b=3, a=14` → **`11`** → `[11]`。
>    - （交叉驗算 Prefix R→L：`2 2 ^ = 4`、`12 4 / = 3`、`3 4 * = 12`、`2 12 + = 14`、`14 3 - = 11`，完全一致！）
> 2. 卡塔蘭數 $C_4 = \frac{1}{4+1}\binom{8}{4} = \frac{70}{5} = \mathbf{14}$ 種。
>    檢查 `3, 1, 4, 2`：第一個輸出 `3` 時，Stack 內由底到頂必為 `[1, 2]`；接下來**只能先 pop 出 `2`**，不可能跳過 `2` 先出 `1`（命中禁用模式 `3 ... 1 ... 2`），故**不合法**！

<a id="q-sec-3"></a>
#### ✏️ 練習題

**Q7.** 將 `1, 2, 3, 4, 5` 依序 `push` 進一個初始為空的 Stack，期間可任意穿插 `pop`。請問總共有幾種合法的輸出排列？且下列哪一個輸出序列**合法**？ `[Medium]`
(A) `120` 種；`4, 3, 5, 2, 1`
(B) `42` 種；`4, 5, 3, 1, 2`
(C) `42` 種；`2, 4, 3, 5, 1`
(D) `42` 種；`3, 1, 2, 4, 5`
(E) `132` 種；`1, 5, 3, 2, 4`

**Q8.** 考慮運算子優先權 `^`（**右結合**）> `*`, `/`（左結合）> `+`, `-`（左結合）：
(1) 求中序運算式 `10 + 2 ^ 3 ^ 2 - 12 / 3 * 2` 的**後序表示式**與運算結果；
(2) 求後序運算式 `7 2 3 ^ + 10 2 / - 4 *` 的運算結果；
(3) 判斷 `AB*+C` 是否為合法二元運算子後序式。
下列選項何者**完全正確**？ `[Hard]`
(A) (1) `10 2 3 2 ^ ^ + 12 3 / 2 * -`，值 `514`；(2) `40`；(3) 不合法
(B) (1) `10 2 3 ^ 2 ^ + 12 3 / 2 * -`，值 `66`；(2) `40`；(3) 不合法
(C) (1) `10 2 3 2 ^ ^ + 12 3 / 2 * -`，值 `514`；(2) `36`；(3) 合法
(D) (1) `10 2 3 2 ^ ^ + 12 3 2 * / -`，值 `520`；(2) `40`；(3) 不合法
(E) (1) `10 2 3 2 ^ ^ + 12 3 / 2 * -`，值 `514`；(2) `48`；(3) 合法

**Q9.** 檢視下列關於 Stack 實作與應用的敘述，哪一項**正確無誤**？ `[Medium]`
(A) 在 C++ 以陣列實作容量 `n` 的 Stack 時，`stack = new int(n);` 與 `stack = new int[n];` 完全等價
(B) 以 Linked List 實作 Stack 執行 `pop()` 時，應寫 `if (top == -1) return false;` 並以 `t->link = top; delete t;` 釋放頂端節點
(C) 遞迴函式呼叫時系統使用 Queue 追蹤呼叫順序，故深度過深會造成 Queue Overflow
(D) 對空 Stack 執行 `pop()` 會發生 Stack Underflow，而以 Linked List 實作 Stack（`top` 為首節點指標）判空條件為 `top == NULL` 且 `pop()` 正確更新指標為 `top = t->link;`
(E) 若中序式為無括號的 `A / B - C * D + E`，其正確後序式為 `ABCD*-/E+`

👉 [查看本節練習題答案與詳細解析](#ans-sec-3)

---

<a id="sec-4"></a>
### 4. 佇列 (Queue)、環狀佇列與雙端佇列 (Queue, Circular Queue & Deque)

#### 📌 核心概念
> **佇列（Queue）** 遵循 **先進先出（First In First Out, FIFO）** 原則（`NB-CS-CON-152`、105 Q6/Q30、107 Q27、109 Q16）：新元素一律從尾端 **Rear（enqueue / add）** 加入，移除一律從前端 **Front（dequeue / delete）** 進行。常見實作結構為 **Array**、**Circular List / Array**、**Linked List**（108 Q27 多選；`Tree` 與 `Graph` 非一般實作結構）。
>
> **線性陣列佇列的致命缺點——假溢位（False Overflow）**（`NB-CS-CON-153`）：隨著 `dequeue` 不斷將 `front` 往右移，陣列前端空出大量未用空間；但當 `rear == n - 1` 時，即便實際元素遠少於 `n`，仍無法再 `enqueue`，稱為 **False Overflow**。解法是使用 **環狀佇列（Circular Queue, CQ）** 以模數 `% n` 將陣列頭尾相連。
>
> **Circular Queue 區分 Empty 與 Full 的三大標準解法**：
> 1. **浪費一格法**（最常考，`NB-CS-CON-154`）：讓 `front` 所指格子**恆不存元素**，容量上限為 **$n - 1$**。
> 2. **額外布林旗標 `flag`（tag）法**（`NB-CS-CON-155`）：可存滿全部 **$n$** 格！用 `flag` 區分 `front == rear` 時究竟是剛填滿（`true`）還是剛清空（`false`）。
> 3. **額外計數器 `count` 法**：維護元素數量 `count`（`0` 空、`n` 滿），同樣可存滿 **$n$** 格且邏輯最直覺。
>
> **雙端佇列（Double-ended Queue, Deque）**（`NB-CS-CON-152`）：兩端（Front 與 Rear）皆可進行插入與刪除（`addFirst`, `addLast`, `removeFirst`, `removeLast`, `first`, `last`）。注意區分「僅查詢不移除（`first`/`last`）」與「查詢並移除（`removeFirst`/`removeLast`）」；且連續呼叫 `addFirst(a); addFirst(b);` 後，`b` 位於 `a` 的**更前面**。

#### 📐 關鍵公式 / 定理
> 假設陣列大小為 $n$（索引 `0 ~ n-1`），初始 `front = rear = 0`（`front` 指向第一個有效元素的**前一格**）：
>
> | 設計方式 | 最大容量 | Empty 條件 | Full 條件 | `enqueue(x)` 關鍵步驟 | `dequeue(x)` 關鍵步驟 |
> | :--- | :---: | :--- | :--- | :--- | :--- |
> | **線性 Queue** | $n$（會假溢位） | `front == rear` | `rear == n - 1` | `if (!isFull()) Q[++rear] = x;` | `if (!isEmpty()) x = Q[++front];` |
> | **CQ 浪費一格版** | **$n - 1$** | `front == rear` | `(rear + 1) % n == front` | `rear = (rear + 1) % n; CQ[rear] = x;` | `front = (front + 1) % n; x = CQ[front];` |
> | **CQ `flag` 滿載版** | **$n$** | `front == rear && !flag` | `front == rear && flag` | `rear = (rear + 1) % n; CQ[rear] = x; if (rear == front) flag = true;` | `front = (front + 1) % n; x = CQ[front]; if (front == rear) flag = false;` |
>
> - **Circular Queue 當前元素個數公式**（浪費一格版）：
>   $$\text{size} = (rear - front + n) \bmod n$$
> - **Linked List 實作 Queue**（無 Dummy Head，維護 `front` 與 `rear` 雙指標，`NB-CS-CON-156`）：
>   - `enqueue(x)`：`t = new Node{x, NULL}; if (rear == NULL) front = rear = t; else { rear->link = t; rear = t; }`
>   - `dequeue(&x)`：`if (front == NULL) return false; Node* t = front; x = t->data; front = front->link; if (front == NULL) rear = NULL; delete t; return true;`（**刪空時務必同步重置 `rear = NULL`，防 Dangling Pointer！**）

#### 💡 重要觀念提醒
> - **原筆記 `NB-CS-ERR-082`–`087` 一次掃雷**（Queue 是筆記勘誤最密集區之一！）：
>   - **`NB-CS-ERR-082`**：`create()` 筆誤寫成「建 Stack」，應為「建 Queue」。
>   - **`NB-CS-ERR-083`**：線性 Queue `isFull()` 誤寫成 `front == n - 1`！加入是在 **`rear`** 端，滿溢必查 **`rear == n - 1`**，否則陣列越界！
>   - **`NB-CS-ERR-084`**：`delete` 簽名誤寫成 `bool add(int item)`（應傳參考 `bool delete(int &item)`），且簡寫誤寫成 `queue[++front] = item`（方向相反！移除應為 **`item = queue[++front];`**）。
>   - **`NB-CS-ERR-085`**：Circular Queue `add` 誤寫 `if (newrear == rear)`（應為 **`if (newrear == front)`**），且 `else` 漏寫 `rear = newrear;` 更新尾指標！
>   - **`NB-CS-ERR-086`**：Circular Queue `delete` 寫 `front = front + 1;` **漏寫 `% n`**；且 `flag` 版 `delete` 後**漏寫 `if (front == rear) flag = false;`**——這會導致「一旦滿載過，即使之後清空也永遠被誤判為滿載而無法再 `add`」！
>   - **`NB-CS-ERR-087`**：Linked Queue `add` 誤寫 `t->link = item;`（應 `t->data = item; t->link = NULL;`）；`delete` 參數寫傳值且指標錯亂（應 `item = t->data; front = t->link; free(t);`）。
> - **快速檢查**：不管哪種實作，FIFO 保證「**元素離開的順序永遠等於進入的順序**」（109 Q16：只要算總共 `dequeue` 幾次，往後數就知道現在 front 是誰！）。
> - 🔗 **關聯**：Chapter 3 — OS Job Queue / Ready Queue / Round-Robin 排程；[第 8 節](#sec-8) BFS 必用 Queue；[第 5 節](#sec-5) 二元樹層序走訪（Level-order Traversal）。

#### 📊 範例
> **題目（Circular Queue 浪費一格版追蹤）**：有一陣列大小 `n = 6`（索引 `0 ~ 5`）的環狀佇列，採「浪費一格版」，初始 `front = 0, rear = 0`。依序執行：`enq(10), enq(20), enq(30), enq(40), deq(), deq(), enq(50), enq(60), enq(70), enq(80)`。寫出每次操作後的 `(front, rear)`、`size` 以及哪一步觸發 Full。
>
> **逐步解題**：
> - `enq(10)`：`rear = 1`, `CQ[1] = 10` → `(f=0, r=1)`，`size=1`
> - `enq(20)`：`rear = 2`, `CQ[2] = 20` → `(f=0, r=2)`，`size=2`
> - `enq(30)`：`rear = 3`, `CQ[3] = 30` → `(f=0, r=3)`，`size=3`
> - `enq(40)`：`rear = 4`, `CQ[4] = 40` → `(f=0, r=4)`，`size=4`
> - `deq()`：`front = 1`，取出 `10` → `(f=1, r=4)`，`size=3`
> - `deq()`：`front = 2`，取出 `20` → `(f=2, r=4)`，`size=2`
> - `enq(50)`：`rear = 5`, `CQ[5] = 50` → `(f=2, r=5)`，`size=3`
> - `enq(60)`：`rear = (5+1)%6 = 0`, `CQ[0] = 60` → `(f=2, r=0)`，`size=(0-2+6)%6=4`
> - `enq(70)`：`rear = (0+1)%6 = 1`, `CQ[1] = 70` → `(f=2, r=1)`，`size=(1-2+6)%6=5`（已達上限 $n-1=5$！）
> - `enq(80)`：檢查 `(1+1)%6 = 2 == front` → **觸發 FULL，拒絕加入！**
>
> **最終答案**：`enq(80)` 時觸發 Full，最終 `(front, rear) = (2, 1)`，內含 `[30, 40, 50, 60, 70]`（依 `CQ[3], CQ[4], CQ[5], CQ[0], CQ[1]` 排列）。

<a id="q-sec-4"></a>
#### ✏️ 練習題

**Q10.** 考慮兩種大小皆固定為陣列長度的環狀佇列實作（初始 `front = rear = 0`）：
- **情境 A**（浪費一格版，`n = 7`，索引 `0..6`）：依序執行 `enq(A, B, C, D, E)`、`deq()` 三次、`enq(F, G, H, I)`。
- **情境 B**（`flag` 滿載版，`n = 4`，索引 `0..3`，初始 `flag = false`）：依序執行 `enq(1, 2, 3, 4)`、`enq(5)`、`deq()` 四次、`enq(9)`。
下列關於兩情境最終狀態的敘述，何者**正確**？ `[Medium]`
(A) 情境 A 最後 `(front, rear) = (3, 2)`，且 `size = 6` 已滿；情境 B 中 `enq(5)` 被拒、`deq()` 四次後 `flag = false`，且 `enq(9)` 成功放入 `CQ[1]`
(B) 情境 A 最後 `(front, rear) = (3, 3)`，已溢位；情境 B 中 `enq(4)` 就已被拒
(C) 情境 A 最後 `(front, rear) = (3, 2)` 且還能再放 1 個；情境 B 中 `enq(9)` 會因為 `flag` 未重置而失敗
(D) 情境 A 最後 `G` 存於 `CQ[6]`；情境 B 中 `enq(4)` 後 `(front, rear) = (0, 3)`
(E) 情境 A 中 `I` 會觸發 Full 失敗；情境 B 中 `enq(5)` 會覆蓋 `1`

**Q11.** 對一個空的雙端佇列（Deque）依序執行下列操作：
`addFirst(4)` → `addLast(7)` → `addFirst(2)` → `addLast(9)` → 印出 `removeLast()` → 印出 `first()` → `addFirst(5)` → 印出 `removeFirst()` → 印出 `last()` → 印出 `removeLast()`。
請問依序印出的數字序列與最終 Deque 內容（由 Front 到 Rear）為何？ `[Medium]`
(A) 印出 `9, 2, 5, 7, 7`；最終 `[2, 4]`
(B) 印出 `9, 2, 5, 4, 7`；最終 `[2]`
(C) 印出 `4, 7, 5, 9, 2`；最終 `[4, 7]`
(D) 印出 `9, 2, 2, 5, 7`；最終 `[4]`
(E) 印出 `9, 2, 5, 7, 7`；最終 `[4, 2]`

👉 [查看本節練習題答案與詳細解析](#ans-sec-4)

---

<a id="sec-5"></a>
### 5. 樹與二元樹：定理、特殊樹與走訪還原 (Trees, Binary Trees & Traversals)

#### 📌 核心概念
> **樹（Tree）** 是由 $N$ 個節點與 $N-1$ 條邊組成的無環連通結構。**二元樹（Binary Tree）** 每個節點最多有 **2** 個子節點，且嚴格區分**左子樹（Left）**與**右子樹（Right）**（即使只有 1 個子節點也分左/右）。
>
> **三大特殊二元樹（常混淆必分清！）**（`NB-CS-CON-164`）：
> - **Full Binary Tree（嚴格/滿二元樹）**：台灣教材常將「Full」與「Perfect」混用，但嚴謹英文考題（CLRS / US 教材）區分為：
>   - **Full（Proper/Strict）BT**：每個節點的子節點數**只能是 0 或 2**（不允許 degree = 1）。
>   - **Perfect BT（完美/完滿二元樹）**：所有內部節點都有 2 個子節點，且所有葉節點皆在**最底層**（高度 $k$ 層共 $2^k - 1$ 個節點）。
> - **Complete Binary Tree（完整二元樹）**：除最底層外每一層皆全滿，且最底層節點**必須由左至右連續靠齊**（編號與 Perfect BT 連續對應，無空洞）。**Perfect BT 是 Complete BT 的特例！**（`NB-CS-ERR-118`）。
> - **Skewed Binary Tree（斜曲二元樹）**：所有節點只有左子（Left-skewed）或只有右子（Right-skewed），高度為 $N$（最差搜尋退化至 $O(n)$）。
>
> **四大走訪（Traversals）**（`NB-CS-CON-159`、106 Q4、109 Q20、113 Q24）：
> - **深度優先（DFS）**：以 `D` = 拜訪根、`L` = 左子樹、`R` = 右子樹定義：
>   - **Preorder（前序）**：`D → L → R`
>   - **Inorder（中序）**：`L → D → R`
>   - **Postorder（後序）**：`L → R → D`
> - **廣度優先（BFS / Level-order）**：由上層至下層、同層由左至右逐層拜訪（106 Q21），實作採 **Queue**。
>
> **唯一還原二元樹條件**（`NB-CS-CON-160`、106 Q1、107 Q13、112 Q13）：
> - ✅ **Preorder + Inorder**：唯一決定！（Preorder 最**前**是根，切開 Inorder 左右子樹）
> - ✅ **Postorder + Inorder**：唯一決定！（Postorder 最**後**是根，切開 Inorder 左右子樹；**建樹建議由後往前先建右子樹再建左子樹**）
> - ❌ **Preorder + Postorder**：**無法唯一決定**！反例：前序 `AB`、後序 `BA` 可對應「`B` 為 `A` 之左子」或「`B` 為 `A` 之右子」兩種不同二元樹。（例外：若額外限定為 **Full / Strict BT** 每個非葉節點必有 2 子，則可唯一還原！）
>
> **引線二元樹（Threaded Binary Tree）與 LCRS 轉換**：
> - **Threaded BT**（`NB-CS-CON-165`）：善用二元樹浪費的空指標（$n$ 個節點必有 **$n + 1$** 個空指標！）：對中序引線樹，若無左子則左指標指向**中序前驅**；若無右子則右指標指向**中序後繼**（可再加 Head Node 消除最後 2 個懸空 `NULL`）。
> - **一般樹 / 森林轉二元樹（Left-Child Right-Sibling, LCRS）**（`NB-CS-CON-166`）：① 每節點左指標僅連**最左子節點**；② 兄弟節點以右指標串接；③ 森林各樹的根以右指標串接（轉成後最右邊的根必無右子，**單一一般樹轉成之二元樹，其根節點絕無右子！**）。

#### 📐 關鍵公式 / 定理
> - **指標浪費率**（$N$ 個節點，每節點 $k$ 個 link，`NB-CS-CON-157`）：
>   - 有效指標 $= N - 1$，空指標（浪費） $= Nk - (N - 1) = Nk - N + 1$
>   - 浪費率 $= \dfrac{Nk - N + 1}{Nk} = \dfrac{k-1}{k} + \dfrac{1}{Nk} \xrightarrow{N \to \infty} \dfrac{k-1}{k}$（在 $k \ge 2$ 中以二元樹 $k=2$ 的漸近浪費率 $1/2$ 最小）。
> - **二元樹三大定理（Root 為 Level 1）**（`NB-CS-CON-158`）：
>   1. 第 $i$ 層**最多**有 **$2^{i-1}$** 個節點。
>   2. 高度（層數）為 $k$ 之二元樹，**總節點數最多**為 **$2^k - 1$**（Complete BT 節點範圍：$2^{k-1} \le n \le 2^k - 1$）。
>   3. **葉節點關係**：$n_0 = n_2 + 1$（由 $N = n_0 + n_1 + n_2$ 與邊數 $N - 1 = 0\cdot n_0 + 1\cdot n_1 + 2\cdot n_2$ 消去 $n_1$ 得證）。
> - **$n$-ary Tree（每節點最多 $n$ 子）高度 $h$（Root 為 Level 1）上下界**（106 Q16）：
>   $$\text{Min Nodes} = h, \qquad \text{Max Nodes} = \sum_{i=0}^{h-1} n^i = \frac{n^h - 1}{n - 1}$$
>   （驗證 106 Q16：$n=3, h=6 \implies \max = \frac{3^6 - 1}{3 - 1} = \frac{728}{2} = \mathbf{364}$，$\min = 6$。）
> - **樹高與節點數遞迴**（`NB-CS-CON-161`）：`Height(T) = (T == NULL) ? 0 : max(Height(L), Height(R)) + 1`；`Count(T) = (T == NULL) ? 0 : Count(L) + Count(R) + 1`。

#### 💡 重要觀念提醒
> | 定義差異陷阱 | Root = Level 1（台灣 Notability / 傳統教材） | Root = Level 0（CLRS / 部分原文書） |
> | :--- | :--- | :--- |
> | **第 $N$ 層最多節點數** | $2^{N-1}$ | $2^N$ |
> | **高 $h$ 樹最多總節點數** | $2^h - 1$（`h` = 節點層數） | $2^{h+1} - 1$（`h` = 邊數 depth） |
> | **109 Q18 關鍵判定** | 選 `(E) None of the above`（非 $2^N$） | 選 `(B) 2^N` |
>
> - **台聯大 105–115 高頻實戰點檢**：
>   - **113 Q24（PDF 圖已驗證）**：根 `3`，左 `9`（左 `10`→右 `5`→左 `7`；右 `2`），右 `4`（右 `8`→左 `6`、右 `1`）→ Preorder = **`3 9 10 5 7 2 4 8 6 1` (D)**。
>   - **107 Q13 & 112 Q13**：兩題 Postorder 皆為 `FECHGDBA`，Inorder 分別為 `EFCABHDG` / `FECABHDG`，**兩者重建後的 Preorder 皆為 `ACEFBDHG`**！
>   - **106 Q17**：`(2+3)*(5-2)` 的運算式樹為 7 節點完滿樹（是 Complete BT），Prefix `*+23-52`、Postfix `23+52-*`；但無括號 Inorder `2+3*5-2` **錯**！
> - **原筆記六大勘誤必防**：
>   - **`NB-CS-ERR-111`**：浪費率在 $N=2$ 並非 $(k-1)/k$，而是 $N\to\infty$ 時趨近 $(k-1)/k$；定理 1 漏寫「**最多**」。
>   - **`NB-CS-ERR-112`**：問 $n_2$ 時停在 `n_0 = 30`（正確應再減 1 得 $n_2 = 29$）。
>   - **`NB-CS-ERR-113`**：走訪時誤把父節點排在左子之前（如 `A(B(D,E),C)` 中序應 `DBEAC`、後序 `DEBCA`）。
>   - **`NB-CS-ERR-114`**：Expression Tree 轉中序式未加括號，導致 `z/(A*B)` 變成 `z/A*B`（左結合變成 `(z/A)*B`，錯！）。
>   - **`NB-CS-ERR-115`**：`Postorder` 虛擬碼誤將 `print(T->data)` 寫在左右遞迴**中間**（那是 Inorder！必放最後）。
>   - **`NB-CS-ERR-118`**：Complete BT 寫成 `n < 2^k - 1`（應含等號 `<=`）。
>   - **`NB-CS-ERR-167`**：寫「深度為 $k$ 的 BT 最多有 $2^{k-1}$ 個 Node」——錯！$2^{k-1}$ 只是**第 $k$ 層單層**最多節點數，整棵樹總節點數最多是 **$2^k - 1$**！
> - 🔗 **關聯**：[第 3 節](#sec-3) 運算式轉換；[第 6 節](#sec-6) BST；[第 7 節](#sec-7) Heap（以 Complete BT 為底層結構）。

#### 📊 範例
> **題目（由前序 + 中序唯一重建二元樹並求後序）**：已知某二元樹的前序走訪 `DLR = MPQRSTU`，中序走訪 `LDR = QPRMTSU`。請重建此二元樹並寫出其後序走訪 `LRD`。
>
> **逐步解題**：
> 1. **取 Preorder 首字為根**：`M`。在 Inorder `QPR | M | TSU` 中切分：
>    - 左子樹：Inorder `QPR`（長 3）→ Preorder `PQR`
>    - 右子樹：Inorder `TSU`（長 3）→ Preorder `STU`
> 2. **遞迴重建左子樹**（Pre `PQR`, In `QPR`）：
>    - 根 `P`，切分 Inorder `Q | P | R` → 左子 `Q`，右子 `R`。
> 3. **遞迴重建右子樹**（Pre `STU`, In `TSU`）：
>    - 根 `S`，切分 Inorder `T | S | U` → 左子 `T`，右子 `U`。
> 4. **後序走訪（L → R → D）**：
>    - 左子樹後序：`Q, R, P`
>    - 右子樹後序：`T, U, S`
>    - 加上根 `M` → **`QRPTUSM`**。
>
> **最終答案**：Postorder = **`QRPTUSM`**（結構為 `M(P(Q, R), S(T, U))`）。

<a id="q-sec-5"></a>
#### ✏️ 練習題

**Q12.** 下列關於樹與二元樹定量性質的敘述，哪一組結果**全部正確**？ `[Medium]`
- (i) 一棵二元樹共有 `45` 個節點，其中 degree = 1 的節點有 `18` 個，求 leaf 節點數 $n_0$ 與 degree = 2 節點數 $n_2$。
- (ii) 一棵 4-ary tree（每節點最多 4 子），若 root 為 level 1 且樹高 $h = 5$，求最大與最小節點數。
- (iii) 一棵有 `20` 個節點、每節點含 `4` 個指標欄位（link）的樹，求空指標數。
(A) (i) $n_0=13, n_2=14$；(ii) max `341`, min `5`；(iii) `61`
(B) (i) $n_0=14, n_2=13$；(ii) max `341`, min `5`；(iii) `61`
(C) (i) $n_0=14, n_2=13$；(ii) max `256`, min `5`；(iii) `60`
(D) (i) $n_0=14, n_2=13$；(ii) max `1024`, min `1`；(iii) `61`
(E) (i) $n_0=13, n_2=13$；(ii) max `341`, min `20`；(iii) `59`

**Q13.** 已知某 9 節點二元樹的後序走訪（Postorder）為 `BADFECHIG`，中序走訪（Inorder）為 `ABCDEFGIH`。請問其唯一重建後的前序走訪（Preorder）為何？且下列關於走訪唯一性的判斷何者正確？ `[Hard]`
(A) `GCABEDFIH`；若只給一般二元樹的 Preorder 與 Postorder，無法唯一重建（但若限定為 Full/Strict BT，每個非葉節點皆有 2 子，則可唯一重建）
(B) `GCABEDFIH`；即使限定為 Full/Strict BT，Preorder 與 Postorder 仍絕不可能唯一重建
(C) `GCAEBDFHI`；Preorder 與 Inorder 無法唯一重建
(D) `GABCEFDHI`；只有 Postorder 與 Inorder 可以唯一重建
(E) `GCABEDFHI`；二元樹高度為 4 時若採 Root = Level 1，最多可有 `8` 個節點

**Q14.** 給定一棵一般樹（General Tree）：根為 `R`，其子節點由左至右為 `X, Y, Z`；`X` 的子節點為 `U, V`；`Z` 的子節點為 `W, P, Q`。利用 **LCRS（Left-Child Right-Sibling）** 轉換為二元樹後，下列哪一組敘述**完全正確**？ `[Hard]`
(A) 轉換後根 `R` 有右子 `Y`；二元樹中序為 `UVXYWPQZR`
(B) 轉換後根 `R` 無右子；二元樹前序為 `RXUVYZWPQ`、中序為 `UVXYWPQZR`、後序為 `VUQPWZYXR`
(C) 轉換後根 `R` 無右子；二元樹中序為 `UVYXWPQZR`；中序引線二元樹（Threaded BT）會把 `V` 的空右指標指向 `R`
(D) 對於運算式樹（根 `+`，左 `-(x, y)`，右 `/(z, *(A, B))`），無括號中序 `x-y+z/A*B` 與原樹語意完全相同
(E) 轉換後二元樹共有 `10` 個空指標，且 `Z` 的左子為 `W`、`W` 的左子為 `P`

👉 [查看本節練習題答案與詳細解析](#ans-sec-5)

---

<a id="sec-6"></a>
### 6. 二元搜尋樹 (BST)：建樹、深度與刪除 (BST Operations & Successor Trap)

#### 📌 核心概念
> **二元搜尋樹（Binary Search Tree, BST）**（`NB-CS-CON-162` 紅筆「每年考」）：對於樹中任一節點 $x$，其**左子樹所有鍵值 $< x$**、**右子樹所有鍵值 $> x$**（若允許重複鍵值則須事先約定放左或放右）。最重要的推論：**對 BST 做中序走訪（Inorder Traversal），必得到嚴格遞增（由小到大排序）之序列！**
>
> **BST 建樹深度與效能**：BST 的形狀完全取決於**插入順序**（112 Q10）。若插入序列已接近排序（遞增或遞減），樹會退化成斜曲鏈結（Skewed Tree），高度達 $O(n)$，搜尋/插入/刪除全退化為 $O(n)$；平衡情況下高度為 $O(\log n)$。
>
> **BST 刪除節點三種情況**（`NB-CS-CON-163`）：
> 1. **Case 1 — 葉節點（0 child）**：直接刪除（令父節點對應指標設 `NULL`）。
> 2. **Case 2 — 單子節點（1 child）**：直接讓該唯一的子節點遞補上去接父節點。
> 3. **Case 3 — 雙子節點（2 children）**：**必須**選擇以下兩者之一的值取代被刪節點，再遞迴刪除該替代節點（該替代節點必最多只有 1 個子節點！）：
>    - **中序後繼（Inorder Successor）** = **右子樹的最小值**（往右走一步，再一路往左到底）。
>    - **中序前驅（Inorder Predecessor）** = **左子樹的最大值**（往左走一步，再一路往右到底）。

> [!CAUTION]
> **🚨 115 Q11 個人實戰失誤急救卡：Inorder Successor vs Inorder Predecessor！**
> 115 Q11 實題：依序插入 `30, 20, 40, 10, 25, 35, 50` 建 BST，題目明確規定「**replaced by its inorder successor**」，刪除節點 `20`，求 Preorder。
> - 寫出 Inorder 排序：`10, [20], 25, 30, 35, 40, 50`！
>   - **Inorder Predecessor（前一個 / 前驅）** = 左邊鄰居 = **左子樹最大值 = `10`** ❌（115 實考誤選 `(A) 30, 10, 25, 40, 35, 50`！）
>   - **Inorder Successor（後一個 / 後繼）** = 右邊鄰居 = **右子樹最小值 = `25`** ✅（正確答案 **`(D) 30, 25, 10, 40, 35, 50`**！）
> - **一秒防呆口訣**：「**Succ = 續 = 排在後面的 = 右子樹最小（右一左到底）**」；「**Pred = 前 = 排在前面的 = 左子樹最大（左一右到底）**」。遇到考題先圈出題幹的 `successor` / `predecessor`，立刻寫下排序後左右相鄰兩個數字再動手刪！

#### 📐 關鍵公式 / 定理
> - **BST 由單一走訪序列還原法則**（`NB-CS-217`）：
>   給定一般二元樹的單一 Preorder 或 Postorder 無法還原樹形；但若已知它是 **BST**，因為 **Inorder 隱含等於將所有鍵值排序（`sorted(keys)`）**，故：
>   - **BST 的 Preorder**（可搭配 sorted Inorder）→ **唯一還原！**
>   - **BST 的 Postorder**（可搭配 sorted Inorder）→ **唯一還原！**
> - **時間複雜度**：
>   | 操作 | 平均（隨機插入） | 最差（已排序/斜曲） |
>   | :--- | :---: | :---: |
>   | Search / Insert / Delete | $O(\log n)$ | **$O(n)$** |
>   | 輸出排序結果（Inorder） | $O(n)$ | $O(n)$ |

#### 💡 重要觀念提醒
> - **112 Q10 快速複核**（選最大深度 BST）：
>   - `(A) [25, 7, 31, 41]`：高 3 層（邊深度 2）
>   - `(B) [25, 31, 7, 41]`：高 3 層（邊深度 2）
>   - **`(C) [41, 7, 31, 25]`**：`41 → 7(左) → 31(右) → 25(左)`，**Z 字型單鏈，高 4 層（邊深度 3），最大！**
>   - `(D) [41, 25, 7, 31]`：高 3 層（邊深度 2）
>   - `(E) [25, 41, 7, 31]`：高 3 層（邊深度 2）
> - **原筆記兩大高頻勘誤必防**：
>   - **`NB-CS-ERR-116`**：手寫 BST 例題中序竟出現 `5, 8, 19, 17, 26...`（顛倒！）。**檢查神器**：寫完 BST 中序後用眼睛掃一遍是否**嚴格遞增**，一秒抓出任何錯！
>   - **`NB-CS-ERR-117`**：原筆記虛擬碼竟然寫成 `拿 Max(右子樹) 取代`！**絕對致命錯誤**（若拿右子樹最大值取代，整棵右子樹會全部比新根還小，直接破壞 BST 性質！正確必為 `Max(左子樹)` 或 **`Min(右子樹)`**）。
> - 🔗 **關聯**：[第 5 節](#sec-5) Pre+In / Post+In 還原；[第 10 節](#sec-10) AVL Tree（解決 BST 退化至 $O(n)$ 的自我平衡技術）。

#### 📊 範例
> **題目（BST 建樹與雙子刪除 Successor vs Predecessor 對照）**：依序將 `45, 22, 68, 12, 35, 55, 80, 28, 40` 插入一棵空的 BST。刪除節點 `22` 後，分別求出採用 (1) **Inorder Successor** 與 (2) **Inorder Predecessor** 取代時的 Preorder 走訪結果，並確認兩者 Inorder 是否相同。
>
> **逐步解題**：
> 1. 建樹後結構：根 `45`；左子樹 `22(12, 35(28, 40))`；右子樹 `68(55, 80)`。
>    原 Inorder：`12, 22, 28, 35, 40, 45, 55, 68, 80`。
> 2. 鎖定 `22` 的左右鄰居：
>    - 左子樹只有 `12` → **Predecessor = `12`**。
>    - 右子樹 `35(28, 40)` 一路向左到底 → **Successor = `28`**。
> 3. **(1) 採 Inorder Successor（`28`）**：將 `22` 改為 `28` 並刪除原葉節點 `28` → 根 `45`，左 `28(12, 35(-, 40))`，右 `68(55, 80)` → Preorder = **`45, 28, 12, 35, 40, 68, 55, 80`**。
> 4. **(2) 採 Inorder Predecessor（`12`）**：將 `22` 改為 `12` 並刪除原葉節點 `12` → 根 `45`，左 `12(-, 35(28, 40))`，右 `68(55, 80)` → Preorder = **`45, 12, 35, 28, 40, 68, 55, 80`**。
> 5. 兩者 Inorder 皆為 `12, 28, 35, 40, 45, 55, 68, 80`（完全相同，驗證 BST 性質保持！）。

<a id="q-sec-6"></a>
#### ✏️ 練習題

**Q15.** 若依由左至右順序將數列插入一棵空的 BST（重複上述建樹規則），下列哪一個序列會產生**最大深度（Depth）**？（註：不論以「節點層數」或「邊數」定義，最大值皆指向同一選項。） `[Medium]`
(A) `50, 30, 70, 20, 40, 60, 80`
(B) `50, 20, 30, 40, 70`
(C) `20, 50, 30, 40, 35`
(D) `40, 20, 60, 30, 50`
(E) `60, 40, 20, 50, 30`

**Q16.** 依序將 `50, 25, 75, 15, 35, 60, 90, 30, 40` 插入一棵空的 BST。假設刪除具兩個子節點的節點時，規定以 **Inorder Successor** 取代。執行刪除節點 `25` 後，該 BST 的 **Preorder** 與 **Postorder** 走訪結果分別為何？ `[Hard]`
(A) Preorder: `50, 15, 35, 30, 40, 75, 60, 90`；Postorder: `30, 40, 35, 15, 60, 90, 75, 50`
(B) Preorder: `50, 30, 15, 35, 40, 75, 60, 90`；Postorder: `15, 40, 35, 30, 60, 90, 75, 50`
(C) Preorder: `50, 40, 15, 35, 30, 75, 60, 90`；Postorder: `15, 30, 35, 40, 60, 90, 75, 50`
(D) Preorder: `50, 30, 15, 35, 40, 75, 60, 90`；Postorder: `15, 35, 40, 30, 60, 90, 75, 50`
(E) Preorder: `50, 35, 15, 30, 40, 75, 60, 90`；Postorder: `15, 30, 40, 35, 60, 90, 75, 50`

**Q17.** 已知某棵 **BST**（節點皆相異整數）的 **Postorder** 走訪序列為 `12, 23, 35, 27, 18, 58, 79, 65, 42`。請問此 BST 的 **Preorder** 走訪序列為何？ `[Hard]`
(A) `42, 18, 12, 27, 23, 35, 65, 58, 79`
(B) `42, 18, 27, 12, 23, 35, 65, 79, 58`
(C) `42, 18, 12, 23, 27, 35, 65, 58, 79`
(D) 條件不足，缺乏 Inorder 無法唯一重建此 BST
(E) `42, 27, 18, 12, 23, 35, 65, 58, 79`

👉 [查看本節練習題答案與詳細解析](#ans-sec-6)

---

<a id="sec-7"></a>
### 7. 堆積與優先佇列 (Binary Heap, Ternary Heap & BuildHeap)

#### 📌 核心概念
> **堆積（Heap）** 是一種以 **完整二元樹（Complete Binary Tree）** 為結構、用**陣列**緊密儲存的 **優先佇列（Priority Queue）** 實作（113 Q5：`ternary heap` 的資料結構類型就是 **Priority Queue**！）。
>
> - **Max-Heap（最大堆積）**：對任一非根節點 `C` 及其父節點 `P`，恆滿足 **`Key(P) >= Key(C)`**（根為最大值！113 Q22 的錯項 (E) 故意寫反成 `P <= C`）。
> - **Min-Heap（最小堆積）**：恆滿足 **`Key(P) <= Key(C)`**（根為最小值）。
> - **注意**：Heap **只要求「父子有序」**，兄弟節點與左右子樹之間**沒有大小規定**（因此對 Heap 做 Inorder 並不會排序！）。
>
> **兩大核心操作**（`NB-CS-CON-192`）：
> 1. **Insert（插入）**：先放到 Complete BT 陣列末尾（Last Node 下一格），再持續與父節點比較交換往上浮——**Sift-up（Bubble-up / Percolate-up）**，時間 **$O(\log n)$**。
> 2. **Extract-Max / Delete-Root（刪除頂端）**：取出根節點後，將**最後一個葉節點**搬到根的位置，再持續與較大（Max-Heap）或較小（Min-Heap）的子節點比較交換往下沉——**Sift-down（Heapify）**，時間 **$O(\log n)$**。
>
> **Bottom-up BuildHeap（Floyd 建堆法）為什麼是 $O(n)$ 而不是 $O(n\log n)$？**
> 葉節點（超過一半的節點！）本身已是合法 Heap，無須處理；只需從最後一個內部節點 `i = floor(n/2)`（1-indexed）往前至 `i = 1` 逐一執行 Sift-down。越底層的節點數量多但最多只需下沉 $1\sim 2$ 步，越頂層的節點雖下沉距離長但數量極少，加總後收斂至線性時間 **$O(n)$**！

#### 📐 關鍵公式 / 定理
> **⚠️ 台聯大 114 Q8 超高危陷阱：務必分清 0-indexed vs 1-indexed！**
>
> | 堆積類型與起始索引 | `Parent(i)` | 子節點索引公式 | 最後一個非葉節點（Last Parent） |
> | :--- | :--- | :--- | :--- |
> | **Binary Heap（0-indexed，索引 `0..n-1`）** | `floor((i - 1) / 2)`（114 Q8 (B)） | 左 `2i + 1`，右 `2i + 2` | `floor(n / 2) - 1` |
> | **Binary Heap（1-indexed，索引 `1..n`）** | `floor(i / 2)`（114 Q8 (A)，`NB-CS-219`） | 左 `2i`，右 `2i + 1` | `floor(n / 2)` |
> | **$d$-ary Heap（0-indexed）** | `floor((i - 1) / d)` | `di + 1, ..., di + d` | `floor((n - 2) / d)` |
> | **$d$-ary Heap（1-indexed）** | `floor((i - 2) / d) + 1` = `ceil((i - 1) / d)` | `d(i - 1) + 2, ..., di + 1` | `floor((n - 2) / d) + 1` |
>
> > **註（114 Q8 爭議提醒）**：114 Q8 原題未寫明 0-indexed 或 1-indexed 卻同時列出了 `(A) floor(i/2)`（CLRS 1-indexed 寫法）與 `(B) floor((i-1)/2)`（C/C++/Java/Python 標準 0-indexed 寫法）——考場通常依現代語言慣例優先選 0-indexed **`floor((i-1)/2)`**，但仍須確認題目是否給定索引範圍（如 `NB-CS-219` 明確指定 $1\sim 1000$ 則必用 `floor(i/2)`！）。
>
> - **Bottom-up BuildHeap 時間複雜度推導**（高度為邊數 $h = \lfloor \log_2 n \rfloor$ 之滿二元樹 $n = 2^{h+1} - 1$）：
>   離底層高 $k$（$k = 1..h$）的節點最多有 $2^{h-k}$ 個，每個最多下沉 $k$ 條邊（每次最多 2 次鍵值比較）：
>   $$\text{Max Total Edges} = \sum_{k=1}^{h} k \cdot 2^{h-k} = 2^h \sum_{k=1}^{h} \frac{k}{2^k} < 2^h \cdot 2 = 2^{h+1} \implies \text{精確值} = n - h - 1 = \mathbf{O(n)}$$
>   （驗算：$h=2, n=7 \implies 7-2-1=4$；$h=3, n=15 \implies 15-3-1=11$；$h=4, n=31 \implies 31-4-1=26$。）
> - **對比**：逐個 Top-down Insert 建立 Heap 的最差時間為 $\sum_{i=1}^n \log i = \mathbf{O(n \log n)}$（因為葉層那 $n/2$ 個點都要走最多 $\log n$ 層上去！）。

#### 💡 重要觀念提醒
> - **Heap vs BST 必考對比**：
>   | 比較項目 | Binary Heap | BST（平衡時） |
>   | :--- | :--- | :--- |
>   | 找最大（Max-Heap）/ 最小（Min-Heap） | **$O(1)$** | $O(\log n)$ |
>   | 在 Max-Heap 中找**最小值** | **$O(n)$**（必在葉層掃描！） | $O(\log n)$ |
>   | 任意鍵值 Search | **$O(n)$** | $O(\log n)$ |
>   | Insert / Delete Root | $O(\log n)$ | $O(\log n)$ |
>   | Bottom-up Build | **$O(n)$** | $O(n \log n)$ |
>   | 儲存方式 | 陣列（無指標浪費、Cache 友善） | 指標鏈結 |
> - **Ternary Heap（3-ary Heap）進階特性**：樹高壓縮至 $\Theta(\log_3 n)$，故 `Insert` (Sift-up) 比較次數比二元堆積少；但 `Extract-Max` (Sift-down) 每層須比 **3** 個子節點（多出比較成本），總比較次數仍為 $O(\log n)$。
> - 🔗 **關聯**：Chapter 6 — Heap Sort（全程 $O(n\log n)$、In-place、**Unstable**）；[第 8 節](#sec-8) Dijkstra 與 Prim 使用 Min-Heap 優化至 $O((|V|+|E|)\log |V|)$。

#### 📊 範例
> **題目（1-indexed Bottom-up BuildMaxHeap）**：給定未排序陣列（1-indexed，長度 `n = 10`）：`A[1..10] = [4, 1, 3, 2, 16, 9, 10, 14, 8, 7]`。請逐步追蹤 Floyd Bottom-up 建構 Max-Heap 的每一次交換，並寫出最終陣列。
>
> **逐步解題**：
> 最後一個非葉節點為 $i = \lfloor 10/2 \rfloor = 5$，由 `i = 5` 倒退至 `1` 執行 Sift-down：
> 1. `i = 5`（值 `16`，左子 `A[10]=7`）：`16 > 7`，不交換。
> 2. `i = 4`（值 `2`，左 `A[8]=14`，右 `A[9]=8`）：與較大子 `14` 交換 → `A[4]=14, A[8]=2`（Swap 1）。
> 3. `i = 3`（值 `3`，左 `A[6]=9`，右 `A[7]=10`）：與較大子 `10` 交換 → `A[3]=10, A[7]=3`（Swap 2）。
> 4. `i = 2`（值 `1`，左 `A[4]=14`，右 `A[5]=16`）：與 `16` 交換 → `A[2]=16, A[5]=1`（Swap 3）；續查 `i=5`（值 `1`，左 `A[10]=7`），與 `7` 交換 → `A[5]=7, A[10]=1`（Swap 4）。
> 5. `i = 1`（值 `4`，左 `A[2]=16`，右 `A[3]=10`）：與 `16` 交換 → `A[1]=16, A[2]=4`（Swap 5）；續查 `i=2`（值 `4`，左 `A[4]=14`，右 `A[5]=7`），與 `14` 交換 → `A[2]=14, A[4]=4`（Swap 6）；續查 `i=4`（值 `4`，左 `A[8]=2`，右 `A[9]=8`），與 `8` 交換 → `A[4]=8, A[9]=4`（Swap 7）。
>
> **最終答案**：Max-Heap `A[1..10] = [16, 14, 10, 8, 7, 9, 3, 2, 4, 1]`（共 7 次交換；逐一驗算每個父節點皆大於等於其子節點！）。

<a id="q-sec-7"></a>
#### ✏️ 練習題

**Q18.** 有一棵 **Ternary Max-Heap（三元最大堆積）** 以陣列緊密儲存，且已知 `ternary heap` 在資料結構分類上屬於 Priority Queue（113 Q5）。若分別考慮 **0-indexed** 與 **1-indexed** 兩種陣列表示法，求索引 `i = 14` 的節點之「父節點索引」與「三個子節點索引」為何？ `[Medium]`
(A) 0-indexed：父 `4`、子 `[43, 44, 45]`；1-indexed：父 `5`、子 `[41, 42, 43]`
(B) 0-indexed：父 `4`、子 `[42, 43, 44]`；1-indexed：父 `4`、子 `[42, 43, 44]`
(C) 0-indexed：父 `6`、子 `[29, 30, 31]`；1-indexed：父 `7`、子 `[28, 29, 30]`
(D) 0-indexed：父 `5`、子 `[43, 44, 45]`；1-indexed：父 `5`、子 `[42, 43, 44]`
(E) 0-indexed：父 `4`、子 `[43, 44, 45]`；1-indexed：父 `4`、子 `[41, 42, 43]`

**Q19.** 有一 **0-indexed Max-Heap** 陣列初始為 `[50, 35, 42, 20, 30, 15, 38]`。依序執行 `push(52)` → `pop()`（Extract-Max）→ `pop()`（Extract-Max）後，陣列內容為何？ `[Medium]`
(A) `[42, 35, 38, 20, 30, 15]`
(B) `[42, 38, 35, 20, 30, 15]`
(C) `[42, 35, 30, 20, 38, 15]`
(D) `[42, 35, 15, 20, 30, 38]`
(E) `[38, 35, 42, 20, 30, 15]`

**Q20.** 對 1-indexed 陣列 `A[1..11] = [5, 12, 8, 20, 17, 25, 30, 3, 9, 15, 22]` 執行 **Floyd Bottom-up BuildMaxHeap**。請問最終陣列內容、總交換次數（swaps）、總鍵值比較次數（child-vs-parent/best key comparisons）及一般 $n$ 個節點下 Bottom-up 建堆的漸近時間複雜度各為何？ `[Hard]`
(A) `[30, 22, 25, 20, 17, 5, 8, 3, 9, 15, 12]`、`6` 次交換、`14` 次比較、$O(n)$
(B) `[30, 22, 25, 20, 17, 5, 8, 3, 9, 15, 12]`、`5` 次交換、`12` 次比較、$O(n \log n)$
(C) `[30, 22, 25, 20, 15, 5, 8, 3, 9, 17, 12]`、`6` 次交換、`14` 次比較、$O(n)$
(D) `[30, 25, 22, 20, 17, 5, 8, 3, 9, 15, 12]`、`7` 次交換、`16` 次比較、$O(n)$
(E) `[30, 22, 25, 20, 17, 5, 8, 3, 9, 15, 12]`、`6` 次交換、`14` 次比較、$O(n \log n)$

👉 [查看本節練習題答案與詳細解析](#ans-sec-7)

---

<a id="sec-8"></a>
### 8. 圖形基礎表示與走訪 (Graphs, Representations & DFS/BFS)

#### 📌 核心概念
> **圖（Graph）** $G = (V, E)$ 由非空**頂點集（Vertices, $V$）**與**邊集（Edges/Arcs, $E$）**組成（106 Q21）。
> - **無向圖（Undirected Graph）**：邊無方向箭頭，$(u, v) = (v, u)$，相鄰矩陣沿主對角線**對稱**（`NB-CS-222`）。
> - **有向圖（Directed Graph / Digraph）**：邊具方向箭頭，$\langle u, v \rangle \neq \langle v, u \rangle$（106 Q21），相鄰矩陣**不一定對稱**（`NB-CS-223`）。
> - **連通性（Connectivity）與特殊子圖**（`NB-CS-CON-168`）：
>   - **連通無向圖（Connected）**：任兩點間皆有路徑可達。
>   - **樹（Tree）的圖論等價定義（台聯考點！）**：「**連通且無環（Connected & Acyclic）**」的無向圖（等價於：連通且 $|E| = |V| - 1$，或無環且 $|E| = |V| - 1$）。
>   - **強連通元件（Strongly Connected Component, SCC）**：有向圖中任兩點皆可**雙向互相到達**之極大子圖（孤立單點亦自成一個 SCC）。
> - **圖形走訪（Graph Traversal）**（`NB-CS-CON-170`）：
>   - **DFS（Depth-First Search）**：利用 **Stack / 遞迴**往深處衝到底再回溯。
>   - **BFS（Breadth-First Search）**：利用 **Queue** 由起點依距離逐層向外擴展（107 Q27 錯項：BFS 最適合的資料結構寫成 tree，錯！應為 **Queue**）。
>   - **關鍵性質**：因鄰接點拜訪順序可任意選取，**同一張圖的 DFS 與 BFS 順序皆不唯一**！

#### 📐 關鍵公式 / 定理
> 設 $|V| = N$，$|E| = M$（簡單圖無自環、無多重邊）：
> - **完全圖（Complete Graph, $K_N$）邊數上限**：
>   - 無向完全圖 $K_N$：$|E| = \dfrac{N(N-1)}{2}$｜有向完全圖：$|E| = N(N-1)$
> - **握手定理（Handshaking Lemma）**（`NB-CS-CON-169`）：
>   - 無向圖：$\displaystyle \sum_{v \in V} \deg(v) = 2|E| \implies$ 奇度頂點個數必為偶數！
>   - 有向圖：$\displaystyle \sum_{v \in V} \text{indeg}(v) = \sum_{v \in V} \text{outdeg}(v) = |E|$。
> - **相鄰矩陣（Adjacency Matrix）vs 相鄰串列（Adjacency List）複雜度對比**：
>   | 操作 | 相鄰矩陣（$N \times N$） | 相鄰串列 |
>   | :--- | :---: | :---: |
>   | **空間複雜度** | $\Theta(N^2)$（稠密圖佳） | $\Theta(N + M)$（稀疏圖佳） |
>   | **判斷 $(u, v) \in E$** | **$O(1)$** | $O(\deg(u))$ |
>   | **求某點分支度（無/有向）** | $O(N)$（有向須掃第 $i$ 列＋第 $i$ 行，共 $2N$） | 無向 $O(\deg(u))$；有向 indeg 需 $O(N+M)$ |
>   | **計算總邊數** | $O(N^2)$ | $O(N + M)$ |
>   | **完整 DFS / BFS 走訪** | $\Theta(N^2)$ | $\Theta(N + M)$ |

#### 💡 重要觀念提醒
> - **原筆記三大勘誤必防**：
>   - **`NB-CS-ERR-126`**：原筆記居然把「有向圖」與「無向圖」的標題與定義**完全寫反**！牢記：Directed = 有箭頭 $\langle u,v\rangle \neq \langle v,u\rangle$；Undirected = 無箭頭 $(u,v) = (v,u)$。
>   - **`NB-CS-ERR-127`**：握手定理 $\frac{\sum \deg(v)}{2}$ 等於**邊數 $|E|$**，不是「degree」！
>   - **`NB-CS-ERR-128`**：DFS 走訪順序不可任意跳到不相鄰節點（原筆記 `ABCEFDF` 犯了 `B` 與 `C` 不相鄰、重複 `F`、漏 `G` 三錯！）；英文拼寫注意是 **`Breadth-First Search (BFS)`**，勿拼成 `Breath` / `BSF`。
> - **BFS 序列合法性隱藏大陷阱（FIFO 父母順序約束）**：
>   不只是「距離遞增（層序正確）」就夠！若頂點 `X` 在佇列中排在 `Y` 前面，則 `X` 首次發現的新鄰居**一定先入列**，因此必須排在 `Y` 首次發現的新鄰居前面！
> - **無向圖簡單度序列（Graphical Sequence）快速檢查**：除了「總和為偶數」與「最大度 $\le N-1$」，還必須滿足 **Havel-Hakimi 定理**（例如 6 頂點度序列 `[5, 5, 5, 3, 2, 0]` 總和 20 為偶且最大 $\le 5$，但度為 5 的點必須連向其他**全部 5 個點**，與存在度為 `0` 的孤立點直接矛盾！）。
> - 🔗 **關聯**：Chapter 6 — 進階圖論演算法：Kruskal/Prim（MST）、Dijkstra/Bellman-Ford/Floyd-Warshall（最短路徑）。

#### 📊 範例
> **題目（無向圖 DFS / BFS 合法性判定）**：無向圖 $G$ 頂點 $\{A,B,C,D,E,F,G\}$，邊集 $\{AB, AC, BD, BE, CF, EG, FG\}$。由 `A` 出發，判斷下列序列是否合法：(1) DFS: `ABEGFCD`；(2) BFS: `ABCDEGF`；(3) BFS: `ABCDEFG`。
>
> **逐步解題**：
> 1. **DFS: `ABEGFCD`**：
>    - `A → B → E → G → F → C`（每步皆相鄰且未訪）；到 `C` 無未訪鄰居，依 Stack 回溯：`C → F → G → E → B`，`B` 尚有未訪鄰居 `D` → 訪問 `D`。**✅ 合法！**
> 2. **BFS: `ABCDEGF`**：
>    - 計算距 `A` 最短距離：`dist(A)=0`, `dist(B)=dist(C)=1`, `dist(D)=dist(E)=dist(F)=2`, `dist(G)=3`。
>    - 序列中 `G`（距離 3）竟然排在 `F`（距離 2）之前，違反逐層擴展原則！**❌ 不合法！**
> 3. **BFS: `ABCDEFG`**：
>    - `A` 出列 → 入列 `B, C`；`B` 出列 → 入列 `D, E`；`C` 出列 → 入列 `F`；`D` 出列（無未訪）；`E` 出列 → 入列 `G`；其餘出列。完全符合 FIFO Queue！**✅ 合法！**

<a id="q-sec-8"></a>
#### ✏️ 練習題

**Q21.** 下列關於圖形理論與表示法的敘述，何者**正確**？ `[Medium]`
(A) 9 個頂點的無向完全圖 $K_9$ 有 `72` 條邊，有向完全圖有 `36` 條邊
(B) 存在一個含 6 個頂點的簡單無向圖（無自環、無多重邊），其各頂點分支度序列為 `[5, 5, 5, 3, 2, 0]`，因為總和 `20` 為偶數且最大度 `<= 5`
(C) 有向圖若以相鄰矩陣（$N \times N$）儲存，求某單一頂點 $v_i$ 的總分支度（`indeg + outdeg`）只需掃描第 $i$ 列，時間為 $O(N)$；在稀疏圖中相鄰矩陣比相鄰串列更省空間
(D) 若無向圖 $G$ 是連通且沒有迴圈（Connected & Acyclic），則 $G$ 必為 Tree（$|E| = |V| - 1$）；在有向圖中，孤立的單一頂點也自成一個 SCC
(E) 握手定理說明無向圖中所有頂點分支度總和的一半等於圖的總分支度（degree）

**Q22.** 已知無向圖 $G$ 含 8 個頂點 $\{A,B,C,D,E,F,G,H\}$ 與邊集 $\{AB, AC, BD, BE, CF, DG, EF, FH\}$。由頂點 `A` 出發，下列哪一組對 **DFS** 與 **BFS** 合法序列的判斷**完全正確**？ `[Hard]`
- DFS 候選：(1) `ABDGEFHC`、(2) `ABCEFDGH`、(3) `ABEFHCDG`
- BFS 候選：(4) `ABCDEFGH`、(5) `ACBDEGFH`、(6) `ACBFDEGH`、(7) `ACBFDEHG`
(A) DFS 合法：(1), (3)；BFS 合法：(4), (7)
(B) DFS 合法：(1), (2), (3)；BFS 合法：(4), (6), (7)
(C) DFS 合法：(1), (3)；BFS 合法：(4), (5), (7)
(D) DFS 合法：(1)；BFS 合法：(4), (6)
(E) DFS 合法：(2), (3)；BFS 合法：(4), (5)

👉 [查看本節練習題答案與詳細解析](#ans-sec-8)

---

<a id="sec-9"></a>
### 9. 雜湊法與碰撞解決 (Hashing & Collision Resolution)

#### 📌 核心概念
> **雜湊法（Hashing）** 透過 **雜湊函數（Hash Function, $h(k)$）** 將鍵值 $k$ 直接映射到雜湊表（Hash Table）的 **Home Address（主位址）**，目標是在理想情況達成 **$O(1)$** 的搜尋/插入/刪除（`NB-CS-CON-173`）。
>
> **關鍵術語（105 Q24 逐字來自 Forouzan 課本！）**：
> - **Bucket（桶）** 與 **Slot（槽）**：表由 $m$ 個 Bucket（編號 `0 ~ m-1`）組成，每個 Bucket 可容納 $s$ 個 Slot（單槽表 $s = 1$）。
> - **Prime Area（主區域）**：存放所有 **Home Addresses** 的檔案/表空間區域（105 Q24 (5) 正確！）。
> - **Synonyms（同義詞）**：映射至**相同 Home Address** 的**鍵值集合**（如 `h(12) = h(19) = 5`，則 `{12, 19}` 為 synonyms）。
> - **Collision（碰撞）**：`x != y` 但 `h(x) = h(y)`（插入時算出來的 home address 已被佔用 → **105 Q24 (1) 刻意偷換成 "synonym"，錯！**）。
> - **Overflow（溢位）**：發生 Collision **且該 Bucket 所有 Slot 都滿了**，必須啟動碰撞/溢位解決機制。
> - **黃金邏輯關係**（`NB-CS-CON-174`）：**有 Overflow $\implies$ 必有 Collision**；但 **有 Collision $\not\Rightarrow$ 必有 Overflow**（當每個 Bucket 有 $s > 1$ 個 Slot 時，碰撞未必溢位！）。
> - **取模除數原則**：使用 Division-Remainder（$h(k) = k \bmod m$）時，$m$ 應取**質數（Prime）**（且遠離 2 的冪次），避免因鍵值模式規律造成大量碰撞（105 Q24 (2)(3) 說 modulo division「無碰撞」，錯！抽出指定位數是 **Digit Extraction**，非 modulo division！）。
>
> **四大碰撞解決機制**：
> 1. **Linear Probing（線性探測，Open Addressing）**（115 Q9）：遇碰撞依序試 $(h(k) + i) \bmod m$（$i = 0,1,2,\dots$）。缺點：產生嚴重的 **Primary Clustering（主群聚）**——連續佔滿的區塊越滾越大，拉長後續搜尋。
> 2. **Quadratic Probing（二次方探測，Open Addressing）**：步長改為平方數（常見兩種題意慣例：① 只加 $(h(k) + i^2) \bmod m$；② 先上後下/正負交替 $(h(k) \pm i^2) \bmod m$，如 Notability 筆記慣例先 $-i^2$ 再 $+i^2$）。可消除 Primary Clustering，但同 Home Address 的鍵值仍走相同探測序列，形成 **Secondary Clustering（次群聚）**。且若 $m$ 非質數或負載因子 $\alpha > 0.5$，可能明明有空位卻找不到！
> 3. **Double Hashing（雙重雜湊，Open Addressing）**（`NB-CS-CON-176`）：使用第二雜湊函數 $h_2(k)$ 決定**每鍵專屬步長**，探測序列為 $(h_1(k) + i \cdot h_2(k)) \bmod m$（要求 $h_2(k) \neq 0$ 且 $\gcd(h_2(k), m) = 1$，通常選 $h_2(k) = q - (k \bmod q)$，$q < m$ 為質數）。可同時消除 Primary 與 Secondary Clustering！
> 4. **Separate Chaining（分離鏈結法）**：每個 Bucket 掛一條 **Linked List** 存放同義詞。可容納 $\alpha > 1$、無群聚效應、刪除簡單；缺點是需要額外指標空間與快取局部性較差。

#### 📐 關鍵公式 / 定理
> 定義 **負載因子（Load Factor）** $\alpha = \dfrac{n}{m}$（$n$ = 已存元素數，$m$ = 總槽數 / Bucket 數；多槽表為 $\alpha = \dfrac{n}{m \cdot s}$）。
>
> - **平均期望探測次數（均勻雜湊假設，Open Addressing 要求 $\alpha < 1$）**：
>   | 方法 | 成功搜尋（Successful） | 失敗搜尋（Unsuccessful） |
>   | :--- | :---: | :---: |
>   | **Separate Chaining** | $1 + \dfrac{\alpha}{2}$ | $\alpha$（或含空頭指標判定 $1 + \alpha$，視教材） |
>   | **Linear Probing** | $\dfrac{1}{2}\!\left(1 + \dfrac{1}{1-\alpha}\right)$ | $\dfrac{1}{2}\!\left(1 + \dfrac{1}{(1-\alpha)^2}\right)$ |
>   | **Double Hashing（理想均勻）** | $\dfrac{1}{\alpha}\ln\!\dfrac{1}{1-\alpha}$ | $\dfrac{1}{1-\alpha}$ |
>
> - **Open Addressing 刪除陷阱（Tombstone / Lazy Deletion）**：刪除時**不可直接標記為 Empty**，否則後續搜尋同一探測鏈後方的鍵值會提前停止並誤判「找不到」！必須標記為 **Deleted（墓碑標記）**：搜尋時穿透繼續往後找，插入時則可重複利用該格。

#### 💡 重要觀念提醒
> - **115 Q9 快速複核**（`m=7, h(k)=k mod 7`, Linear Probing, 插入 `12, 19, 28, 33, 26`）：
>   - `12`: `12%7 = 5` → 放 **`5`**
>   - `19`: `19%7 = 5`（滿）→ 試 **`6`**（空）→ 放 **`6`**
>   - `28`: `28%7 = 0` → 放 **`0`**
>   - `33`: `33%7 = 5 → 6 → 0 → 1`（空）→ 放 **`1`**
>   - `26`: `26%7 = 5 → 6 → 0 → 1 → 2`（空）→ 放 **`2` (B)**！
> - **原筆記勘誤 `NB-CS-ERR-155`**：線性探測遇到表尾必須 **wrap-around（折返經過 `0`！）**——原筆記在 `32 mod 11 = 10` 的文字箭頭寫 `10 -> 1 -> 2`，漏寫已被 `22` 佔用的 Bucket `0`（正確：`10 -> 0 -> 1 -> 2`）。
> - **Quadratic Probing 審題必看**：題目給 `(h(k) + i^2) mod m` 還是 `(h(k) - i^2)` 先於 `+i^2`？**兩種結果截然不同！**（且如 `(h(k) - i^2) mod m` 若為負數，記得加 $m$ 轉為 $0 \sim m-1$）。
> - **Double Hashing 雙層取模陷阱**：`NB-CS-236` 裡 $h_2(k) = 13 - (k \bmod 13)$，內層是 **`mod 13`** 而外層位移折返才是 **`mod 17`**，萬勿搞混！
> - 🔗 **關聯**：[第 2 節](#sec-2) Chaining 使用 Linked List；Chapter 8 — 密碼學雜湊（Cryptographic Hash, SHA-256，具抗碰撞性要求，**不可**與資料結構 Hash Table 混為一談！）。

#### 📊 範例
> **題目（三法大對決）**：Hash Table 大小 `m = 11`（索引 `0..10`），$h_1(k) = k \bmod 11$，依序插入 `18, 29, 7, 40, 15, 26`。分別求：
> (1) Linear Probing；(2) Quadratic Probing（只加 $+i^2 \bmod 11$）；(3) Double Hashing（$h_2(k) = 7 - (k \bmod 7)$）的最終存放位置。
>
> **逐步解題**：
> 先算 Home Address：`18%11=7, 29%11=7, 7%11=7, 40%11=7, 15%11=4, 26%11=4`。
> 1. **Linear Probing**：`18→7`；`29: 7→8`；`7: 7→8→9`；`40: 7→8→9→10`；`15→4`；`26: 4→5`。
>    結果：`4:15, 5:26, 7:18, 8:29, 9:7, 10:40`。
> 2. **Quadratic Probing（$+i^2 \bmod 11$）**：
>    - `18→7`；`29: 7, (7+1)%11=8`；`7: 7, 8(滿), (7+4)%11=0`；
>    - `40: 7, 8(滿), 0(滿), (7+9)%11=5`；`15→4`；
>    - `26: 4, (4+1)%11=5(滿), (4+4)%11=8(滿), (4+9)%11=2`。
>    結果：`0:7, 2:26, 4:15, 5:40, 7:18, 8:29`。
> 3. **Double Hashing（$h_2(k)=7-(k\bmod 7)$）**：
>    - `18→7`
>    - `29`：`h2=7-(29%7)=7-1=6` → `(7+6)%11=2`
>    - `7`：`h2=7-0=7` → `(7+7)%11=3`
>    - `40`：`h2=7-5=2` → `(7+2)%11=9`
>    - `15→4`
>    - `26`：`h2=7-5=2` → `(4+2)%11=6`。
>    結果：`2:29, 3:7, 4:15, 6:26, 7:18, 9:40`（**除了 Home 以外零二次碰撞！**）。

<a id="q-sec-9"></a>
#### ✏️ 練習題

**Q23.** 有一大小為 `11`（索引 `0..10`）的雜湊表，使用 $h(k) = k \bmod 11$ 與 **Linear Probing**。由空表依序插入 `21, 32, 10, 43, 22, 54, 1`。請問 `54` 與 `1` 最終各自存放於哪個索引？以及插入這 7 個鍵值的**總探測次數（Total Probes，無碰撞計 1 次）**為何？ `[Medium]`
(A) `54` 在 `4`、`1` 在 `5`；總探測次數 `25`
(B) `54` 在 `4`、`1` 在 `5`；總探測次數 `20`
(C) `54` 在 `3`、`1` 在 `4`；總探測次數 `22`
(D) `54` 在 `5`、`1` 在 `6`；總探測次數 `26`
(E) `54` 在 `4`、`1` 在 `1`；總探測次數 `19`

**Q24.** 有一大小為 `13`（索引 `0..12`）的雜湊表，第一雜湊函數為 $h_1(k) = k \bmod 13$。比較下列三種探測規則：
- (I) **Quadratic Probing（$+i^2 \bmod 13$）**，依序插入 `15, 28, 41, 54, 67`；
- (II) **Quadratic Probing（先 $-i^2$ 再 $+i^2 \pmod{13}$）**，依序插入 `15, 28, 41, 54, 67`；
- (III) **Double Hashing（$h_2(k) = 7 - (k \bmod 7)$）**，依序插入 `15, 28, 41, 54, 67, 22`。
請問 `(I) 中 67`、`(II) 中 67`、`(III) 中 22` 最終所在索引與 `(III) 中 22` 的探測路徑為何？ `[Hard]`
(A) `5`、`6`、`8`；路徑 `9 -> 2 -> 8`
(B) `5`、`5`、`8`；路徑 `9 -> 2 -> 8`
(C) `6`、`5`、`2`；路徑 `9 -> 2`
(D) `5`、`6`、`1`；路徑 `9 -> 1`
(E) `11`、`6`、`8`；路徑 `9 -> 6 -> 8`

**Q25.** 下列關於雜湊表理論、術語與期望效能的敘述，何者**正確**？ `[Hard]`
(A) 當雜湊表每個 Bucket 有 3 個 Slot 時，只要發生 Collision 就必然發生 Overflow
(B) 雜湊函數為一鍵值算出已佔用的位址稱為 Synonym；使用 Modulo Division（取餘數法）可完全避免 Collision；Prime Area 用來存放溢位鏈結串列
(C) 當負載因子 $\alpha = 0.75$ 時，理想上 **Linear Probing** 的失敗搜尋平均探測數為 `8.5` 次、成功搜尋為 `2.5` 次；而 **Separate Chaining** 的成功搜尋為 `1.375` 次、失敗搜尋約 `0.75` 次
(D) 在 Open Addressing 雜湊表中刪除鍵值時，直接將該槽標記為 Empty 不會影響後續其他鍵值的搜尋正確性
(E) 使用 Quadratic Probing 即使負載因子 $\alpha = 0.9$ 且表長為合數，也保證只要表內仍有空槽就一定能插入成功

👉 [查看本節練習題答案與詳細解析](#ans-sec-9)

---

<a id="sec-10"></a>
### 10. 進階樹：AVL Tree、Huffman Tree 與 B-Tree (Advanced Trees)

#### 📌 核心概念
> **1. AVL Tree（高度平衡二元搜尋樹）**（`NB-CS-CON-177`）：
> 滿足 BST 性質，且**每個節點**的平衡因子（Balance Factor）$|BF| = |H_L - H_R| \le 1$（定義 $BF = H_L - H_R$，高度以節點計，空樹高 0）。一旦插入/刪除使某祖先節點 $|BF| = 2$，對**離新節點最近的那個失衡祖先**依「新節點落入方向」執行對應旋轉（**中向上、小→左、大→右**）：
> - **LL（左左，失衡點 $BF=+2$，左子 $BF\ge 0$）**：單次**右旋（Right Rotate）**。
> - **RR（右右，失衡點 $BF=-2$，右子 $BF\le 0$）**：單次**左旋（Left Rotate）**。
> - **LR（左右，失衡點 $BF=+2$，左子 $BF=-1$）**：先對左子**左旋**，再對失衡點**右旋**。
> - **RL（右左，失衡點 $BF=-2$，右子 $BF=+1$）**：先對右子**右旋**，再對失衡點**左旋**。
> - 旋轉時別忘了**內側子樹過繼**（例如右旋 `y` 讓 `x` 升上來時，`x` 原本的右子樹 $T_2$ 必須掛回 `y` 的左子樹，以維持 BST 大小序！）。
>
> **2. Huffman Tree 與 MWEPL（最小加權外部路徑長度）**（`NB-CS-CON-178`、107 Q26）：
> 採 **Greedy（貪婪）演算法**：反覆從集合取出**頻率最小的兩個節點**合併為一新節點（權重為兩者之和），**並把新節點放回集合重新排序**，直到只剩 1 個根節點。左邊標 `0`、右邊標 `1` 可得最佳**前綴無歧義碼（Prefix-free Code）**——**頻率越高碼長越短**。左右子樹交換會改變 `0/1` 字串，但**不影響 MWEPL 總位元數**（若遇平手頻率，不同打破平手方式可能微調個別碼長，但 MWEPL 唯一最小！）。
>
> **3. $m$-way B-Tree（多路平衡搜尋樹）**（`NB-CS-CON-179`）：
> 專為**磁碟/資料庫索引（減少 Disk I/O 次數）**設計的多路平衡樹。依 **Knuth 定義（Order $m$ = 最多子指標數，Notability 筆記與台灣考題標準）**，令 $t = \lceil m/2 \rceil$：
> - **Root**：若非葉節點，至少有 `2` 個子節點（`1 ~ m-1` 個 keys）。
> - **非 Root 之內部節點**：子節點數介於 $\lceil m/2 \rceil \sim m$（key 數介於 **$\lceil m/2 \rceil - 1 \sim m - 1$**）。
> - **所有葉節點（Leaf）必須在完全相同的層級（Same Level）**。
> - **插入溢位分裂（Split）**：葉節點達 $m$ 個 key 時（上限為 $m-1$），將**中位數 key 上推給父節點**，左右兩半裂為兩個節點（若根也分裂則樹高 $+1$，**B-Tree 由底向上生長！**）。

#### 📐 關鍵公式 / 定理
> - **AVL 樹高上限**：$N$ 個節點的 AVL 樹高度保證 $H = O(\log n)$（精確上界 $< 1.44 \log_2(N+2) - 0.328$；高 $h$ 的最少節點數遵循費氏關係 $N_h = N_{h-1} + N_{h-2} + 1$，$N_1=1, N_2=2, N_3=4, N_4=7, N_5=12$）。
> - **Huffman 最小加權外部路徑長度（MWEPL）**：
>   $$\text{MWEPL} = \sum_{i} w_i \cdot \ell_i = \sum_{\text{所有合併產生之內部節點}} w_{\text{internal}}$$
>   （**雙重驗算神器**：所有非葉合併權重總和，必嚴格等於 $\sum (\text{字元頻率} \times \text{編碼長度})$！）
> - **$m$-way B-Tree 高度 $h$（Root 為 Level 1，含 $N$ 個 keys，令 $t = \lceil m/2 \rceil$）**：
>   $$2\,t^{h-1} - 1 \le N \le m^h - 1$$
>   $$\implies \log_m(N + 1) \le h \le 1 + \log_t\!\left(\frac{N + 1}{2}\right)$$
>   （**注意 CLRS 差異**：CLRS 用 *minimum degree* $t$ 定義，每非根節點含 $t-1 \sim 2t-1$ 個 keys，對應偶數階 Knuth order $m = 2t$，例如 $t=2 \leftrightarrow m=4$ 的 **2-3-4 Tree**。）

#### 💡 重要觀念提醒
> - **107 Q26 Huffman 快速複核**（`A:20, B:8, C:9, D:2, E:14`）：
>   - 合併 1：`D(2) + B(8) = 10`
>   - 合併 2：`C(9) + 10 = 19`
>   - 合併 3：`E(14) + 19 = 33`
>   - 合併 4：`A(20) + 33 = 53`
>   - 編碼長度：`A: 1 bit, E: 2 bits, C: 3 bits, B: 4 bits, D: 4 bits`（MWEPL $= 10+19+33+53 = \mathbf{115}$）。
>   - （對照原 107 Q26 選項：`A:1, D:4, E:2` 正確，`B:3` 與 `C:2` 錯！）
> - **AVL 旋轉失衡節點定位錯誤**：`NB-CS-237` 插入後可能影響多個祖先，**只能調整離新節點「最近」的那一個失衡點**，且每次插入**最多只需 1 次單旋或 1 次雙旋**即可恢復整棵樹平衡！
> - **Huffman 常見錯誤**：合併出新權重後忘記丟回候選池重新比較最小兩數（例如 `NB-CS-241` 中 `5+6=11` 後，下一輪最小兩者是 **`6` 與 `7`**，不是 `11` 與 `6`！）。
> - **B-Tree vs B+-Tree（資料庫考點連結）**：B-Tree 每個內部節點與葉節點都存實際 record 指標；B+-Tree 內部節點**只存索引 key**（分支度更高、樹更矮），**所有資料集中在葉層並以 Linked List 串接**（範圍查詢 Range Query 極快！）。
> - 🔗 **關聯**：Chapter 6 — 資訊壓縮與 Prefix-free Code（Lossless Compression）；Chapter 8 — 資料庫索引（DB Indexing: B-Tree / B+-Tree）。

#### 📊 範例
> **題目（AVL 連續插入命中四大旋轉）**：依序將 `40, 20, 10, 25, 30, 22, 50` 插入一棵空的 AVL Tree。逐步記錄每次失衡類型、旋轉點與最終 Preorder 走訪結果。
>
> **逐步解題**：
> 1. `ins 40, 20, 10`：節點 `40` 出現 **LL 失衡**（`40→20→10`）→ 右旋成 `20(10, 40)`。
> 2. `ins 25`：`20(10, 40(25, -))`，全樹平衡。
> 3. `ins 30`（於 `25` 右）：節點 `40` 出現 **LR 失衡**（`40→25→30`）→ LR 雙旋成 `30(25, 40)`，整樹為 `20(10, 30(25, 40))`。
> 4. `ins 22`（於 `25` 左）：根 `20` 之 $H_L=1, H_R=3$（**RL 失衡**，`20→30→25`）→ 先右旋 `30` 成 `25(22, 30(-, 40))`，再左旋 `20` 成 **`25(20(10, 22), 30(-, 40))`**。
> 5. `ins 50`（於 `40` 右）：節點 `30` 出現 **RR 失衡**（`30→40→50`）→ 左旋成 `40(30, 50)`。
>
> **最終答案**：最終樹為 `25(20(10, 22), 40(30, 50))`，Preorder = **`[25, 20, 10, 22, 40, 30, 50]`**，Inorder = `[10, 20, 22, 25, 30, 40, 50]`。

<a id="q-sec-10"></a>
#### ✏️ 練習題

**Q26.** 依序將 `40, 20, 10, 25, 30, 60, 50, 70, 80` 插入一棵空的 AVL Tree。請問總共觸發了哪幾次旋轉（按發生順序）？最終 AVL Tree 的 **Preorder** 走訪結果為何？ `[Hard]`
(A) `LL → LR → RR → RL → RR`；Preorder: `30, 20, 10, 25, 50, 40, 70, 60, 80`
(B) `LL → LR → RL → RR`；Preorder: `30, 20, 10, 25, 50, 40, 60, 70, 80`
(C) `LL → LR → RR → RL → RR`；Preorder: `40, 30, 20, 10, 25, 50, 70, 60, 80`
(D) `LL → LR → RR → RR → RL`；Preorder: `30, 20, 10, 25, 50, 40, 70, 60, 80`
(E) `LL → LL → RR → RL → RR`；Preorder: `30, 20, 10, 25, 50, 40, 70, 60, 80`

**Q27.** 某文件含 7 種字元，出現頻率分別為 `A:6, B:14, C:2, D:25, E:9, F:4, G:18`（共 `78` 字元）。建立 Huffman Tree 後，請問該編碼的 **MWEPL（總位元數）**、相較於定長編碼（Fixed-length 3-bit）省下的位元數，以及字元 `A` 與 `C` 的編碼長度各為何？ `[Medium]`
(A) MWEPL `195` bits、省下 `39` bits、`A: 4` bits、`C: 5` bits
(B) MWEPL `195` bits、省下 `39` bits、`A: 3` bits、`C: 4` bits
(C) MWEPL `201` bits、省下 `33` bits、`A: 4` bits、`C: 5` bits
(D) MWEPL `189` bits、省下 `45` bits、`A: 4` bits、`C: 5` bits
(E) MWEPL `195` bits、省下 `117` bits、`A: 3` bits、`C: 5` bits

**Q28.** 考慮 Knuth 定義之 $m$-way B-Tree（Root 為 Level 1）：
(1) 一棵儲存 `N = 1000` 個鍵值的 **5-way B-Tree**（$m = 5$），其**合法樹高 $h$** 的可能值有哪些？
(2) 從空的 **3-way B-Tree**（$m = 3$，每節點最多 `2` 個 key，滿 3 個即取中位數上推分裂）依序插入 `10, 20, 30, 40, 50, 25, 35, 22`，最終 Root 與各層節點為何？
下列選項何者**完全正確**？ `[Hard]`
(A) (1) $h \in \{5, 6\}$；(2) Level 1 `[30]`｜Level 2 `[20]`, `[40]`｜Level 3 `[10]`, `[22, 25]`, `[35]`, `[50]`
(B) (1) $h \in \{4, 5\}$；(2) Level 1 `[30]`｜Level 2 `[20]`, `[40]`｜Level 3 `[10]`, `[22, 25]`, `[35]`, `[50]`
(C) (1) $h \in \{5, 6\}$；(2) Level 1 `[25, 30]`｜Level 2 `[10, 20]`, `[22]`, `[35, 40, 50]`
(D) (1) $h \in \{5, 6, 7\}$；(2) Level 1 `[30]`｜Level 2 `[20]`, `[40]`｜Level 3 `[10]`, `[22, 25]`, `[35]`, `[50]`
(E) (1) $h = 5$ 唯一；(2) Level 1 `[20, 40]`｜Level 2 `[10]`, `[22, 25]`, `[30, 35]`, `[50]`

👉 [查看本節練習題答案與詳細解析](#ans-sec-10)

---

## 📋 本章重點速記表

| # | 觀念 | 一句話定義 | 核心公式 / 結論 |
|:--|:-----|:----------|:----------------|
| 1 | **ADT & Array** | ADT 封裝操作規範不含實作；Array 靜態連續同型態隨機存取 | $A[i,j]$ Row 乘 $n$、Col 乘 $m$；$m=u_1-l_1+1$ |
| 2 | **Linked List** | 動態節點循序存取；插入「先連後斷」；環狀尾指標合併回收 $O(1)$ | `newNode->next = p->next; p->next = newNode;` |
| 3 | **Stack & Catalan** | LIFO 同端操作；DFS/遞迴 Call Stack/運算式求值底層 | $C_n = \frac{1}{n+1}\binom{2n}{n}$；$1,2,5,14,42,132$ |
| 4 | **Queue & CQ** | FIFO 尾進頭出；線性假溢位以環狀佇列 `% n` 解決 | 浪費一格滿：`(rear+1)%n == front`（容量 $n-1$） |
| 5 | **Binary Tree** | 最多 2 子且分左右；Pre/Post + In 唯一還原（Pre+Post 不可） | $n_0 = n_2 + 1$；$n$-ary max $= \frac{n^h-1}{n-1}$ |
| 6 | **BST** | 左小右大，中序必嚴格遞增；雙子刪除取後繼或前驅 | **Successor = 右子樹最小**；**Predecessor = 左子樹最大** |
| 7 | **Heap** | Complete BT 實作 Priority Queue；Floyd 建堆線性時間 | 0-idx 父 $\lfloor(i-1)/2\rfloor$；1-idx 父 $\lfloor i/2\rfloor$；Build $O(n)$ |
| 8 | **Graph** | 無向邊無方向、有向邊有方向；Tree = 連通無環 | $K_N = \frac{N(N-1)}{2}$；$\sum \deg(v) = 2\|E\|$ |
| 9 | **Hashing** | 鍵值映射主位址（Prime Area）；有 Overflow 必有 Collision | $\alpha = n/m$；Linear 易主群聚、Double 消群聚 |
| 10 | **AVL / Huffman / B-Tree** | AVL 平衡旋轉；Huffman 貪婪最優前綴碼；B-Tree 磁碟平衡樹 | $\|BF\|\le 1$；MWEPL $= \sum w_{\text{internal}}$；$2t^{h-1}-1 \le N \le m^h-1$ |

---

## 🃏 考前速查卡片

| 正面 (問題) | 背面 (答案) |
|:-----------|:-----------|
| 115 Q8：在 `p` 與 `p->next` 間插入 `newNode`，為何 `newNode = p->next` 是錯的？ | 它改的是指標變數 `newNode` 本身（弄丟新節點），而非欄位 `newNode->next`！正解：`newNode->next = p->next; p->next = newNode;` |
| 115 Q11：BST 刪除雙子節點，題目寫 `inorder successor` 要選誰？ | **右子樹最小值**（排序後緊接在右邊的數），不是左子樹最大值（Predecessor）！ |
| 114 Q8：Max-Heap 的 0-indexed 與 1-indexed 父節點公式各為何？ | 0-indexed：`floor((i - 1) / 2)`；1-indexed：`floor(i / 2)`。 |
| 113 Q5：`ternary heap` 屬於哪種資料結構（ADT）？ | **Priority Queue**（優先佇列）。 |
| `Sequential list` 是 Random Access 還是 Sequential Access？ | **Random Access**（以連續陣列實作，支援 $O(1)$ 存取）！真正循序存取的是 Linked List。 |
| 二維陣列 `A[l1..u1, l2..u2]` Row-Major 乘 $m$ 還是 $n$？ | 乘**行數 $n = u_2 - l_2 + 1$**；Column-Major 才乘**列數 $m = u_1 - l_1 + 1$**。 |
| 哪些走訪配對能唯一還原一般二元樹？哪一組例外可還原？ | `Pre+In` 與 `Post+In` 可；`Pre+Post` 不可（除非額外限定 Full/Strict BT）；若是 **BST**，單給 Pre 或 Post 即可！ |
| 合法後序式（二元運算子）如何 3 秒驗算？ | 運算元 `+1`、運算子 `-1`：過程中每步恆 $\ge 1$，且結尾總和恰等於 `1`。 |
| Circular Queue 採 `flag` 滿載版，`delete` 後忘記寫什麼會永久假滿？ | `if (front == rear) flag = false;`（一旦滿載過清空後會永遠誤判滿載）。 |
| Collision、Overflow、Synonym 三者怎麼分？ | **Synonym**：映射到同位址的鍵值群；**Collision**：插入時遇已佔位址；**Overflow**：該 Bucket 所有 Slot 全滿。有 Overflow $\Rightarrow$ 必有 Collision，反之不然。 |
| Open Addressing 刪除鍵值為何不能直接設 Empty？ | 會截斷同一探測鏈，導致後方元素搜尋提前中斷失聯；必須放 **Tombstone（Deleted 標記）**。 |
| `106 Q16`：$n$-ary tree 高度 $h$（Root Level 1）的節點上下界？ | 最小 $h$ 個，最大 $\dfrac{n^h - 1}{n - 1}$ 個（`n=3, h=6` 為 `6` 到 `364`）。 |
| Huffman 每次合併後最重要的一步是什麼？ | 把新合成的父節點**放回候選集合重新排序取最小兩個**！MWEPL = 所有合併內部節點權重總和。 |
| 5-way B-Tree 非根節點容許幾個 key？所有葉子有何要求？ | $t = \lceil 5/2 \rceil = 3 \implies$ `2 ~ 4` 個 keys（`3 ~ 5` 個 children）；**所有葉節點必須在同一層**。 |

---

## ⚠️ 本章常見考試陷阱（含原筆記勘誤）

1. **115 實考漏看欄位（115 Q8）**：把 `newNode = p->next` 誤看成 `newNode->next = p->next` → 先圈出 `=` 左側是否帶 `->next`！
2. **115 實考前驅/後繼顛倒（115 Q11）**：BST 刪雙子節點將 **Successor（右子樹最小）** 與 **Predecessor（左子樹最大）** 搞混 → 先列出 Inorder 鄰居再取代。
3. **陣列 Row/Col-Major 維度與算術勘誤（`NB-CS-ERR-048`, `049`, `050`）**：Row-Major 誤乘 $m$、$8-(-5)$ 誤算 `12`、相對位移索引差順序寫反、$6\times 35$ 錯算 `150`（應 `210`） → 區間必 $+1$、列出位移式二次驗算乘法。
4. **單向/雙向/環狀串列指標與等號勘誤（`NB-CS-ERR-063`, `064`, `065`, `066`）**：`if (y = null)` 指派誤寫（必用 `==`）、`ret(L)` 未查 `L != NULL`、雙向插入寫錯 `t->link` 與 `X->Llink`（應 `t->Rlink` 與 `(X->Rlink)->Llink`）、合併函式漏傳參考且對單向串列套環狀 $O(1)$ 程式 → 所有指標操作必畫圖確認箭頭方向與空指標邊界。
5. **Stack 動態配置、pop 與括號勘誤（`NB-CS-ERR-079`, `080`, `081`）**：`new int(n)` 僅配 1 整數（應 `new int[n]`）、Linked Stack `pop` 誤寫 `top == -1` 與 `t->link = top;`（應 `top == NULL` 與 `top = t->link;`）、括號法須核對題幹到底有沒有括號。
6. **Queue 與 Circular Queue 全系列勘誤（`NB-CS-ERR-082`–`087`）**：`create()` 筆誤建 Stack、線性 Queue `isFull` 誤檢 `front`（應 `rear == n-1`）、`delete` 簽名與指派方向相反、CQ 誤檢 `newrear == rear` 且漏更新 `rear`、漏寫 `% n`、flag 版 `delete` 漏重置 `flag = false`、Linked Queue 誤寫 `t->link = item;` → 每次寫完必拿 2–3 筆資料手動跑滿載→清空→再插入循環。
7. **二元樹定理、層級定義與走訪勘誤（`NB-CS-ERR-111`–`115`, `118`, `167`）**：浪費率趨近條件寫成 $N=2$、$n_2$ 與 $n_0$ 混答、走訪父節點順序錯、Expression Tree 中序漏括號、Postorder 把 `print` 放中間、Complete BT 漏等號 `<=`、組合數分母誤寫 `(n-k)!`、誤稱深度 $k$ 樹總數為 $2^{k-1}$（應為 $2^k-1$，且留意 109 Q18 的 Root Level 0 vs 1 差異！）。
8. **BST 中序非遞增與 `Max(右子樹)` 勘誤（`NB-CS-ERR-116`, `117`）**：手寫中序顛倒 `19, 17`；虛擬碼錯寫 `Max(右子樹)`（必為 `Min(右子樹)` 或 `Max(左子樹)`）。
9. **圖論有向/無向對調與 DFS/BFS 勘誤（`NB-CS-ERR-126`, `127`, `128`）**：原筆記將 Directed / Undirected 標題完全寫反；把 $\sum\deg/2$ 稱為 degree（應為邊數 $|E|$）；DFS 跳躍不相鄰點且重複頂點；BFS 拼錯且忘記「同層父母 FIFO 順序約束」。
10. **雜湊繞回與術語陷阱（`NB-CS-ERR-155`、105 Q24、115 Q9）**：Linear Probing 過表尾漏寫經過 Slot `0`；將 Collision 偷換成 Synonym；誤認 Modulo Division 無碰撞；Quadratic Probing 未看清 `+i^2` 還是 `-i^2` 優先；Open Addressing 刪除直接清成 Empty 導致斷鏈。

---

## 🔑 本章練習題答案與詳細解析 (Answer Key)

> 💡 **自我檢驗提醒**：請先完成各節練習題再核對下方答案。每題皆含誘答選項分析，協助拆解台聯大 A4 出題陷阱。

<a id="ans-sec-1"></a>
### 第 1 節答案（[↩ 返回題目](#q-sec-1)｜[🗺️ 返回架構圖](#tree-diagram)）

- **Q1**：**(B)**
  - 詳解：元素偏移量 $\Delta = (1088 - 1068) / 4 = 5$；索引差 $i_2 - i_1 = -1 - 1 = -2$，$j_2 - j_1 = 6 - 5 = +1$。
    - 測 Row-Major：$-2n + 1 = 5 \implies n = -2$（負數，不可能）。
    - 測 Column-Major：$-2 + 1\cdot m = 5 \implies m = 7$（正整數，合法！）。
    - 故為 Column-Major，$m = 7$：$\text{Addr}(A[3,7]) = 1068 + 4[(3-1) + (7-5)\times 7] = 1068 + 4(2 + 14) = 1068 + 64 = \mathbf{1132}$。
  - 誘答分析：(A)/(D) 為誤套 Row-Major 或誤讀列數；(C) 誤算區間少加 1 得 $m=6$（忘記正整數檢驗必須解得 `7`）。

- **Q2**：**(A)**
  - 詳解：列數 $m = 3 - (-4) + 1 = 8$，行數 $n = 7 - (-2) + 1 = 10$；位移 $i-l_1 = 1-(-4)=5$，$j-l_2 = 4-(-2)=6$。
    - $\text{Row} = 2000 + 8(5\times 10 + 6) = 2000 + 8\times 56 = 2448$。
    - $\text{Col} = 2000 + 8(5 + 6\times 8) = 2000 + 8\times 53 = 2424$。
    - 差值 $= 2424 - 2448 = \mathbf{-24}$。
  - 誘答分析：(B) 為把 `Row - Col` 與 `Col - Row` 方向寫反；(C) 為計算 `m, n` 忘記 $+1$（得 `m=7, n=9` → `2376 - 2408 = -32`），精準對應高頻失誤！

- **Q3**：**(D)**
  - 詳解：依據 113 Q22 與 `NB-CS-CON-138`/`148`，靜態結構大小固定、管理通常比動態結構容易，且 STL 屬於 C++。
  - 誘答分析：(A) `Sequential List` 是陣列實作，屬 $O(1)$ Random Access（109 Q8）；(B) Record 可存**不同**型態，且不含指標（指標是 Linked List，105 Q29）；(C) ADT Specification 只定義介面規範，隱藏實作細節；(E) 描述的是 Queue（非 Stack）且兩者皆非 Random Access。

---

<a id="ans-sec-2"></a>
### 第 2 節答案（[↩ 返回題目](#q-sec-2)｜[🗺️ 返回架構圖](#tree-diagram)）

- **Q4**：**(A)**
  - 詳解：對照 **115 Q8** 急救重點：
    - **III**（先連後斷）：`newNode->next = p->next`（`30→40`），再 `p->next = newNode`（`20→30`）→ 成功變成 `10->20->30->40->50->NULL`！
    - **I**：`newNode = p->next` 把指標變數 `newNode` 改指向 `40`（丟失 `30`），再 `p->next = newNode` 只是將 `20->next` 重設回 `40`，串列不變！
    - **II**：`p->next = newNode` 先把 `20->next` 覆寫為 `30`（丟失 `40, 50`），再 `newNode->next = p->next` 等價於 `30->next = 30`（Self-loop）！
    - **IV**：`p = newNode` 把 `p` 改指 `30`（其 `next` 為 `NULL`），故 `30->next = NULL`，`20` 根本沒改動。
  - 誘答分析：(B)/(C) 專抓 115 Q8 漏看 `->next` 的視錯覺陷阱；(E) 誤以為 `p` 在 `p = newNode` 後還指向 `20`。

- **Q5**：**(B)**
  - 詳解：非環狀雙向插入若 `X` 是尾節點，`X->Rlink` 為 `NULL`，不可直接存取 `(X->Rlink)->Llink`（Segfault），必加 `if (X->Rlink != NULL)`；且單向刪除判斷首節點必用 `==`（防 `NB-CS-ERR-063`）。
  - 誘答分析：(A) 在尾節點時崩潰；(C) 重現 **`NB-CS-ERR-065`** 錯改 `Llink` 毀損左鄰節點；(D) 漏更新右鄰的 `Llink`；(E) 迴圈跑完 `p` 已成 `NULL`，`p->link` 直接當機（應寫 `while (p->link != NULL)`）。

- **Q6**：**(B)**
  - 詳解：兩尾指標環狀串列合併：`p` 保存 `A` 首（`1`），`A->link = B->link`（`3→4`），`B->link = p`（`5→1`），形成 `1→2→3→4→5→1`，新尾指標是 **`B`（`5`）**；環狀計數必先防 `C == NULL` 再用 `do-while`（`NB-CS-195`、`ERR-066`）。
  - 誘答分析：(A) 回傳 `A` 只是中間節點 `3`（非尾），且 `while (p != C)` 永遠回傳 `0`；(C) 重現 `NB-CS-ERR-066` 錯把環狀法套在非環狀串列；(D) 環狀串列透過 `L->link` 即可 $O(1)$ 回收；(E) 應回傳 `B`。

---

<a id="ans-sec-3"></a>
### 第 3 節答案（[↩ 返回題目](#q-sec-3)｜[🗺️ 返回架構圖](#tree-diagram)）

- **Q7**：**(C)**
  - 詳解：總數 $C_5 = \frac{1}{6}\binom{10}{5} = \frac{252}{6} = \mathbf{42}$。
    - 驗證 `2, 4, 3, 5, 1`：`push(1,2) → pop(2) → push(3,4) → pop(4) → pop(3) → push(5) → pop(5) → pop(1)` → **合法**！
    - 驗證其他：`4, 5, 3, 1, 2`（`3` 後只剩 `[1,2]` 應先出 `2`）、`3, 1, 2, 4, 5`（`3` 後不能先出 `1`）、`1, 5, 3, 2, 4`（`5` 後不能跳過 `4` 先出 `3`）。（另注意 `(A)` 中 `4, 3, 5, 2, 1` 其實合法，但總數 `120 = 5!` 錯了！）
  - 誘答分析：(A) 用全排列 $5! = 120$ 誘騙忽略 Stack 限制者；(E) 誤背成 $C_6 = 132$。

- **Q8**：**(A)**
  - 詳解：
    - (1) 完全括號化：`((10 + (2 ^ (3 ^ 2))) - ((12 / 3) * 2))` → 後序 `10 2 3 2 ^ ^ + 12 3 / 2 * -`。求值：$3^2=9,\; 2^9=512,\; 10+512=522,\; 12/3=4,\; 4\times 2=8,\; 522-8=\mathbf{514}$。
    - (2) `7 2 3 ^ + 10 2 / - 4 *` → `7 8 + = 15`；`10 2 / = 5`；`15 5 - = 10`；`10 4 * =` **`40`**。
    - (3) `AB*+C`：掃描深度 `1 → 2 → 1 → 0（underflow!）`，且 3 運算元配 2 運算子但位置錯，**不合法**！
  - 誘答分析：(B) 誤把 `^` 當左結合算出 `(2^3)^2 = 64 → 66`；(D) 誤將 `/` 與 `*` 當右結合先算 `3*2=6 → 12/6=2 → 520`；(C) 誤算 `10 / 2` 或加減順序。

- **Q9**：**(D)**
  - 詳解：空 Stack `pop` 發生 Underflow（107 Q27）；Linked Stack 判空必為 `top == NULL` 且更新 `top = t->link;`（`NB-CS-ERR-080`）。
  - 誘答分析：(A) **`NB-CS-ERR-079`**（`new int(n)` 僅配 1 整數）；(B) **`NB-CS-ERR-080`** 兩錯全中；(C) 遞迴呼叫追蹤是 **Stack**（108 Q18）；(E) **`NB-CS-ERR-081`**（無括號時應為 `AB/CD*-E+`）。

---

<a id="ans-sec-4"></a>
### 第 4 節答案（[↩ 返回題目](#q-sec-4)｜[🗺️ 返回架構圖](#tree-diagram)）

- **Q10**：**(A)**
  - 詳解：
    - **情境 A**（`n=7`，容量 6）：`enq(A..E)` → `f=0, r=5`（`CQ[1..5]=A..E`）；`deq()×3`（移 A,B,C）→ `f=3, r=5`；`enq(F)` → `r=6`, `CQ[6]=F`；`enq(G)` → `r=0`, `CQ[0]=G`；`enq(H)` → `r=1`, `CQ[1]=H`；`enq(I)` → `r=2`, `CQ[2]=I`。最後 `(f, r) = (3, 2)`，`(2+1)%7 = 3 == f` → `size = 6` **剛好全滿**！
    - **情境 B**（`n=4`, `flag` 版，容量 4）：`enq(1,2,3,4)` 後 `f=0, r=0, flag=true`；`enq(5)` 觸發 Full 被拒；`deq()×4` 後 `f=0, r=0` 且 `if (f==r) flag=false`；接著 `enq(9)` 成功，`r=(0+1)%4=1`，放入 `CQ[1]`！
  - 誘答分析：(B) 誤以為 `enq(4)` 在 `flag` 版也被拒；(C) 重現 **`NB-CS-ERR-086`** 忘記重置 `flag = false` 的錯誤推理；(D)/(E) 忘記模數繞回至 `0`。

- **Q11**：**(A)**
  - 詳解：逐步追蹤 Deque 內容（左 Front、右 Rear）：
    1. `addFirst(4)` → `[4]`
    2. `addLast(7)` → `[4, 7]`
    3. `addFirst(2)` → `[2, 4, 7]`
    4. `addLast(9)` → `[2, 4, 7, 9]`
    5. `removeLast()` → 印 **`9`**，剩 `[2, 4, 7]`
    6. `first()`（**不移除！**）→ 印 **`2`**，剩 `[2, 4, 7]`
    7. `addFirst(5)` → `[5, 2, 4, 7]`
    8. `removeFirst()` → 印 **`5`**，剩 `[2, 4, 7]`
    9. `last()`（**不移除！**）→ 印 **`7`**，剩 `[2, 4, 7]`
    10. `removeLast()` → 印 **`7`**，最終 **`[2, 4]`**。
  - 誘答分析：(B)/(D) 混淆 `first()` 與 `removeFirst()` 是否刪除元素；(E) 顛倒 Front/Rear 方向。

---

<a id="ans-sec-5"></a>
### 第 5 節答案（[↩ 返回題目](#q-sec-5)｜[🗺️ 返回架構圖](#tree-diagram)）

- **Q12**：**(B)**
  - 詳解：
    - (i) $45 = n_0 + 18 + (n_0 - 1) = 2n_0 + 17 \implies 2n_0 = 28 \implies \mathbf{n_0 = 14,\; n_2 = 13}$。
    - (ii) 4-ary, $h=5$：$\max = \dfrac{4^5 - 1}{4 - 1} = \dfrac{1023}{3} = \mathbf{341}$，$\min = h = \mathbf{5}$。
    - (iii) 空指標數 $= Nk - (N - 1) = 20\times 4 - 19 = 80 - 19 = \mathbf{61}$。
  - 誘答分析：(A) 故意對調 $n_0$ 與 $n_2$（呼應 **`NB-CS-ERR-112`**）；(C) 誤算空指標少加 1 得 `60` 且錯套 $4^4$；(D) 誤用 $n^h$ 漏除 $n-1$。

- **Q13**：**(A)**
  - 詳解：Postorder `BADFECHIG`（末字 `G` 為根），切 Inorder `ABCDEF | G | IH` → 左 In `ABCDEF`（Post `BADFEC`），右 In `IH`（Post `HI`）。
    - 左子樹根 `C`：切 `AB | C | DEF` → 左 `A(-, B)`，右 `E(D, F)`（因 Post `DFE` 末字為 `E`）。
    - 右子樹根 `I`：切 `I | H` → `I` 的右子為 `H`（注意此非 BST！）。
    - Preorder：`G` + (`C` + `AB` + `EDF`) + (`I` + `H`) = **`GCABEDFIH`**。
    - 唯一性：一般二元樹 Pre+Post 無法區分單子在左或右；但若限定 Full/Strict BT（每非葉必 2 子），`pre[1]` 必是左子樹根，可在 Post 中精確切分左右子樹，故可唯一重建！
  - 誘答分析：(B) 以偏概全；(C)/(D) 違反唯一還原定理；(E) 重現 **`NB-CS-ERR-167`** 混淆第 4 層最多 `8` 與整棵樹最多 `15`！

- **Q14**：**(B)**
  - 詳解：LCRS 轉換結果：`R.left = X`、`R.right = NULL`；`X.left = U`、`U.right = V`、`X.right = Y`、`Y.right = Z`；`Z.left = W`、`W.right = P`、`P.right = Q`。
    - 前序：`RXUVYZWPQ`｜中序：`UVXYWPQZR`｜後序：`VUQPWZYXR`！
  - 誘答分析：(A) 單一樹轉二元樹根 `R` 必無右子；(C) `V` 之中序後繼是 `X`（非 `R`），且中序寫錯；(D) 重現 **`NB-CS-ERR-114`**（缺括號改變運算順序）；(E) 9 節點二元樹空指標為 $9+1=10$，但 `P` 應為 `W` 的**右**子（兄弟關係）。

---

<a id="ans-sec-6"></a>
### 第 6 節答案（[↩ 返回題目](#q-sec-6)｜[🗺️ 返回架構圖](#tree-diagram)）

- **Q15**：**(C)**
  - 詳解：逐一建 BST 並計算節點高度（括號內為邊深度）：
    - (A) 完美平衡樹：高 3（深度 2）
    - (B) `50 → 20 → 30 → 40`（`70` 在右）：高 4（深度 3）
    - **(C) `20 → 50(右) → 30(左) → 40(右) → 35(左)`：一路 Z 字單鏈，高 5（深度 4），最大！**
    - (D) 高 3（深度 2）
    - (E) `60 → 40 → 20 → 30`：高 4（深度 3）。
  - 誘答分析：(B)/(E) 都長達 4 層但比 (C) 少 1 層；(C) 對應 112 Q10 同型 Z 字型退化陷阱！

- **Q16**：**(B)**
  - 詳解：建樹結果：根 `50`；左 `25(15, 35(30, 40))`；右 `75(60, 90)`。
    - 題目規定用 **Inorder Successor** → `25` 右子樹最小值 = **`30`**（**非 `15`！**）。
    - 取代後左子樹：`30(15, 35(-, 40))`，右子樹維持 `75(60, 90)`。
    - Preorder：`50, 30, 15, 35, 40, 75, 60, 90`；Postorder：`15, 40, 35, 30, 60, 90, 75, 50`。
  - 誘答分析：**(A) 為 115 Q11 個人實誤陷阱**（誤用 Predecessor `15` 取代！）；(C) 重現 **`NB-CS-ERR-117`**（錯用右子樹最大 `40`）；(D) `40` 是 `35` 的右子，Postorder 必先輸出 `40` 再 `35`；(E) 誤直接拉右子 `35` 頂替（未找最小值 `30`）。

- **Q17**：**(A)**
  - 詳解：雖僅給 Postorder，但題目明示為 **BST**，故隱含 **Inorder = 由小到大排序** = `12, 18, 23, 27, 35, 42, 58, 65, 79`。
    - Postorder 末字 `42` 為根 → 左 In `12,18,23,27,35`（Post `12,23,35,27,18`），右 In `58,65,79`（Post `58,79,65`）。
    - 左子樹根 `18`，左 `12`，右 `27(23, 35)`；右子樹根 `65(58, 79)`。
    - Preorder：`42, 18, 12, 27, 23, 35, 65, 58, 79`！
  - 誘答分析：(D) 忘記 BST 的 Inorder 就是排序結果（`NB-CS-217` 經典考點）；(B)/(C)/(E) 為未依後序由後往前正確鎖定子樹根。

---

<a id="ans-sec-7"></a>
### 第 7 節答案（[↩ 返回題目](#q-sec-7)｜[🗺️ 返回架構圖](#tree-diagram)）

- **Q18**：**(A)**
  - 詳解：代入 $d$-ary Heap（$d = 3, i = 14$）：
    - **0-indexed**：父 $= \lfloor (14-1)/3 \rfloor = \lfloor 13/3 \rfloor = \mathbf{4}$；子 $= [3(14)+1, +2, +3] = \mathbf{[43, 44, 45]}$。
    - **1-indexed**：父 $= \lfloor (14-2)/3 \rfloor + 1 = 4 + 1 = \mathbf{5}$；子 $= [3(13)+2, +3, +4] = \mathbf{[41, 42, 43]}$。
    （反向驗證：1-idx 父 `5` 的子確實為 `41, 42, 43`，而 `14` 是父 `5`（`3×4+2=14`）的最左子！完全正確。）
  - 誘答分析：(B)/(E) 把 0-idx 的 `(i-1)/d` 與 1-idx 的 `ceil((i-1)/d)` 搞混（對 `14` 而言 `13/3=4.33`，floor 得 `4`、ceil 得 `5`！）；(C) 誤套 Binary Heap（$d=2$）。

- **Q19**：**(A)**
  - 詳解：
    1. `push(52)`：放末格 index `7` → `[50,35,42,20,30,15,38,52]` → 向上交換 `52↔20` (idx 3) → `52↔35` (idx 1) → `52↔50` (idx 0) → `[52, 50, 42, 35, 30, 15, 38, 20]`。
    2. 第 1 次 `pop()`（移出 `52`）：末格 `20` 補根 → `[20,50,42,35,30,15,38]` → 往下交換 `20↔50` → `20↔35` → `[50, 35, 42, 20, 30, 15, 38]`。
    3. 第 2 次 `pop()`（移出 `50`）：末格 `38` 補根 → `[38,35,42,20,30,15]` → 與較大子 `42` 交換 → **`[42, 35, 38, 20, 30, 15]`**。
  - 誘答分析：(B) 未注意到 `42` 必須和 `38` 互換而非與 `35` 互換；(D) Sift-down 時誤跟較小子 `15` 交換（會破壞 Max-Heap）。

- **Q20**：**(A)**
  - 詳解：1-indexed，$n = 11$，由 `i = floor(11/2) = 5` 倒退執行 Sift-down：
    - `i=5` (`17`, 子 `15, 22`)：比 `17` 與 `15` (1)、`17` 與 `22` (2)，換 `17↔22`（Swap 1）→ `[..., 22, ..., 17]`
    - `i=4` (`20`, 子 `3, 9`)：2 次比較，不換
    - `i=3` (`8`, 子 `25, 30`)：2 次比較，換 `8↔30`（Swap 2）→ `A[3]=30, A[7]=8`
    - `i=2` (`12`, 子 `20, 22`)：2 次比較，換 `12↔22`（Swap 3）；續下沉 `i=5` (`12`, 子 `15, 17`)：2 次比較，換 `12↔17`（Swap 4）
    - `i=1` (`5`, 子 `22, 30`)：2 次比較，換 `5↔30`（Swap 5）；續下沉 `i=3` (`5`, 子 `25, 8`)：2 次比較，換 `5↔25`（Swap 6）。
    - 最終：**`[30, 22, 25, 20, 17, 5, 8, 3, 9, 15, 12]`**；總鍵值比較 $= 2+2+2+2+2+2+2 = \mathbf{14}$；交換 $= \mathbf{6}$；複雜度 **$\mathbf{O(n)}$**。
  - 誘答分析：(E) 是經典錯觀念——把 Bottom-up BuildHeap 誤以為 $O(n\log n)$（只有逐個 Top-down Insert 才是 $O(n\log n)$）；(C) 忘記 `i=2` 換下的 `12` 還須繼續 Sift-down 比較 `15, 17`。

---

<a id="ans-sec-8"></a>
### 第 8 節答案（[↩ 返回題目](#q-sec-8)｜[🗺️ 返回架構圖](#tree-diagram)）

- **Q21**：**(D)**
  - 詳解：連通無環無向圖即為 Tree（$|E|=|V|-1$），且有向圖單一孤立頂點自成 SCC（`NB-CS-CON-168`）。
  - 誘答分析：(A) 數值顛倒！無向 $K_9 = 9\times 8/2 = 36$，有向 $= 72$；(B) 存在三個度為 `5` 的頂點，每個都必須連向其餘全部 5 個頂點，不可能存在度為 `0` 的頂點（違反 Havel-Hakimi）；(C) 有向圖求總分支度需同時掃第 $i$ 列（outdeg）與第 $i$ 行（indeg），且稀疏圖是相鄰串列較省空間；(E) **`NB-CS-ERR-127`**（等於邊數 $|E|$，非 degree）。

- **Q22**：**(A)**
  - 詳解：鄰接表：`A:{B,C}, B:{A,D,E}, C:{A,F}, D:{B,G}, E:{B,F}, F:{C,E,H}, G:{D}, H:{F}`。
    - **DFS (1) `ABDGEFHC`**：`A→B→D→G`（回溯至 `B`）→ `E→F→H`（回溯至 `F`）→ `C`。✅ 合法！
    - **DFS (2) `ABCEFDGH`**：`A→B` 後 `B` 尚有未訪 `D, E`，**不能跳回 `A` 去走 `C`**！❌ 不合法！
    - **DFS (3) `ABEFHCDG`**：`A→B→E→F→H`（回溯至 `F`）→ `C`（回溯至 `B`）→ `D→G`。✅ 合法！
    - **BFS (4) `ABCDEFGH`**：`A`→`B,C`；`B`→`D,E`；`C`→`F`；`D`→`G`；`F`→`H`。✅ 合法！
    - **BFS (5) `ACBDEGFH`**：`A` 先入列 `C,B`，則 `C` 必須先出列並將 **`F` 排在 `D,E` 前面**！❌ 不合法！
    - **BFS (6) `ACBFDEGH`**：同上，`F` 排在 `D` 前面，故 `F` 的未訪鄰居 **`H` 必須先於 `D` 的 `G`**！❌ 不合法！
    - **BFS (7) `ACBFDEHG`**：完全符合 FIFO 父母佇列順序！✅ 合法！
  - 誘答分析：(B)/(C)/(D) 專測「距離遞增不等於合法 BFS」這個超隱蔽的 FIFO 約束陷阱！

---

<a id="ans-sec-9"></a>
### 第 9 節答案（[↩ 返回題目](#q-sec-9)｜[🗺️ 返回架構圖](#tree-diagram)）

- **Q23**：**(A)**
  - 詳解：表長 `11`，逐步追蹤（注意過 `10` 後必須繞回 **`0`**，`NB-CS-ERR-155`）：
    - `21` (`%11=10`): `10`（1 次）
    - `32` (`%11=10`): `10 → 0`（2 次）
    - `10` (`%11=10`): `10 → 0 → 1`（3 次）
    - `43` (`%11=10`): `10 → 0 → 1 → 2`（4 次）
    - `22` (`%11=0`): `0 → 1 → 2 → 3`（4 次）
    - `54` (`%11=10`): `10 → 0 → 1 → 2 → 3 → 4`（6 次）
    - `1` (`%11=1`): `1 → 2 → 3 → 4 → 5`（5 次）
    - 最終位置：`54` 在 **`4`**，`1` 在 **`5`**；總探測數 $= 1+2+3+4+4+6+5 = \mathbf{25}$。
  - 誘答分析：(C) 漏經過槽 `0` 導致全部左移一格；(B)/(D) 誤算 `22` 或 `1` 的起始 home address 探測數。

- **Q24**：**(A)**
  - 詳解：
    - **(I) Quadratic ($+i^2 \bmod 13$)**（`15, 28, 41, 54, 67` 全皆 $\equiv 2 \pmod{13}$）：
      `15→2`；`28→(2+1)=3`；`41→(2+4)=6`；`54→(2+9)=11`；`67→(2+16)%13 = 18%13 =` **`5`**。
    - **(II) Quadratic (先 $-i^2$ 再 $+i^2 \pmod{13}$)**：
      `15→2`；`28→(2-1)=1`；`41→(2+1)=3`；`54→(2-4)%13 = 11`；`67→(2+4)=` **`6`**。
    - **(III) Double Hashing ($h_2(k) = 7 - (k\bmod 7)$)**：
      - `15`: `h1=2` → `2` (`h2=6`)
      - `28`: `h1=2`(滿), `h2=7-0=7` → `(2+7)=9`
      - `41`: `h1=2`(滿), `h2=7-6=1` → `3`
      - `54`: `h1=2`(滿), `h2=7-5=2` → `4`
      - `67`: `h1=2`(滿), `h2=7-4=3` → `5`
      - `22`: `h1=22%13=9`(滿！), `h2=7-(22%7)=7-1=6` → `(9+6)%13 = 2`(滿！) → `(2+6)%13 =` **`8`**（空）！路徑：**`9 -> 2 -> 8`**。
  - 誘答分析：(B) 未區分兩種 Quadratic 慣例；(C) 只計算到 `2` 沒檢查 `2` 已被 `15` 佔用；(D) 誤將 `(9+6)` 算成 `mod 14`。

- **Q25**：**(C)**
  - 詳解：代入 $\alpha = 0.75$（$1 - \alpha = 0.25$）：
    - Linear Probing 成功 $= \frac{1}{2}(1 + \frac{1}{0.25}) = \frac{5}{2} = \mathbf{2.5}$；失敗 $= \frac{1}{2}(1 + \frac{1}{0.25^2}) = \frac{1+16}{2} = \mathbf{8.5}$。
    - Separate Chaining 成功 $= 1 + \frac{0.75}{2} = \mathbf{1.375}$；失敗 $= \alpha = \mathbf{0.75}$。
  - 誘答分析：(A) 混淆 Collision 與 Overflow（多槽時有 Collision 未必 Overflow）；(B) 105 Q24 三大錯項合集（應為 Collision、Modulo 仍有碰撞、Prime Area 存 Home Address）；(D) Open Addressing 刪除須放 Tombstone，不可設 Empty；(E) Quadratic Probing 僅在表長為質數且 $\alpha < 0.5$ 時保證必能插入。

---

<a id="ans-sec-10"></a>
### 第 10 節答案（[↩ 返回題目](#q-sec-10)｜[🗺️ 返回架構圖](#tree-diagram)）

- **Q26**：**(A)**
  - 詳解：逐步追蹤（每步檢查最近失衡點）：
    1. `ins 40, 20, 10` → **LL**（於 `40` 右旋）→ `20(10, 40)`
    2. `ins 25` → `20(10, 40(25, -))`
    3. `ins 30` → **LR**（於 `40` 經 `25` 雙旋）→ `20(10, 30(25, 40))`
    4. `ins 60`（於 `40` 右）→ 根 `20` $BF = 1 - 3 = -2$，右子 `30` $BF = -1$ → **RR**（於 `20` 左旋，內側 `25` 過繼給 `20` 當右子！）→ `30(20(10, 25), 40(-, 60))`
    5. `ins 50`（於 `60` 左）→ `40` $BF = -2$，右子 `60` $BF = +1$ → **RL**（於 `40` 經 `60` 雙旋）→ `30(20(10, 25), 50(40, 60))`
    6. `ins 70` → 平衡；`ins 80`（於 `70` 右）→ **RR**（於 `60` 左旋）→ `30(20(10, 25), 50(40, 70(60, 80)))`。
    - Preorder：**`30, 20, 10, 25, 50, 40, 70, 60, 80`**！
  - 誘答分析：(B) 漏掉插入 `60` 時根 `20` 的 RR 旋轉；(C) 忘記 `20` 已被降為 `30` 左子；(D) 顛倒 `60` 與 `50` 觸發的旋轉類型；(E) 把 `ins 30` 誤認成 LL。

- **Q27**：**(A)**
  - 詳解：Greedy 合併（每次取最小兩者並放回）：
    1. `C(2) + F(4) = 6`
    2. `A(6) + 6 = 12`
    3. `E(9) + 12 = 21`
    4. `B(14) + G(18) = 32`
    5. `21 + D(25) = 46`
    6. `32 + 46 = 78`
    - MWEPL = 非葉權重和 $= 6 + 12 + 21 + 32 + 46 + 78 = \mathbf{195}$ bits。
    - 驗算碼長：`B:2, G:2, D:2, E:3, A:4, C:5, F:5` → $14(2)+18(2)+25(2)+9(3)+6(4)+2(5)+4(5) = 28+36+50+27+24+10+20 = \mathbf{195}$ ✅。
    - 3-bit 定長編碼總長 $= 78 \times 3 = 234$ bits → 省下 $234 - 195 = \mathbf{39}$ bits！
  - 誘答分析：(C) 在第 4 步誤將 `E(9)` 後產生的 `21` 直接與 `B(14)` 合併（忘記放回重新挑 `B(14)+G(18)=32`）；(E) 把定長算成 `78*4=312`；(B) 錯誤估算 `A, C` 碼長。

- **Q28**：**(A)**
  - 詳解：
    - **(1) 5-way B-Tree ($m=5, t=\lceil 5/2\rceil = 3$)**：
      - $h=4$: max $= 5^4 - 1 = 624 < 1000$（不夠放！）
      - $h=5$: min $= 2\cdot 3^4 - 1 = 161 \le 1000 \le 5^5 - 1 = 3124$ ✅
      - $h=6$: min $= 2\cdot 3^5 - 1 = 485 \le 1000 \le 5^6 - 1 = 15624$ ✅
      - $h=7$: min $= 2\cdot 3^6 - 1 = 1457 > 1000$（超過最少所需 key 數！）
      - 故合法高度 **$h \in \{5, 6\}$**！
    - **(2) 3-way B-Tree 插入 `10, 20, 30, 40, 50, 25, 35, 22`**（最多 2 keys）：
      - `10, 20` → `[10, 20]`
      - `30` → `[10, 20, 30]` 分裂上推 `20` → Root `[20]`（`[10]`, `[30]`）
      - `40` → `[30, 40]`；`50` → `[30, 40, 50]` 上推 `40` → Root `[20, 40]`（`[10]`, `[30]`, `[50]`）
      - `25` → `[25, 30]`；`35` → `[25, 30, 35]` 上推 `30` → Root `[20, 30, 40]` 再分裂上推 `30` → Root `[30]`（左 `[20]`（`[10]`, `[25]`），右 `[40]`（`[35]`, `[50]`））
      - `22` → 進入 `[25]` 成 `[22, 25]`（合法！）。
      - 最終：**Level 1 `[30]`｜Level 2 `[20]`, `[40]`｜Level 3 `[10]`, `[22, 25]`, `[35]`, `[50]`**。
  - 誘答分析：(B) 誤以 5-way 算 $h=4$ 可放 1000 個；(D) 誤以為 $h=7$ 最少僅需 $< 1000$ 個（忘記套 $2t^{h-1}-1$）；(C)/(E) 忘記根達 3 個 key 時必須分裂並增加樹高。

---

## 📊 本章練習題統計

| 難度 | 題數 | 題號清單 |
|:-----|:----:|:---------|
| Easy | 0 | — |
| Medium | 14 | Q2, Q3, Q4, Q7, Q9, Q10, Q11, Q12, Q15, Q18, Q19, Q21, Q23, Q27 |
| Hard | 14 | Q1, Q5, Q6, Q8, Q13, Q14, Q16, Q17, Q20, Q22, Q24, Q25, Q26, Q28 |
| **合計** | **28** | **Q1 – Q28（全 10 節覆蓋）** |

> [!TIP]
> **後續複習建議**：
> 1. 優先重刷與 **115 實考失誤**直接對應的 **Q4（115 Q8 型）**、**Q16（115 Q11 型）**、**Q23（115 Q9 型）**。
> 2. 接著可使用 **Question Sweeper** 針對 🔴 第 5 章進行計時抽考，並同步更新 [Learning_Status.md](./../../Test_Bank/Exam_paper/Transfer/計算機概論/Learning_Status.md)。
