# Chapter 7: Introduction to Trees (樹狀結構導論)

> 📅 生成日期：2026-12-07  
> 📖 對應章節：Chapter 7 Introduction to Trees (7-1 Basic Tree Concepts ~ 7-6 Huffman Code)  
> 📄 來源檔案：[DS_Ch7.pdf](./../../Reference/NCU_Classes/資料結構/DS_Ch7.pdf)（全 38 頁 / 76 投影片 / Slide 1 ~ 76）  
> 👨‍🏫 授課教師：蘇昆良 教授 (Kuen-Liang Sue, NCU IM)  
> 🔖 先修觀念：[Chapter 3 鏈結串列](./Chapter_3_教材.md)、[Chapter 4 堆疊與算式求值](./Chapter_4_教材.md)、[Chapter 5 佇列 FIFO](./Chapter_5_教材.md)  
> 🔗 進階延伸：[Trees 完整進階講義（含 BST / AVL / 引線樹）](./Trees_教材.md)

---

## 🗺️ 知識架構總覽 (Tree Diagram)

```mermaid
flowchart LR
    Root(["Chapter 7: Introduction to Trees 樹狀結構導論<br>📄 Slide 1 ~ 76 (PDF P.1 ~ P.38)"])

    Root --> Sec1["7-1 樹的基本概念與術語<br>(Basic Tree Concepts)<br>📄 Slide 3 ~ 17 (PDF P.2 ~ P.9)"]
    Sec1 --> Sub1_1["節點、分支與度數定義<br>(Nodes, Branches, Indegree/Outdegree)"]
    Sec1 --> Sub1_2["家族關係、層級、高度與遞迴子樹<br>(Leaf, Internal, Level 0, Height, Subtree)"]
    Sec1 --> Sub1_3["樹的表示法與括號標記<br>(General Tree & Parenthetical Listing)"]

    Root --> Sec2["7-2 二元樹結構、高度與平衡<br>(Binary Trees)<br>📄 Slide 18 ~ 27 (PDF P.9 ~ P.14)"]
    Sec2 --> Sub2_1["二元樹定義與最大／最小高度公式<br>(H_max = N, H_min = floor(log2 N) + 1)"]
    Sec2 --> Sub2_2["平衡因子與平衡樹定義<br>(Balance Factor B = HL - HR ∈ {-1, 0, +1})"]
    Sec2 --> Sub2_3["課本名詞陷阱：Complete vs. Nearly Complete<br>(Complete=滿二元樹 / Nearly Complete=完全二元樹)"]

    Root --> Sec3["7-3 二元樹走訪演算法<br>(Binary Tree Traversals)<br>📄 Slide 28 ~ 48 (PDF P.14 ~ P.24)"]
    Sec3 --> Sub3_1["深度優先三大走訪（使用 Stack / 遞迴）<br>(Preorder NLR / Inorder LNR / Postorder LRN)"]
    Sec3 --> Sub3_2["廣度優先層序走訪（使用 Queue）<br>(Breadth-First Traversal / Level-Order)"]

    Root --> Sec4["7-4 運算式樹<br>(Expression Trees)<br>📄 Slide 49 ~ 59 (PDF P.25 ~ P.30)"]
    Sec4 --> Sub4_1["葉節點為運算元、內部節點為運算子<br>(Leaf=Operand, Internal/Root=Operator)"]
    Sec4 --> Sub4_2["三種走訪與三種算式（中序須補括號）<br>(Infix+Parens / Postfix / Prefix)"]

    Root --> Sec5["7-5 一般樹轉換與動態增刪<br>(General Trees)<br>📄 Slide 60 ~ 67 (PDF P.30 ~ P.34)"]
    Sec5 --> Sub5_1["一般樹轉二元樹（左長子右兄弟法）<br>(Parent-to-Child & Sibling-to-Sibling)"]
    Sec5 --> Sub5_2["三大插入規則與限葉節點刪除<br>(FIFO / LIFO / Key-Sequenced & Leaf-Only Delete)"]

    Root --> Sec6["7-6 霍夫曼編碼與資料壓縮<br>(Huffman Code)<br>📄 Slide 68 ~ 76 (PDF P.34 ~ P.38)"]
    Sec6 --> Sub6_1["定長編碼 vs. 變長最佳前綴碼<br>(ASCII 7-bit / EBCDIC 8-bit vs. Huffman)"]
    Sec6 --> Sub6_2["貪婪建樹三步驟與 0/1 編碼<br>(Merge Two Smallest Weights; Left=0, Right=1)"]

    click Sec1 href "#sec-1" "👉 點擊前往 7-1 樹的基本概念與術語"
    click Sec2 href "#sec-2" "👉 點擊前往 7-2 二元樹結構、高度與平衡"
    click Sec3 href "#sec-3" "👉 點擊前往 7-3 二元樹走訪演算法"
    click Sec4 href "#sec-4" "👉 點擊前往 7-4 運算式樹"
    click Sec5 href "#sec-5" "👉 點擊前往 7-5 一般樹轉換與動態增刪"
    click Sec6 href "#sec-6" "👉 點擊前往 7-6 霍夫曼編碼與資料壓縮"
```

<a id="tree-diagram"></a>

### 🎯 本章學習進度檢核 (完成後打勾，建立成就反饋)

