# Chapter 4: Stacks — ADT, Implementations & Classic Applications (堆疊結構與應用)

> 📚 **課程名稱**：資料結構 (Data Structures)  
> 📖 **對應章節**：Chapter 4 Stacks (4-1 Basic Stack Operations ~ 4-5 Stack ADT ─ Array Implementation)  
> 👨‍🏫 **授課教師**：蘇昆良 教授 (Kuen-Liang Sue, NCU IM)  
> 📄 **參考講義**：[DS_Ch4.pdf](./../../Reference/NCU_Classes/資料結構/DS_Ch4.pdf)（全 42 頁 / 84 投影片 / Slide 1 ~ 84）  
> 🔖 **先修觀念**：[Chapter 1 演算法複雜度與 ADT](./Chapter_1_教材.md)、[Chapter 3 鏈結串列實作](./Chapter_3_教材.md)、C++ 指標與動態記憶體配置

---

## 🗺️ 知識架構總覽 (Tree Diagram)

```mermaid
flowchart LR
    Root(["Chapter 4: Stacks 堆疊結構與應用<br>📄 Slide 1 ~ 84 (PDF P.1 ~ P.42)"])

    Root --> Sec1["4-1 堆疊抽象資料型態與基本操作<br>(Basic Stack Operations)<br>📄 Slide 3 ~ 13 (PDF P.2 ~ P.7)"]
    Sec1 --> Sub1_1["LIFO 原理與結構模型<br>(Last-In First-Out & Top Pointer)"]
    Sec1 --> Sub1_2["三大核心操作與異常邊界<br>(Push / Pop / StackTop / Overflow & Underflow)"]

    Root --> Sec2["4-2 & 4-4~4-5 鏈結、ADT 與陣列實作<br>(Linked List, Stack ADT & Array Implementations)<br>📄 Slide 14~37, 78~84 (PDF P.7~19, P.39~42)"]
    Sec2 --> Sub2_1["4-2 鏈結串列實作演算法<br>(Stack Head & O(1) Top Insert/Delete)"]
    Sec2 --> Sub2_2["4-4 ~ 4-5 Stack ADT 與循序陣列實作<br>(Top Index, Overflow & Underflow)"]
    Sec2 --> Sub2_3["雙結構效能與空間權衡<br>(Time Complexity & Overhead Tradeoffs)"]

    Root --> Sec3["4-3 (中) 經典應用：算式解析與轉換<br>(Postponement: Infix to Postfix & Evaluation)<br>📄 Slide 49 ~ 66 (PDF P.25 ~ P.33)<br>附 Reversing Data: Slide 38 ~ 44 (PDF P.19 ~ P.22)"]
    Sec3 --> Sub3_1["後序算式求值演算法<br>(Postfix / RPN Evaluation Algorithm)"]
    Sec3 --> Sub3_2["中序轉後序演算法<br>(Infix to Postfix & Precedence Stack)"]
    Sec3 --> Sub3_3["運算子優先權規則<br>(In-Stack vs In-Coming Priority, ICP/ISP)"]

    Root --> Sec4["4-3 (前/後) 經典應用：括號對稱與回溯搜尋<br>(Parsing, Backtracking & Call Stack)<br>📄 Slide 45~48, 67~77 (PDF P.23~24, P.34~39)"]
    Sec4 --> Sub4_1["符號對稱性檢查演算法<br>(Balanced Parentheses Parsing)"]
    Sec4 --> Sub4_2["迷宮與八皇后回溯演算法<br>(Goal Seeking & Eight Queens Backtracking)"]
    Sec4 --> Sub4_3["系統呼叫堆疊與活動紀錄<br>(Activation Record & Call Stack Frame)"]

    click Sec1 href "#sec-1" "👉 點擊前往 4-1 堆疊抽象資料型態與基本操作"
    click Sec2 href "#sec-2" "👉 點擊前往 4-2 & 4-4~4-5 堆疊之鏈結串列與陣列實作"
    click Sec3 href "#sec-3" "👉 點擊前往 4-3 經典應用：算式解析與轉換"
    click Sec4 href "#sec-4" "👉 點擊前往 4-3 經典應用：括號對稱與回溯搜尋"
```

<a id="tree-diagram"></a>

### 🎯 本章學習進度檢核 (完成後打勾，建立成就反饋)