- [ ] [7-1 樹的基本概念、術語與括號表示法 (Degree, Root, Leaf, Level, Height, Parenthetical) 📄 (Slide 3 ~ 17 / PDF P.2 ~ P.9)](#sec-1)
- [ ] [7-2 二元樹性質、高度邊界與平衡因子 (Height Formulas, Balance Factor, Complete vs. Nearly Complete) 📄 (Slide 18 ~ 27 / PDF P.9 ~ P.14)](#sec-2)
- [ ] [7-3 二元樹走訪：DFS 三序列與 BFS 佇列實作 (NLR, LNR, LRN, Breadth-First) 📄 (Slide 28 ~ 48 / PDF P.14 ~ P.24)](#sec-3)
- [ ] [7-4 運算式樹與三種算式轉換 (Expression Tree, Infix Parentheses, Postfix, Prefix) 📄 (Slide 49 ~ 59 / PDF P.25 ~ P.30)](#sec-4)
- [ ] [7-5 一般樹轉二元樹與插入刪除規則 (Left-Child Right-Sibling, FIFO/LIFO/Key-Sequenced, Delete) 📄 (Slide 60 ~ 67 / PDF P.30 ~ P.34)](#sec-5)
- [ ] [7-6 霍夫曼編碼壓縮演算法 (ASCII/EBCDIC, Weight Tree Construction, Left=0 / Right=1) 📄 (Slide 68 ~ 76 / PDF P.34 ~ P.38)](#sec-6)

---

## 📖 知識點教材

<a id="sec-1"></a>

### 7-1 樹的基本概念與術語 (Basic Tree Concepts) 📄 [Slide 3 ~ 17 / PDF P.2 ~ P.9]

> 📍 **講義對應範圍**：[DS_Ch7.pdf](./../../Reference/NCU_Classes/資料結構/DS_Ch7.pdf) 7-1 Basic Tree Concepts — Slide 3 ~ 17 (PDF P.2 ~ P.9)  
> 🔗 **關聯**：[Chapter 3](./Chapter_3_教材.md)（從線性一對一串列邁向非線性一對多階層結構）

#### 📌 核心概念

**樹（Tree）**是由有限個**節點（Nodes）**與連接節點的有限條有向**分支（Branches / Edges）**構成的非線性階層資料結構（Slide 3）。

1. **分支度（Degree，Slide 4 ~ 5）**：
   - **入度（Indegree）**：指向該節點的分支數。在非空樹中，**根節點（Root）的入度為 0**，其餘**每一個節點的入度必恰好為 1**（保證從根到任意節點皆存在**唯一路徑 Unique Path**，Slide 10）。
   - **出度（Outdegree）**：由該節點指出的分支數，可為 $0, 1,$ 或多個。
   - **節點度數（Degree of a Node）**：本課程講義定義為 **$\text{Degree} = \text{Indegree} + \text{Outdegree}$**（Slide 4，注意與某些只算 outdegree 的教科書有別！）。
2. **節點角色與親屬術語（Slide 7 ~ 10）**：
   - **葉節點（Leaf）**：出度為 0 的節點（無子節點）。
   - **內部節點（Internal Node）**：既非根節點也非葉節點的中間節點（Slide 7 特別定義）。
   - **父節點（Parent）**與**子節點（Child）**、**兄弟節點（Siblings，同父節點）**、**祖先（Ancestor，根至該節點路徑上的所有節點）**、**後代（Descendant，該節點下方路徑上的所有節點）**。
   - **兄弟節點必在同一層（Level），但同一層的節點不一定是兄弟**（Slide 10 經典是非題！）。
3. **層級（Level）、高度（Height）與遞迴定義（Slide 10 ~ 14）**：
   - **層級（Level）**：節點距離根節點的邊數；**根節點為 Level 0**，其子節點為 Level 1，依此類推。
   - **高度（Height / Depth）**：最長路徑葉節點的層級加 1（即節點層數，空樹高度講義標註為 `-1 (0)`，Slide 11）。
   - **子樹（Subtree）**：樹具有天然的**遞迴定義**——樹要嘛是空樹，要嘛包含一個根節點與零或多棵互不相交的子樹；單一節點本身也是一棵子樹（Slide 12 ~ 14）。
4. **括號標記法（Parenthetical Listing，Slide 16 ~ 17）**：用左括號 `(` 表示進入下一層子樹、右括號 `)` 表示結束目前層級並回上一層（例如 `A ( B ( C D ) E ( F ) )`），常見於代數結構與樹序列化（Algorithm 7-1）。

#### 📐 關鍵公式 / 定理

- **節點數 $N$ 與分支數 $E$ 的關係**：因除根節點外每個節點入度皆為 1，故任一非空樹必滿足：
  $$E = N - 1$$
- **本課程之節點度數公式（Slide 4）**：
  $$\text{Degree}(v) = \text{Indegree}(v) + \text{Outdegree}(v)$$
  （根節點 $\text{Indegree} = 0$；所有非根節點 $\text{Indegree} = 1$。）

#### 💡 重要觀念提醒

- **課本定義差異警告**：
  1. 本講義（Forouzan / Gilberg 課本體系）規定 **Root 在 Level 0**，且 **Height = 最深葉子 Level + 1**（單一節點樹 Height = 1；空樹 Height = 0 或依邊數為 -1）。
  2. 本講義（Slide 7）將 **Internal node** 界定為「既不是 root 也不是 leaf 的中間節點」；考試作答請依蘇教授講義為準。

#### 📊 範例

**題目**：  
一棵樹的括號表示法為 `A ( B ( E F ) C G ( H ) )`，其中 `A` 為根節點。請寫出：  
(1) 節點 `E` 的層級（Level）與所有祖先（Ancestors）；  
(2) 節點 `B` 的入度、出度與總度數（依講義 Slide 4）；  
(3) 整棵樹的葉節點與高度（依講義 Slide 11）。

**解題步驟**：
1. 還原樹結構：根 `A` 有子節點 `B, C, G`；`B` 有子節點 `E, F`；`G` 有子節點 `H`。
2. `E` 距根 `A` 兩條邊 $\implies$ **Level = 2**；路徑為 `A → B → E`，祖先為 **`A, B`**。
3. `B` 有父節點 `A`（Indegree = 1）與子節點 `E, F`（Outdegree = 2），故總度數 $= 1 + 2 = \mathbf{3}$。
4. 葉節點（Outdegree = 0）：**`E, F, C, H`**；最深葉子在 Level 2，故樹高度 $= 2 + 1 = \mathbf{3}$。

<a id="q-sec-1"></a>

#### ✏️ 練習題

**Q1.** `[Medium]` 關於一般樹（Tree）的基本性質，下列敘述何者**正確**？  
(A) 位於同一層級（Level）的所有節點彼此必然互為兄弟節點（Siblings）  
(B) 非空樹中，每一個節點的入度（Indegree）皆必恰好為 1  
(C) 若一棵非空樹共有 15 個節點，則其有向分支（Branches）總數必恰好為 14 條  
(D) 一個沒有子節點的孤立葉節點無法構成合法的子樹（Subtree）

**Q2.** `[Medium]` 給定括號標記樹 `R ( X ( P Q ) Y ( S ( T ) ) Z )`，依本課程講義（Root 為 Level 0、Height = 最長路徑葉層級 + 1），請問該樹的內部節點（非根且非葉）有哪些？整棵樹的高度為多少？  
(A) 內部節點：`X, Y, S`；高度：4  
(B) 內部節點：`R, X, Y, S`；高度：3  
(C) 內部節點：`X, Y, S`；高度：3  
(D) 內部節點：`X, Y, Z`；高度：4

👉 [查看本節練習題答案與詳細解析](#ans-sec-1)

---

<a id="sec-2"></a>

### 7-2 二元樹結構、高度與平衡 (Binary Trees) 📄 [Slide 18 ~ 27 / PDF P.9 ~ P.14]

> 📍 **講義對應範圍**：[DS_Ch7.pdf](./../../Reference/NCU_Classes/資料結構/DS_Ch7.pdf) 7-2 Binary Trees — Slide 18 ~ 27 (PDF P.9 ~ P.14)  
> 🔗 **關聯**：[Trees_教材.md](./Trees_教材.md)（二元樹五大定理與 AVL 平衡旋轉）

#### 📌 核心概念

**二元樹（Binary Tree，Slide 18）**是每個節點最多只有**兩棵子樹**的有序樹（區分 **Left Subtree 左子樹** 與 **Right Subtree 右子樹**；空樹稱為 **Null Tree**）。每個節點結構包含「資料欄（Data）」與「左右兩個指標（Left Pointer, Right Pointer）」（Slide 27）。

1. **高度與節點數的極值邊界（Slide 21 ~ 22）**：
   - 給定 $N$ 個節點：
     - **最大高度（偏斜樹 Skewed Tree，全往單側長）**：$H_{\max} = N$（退化成鏈結串列，搜尋降為 $O(N)$）。
     - **最小高度（儘量塞滿每層）**：$H_{\min} = \lfloor \log_2 N \rfloor + 1$。
   - 給定高度 $H$（單節點 $H = 1$）：
     - **最少節點數**：$N_{\min} = H$。
     - **最多節點數**：$N_{\max} = 2^H - 1$。
2. **平衡因子（Balance Factor, $B$）與平衡二元樹（Slide 23 ~ 24）**：
   - 任一節點的平衡因子定義為左子樹高度減右子樹高度：**$B = H_L - H_R$**。
   - **嚴格平衡（Definition 1）**：$B = 0$ 且所有子樹亦平衡。
   - **通用平衡（Definition 2，AVL 樹標準）**：**$B \in \{-1, 0, +1\}$** 且**所有子樹也必須平衡**（Slide 24 教授特別提問 `Question: What is "it"?` —— 指的是「**樹中的每一個節點（子樹）**」，不能只檢查根節點！）。
3. **本課本超重要名詞對照：Complete vs. Nearly Complete（Slide 25 ~ 26）**：
   - **Complete Tree（其他多數書籍稱為 Full / Perfect Binary Tree 滿二元樹）**：在給定高度 $H$ 下擁有**最大節點數 $2^H - 1$**，最後一層完全填滿。
   - **Nearly Complete Tree（其他多數書籍稱為 Complete Binary Tree 完全二元樹）**：擁有給定節點數 $N$ 的**最小高度**，且最後一層的所有節點**由左至右連續靠左排列**（中間不得有空缺）。

#### 📐 關鍵公式 / 定理

$$H_{\max}(N) = N, \qquad H_{\min}(N) = \lfloor \log_2 N \rfloor + 1$$
$$N_{\min}(H) = H, \qquad N_{\max}(H) = 2^H - 1$$
$$\text{Balance Factor: } B = H_L - H_R \in \{-1, 0, +1\} \quad (\forall \text{ node in the tree})$$

#### 💡 重要觀念提醒

| 本課程講義名詞 (Forouzan / 蘇教授) | 其他常見教科書名詞 (Horowitz / CLRS) | 結構定義 |
| :--- | :--- | :--- |
| **Complete Tree** | **Full / Perfect Binary Tree**（滿二元樹） | 節點數恰好等於 $2^H - 1$，最後一層全滿 |
| **Nearly Complete Tree** | **Complete Binary Tree**（完全二元樹） | 高度最小，且最後一層節點**全數靠左連續對齊** |

> 💡 **考場保命提醒**：看到 Slide 24 的平衡定義務必確認「**整棵樹的每一棵子樹**」都滿足 $|H_L - H_R| \le 1$；如果根節點 $H_L = 3, H_R = 3$（$B = 0$），但左子樹本身是一條歪斜鏈（$B = +2$），整棵樹仍然**不平衡**！

#### 📊 範例

**題目**：  
一棵二元樹共有 $N = 100$ 個節點。請依本課程高度定義求出：(1) 該樹可能的最大高度與最小高度；(2) 若高度 $H = 5$，該樹成為本講義所稱「Complete Tree」時需有幾個節點？

**解題步驟**：
1. 最大高度：$H_{\max} = N = \mathbf{100}$（單側偏斜樹）。
2. 最小高度：因 $2^6 = 64 \le 100 < 128 = 2^7$，故 $\lfloor \log_2 100 \rfloor = 6 \implies H_{\min} = 6 + 1 = \mathbf{7}$。
3. 高度 $H = 5$ 的 Complete Tree（滿二元樹）節點數：$2^5 - 1 = 32 - 1 = \mathbf{31}$ 個節點。

<a id="q-sec-2"></a>

#### ✏️ 練習題

**Q1.** `[Medium]` 某二元樹共有 35 個節點。請問其最小可能高度（$H_{\min}$）與最大可能高度（$H_{\max}$）分別為多少？（單一節點樹高度為 1）  
(A) $H_{\min} = 5$；$H_{\max} = 35$  
(B) $H_{\min} = 6$；$H_{\max} = 35$  
(C) $H_{\min} = 6$；$H_{\max} = 34$  
(D) $H_{\min} = 7$；$H_{\max} = 35$

**Q2.** `[Hard]` 關於講義 Slide 24 ~ 26 的「平衡樹」與「Nearly Complete Tree」，下列敘述何者**正確**？  
(A) 只要根節點的平衡因子 $B = H_L - H_R = 0$，整棵二元樹就必然是平衡樹  
(B) 一棵具有 6 個節點且高度為 3 的二元樹，只要最後一層有 3 個節點，無論這 3 個節點放在哪個位置，都是 Nearly Complete Tree  
(C) 每一棵 Complete Tree（滿二元樹）同時也符合 Nearly Complete Tree 的條件  
(D) 若某節點左子樹高度為 1、右子樹高度為 3，其平衡因子為 $+2$，屬於平衡節點

👉 [查看本節練習題答案與詳細解析](#ans-sec-2)

---

<a id="sec-3"></a>

### 7-3 二元樹走訪演算法 (Binary Tree Traversals) 📄 [Slide 28 ~ 48 / PDF P.14 ~ P.24]

> 📍 **講義對應範圍**：[DS_Ch7.pdf](./../../Reference/NCU_Classes/資料結構/DS_Ch7.pdf) 7-3 Binary Tree Traversals — Slide 28 ~ 48 (PDF P.14 ~ P.24)  
> 🔗 **關聯**：[Chapter 4](./Chapter_4_教材.md)（遞迴呼叫堆疊 Call Stack）、[Chapter 5](./Chapter_5_教材.md)（BFS 佇列 FIFO 機制）

#### 📌 核心概念

**二元樹走訪（Traversal）**要求將樹中每個節點**恰好拜訪一次（once and only once）**。分為兩大派系：

1. **深度優先走訪（Depth-First Traversal, DFS，Slide 29 ~ 44）**：先深入走完一個子樹的所有後代，再處理下一個子樹；實作上仰賴 **Stack（或遞迴隱含的 Call Stack）**。以 `N` 代表根節點（Node）、`L` 代表左子樹（Left）、`R` 代表右子樹（Right），維持先左後右共有三種標準順序：
   - **前序走訪（Preorder, `NLR`，Slide 31 ~ 36）**：**根 → 左 → 右**（先印根，常用於複製樹或產生前序運算式）。講義圖 7-10 範例：`A B C D E F`。
   - **中序走訪（Inorder, `LNR`，Slide 37 ~ 40）**：**左 → 根 → 右**（根夾中間，在二元搜尋樹 BST 中會輸出由小到大排序結果）。講義圖 7-12 範例：`C B D A E F`。
   - **後序走訪（Postorder, `LRN`，Slide 41 ~ 44）**：**左 → 右 → 根**（最後印根，常用於安全釋放／刪除整棵樹節點或產生後序運算式）。講義圖 7-13 範例：`C D B F E A`。
2. **廣度優先走訪（Breadth-First / Level-Order Traversal, BFS，Slide 45 ~ 48）**：逐層由上而下、同層由左而右處理完所有節點後才進入下一層；實作上必須使用 **Queue（佇列）**（Algorithm 7-5）：
   - 起始將 `root` 放入佇列（或設為 `currentNode`），每處理一個節點，依序將其非空的**左子節點**、**右子節點**執行 `enqueue`，再 `dequeue` 下一個節點直到佇列為空。

#### 📐 關鍵公式 / 定理

- **時間與空間複雜度**（設節點數為 $N$、樹高為 $H$）：
  - **時間複雜度**：四種走訪（Pre / In / Post / BFS）皆為 **$O(N)$**（每節點拜訪一次）。
  - **輔助空間複雜度**：
    - DFS（遞迴 Stack）：**$O(H)$**（最差偏斜樹 $O(N)$，平衡樹 $O(\log N)$）。
    - BFS（Queue）：**$O(W)$**，$W$ 為樹的最大寬度（最差最後一層約 $N/2$，即 $O(N)$）。
- **唯一還原二元樹定理**：給定「**中序（LNR）**＋前序（NLR）」或「**中序（LNR）**＋後序（LRN）」可**唯一還原**原二元樹；但僅給「前序＋後序」**無法唯一決定**（單子樹無法分左右）。

#### 💡 重要觀念提醒

| 走訪名稱 | 順序代號 | 根節點出現位置 | 底層資料結構 | 經典實務用途 |
| :--- | :---: | :---: | :---: | :--- |
| **Preorder（前序）** | `NLR` | 序列**最前面** | Stack / Recursion | 樹結構複製、產生 Prefix 式 |
| **Inorder（中序）** | `LNR` | 左右子樹**正中間** | Stack / Recursion | BST 排序輸出、產生 Infix 式 |
| **Postorder（後序）** | `LRN` | 序列**最後面** | Stack / Recursion | 刪除/釋放整棵樹、產生 Postfix 式 |
| **Breadth-First（廣度）** | Level-by-Level | Level 0 最先出 | **Queue (FIFO)** | 層序輸出、無權重最短路徑 |

#### 📊 範例

**題目**：  
一棵二元樹的結構如下：根為 `A`；`A` 的左子為 `B`、右子為 `E`；`B` 的左子為 `C`、右子為 `D`；`E` 的右子為 `F`（即講義 Fig. 7-9）。請寫出四種走訪序列。

**解題步驟**：
- **Preorder (`NLR`)**：`A` → (`B C D`) → (`E F`) $\implies$ **`A B C D E F`**
- **Inorder (`LNR`)**：(`C B D`) → `A` → (`E F`) $\implies$ **`C B D A E F`**
- **Postorder (`LRN`)**：(`C D B`) → (`F E`) → `A` $\implies$ **`C D B F E A`**
- **Breadth-First（Queue 層序）**：Level 0 (`A`) → Level 1 (`B E`) → Level 2 (`C D F`) $\implies$ **`A B E C D F`**

<a id="q-sec-3"></a>

#### ✏️ 練習題

**Q1.** `[Hard]` 已知某二元樹的前序走訪（Preorder）結果為 `P Q R S T U`，中序走訪（Inorder）結果為 `R Q S P U T`。請問該二元樹的**後序走訪（Postorder）**與**廣度優先走訪（BFS）**結果各為何？  
(A) Postorder: `R S Q U T P`；BFS: `P Q T R S U`  
(B) Postorder: `R Q S U T P`；BFS: `P Q R S T U`  
(C) Postorder: `R S Q T U P`；BFS: `P Q T R S U`  
(D) Postorder: `S R Q U T P`；BFS: `P T Q U R S`

**Q2.** `[Medium]` 實作二元樹的深度優先走訪（DFS）與廣度優先走訪（BFS）時，最核心使用的輔助資料結構分別為何？  
(A) DFS 使用 Queue；BFS 使用 Stack  
(B) DFS 與 BFS 皆必須使用 Queue  
(C) DFS 使用 Stack（或系統呼叫堆疊）；BFS 使用 Queue  
(D) DFS 使用雜湊表；BFS 使用雙向鏈結串列

👉 [查看本節練習題答案與詳細解析](#ans-sec-3)

---

<a id="sec-4"></a>

### 7-4 運算式樹 (Expression Trees) 📄 [Slide 49 ~ 59 / PDF P.25 ~ P.30]

> 📍 **講義對應範圍**：[DS_Ch7.pdf](./../../Reference/NCU_Classes/資料結構/DS_Ch7.pdf) 7-4 Expression Trees — Slide 49 ~ 59 (PDF P.25 ~ P.30)  
> 🔗 **關聯**：[Chapter 4](./Chapter_4_教材.md)（中序轉後序、後序算式求值）

#### 📌 核心概念

**運算式樹（Expression Tree）**是將算術運算式以二元樹結構化表示的經典應用（Slide 49 ~ 50），具備四大核心性質：
1. 本身必為一棵**二元樹**（針對二元算術運算子 `+`, `-`, `*`, `/`）。
2. 每一個**葉節點（Leaf）**都是**運算元（Operand，如變數或常數）**。
3. **根節點與所有內部節點**都是**運算子（Operator）**。
4. 每一棵**子樹（Subtree）**都代表一個獨立的**子運算式（Subexpression）**，優先權越高（越先計算）的運算子位於樹的**越底層**，最後計算的運算子位於**根節點**！

##### 三種走訪對應三種算式（Slide 51 ~ 59）

- **中序走訪（Inorder `LNR`）$\to$ 中序式（Infix）**：**必須補括號！**每當進入一個非葉節點（運算子子樹）時，走訪左子樹前印 `(`、走訪右子樹後印 `)`，才能保證運算優先順序不失真（Slide 53 ~ 55，Algorithm 7-6）。
- **後序走訪（Postorder `LRN`）$\to$ 後序式（Postfix / RPN）**：**不需要括號**（Algorithm 7-7）。
- **前序走訪（Preorder `NLR`）$\to$ 前序式（Prefix / Polish）**：**不需要括號**（Algorithm 7-8）。

#### 📐 關鍵公式 / 定理

```text
algorithm infix (val tree <nodePointer>)
  if (tree not null)
    if (tree->token is operator)
      print (open parenthesis '(')
    infix (tree->left)
    print (tree->token)
    infix (tree->right)
    if (tree->token is operator)
      print (close parenthesis ')')
end infix
```

#### 💡 重要觀念提醒

- **考題常見錯誤**：畫運算式樹時，切記「**最後算的運算子當樹根**」！例如 $a + b \times c$ 中，因 $\times$ 優先於 $+$，所以 `+` 是根節點，左子為 `a`，右子為 `*(b, c)`。
- **為什麼後序式與前序式不需括號？**因為運算子相對於運算元的固定前後順序已唯一決定結合方式，不像中序式若去掉括號會把 $(a + b) \times c$ 誤解成 $a + b \times c$。

#### 📊 範例

**題目**：  
為運算式 `(A + B) * (C - D / E)` 建立運算式樹，並寫出其前序（Prefix）與後序（Postfix）表示法。

**解題步驟**：
1. 最後執行的是中間的 `*`，故 `*` 為根節點。
2. 左子樹為 `A + B`：根 `+`，左 `A`、右 `B`。
3. 右子樹為 `C - D / E`：因 `/` 優先於 `-`，故 `-` 為右子樹根，左 `C`，右為 `/(D, E)`。
4. 走訪結果：
   - **Prefix（Preorder `NLR`）**：`* + A B - C / D E`
   - **Postfix（Postorder `LRN`）**：`A B + C D E / - *`

<a id="q-sec-4"></a>

#### ✏️ 練習題

**Q1.** `[Medium]` 針對合法的二元運算式樹（僅含二元算術運算子），下列敘述何者**錯誤**？  
(A) 所有運算元（Operands）都必須位於葉節點  
(B) 對運算式樹進行後序走訪（Postorder）可得不需括號的後序式（Postfix）  
(C) 若對運算式樹執行單純的中序走訪（不加括號），永遠能精準還原原本運算式的計算優先權  
(D) 運算優先權最低（最後才執行）的運算子會位於樹的根節點

**Q2.** `[Medium]` 若一棵運算式樹的後序走訪結果為 `8 2 3 * + 4 -`，請問此運算式樹的根節點是什麼運算子？整個運算式的求值結果為何？  
(A) 根節點為 `-`；求值結果為 `10`  
(B) 根節點為 `+`；求值結果為 `10`  
(C) 根節點為 `-`；求值結果為 `26`  
(D) 根節點為 `*`；求值結果為 `10`

👉 [查看本節練習題答案與詳細解析](#ans-sec-4)

---

<a id="sec-5"></a>

### 7-5 一般樹轉換與動態增刪 (General Trees) 📄 [Slide 60 ~ 67 / PDF P.30 ~ P.34]

> 📍 **講義對應範圍**：[DS_Ch7.pdf](./../../Reference/NCU_Classes/資料結構/DS_Ch7.pdf) 7-5 General Trees — Slide 60 ~ 67 (PDF P.30 ~ P.34)  
> 🔗 **關聯**：[Trees_教材.md](./Trees_教材.md)（森林轉二元樹與還原）

#### 📌 核心概念

**一般樹（General Tree，Slide 60）**不限制每個節點的出度（可有任意多個子節點）。為了在記憶體中以統一的固定雙指標結構儲存，電腦科學常將一般樹轉換為等價的二元樹：

1. **一般樹轉二元樹：左長子、右兄弟表示法（Left-Child Right-Sibling, LCRS，Slide 60 ~ 61）**：
   - 每個節點只保留兩種關係指標：
     - **左指標（`left`）**：指向該節點的**第一個子節點（Parent-to-First-Child）**。
     - **右指標（`right`）**：指向該節點的**下一個兄弟節點（Sibling-to-Next-Sibling）**。
   - **轉換三步驟口訣**：
     1. 同一父節點的所有兄弟之間連水平線。
     2. 每個父節點**只保留指向最左邊長子的連線**，刪除指向其餘子節點的舊連線。
     3. 將圖形順時針旋轉 45 度，原父子線成左斜邊、原兄弟線成右斜邊（注意：**單一一般樹轉出的二元樹，其根節點必無右子樹！**）。
2. **一般樹的三種插入規則（給定目標父節點，Slide 62 ~ 66）**：
   - **FIFO 插入（Slide 63）**：新節點插入在該父節點之**兄弟串列的尾端**（類似 Queue Enqueue，需沿 `right` 指標走到尾端）。
   - **LIFO 插入（Slide 64）**：新節點直接插入在**兄弟串列的開頭**，成為父節點新的第一個子節點（`newNode->right = parent->left; parent->left = newNode`），時間 $O(1)$。
   - **Key-Sequenced 鍵值排序插入（Slide 65 ~ 66）**：從父節點的第一個子節點出發，沿 `right`（兄弟指標）找到依鍵值排序的正確位置後插入並維護前後連結。
3. **一般樹的刪除規則（Slide 67）**：
   - 基本安全準則：**只有葉節點（Leaf）可以被直接刪除**。
   - 若嘗試刪除仍有子節點的內部節點，系統應回報錯誤並要求使用者先刪除其子節點（或由應用程式採後序遞迴先清空所有子孫節點後再刪除該節點）。

#### 📐 關鍵公式 / 定理

- **單一一般樹轉二元樹不變量**：因一般樹的根節點沒有兄弟，轉換成 LCRS 二元樹後，**根節點的右指標必為 `null`**（若有右子樹，代表原圖是由多棵樹組成的「森林 Forest」）。

#### 💡 重要觀念提醒

| 插入模式 | 在兄弟串列中的插入位置 | 實作指標操作特性 | 適用情境 |
| :--- | :--- | :--- | :--- |
| **FIFO Insertion** | 兄弟串列**最尾端** | 沿 `right` 走到尾端接上（同佇列） | 維持子節點加入先後順序 |
| **LIFO Insertion** | 兄弟串列**最前端** | 直接掛在 `parent->left`（同堆疊，$O(1)$） | 需反序處理最新加入之兄弟 |
| **Key-Sequenced** | 依鍵值大小插入對應位置 | 沿 `right` 搜尋排序位置後插入 | 需保持同層兄弟有序（如目錄依字母排） |

#### 📊 範例

**題目**：  
一棵一般樹中，根 `A` 有三個子節點依序為 `B, C, D`；`B` 有兩個子節點 `E, F`；`D` 有一個子節點 `G`。請以左長子右兄弟法（LCRS）轉成二元樹，並列出每個節點的 `(left, right)` 指標。

**解題步驟**：
- `A`：長子 `B`，無兄弟 $\implies$ `(B, null)`
- `B`：長子 `E`，右兄弟 `C` $\implies$ `(E, C)`
- `C`：無子，右兄弟 `D` $\implies$ `(null, D)`
- `D`：長子 `G`，無右兄弟 $\implies$ `(G, null)`
- `E`：無子，右兄弟 `F` $\implies$ `(null, F)`
- `F`：`(null, null)`；`G`：`(null, null)`。
（驗算：原本 7 個節點，轉換後仍是 7 個節點，且根 `A` 的右子樹確為 `null`。）

<a id="q-sec-5"></a>

#### ✏️ 練習題

**Q1.** `[Medium]` 將一棵非空的一般樹（單一棵樹，非森林）利用「左長子、右兄弟（Left-Child Right-Sibling）」法轉換為二元樹後，下列哪項特徵**必然成立**？  
(A) 轉換後的二元樹必然是平衡二元樹  
(B) 轉換後二元樹的根節點一定沒有左子樹  
(C) 轉換後二元樹的根節點一定沒有右子樹  
(D) 原本一般樹的所有葉節點，在二元樹中都還是葉節點

**Q2.** `[Medium]` 在以左長子右兄弟（LCRS）實作的一般樹中，若對父節點 `P`（已有子節點依序 `C1 → C2`）執行 **LIFO 插入**新節點 `C3`，則插入後 `P` 的左子節點與 `C3` 的右兄弟指標分別指向誰？  
(A) `P->left = C1`；`C3->right = null`  
(B) `P->left = C3`；`C3->right = C1`  
(C) `P->left = C3`；`C3->right = C2`  
(D) `P->left = C2`；`C3->right = C1`

👉 [查看本節練習題答案與詳細解析](#ans-sec-5)

---

<a id="sec-6"></a>

### 7-6 霍夫曼編碼與資料壓縮 (Huffman Code) 📄 [Slide 68 ~ 76 / PDF P.34 ~ P.38]

> 📍 **講義對應範圍**：[DS_Ch7.pdf](./../../Reference/NCU_Classes/資料結構/DS_Ch7.pdf) 7-6 Huffman Code — Slide 68 ~ 76 (PDF P.34 ~ P.38)  
> 🔗 **關聯**：[Trees_教材.md](./Trees_教材.md)（最佳二元樹與加權路徑長度 WPL）

#### 📌 核心概念

1. **定長編碼的浪費（Slide 68）**：
   - **ASCII**：每個字元固定使用 **7 bits**。
   - **EBCDIC**：每個字元固定使用 **8 bits**。
   - 缺點：出現頻率極高的字母（如 `E`）與極罕見的字母（如 `Z`）佔用一樣多的位元，造成儲存與傳輸空間浪費。
2. **霍夫曼編碼（Huffman Code，Slide 69 ~ 70）**：
   - 屬於**無失真變長資料壓縮（Lossless Variable-Length Compression）**與**前綴碼（Prefix Code，任一字元編碼絕非另一字元編碼的前綴，故解碼無歧義）**。
   - 核心原則：**出現頻率（Weight）越高的字元，給越短的位元碼；頻率越低的字元，給越長的位元碼**。
3. **霍夫曼樹貪婪建樹三步驟（Slide 71 ~ 74）**：
   - **Step 1**：將所有字元依其權重（出現頻率）排列成一列（由大到小或由小到大）。
   - **Step 2**：從目前所有尚未合併的節點中，挑選**權重最小的兩個節點**合併為一個新的父節點，其權重等於**兩子節點權重總和**。
   - **Step 3**：將新節點放回集合中，**重複 Step 2**，直到所有節點合併成唯一一棵樹為止。
4. **0 / 1 編碼指派規則（Slide 75 ~ 76）**：
   - 每個分支：**左分支標記 `0`**、**右分支標記 `1`**。
   - 從根節點走到各字元葉節點沿途經過的 `0`/`1` 序列，即為該字元的霍夫曼碼（所有字元皆必位於**葉節點**）。

#### 📐 關鍵公式 / 定理

- **加權外部路徑長度（Weighted Path Length, WPL）＝ 總編碼位元數**：
  $$\text{WPL} = \sum_{i=1}^{k} w_i \cdot l_i$$
  其中 $w_i$ 為字元 $i$ 的出現次數（或頻率），$l_i$ 為字元 $i$ 到根節點的路徑長度（編碼位元數）。霍夫曼演算法保證產生的二元樹具有**最小的 WPL**！
- **平均每位元組長（Average Code Length）**：若 $w_i$ 為機率百分比（$\sum w_i = 1$），則平均碼長即為 $\sum w_i \cdot l_i$ bits/char。

#### 💡 重要觀念提醒

- **重要特性檢查**：
  1. 霍夫曼樹中**不會有任何出度為 1 的節點**（每個內部節點必有 2 個子節點）；若有 $k$ 個字元（葉節點），則內部節點數必為 $k - 1$，總節點數必為 **$2k - 1$**。
  2. **霍夫曼碼不必然唯一**（若同權重或左右互換，可能產生不同編碼字串），但**最小加權路徑長度（WPL）永遠唯一**！

#### 📊 範例

**題目**：  
某份文件僅包含 4 種字元，出現頻率為：`A: 45%`, `B: 30%`, `C: 15%`, `D: 10%`。請建構霍夫曼樹（每次合併採小者置左或依序置左 `0`、右 `1`），求出各字元編碼與平均碼長，並比較 2-bit 定長編碼的壓縮省幅。

**解題步驟**：
1. 排序：`D(10), C(15), B(30), A(45)`。
2. 合併最小兩者 `D(10)` 與 `C(15)` $\to$ `N1(25)`；剩餘：`N1(25), B(30), A(45)`。
3. 合併最小兩者 `N1(25)` 與 `B(30)` $\to$ `N2(55)`；剩餘：`A(45), N2(55)`。
4. 合併 `A(45)` 與 `N2(55)` $\to$ `Root(100)`。
5. 編碼（左 `0` 右 `1`，小者放左）：
   - `A` = `0`（1 bit）
   - `B` = `11`（2 bits）
   - `C` = `101`（3 bits）
   - `D` = `100`（3 bits）
6. **平均碼長（WPL）**：
   $$0.45 \times 1 + 0.30 \times 2 + 0.15 \times 3 + 0.10 \times 3 = 0.45 + 0.60 + 0.45 + 0.30 = \mathbf{1.80 \text{ bits/char}}$$
   相較 2-bit 定長編碼節省了 $\dfrac{2.00 - 1.80}{2.00} = \mathbf{10\%}$ 空間！

<a id="q-sec-6"></a>

#### ✏️ 練習題

**Q1.** `[Hard]` 某訊息包含 5 個符號，出現次數分別為：`A: 5`, `B: 9`, `C: 12`, `D: 13`, `E: 45`。請問建構霍夫曼樹後，**總編碼位元數（最小 WPL）**以及整棵霍夫曼樹的**總節點數**各為多少？  
(A) WPL = 165 bits；總節點數 = 9  
(B) WPL = 162 bits；總節點數 = 9  
(C) WPL = 162 bits；總節點數 = 10  
(D) WPL = 168 bits；總節點數 = 9

**Q2.** `[Medium]` 關於霍夫曼編碼（Huffman Code），下列敘述何者**錯誤**？  
(A) 所有待編碼的原始字元都必然位於霍夫曼樹的葉節點上  
(B) 頻率越高的字元距離根節點越近，獲得的位元碼越短  
(C) 給定一組字元權重後，任何合法的霍夫曼樹都必然對應唯一的編碼字串（不可能有多種等價編碼）  
(D) 霍夫曼編碼屬於前綴碼（Prefix Code），解碼時不會發生碼字邊界歧義

👉 [查看本節練習題答案與詳細解析](#ans-sec-6)

---

## 📋 本章重點速記表

| # | 觀念 | 講義出處 | 一句話定義 | 核心公式 / 規格 |
| :-- | :----- | :---: | :---------- | :--------- |
| 1 | 樹分支與度數 | 7-1 / Slide 3~6 (P.2~3) | 非空樹根入度為 0、其餘入度為 1；講義定義度數為入度加出度 | $E = N - 1$；$\text{Deg} = \text{In} + \text{Out}$ |
| 2 | 二元樹高度邊界 | 7-2 / Slide 18~22 (P.9~11) | $N$ 節點最高為偏斜樹，最低為近滿二元樹 | $H_{\max} = N$；$H_{\min} = \lfloor \log_2 N \rfloor + 1$ |
| 3 | 平衡二元樹 | 7-2 / Slide 23~24 (P.12) | 樹中**每個節點**左右子樹高度差皆在 $\{-1, 0, +1\}$ 內 | $B = H_L - H_R \in \{-1, 0, +1\}$ |
| 4 | Complete vs. Nearly Complete | 7-2 / Slide 25~26 (P.13) | 講義 Complete＝滿（$2^H-1$）；Nearly Complete＝最後層靠左滿 | $N_{\max}(H) = 2^H - 1$ |
| 5 | 四大走訪 | 7-3 / Slide 28~48 (P.14~24) | DFS 三種用 Stack/遞迴；BFS 層序用 Queue，時間皆線性 | Time $O(N)$；中序＋前/後序可唯一還原 |
| 6 | 運算式樹 | 7-4 / Slide 49~59 (P.25~30) | 葉子皆運算元、根與內部皆運算子；中序輸出必須補括號 | `LNR`=Infix、`LRN`=Postfix、`NLR`=Prefix |
| 7 | 一般樹轉二元樹 | 7-5 / Slide 60~67 (P.30~34) | 左指標指長子、右指標指右兄弟；單樹轉換後根無右子樹 | LIFO 頭插 $O(1)$；刪除限葉節點 |
| 8 | 霍夫曼樹 | 7-6 / Slide 68~76 (P.34~38) | 每次合併最小兩權重節點，左 `0` 右 `1`，最小化 WPL | $\text{WPL} = \sum w_i l_i$；總節點 $= 2k - 1$ |

---

## 🃏 考前速查卡片

| 正面 (問題) | 背面 (答案) |
| :----------- | :----------- |
| 同一層級（Level）的兩個節點一定是兄弟（Siblings）嗎？ | 不是！兄弟必須擁有「相同的父節點」；兄弟必同層，但同層未必是兄弟。 |
| 蘇教授講義中的 `Complete Tree` 與 `Nearly Complete Tree` 各對應一般教材的什麼？ | `Complete Tree` = Full/Perfect Binary Tree（滿二元樹，$2^H-1$）；`Nearly Complete Tree` = Complete Binary Tree（完全二元樹，最後一層靠左連續）。 |
| 為什麼僅檢查根節點的 Balance Factor 為 0 不足以判定整棵樹平衡？ | 因為平衡條件是遞迴定義的，樹中「每一棵子樹」的平衡因子都必須落在 $\{-1, 0, +1\}$ 內。 |
| 運算式樹用哪種走訪輸出時**必須加上括號**？ | **Inorder（中序走訪）**！Preorder（前序）與 Postorder（後序）皆不需要括號。 |
| 單一棵一般樹以左長子右兄弟（LCRS）轉成二元樹後，根節點有什麼必然特徵？ | 根節點的**右子樹必然為空（`null`）**，因為原樹的根節點沒有兄弟。 |
| 有 $k$ 個不同字元時，建出的霍夫曼樹共有幾個節點？ | 葉節點 $k$ 個 ＋ 合併產生的內部節點 $k - 1$ 個 ＝ 總共 **$2k - 1$ 個節點**。 |

---

## ⚠️ 本章常見考試陷阱

1. **混淆 `Complete` 與 `Nearly Complete`（Slide 25）**：本課本把「滿二元樹（$2^H - 1$）」叫 Complete Tree、把「最後一層靠左填滿」叫 Nearly Complete Tree，答題務必先辨認題目採用的教科書體系。
2. **計算節點 `Degree` 漏加 `Indegree`（Slide 4）**：講義明確寫 `Degree = Indegree + Outdegree`，所以非根葉節點依講義度數為 `1` 而非 `0`（但若題目特別問 `Outdegree` 則為 `0`）。
3. **誤以為一般樹的葉節點轉成 LCRS 二元樹後仍是葉節點**：錯！若原葉節點有右兄弟，轉換後它的 `right` 指標會指向右兄弟，在二元樹中就不再是葉節點了。
4. **給定前序＋後序嘗試唯一還原二元樹**：若樹中有只具單一子節點的節點，前序與後序無法分辨該子節點是左子還是右子，必須搭配**中序（Inorder）**才能唯一還原。
5. **計算霍夫曼 WPL 時忘記把「每次合併出的新節點權重」加總**：小技巧——**最小 WPL 剛好等於所有非葉（內部）節點的權重總和**，考場可用此法 5 秒驗算！

---

## 🔑 本章練習題答案與詳細解析 (Answer Key)

<a id="ans-sec-1"></a>

### 7-1 解答（[回到題目](#q-sec-1) ｜ [返回架構圖](#tree-diagram)）

- **Q1 答案：(C)**
  - **解析**：非空樹中根節點入度為 0、其餘 $N - 1$ 個節點入度各為 1，故邊數 $E = 15 - 1 = 14$，(C) 正確。
  - **錯誤選項**：(A) 同層節點可能是堂兄弟，不一定是親兄弟；(B) 根節點入度為 0；(D) Slide 12 明言「單一節點本身即是一棵子樹」。

- **Q2 答案：(A)**
  - **解析**：還原層級：Level 0 = `R`；Level 1 = `X, Y, Z`；Level 2 = `P, Q, S`；Level 3 = `T`。
  - 內部節點（非根且非葉）：`X`（有子 `P, Q`）、`Y`（有子 `S`）、`S`（有子 `T`），共 `X, Y, S`。最長路徑葉子 `T` 在 Level 3，故高度 $= 3 + 1 = \mathbf{4}$。

<a id="ans-sec-2"></a>

### 7-2 解答（[回到題目](#q-sec-2) ｜ [返回架構圖](#tree-diagram)）

- **Q1 答案：(B)**
  - **解析**：$H_{\max} = N = 35$；因 $2^5 = 32 \le 35 < 64 = 2^6$，故 $\lfloor \log_2 35 \rfloor = 5 \implies H_{\min} = 5 + 1 = \mathbf{6}$。

- **Q2 答案：(C)**
  - **解析**：Complete Tree（滿二元樹）具最小高度且最後一層全滿（自然靠左無空缺），故必為 Nearly Complete Tree。
  - **錯誤選項**：(A) 必須所有子樹皆平衡；(B) Nearly Complete 要求最後一層的 3 個節點**必須靠左連續排列**，不能跳空；(D) $B = 1 - 3 = -2$，且絕對值超過 1 故**不平衡**。

<a id="ans-sec-3"></a>

### 7-3 解答（[回到題目](#q-sec-3) ｜ [返回架構圖](#tree-diagram)）

- **Q1 答案：(A)**
  - **解析**：
    1. 前序 `P Q R S T U` $\implies$ 根為 `P`。
    2. 中序 `R Q S | P | U T` $\implies$ 左子樹 `{R, Q, S}`、右子樹 `{U, T}`。
    3. 左子樹前序 `Q R S`、中序 `R Q S` $\implies$ 根 `Q`，左 `R`、右 `S`。
    4. 右子樹前序 `T U`、中序 `U T` $\implies$ 根 `T`，左 `U`、右空。
    5. 故 **Postorder (`LRN`)** = `(R S Q) (U T) P` = **`R S Q U T P`**；**BFS（層序）** = `P` → `Q T` → `R S U` = **`P Q T R S U`**。

- **Q2 答案：(C)**
  - **解析**：DFS（Pre/In/Post）仰賴 Stack（或遞迴呼叫堆疊），BFS（Level-order）仰賴 Queue（FIFO），見 Slide 45。

<a id="ans-sec-4"></a>

### 7-4 解答（[回到題目](#q-sec-4) ｜ [返回架構圖](#tree-diagram)）

- **Q1 答案：(C)**
  - **解析**：單純中序走訪若不於每棵運算子子樹前後加上 `(` 與 `)`，會遺失括號結構導致優先權錯亂（例如 `(A + B) * C` 印成 `A + B * C`），故 (C) 錯誤。

- **Q2 答案：(A)**
  - **解析**：後序式最後一個字元必為整棵運算式樹的根節點，即 **`-`**。依後序求值：`2 * 3 = 6` $\to$ `8 + 6 = 14` $\to$ `14 - 4 = 10`。

<a id="ans-sec-5"></a>

### 7-5 解答（[回到題目](#q-sec-5) ｜ [返回架構圖](#tree-diagram)）

- **Q1 答案：(C)**
  - **解析**：因單一棵一般樹的根節點沒有兄弟，故轉成 LCRS 二元樹後根節點的 `right` 指標必為 `null`（無右子樹）。
  - **陷阱說明**：(D) 是經典陷阱——原一般樹的葉節點若有右兄弟，在 LCRS 二元樹中會有右子節點，因而不再是葉節點。

- **Q2 答案：(B)**
  - **解析**：LIFO 插入（Slide 64）將新節點 `C3` 插入在兄弟串列開頭：`C3` 成為 `P` 新的第一個子節點（`P->left = C3`），並由 `C3` 的右兄弟指標串接原本的第一個子節點 `C1`（`C3->right = C1`）。

<a id="ans-sec-6"></a>

### 7-6 解答（[回到題目](#q-sec-6) ｜ [返回架構圖](#tree-diagram)）

- **Q1 答案：(B)**
  - **解析**：逐步合併最小兩權重：
    1. `A(5) + B(9) = 14` $\implies$ 集合 `{12, 13, 14, 45}`
    2. `C(12) + D(13) = 25` $\implies$ 集合 `{14, 25, 45}`
    3. `14 + 25 = 39` $\implies$ 集合 `{39, 45}`
    4. `39 + 45 = 84`（根節點）
  - **WPL 驗算（雙重確認）**：
    - 逐葉計算：`E(45)` 深度 1（$45 \times 1 = 45$）、`C(12)` 與 `D(13)` 深度 3（$(12 + 13) \times 3 = 75$）、`A(5)` 與 `B(9)` 深度 3（$(5 + 9) \times 3 = 42$），總 $\text{WPL} = 45 + 75 + 42 = \mathbf{162\text{ bits}}$。
    - 內部節點權重總和速算法：$14 + 25 + 39 + 84 = \mathbf{162\text{ bits}}$。
  - **總節點數**：$k = 5$ 個葉節點加上 $k - 1 = 4$ 個內部節點，總計 $2k - 1 = \mathbf{9}$ 個節點，故選 **(B)**。

- **Q2 答案：(C)**
  - **解析**：霍夫曼樹的**最小 WPL 唯一**，但左右子樹交換或相同權重挑選順序不同皆可能產生不同但等價的最佳編碼字串，故 (C) 錯誤。

---

## 📊 本章練習題統計

| 難度 | 題數 |
| :----- | :----- |
| Easy | 0 |
| Medium | 9 |
| Hard | 3 |
| **合計** | **12** |