- [ ] [4-1 堆疊抽象資料型態與基本操作 (LIFO, Push, Pop, StackTop, IsEmpty, IsFull) 📄 (Slide 3 ~ 13 / PDF P.2 ~ P.7)](#sec-1)
- [ ] [4-2 & 4-4~4-5 堆疊之鏈結串列、ADT 與陣列實作 (Linked Stack vs Array Stack, Memory & Overflow) 📄 (Slide 14 ~ 37, 78 ~ 84 / PDF P.7 ~ P.19, P.39 ~ P.42)](#sec-2)
- [ ] [4-3 (中) 經典應用：算式解析與轉換 (Postfix Evaluation, Infix-to-Postfix, ICP/ISP；含 Reversing Data S38~44) 📄 (Slide 49 ~ 66 / PDF P.25 ~ P.33)](#sec-3)
- [ ] [4-3 (前/後) 經典應用：括號對稱與回溯搜尋 (Balanced Delimiters, Goal Seeking, Eight Queens, Activation Records) 📄 (Slide 45 ~ 48, 67 ~ 77 / PDF P.23 ~ P.24, P.34 ~ P.39)](#sec-4)

---

## 📖 知識點教材

<a id="sec-1"></a>

### 4-1 堆疊抽象資料型態與基本操作 (Basic Stack Operations) 📄 [Slide 3 ~ 13 / PDF P.2 ~ P.7]

> 📍 **講義對應範圍**：[DS_Ch4.pdf](./../../Reference/NCU_Classes/資料結構/DS_Ch4.pdf) 4-1 Basic Stack Operations — Slide 3 ~ 13 (PDF P.2 ~ P.7)

#### 📌 核心概念

堆疊（Stack）是一種特殊的**受限型線性串列（Restricted Linear List）**。在堆疊中，**所有資料的插入（Insertion）與刪除（Deletion）操作都被嚴格限制在串列的同一端進行**，這一端被稱為**頂端（Top）**；而另一端固定封閉，稱為**底端（Bottom）**。
這種存取特性賦予了堆疊**後進先出（LIFO, Last-In First-Out）**的核心運作準則：最晚被放進堆疊的元素，將會是最早被取出移出的元素。

#### 📐 關鍵公式 / 定理

1. **五大核心操作合約 (Core Operations)**：
   - `createStack()`：初始化一個空堆疊。
   - `push(item)`：將新元素 `item` 置入堆疊頂端。若堆疊已無剩餘空間，產生 **Stack Overflow（堆疊溢位）**。
   - `pop()`：將頂端元素自堆疊中移出並回傳。若堆疊為空，產生 **Stack Underflow（堆疊下溢）**。
   - `stackTop() / peek()`：檢視並回傳頂端元素的值，**但完全不修改或刪除堆疊內容**。
   - `emptyStack()`：檢查堆疊是否為空（回傳 Boolean）。
   - `fullStack()`：檢查堆疊是否已達容量上限（回傳 Boolean）。

2. **堆疊元素存取順序數學特性**：
   若元素以順序 $\langle 1, 2, 3, \dots, n \rangle$ 依序進入堆疊（允許在 Push 之間隨機插入 Pop 操作），所能產生的相異輸出排列總數符合**卡特蘭數（Catalan Number）**：
   $$C_n = \frac{1}{n + 1} \binom{2n}{n} = \frac{(2n)!}{(n + 1)! \, n!}$$
   *考題高頻特性*：若輸入序列為 $1, 2, 3$，輸出序列絕不可能為 `3, 1, 2`（因為 3 先出代表 1 與 2 仍在堆疊中，2 必然在 1 的上方，只能先出 2 再出 1）。

#### 💡 重要觀念提醒

| 操作名稱 | 邊界檢查責任 | 失敗狀況 | 時間複雜度 |
| :--- | :--- | :--- | :---: |
| **push(item)** | 必須先檢查 `isFull()` | Stack Overflow（溢位） | $O(1)$ |
| **pop()** | 必須先檢查 `isEmpty()` | Stack Underflow（下溢） | $O(1)$ |
| **stackTop()** | 必須先檢查 `isEmpty()` | 回傳錯誤代碼或引發異常 | $O(1)$ |

#### 📊 範例

**【題目】** 某空堆疊容量為 4。現依序執行以下操作：
`Push(A)`, `Push(B)`, `Push(C)`, `Pop()`, `Push(D)`, `Push(E)`, `StackTop()`, `Pop()`, `Pop()`。
請畫出每一步驟的堆疊內部內容，並寫出所有被 `Pop()` 出來的元素順序。

**【逐步解題】**

1. `Push(A)` $\implies \text{Stack: } [A] \quad (\text{Top} = A)$
2. `Push(B)` $\implies \text{Stack: } [A, B] \quad (\text{Top} = B)$
3. `Push(C)` $\implies \text{Stack: } [A, B, C] \quad (\text{Top} = C)$
4. `Pop()` $\implies$ 移除 $C$，輸出 **$C$**，$\text{Stack: } [A, B]$
5. `Push(D)` $\implies \text{Stack: } [A, B, D] \quad (\text{Top} = D)$
6. `Push(E)` $\implies \text{Stack: } [A, B, D, E] \quad (\text{Top} = E)$
7. `StackTop()` $\implies$ 僅讀取 $E$，堆疊不變：$[A, B, D, E]$
8. `Pop()` $\implies$ 移除 $E$，輸出 **$E$**，$\text{Stack: } [A, B, D]$
9. `Pop()` $\implies$ 移除 $D$，輸出 **$D$**，$\text{Stack: } [A, B]$

- **Pop 出的元素順序為：$C, E, D$**。

<a id="q-sec-1"></a>

#### ✏️ 練習題

**Q1.** [Medium] 若輸入序列為 $A, B, C, D$，且在進入堆疊的過程中可以隨時 Pop，下列哪一個輸出序列是**不可能**出現的合法排列？
(A) $B, A, D, C$  
(B) $C, B, D, A$  
(C) $D, C, A, B$  
(D) $A, B, C, D$  

**Q2.** [Hard] 某堆疊以陣列實作，若 $n = 4$ 個元素依序 push 入堆疊，理論上所有可能產生的合法 pop 輸出排列組合總共有幾種？
(A) 12 種  
(B) 14 種  
(C) 16 種  
(D) 24 種  

👉 [查看本節練習題答案與詳細解析](#ans-sec-1)

---

<a id="sec-2"></a>

### 4-2 & 4-4~4-5 堆疊之鏈結串列、ADT 與陣列實作 (Linked List, Stack ADT & Array Implementations) 📄 [Slide 14 ~ 37, 78 ~ 84 / PDF P.7 ~ P.19, P.39 ~ P.42]

> 📍 **講義對應範圍**：[DS_Ch4.pdf](./../../Reference/NCU_Classes/資料結構/DS_Ch4.pdf) 4-2 Stack Linked List Implementation (Slide 14 ~ 37 / PDF P.7 ~ P.19)、4-4 Stack ADT Implementation (Slide 78 ~ 80 / PDF P.39 ~ P.40) & 4-5 Stack ADT ─ Array Implementation (Slide 81 ~ 84 / PDF P.41 ~ P.42)

#### 📌 核心概念

堆疊 ADT 可以透過**鏈結串列（Linked List）**或**循序陣列（Sequential Array）**兩種物理結構實作。兩者在時間複雜度上均為 $O(1)$，但空間效率、容量限制與動態彈性各有優劣。

#### 📐 關鍵公式 / 定理

1. **鏈結串列實作架構 (Linked Stack)**：
   - 包含兩組結構體：
     - **Stack Head**：包含計數欄位 `count`，以及指向頂端節點的指標 `top`。
     - **Stack Node**：包含資料欄位 `data`，以及指向下一個次頂端節點的指標 `next`。
   - **演算法核心**：
     - `push(item)`：相當於單向鏈結串列的**首端插入（Insert at Beginning）**：

       ```cpp
       Node* pNew = new Node{item, stack->top};
       stack->top = pNew;
       stack->count++;
       ```

     - `pop()`：相當於單向鏈結串列的**首端刪除（Delete at Beginning）**：

       ```cpp
       if (stack->top == nullptr) return UNDERFLOW;
       Node* pDlt = stack->top;
       item = pDlt->data;
       stack->top = stack->top->next;
       delete pDlt;
       stack->count--;
       ```

   - **優勢**：動態擴展，實務上只要實體 RAM 尚未耗盡，**絕不會發生 Stack Overflow**！

2. **循序陣列實作架構 (Array Stack)**：
   - 配置固定大小陣列 `data[MAX_STACK]`，並維護整數變數 `top`。
   - **慣用指標定位慣例**：
     - 慣例 A（`top` 指向最後一個有效元素）：初始 `top = -1`。
       - `push`：`top = top + 1; data[top] = item;`
       - `pop`：`item = data[top]; top = top - 1;`
       - 滿條件：`top == MAX_STACK - 1`；空條件：`top == -1`。
     - 慣例 B（`top` 指向第一個可用空位）：初始 `top = 0`。
       - `push`：`data[top] = item; top = top + 1;`
       - `pop`：`top = top - 1; item = data[top];`

#### 💡 重要觀念提醒

| 比較維度 | 陣列實作 (Array Implementation) | 鏈結串列實作 (Linked List Implementation) |
| :--- | :--- | :--- |
| **Push 時間複雜度** | $O(1)$ | $O(1)$ |
| **Pop 時間複雜度** | $O(1)$ | $O(1)$ |
| **空間開銷** | 預先宣告固定大小，未用滿造成空間閒置 | 每個節點額外耗費 1 個 `next` 指標空間 |
| **容量限制** | 受限於宣告上限，易發生 **Stack Overflow** | **無固定容量上限**，動態配置 |
| **快取友善度** | 連續記憶體，**CPU Cache 命中率極高** | 節點分散在 Heap，Cache 命中率低 |

#### 📊 範例

**【題目】** 請用 C++ 寫出以「單向鏈結串列」實作堆疊 `pop` 操作之防禦型程式碼，並說明如何防止記憶體洩漏（Memory Leak）。

**【程式碼實作】**

```cpp
bool pop(Stack* stack, ItemType* dataOut) {
    // 1. 邊界條件檢查：防止 Stack Underflow
    if (stack == nullptr || stack->top == nullptr) {
        return false; // 下溢失敗
    }
    
    // 2. 指標暫存即將被刪除的節點
    Node* pDelete = stack->top;
    
    // 3. 取出資料傳回給呼叫端
    *dataOut = pDelete->data;
    
    // 4. 移動 top 指針指向次頂端節點
    stack->top = stack->top->next;
    
    // 5. 實體釋放記憶體，杜絕 Memory Leak
    delete pDelete;
    
    // 6. 更新元素計數器
    stack->count--;
    return true;
}
```

<a id="q-sec-2"></a>

#### ✏️ 練習題

**Q1.** [Medium] 關於堆疊的實作方式，下列敘述何者正確？
(A) 以單向鏈結串列實作堆疊時，將鏈尾（Tail）作為 Top 端的效率高於將鏈首（Head）作為 Top 端  
(B) 循序陣列實作的堆疊在執行 Push 操作時，最壞情況的時間複雜度必定為 $O(n)$  
(C) 鏈結串列實作的堆疊在理想環境下幾乎不會發生 Stack Overflow，除非系統實體記憶體耗盡無法分配新節點  
(D) 陣列實作的堆疊無法得知當前儲存的元素數量，必須走訪全陣列計數  

👉 [查看本節練習題答案與詳細解析](#ans-sec-2)

---

<a id="sec-3"></a>

### 4-3 (中) 經典應用：算式解析與轉換 (Stack Applications: Postponement) 📄 [Slide 49 ~ 66 / PDF P.25 ~ P.33]

> 📍 **講義對應範圍**：[DS_Ch4.pdf](./../../Reference/NCU_Classes/資料結構/DS_Ch4.pdf) 4-3 Stack Applications — Postponement (Infix to Postfix: Slide 49 ~ 62 / PDF P.25 ~ P.31；Postfix Evaluation: Slide 63 ~ 66 / PDF P.32 ~ P.33)。  
> 💡 **附註（4-3 Reversing Data）**：4-3「Stack Applications」始於 Slide 38 (PDF P.19)，其中 **Reversing Data**（`Reverse a list` Alg 4-9 與 `Convert Decimal to Binary` Alg 4-10）位於 **Slide 38 ~ 44 (PDF P.19 ~ P.22)**，屬於堆疊反轉資料之基礎應用。

#### 📌 核心概念

人類習慣使用**中序表示法（Infix Notation）**書寫算式（例如 `A + B * C`），運算子置於兩運算元中間，運算順序仰賴運算子優先權與括號強制調整。
然而，電腦若直接解析中序算式需要繁瑣的重複走訪與回溯。波蘭邏輯學家 Jan Łukasiewicz 提出了無須括號即可精準定義計算順序的表示法：

- **前序表示法 (Prefix / Polish Notation)**：運算子置於運算元前（如 `+ A * B C`）。
- **後序表示法 (Postfix / Reverse Polish Notation, RPN)**：運算子置於運算元後（如 `A B C * +`）。**現代編譯器與虛擬機器（如 JVM、Python Bytecode、HP 計算機）的核心運算引擎**！

#### 📐 關鍵公式 / 定理

1. **後序算式求值演算法 (Postfix Evaluation, 核心高頻考點)**：
   - 建立一個空的**數值堆疊（Operand Stack）**。
   - 由左至右依序掃描後序表示式的每個 Token：
     - 若為**運算元 (Operand)**：直接 Push 進堆疊。
     - 若為**運算子 (Operator $\theta$)**：
       - 從堆疊 Pop 出頂端第一個數，設為 **右運算元 $B$**（務必注意順序！先出的是右手邊）。
       - 再從堆疊 Pop 出下一個數，設為 **左運算元 $A$**。
       - 計算結果 $R = A \ \theta \ B$。
       - 將結果 $R$ **Push 回堆疊**。
   - 掃描結束時，堆疊內僅剩的單一數值即為算式最終解答！

2. **中序轉後序演算法 (Infix-to-Postfix Conversion, 經典考題)**：
   - 建立一個空的**運算子堆疊（Operator Stack）**。
   - 由左至右掃描中序運算式的每個 Token：
     - 若為**運算元**：直接輸出到後序結果字串。
     - 若為**左括號 `(`**：直接 Push 入堆疊。
     - 若為**右括號 `)`**：不斷 Pop 堆疊並輸出運算子，**直到遇見左括號 `(` 為止**；將左括號 Pop 丟棄，括號本身不輸出！
     - 若為**運算子**：
       - 只要堆疊不為空，且**堆疊頂端運算子的優先權 $\ge$ 當前運算子之優先權**，則不斷 Pop 堆疊頂端運算子輸出。
       - 直到條件不成立，將當前運算子 Push 入堆疊。
   - 掃描完畢後，將堆疊中所有殘留的運算子依序 Pop 輸出。

3. **運算子優先權 (Precedence: ICP vs ISP)**：
   為精確處理括號與結合律，引入兩種優先權數值：
   - **ISP (In-Stack Priority，在堆疊內的優先權)**：
     - `(` 的 ISP 極低（通常為 0），確保其他運算子可順利壓在它上方而不觸發 Pop。
   - **ICP (In-Coming Priority，剛抵達準備進入的優先權)**：
     - `(` 的 ICP 極高（通常為最高級別），保證它遇到任何運算子都能無條件順利入棧！

#### 💡 重要觀念提醒

| 運算子 | ICP (進入優先權) | ISP (棧內優先權) | 結合律 (Associativity) |
| :---: | :---: | :---: | :---: |
| `)` | 0 (或最低) | - | - |
| `+`, `-` | 1 | 1 | 左到右 (Left-to-Right) |
| `*`, `/` | 2 | 2 | 左到右 (Left-to-Right) |
| `^` (次方) | 4 | 3 | **右到左 (Right-to-Left)** |
| `(` | **最高** | **0 (最低)** | - |

#### 📊 範例

**【題目】**
(1) 將中序表示式 `A + B * (C - D) / E` 轉換為後序表示式。
(2) 若給定後序算式 `5 3 2 - * 6 2 / +`，請詳細推演求值過程。

**【逐步解題】**

1. **中序轉後序**：
   - 掃描 `A` $\implies$ 輸出：`A`
   - 遇 `+` $\implies$ Stack: `[+]`
   - 掃描 `B` $\implies$ 輸出：`A B`
   - 遇 `*` $\implies$ `*` 優先權高於 `+`，Push。Stack: `[+, *]`
   - 遇 `(` $\implies$ Push。Stack: `[+, *, ( ]`
   - 掃描 `C` $\implies$ 輸出：`A B C`
   - 遇 `-` $\implies$ `(` 在棧內優先權最低，`-` 直接 Push。Stack: `[+, *, (, -]`
   - 掃描 `D` $\implies$ 輸出：`A B C D`
   - 遇 `)` $\implies$ Pop 出 `-` 輸出，丟棄 `(`。輸出：`A B C D -`，Stack: `[+, *]`
   - 遇 `/` $\implies$ 棧頂為 `*`，優先權相等（左結合），Pop `*` 輸出；再將 `/` Push。輸出：`A B C D - *`，Stack: `[+, /]`
   - 掃描 `E` $\implies$ 輸出：`A B C D - * E`
   - 結束掃描，清空堆疊：Pop `/`，Pop `+`。
   - **後序結果：`A B C D - * E / +`**。
2. **後序求值**：
   - `5, 3, 2` $\implies$ Stack: `[5, 3, 2]`
   - 遇 `-` $\implies$ Pop $B = 2$, Pop $A = 3$ $\implies 3 - 2 = 1$ $\implies$ Stack: `[5, 1]`
   - 遇 `*` $\implies$ Pop $B = 1$, Pop $A = 5$ $\implies 5 \times 1 = 5$ $\implies$ Stack: `[5]`
   - `6, 2` $\implies$ Stack: `[5, 6, 2]`
   - 遇 `/` $\implies$ Pop $B = 2$, Pop $A = 6$ $\implies 6 / 2 = 3$ $\implies$ Stack: `[5, 3]`
   - 遇 `+` $\implies$ Pop $B = 3$, Pop $A = 5$ $\implies 5 + 3 = 8$ $\implies$ Stack: `[8]`
   - **最終答案為：$8$**。

<a id="q-sec-3"></a>

#### ✏️ 練習題

**Q1.** [Medium] 給定中序算式 `(A + B) * C - (D - E) ^ F`，其對應的後序算式（Postfix Expression）為何？
(A) `A B + C * D E - F ^ -`  
(B) `A B + C * D E - - F ^`  
(C) `A B C + * D E F - ^ -`  
(D) `+ A B * C - - D E ^ F`  

**Q2.** [Hard] 後序運算式 `8 4 / 3 * 2 3 ^ + 1 -` 的計算結果數值為何？
(A) 11  
(B) 13  
(C) 15  
(D) 17  

👉 [查看本節練習題答案與詳細解析](#ans-sec-3)

---

<a id="sec-4"></a>

### 4-3 (前/後) 經典應用：括號對稱與回溯搜尋 (Stack Applications: Parsing & Backtracking) 📄 [Slide 45 ~ 48, 67 ~ 77 / PDF P.23 ~ P.24, P.34 ~ P.39]

> 📍 **講義對應範圍**：[DS_Ch4.pdf](./../../Reference/NCU_Classes/資料結構/DS_Ch4.pdf) 4-3 Stack Applications — Parsing 括號檢查 (Slide 45 ~ 48 / PDF P.23 ~ P.24) & Backtracking 回溯尋徑、八皇后問題 (Slide 67 ~ 77 / PDF P.34 ~ P.39)

#### 📌 核心概念

除了算術運算式解析，堆疊也是電腦科學中解決**巢狀結構（Nesting Structure）**與**狀態回溯（Backtracking）**的最關鍵工具。

#### 📐 關鍵公式 / 定理

1. **符號對稱性檢查 (Balanced Parentheses / Delimiters)**：
   編譯器檢查原始碼中的括號對稱性（如 `()`, `{}`, `[]`）：
   - 由左至右走訪字元：
     - 若遇到**左括號**：將其 Push 入堆疊。
     - 若遇到**右括號**：
       - 若堆疊為空 $\implies$ **括號不對稱（右括號多出）**，報錯！
       - 若堆疊非空 $\implies$ Pop 出棧頂符號，比對是否為同類對應配對。若不吻合 $\implies$ **型態不匹配**，報錯！
   - 走訪結束時：
     - 若堆疊為空 $\implies$ **括號完全合法對稱**。
     - 若堆疊非空 $\implies$ **括號不對稱（左括號未閉合）**，報錯！

2. **回溯搜尋與迷宮問題 (Backtracking & Maze Pathfinding)**：
   - 在迷宮探索中，從起點出發走訪相鄰通道：
   - 每次走進一個合法新座標，將當前座標與前進方向 Push 入堆疊，並將該位置標記為「已走過（Visited）」。
   - 若前方四周皆為死路（Dead End）：執行 `pop()`，退回到上一個分支路口，換一個方向繼續探索。
   - 堆疊記錄了由起點到當前位置的**單一有效路徑**！

3. **函式呼叫堆疊 (Call Stack / Run-time Stack)**：
   作業系統與編譯器利用實體記憶體堆疊段管理程式執行：
   - 每次函式呼叫時，系統在 Stack 自動配置一塊空間，稱為**活動紀錄（Activation Record / Stack Frame）**。
   - **Stack Frame 內容包含**：
     1. 函式傳入參數（Parameters）
     2. 區域變數（Local Variables）
     3. 回傳位址（Return Address，告訴 CPU 函式結束後回跳哪一行繼續執行）
     4. 前一個 Frame 的基底指標（Frame Pointer / Saved EBP）
   - 函式返回時，該 Frame 自動被 Pop 彈出並釋放記憶體。遞迴呼叫若過深且缺乏終止條件，將塞爆 Stack 段，引發致命的 **Stack Overflow 崩潰**。

#### 💡 重要觀念提醒

| 應用場景 | 堆疊存放項目 | Pop 時機 |
| :--- | :--- | :--- |
| **括號檢查** | 左括號符號 | 遇見吻合的右括號時 |
| **迷宮回溯** | 座標位置 $\langle x, y, \text{dir} \rangle$ | 四面碰壁無路可走時，回溯至前一位置 |
| **函式呼叫** | Stack Frame (參數/區域變數/返回位址) | 函式執行完畢 `return` 時 |

<a id="q-sec-4"></a>

#### ✏️ 練習題

**Q1.** [Medium] 使用堆疊演算法檢查括號對稱性時，若輸入字串為 `{[()]}`，處理過程中堆疊內曾達到之**最大深度（Max Depth）**為多少？
(A) 1  
(B) 2  
(C) 3  
(D) 4  

**Q2.** [Hard] 關於執行時期函式呼叫堆疊（Call Stack）與活動紀錄（Activation Record），下列敘述何者**錯誤**？
(A) 活動紀錄（Stack Frame）是在編譯時期就預先在二進位執行檔中分配好實體記憶體的  
(B) 每次呼叫函式時，返回位址（Return Address）會被存入當前的活動紀錄中  
(C) 區域變數（Local Variables）隨著所屬函式的活動紀錄建立而配置，隨函式返回而自動銷毀釋放  
(D) 遞迴函式缺乏基礎終止條件（Base Case）會持續無止盡配置 Stack Frame，最終引發 Stack Overflow  

👉 [查看本節練習題答案與詳細解析](#ans-sec-4)

---

## 📋 本章重點速記表

| # | 觀念 / 機制 | 講義出處 | 一句話定義 | 核心公式 / 關鍵規則 |
| :-- | :--- | :---: | :--- | :--- |
| 1 | **Stack 核心準則** | 4-1 / Slide 3~13 (P.2~7) | 後進先出（Last-In First-Out, LIFO） | 限制所有操作僅能在頂端（Top）進行 |
| 2 | **Catalan 數** | 理論推導 | $n$ 個相異元素合法出棧序列排列總數 | $C_n = \frac{1}{n+1}\binom{2n}{n}$ |
| 3 | **Linked Stack** | 4-2 / Slide 14~37 (P.7~19) | 以鏈結串列實現的堆疊，頭端即 Top 端 | Push/Pop 皆為 $O(1)$，無固定容量上限 |
| 4 | **Array Stack** | 4-4~4-5 / Slide 78~84 (P.39~42) | 以循序陣列實現的堆疊，維持 top 索引 | Cache 友善度高，但有溢位（Overflow）風險 |
| 5 | **資料反轉應用** | 4-3 / Slide 38~44 (P.19~22) | 利用 LIFO 將序列反轉或十進位轉二進位 | Alg 4-9 反轉數列；Alg 4-10 反序輸出餘數 |
| 6 | **括號檢查** | 4-3 / Slide 45~48 (P.23~24) | 遇左括號入棧，遇右括號比對彈出 | 結束時堆疊為空代表合法配對 (Alg 4-11) |
| 7 | **中序轉後序** | 4-3 / Slide 49~62 (P.25~31) | 運算子棧暫存，棧頂優先權大於等於當前則彈出 | 括號保證計算優先級，轉換後括號完全消失 (Alg 4-12) |
| 8 | **後序求值** | 4-3 / Slide 63~66 (P.32~33) | 遇運算元入棧，遇運算子彈出兩數計算回填 | **先彈出者為右運算元，後彈出者為左運算元** (Alg 4-13) |
| 9 | **回溯與活動紀錄** | 4-3 / Slide 67~77 (P.34~39) ＋ 系統延伸 | 堆疊保存決策路徑與函式 Frame（參數/區域變數/返回位址） | Goal Seeking (Alg 4-14)、八皇后與 Call Stack |

---

## 🃏 考前速查卡片

| 正面 (問題) | 背面 (答案) |
| :--- | :--- |
| 為什麼鏈結串列實作堆疊時，一定要把 Head 當作 Top，而不能把 Tail 當作 Top？ | 單向串列在 Head 插入與刪除均為 $O(1)$；若以 Tail 當 Top，刪除時需回溯找到前驅節點，時間複雜度暴跌至 $O(n)$。 |
| 在後序算式求值中，若遇到減號 `-` 或除號 `/`，運算元順序該如何指定？ | 先 Pop 出來的數值是**右運算元 $B$**，後 Pop 出來的才是**左運算元 $A$**，計算 $A - B$ 或 $A / B$（顛倒則答案全錯）。 |
| 為什麼次方運算子 `^` 在中序轉後序時具有特殊性？ | 次方運算為**右結合（Right-Associative，如 $2^{3^2} = 2^9$）**，因此其進入優先權 ICP 必須高於棧內優先權 ISP。 |

---

## ⚠️ 本章常見考試陷阱

1. **後序計算中除法與減法的先後順序陷阱**：
   - 陷阱：直接用先彈出的數字除以後彈出的數字。
   - 正確觀念：若堆疊依序彈出 $3$ 與 $6$，計算必須是 $6 / 3 = 2$ 或 $6 - 3 = 3$！
2. **中序轉後序中右括號的處理**：
   - 陷阱：將右括號 `)` 壓入堆疊或輸出到結果中。
   - 正確觀念：右括號**絕對不能壓入堆疊，也絕對不能輸出**；它僅作為觸發條件，將堆疊一路彈出至左括號，並將左括號彈出丟棄！
3. **判斷是否為合法出棧序列**：
   - 陷阱：只檢視開頭數字，未追蹤堆疊內殘留順序。
   - 正確技巧：只要某數字出棧，所有比它早入棧且尚未出棧的數字，在堆疊內必定維持嚴格的「由上而下遞減」順序！

---

## 📊 本章練習題統計

| 難度 | 題數 |
| :--- | :---: |
| Easy | 0 |
| Medium | 4 |
| Hard | 4 |
| **合計** | **8** |

---

<a id="ans-sec-1"></a>

## 🔑 本章練習題答案與詳細解析 (Answer Key)

### 4-1 練習題解析

**Q1 答案：(C)**  

- **詳細解析**：
  - 檢視選項 (C)：$D, C, A, B$。
  - $D$ 首先出棧，代表 $A, B, C, D$ 必須全部已經壓入堆疊。此時堆疊內部自頂向下為：$[C, B, A]$。
  - 接下來 $C$ 出棧，堆疊剩餘 $[B, A]$。
  - 此時棧頂是 $B$！下一個出棧的**必須是 $B$**，絕不可能跨過 $B$ 去先出底部的 $A$！因此輸出 $D, C, A, B$ 是物理上不可能的。
  - 故選 (C)。
- ↩️ [返回 Section 1 題目](#q-sec-1)

**Q2 答案：(B)**  

- **詳細解析**：
  - 依據卡特蘭數公式 $C_n = \frac{1}{n+1} \binom{2n}{n}$，當 $n = 4$ 時：
    $$C_4 = \frac{1}{5} \binom{8}{4} = \frac{1}{5} \times \frac{8 \times 7 \times 6 \times 5}{4 \times 3 \times 2 \times 1} = \frac{1}{5} \times 70 = 14$$
  - 故共有 14 種相異的合法出棧排列。選 (B)。
- ↩️ [返回 Section 1 題目](#q-sec-1)

---

<a id="ans-sec-2"></a>

### 4-2 & 4-4~4-5 練習題解析

**Q1 答案：(C)**  

- **詳細解析**：
  - (A) 錯誤：單向串列若以 Tail 為 Top，Pop 時無法在 $O(1)$ 取得前驅節點，需 $O(n)$ 走訪；以 Head 為 Top 則均為 $O(1)$。
  - (B) 錯誤：循序陣列實作的 Push 在一般情況下直接賦值 `data[++top] = item`，時間複雜度為穩定的 $O(1)$。
  - (C) 正確：鏈結串列依需求動態在 Heap 配置節點，沒有宣告上限，除非實體記憶體耗盡否則不會溢位。
  - (D) 錯誤：陣列堆疊直接由 `top + 1` 即可在 $O(1)$ 得知元素總數。
- ↩️ [返回 Section 2 題目](#q-sec-2)

---

<a id="ans-sec-3"></a>

### 4-3 (算式解析) 練習題解析

**Q1 答案：(A)**  

- **詳細解析**：
  - 中序：`(A + B) * C - (D - E) ^ F`
  1. `(A + B)` 轉為後序 `A B +`。
  2. 乘以 `C` 轉為 `A B + C *`。
  3. `(D - E)` 轉為 `D E -`。
  4. 次方 `^ F` 結合為 `D E - F ^`。
  5. 最後用減號 `-` 連接：`A B + C * D E - F ^ -`。
  - 故選 (A)。
- ↩️ [返回 Section 3 題目](#q-sec-3)

**Q2 答案：(B)**  

- **詳細解析**：
  - 逐項運算：
    1. `8 4 /` $\implies 8 / 4 = 2$。算式變為：`2 3 * 2 3 ^ + 1 -`
    2. `2 3 *` $\implies 2 \times 3 = 6$。算式變為：`6 2 3 ^ + 1 -`
    3. `2 3 ^` $\implies 2^3 = 8$。算式變為：`6 8 + 1 -`
    4. `6 8 +` $\implies 6 + 8 = 14$。算式變為：`14 1 -`
    5. `14 1 -` $\implies 14 - 1 = 13$。
  - 故選 (B)。
- ↩️ [返回 Section 3 題目](#q-sec-3)

---

<a id="ans-sec-4"></a>

### 4-3 (括號與回溯) 練習題解析

**Q1 答案：(C)**  

- **詳細解析**：
  - 輸入：`{[()]}`
  - `{` 入棧 $\implies \text{Depth} = 1$
  - `[` 入棧 $\implies \text{Depth} = 2$
  - `(` 入棧 $\implies \text{Depth} = 3$（達到最大深度 3）
  - 遇 `)` 彈出 `(` $\implies \text{Depth} = 2$
  - 遇 `]` 彈出 `[` $\implies \text{Depth} = 1$
  - 遇 `}` 彈出 `{` $\implies \text{Depth} = 0$
  - 最大深度為 3。選 (C)。
- ↩️ [返回 Section 4 題目](#q-sec-4)

**Q2 答案：(A)**  

- **詳細解析**：活動紀錄（Stack Frame）是在程式**執行時期（Run Time）呼叫函式的瞬間**，由作業系統動態在記憶體堆疊段（Stack Segment）中配置的，絕非在編譯時期預先分配！故 (A) 敘述完全錯誤，選 (A)。  
- ↩️ [返回 Section 4 題目](#q-sec-4)
