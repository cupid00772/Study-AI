# Chapter 5: Queues — ADT, Linked List Design, Queuing Theory & Applications (佇列結構與應用)

> 📅 生成日期：2026-11-30  
> 📖 對應章節：Chapter 5 Queues (5-1 Queue Operations ~ 5-4 Queue Applications)  
> 📄 來源檔案：[DS_Ch5.pdf](./../../Reference/NCU_Classes/資料結構/DS_Ch5.pdf)（全 40 頁 / 80 投影片 / Slide 1 ~ 80）  
> 👨‍🏫 授課教師：蘇昆良 教授 (Kuen-Liang Sue, NCU IM)  
> 🔖 先修觀念：[Chapter 1 演算法複雜度與 ADT](./Chapter_1_教材.md)、[Chapter 3 鏈結串列操作](./Chapter_3_教材.md)、[Chapter 4 堆疊 LIFO 結構](./Chapter_4_教材.md)

---

## 🗺️ 知識架構總覽 (Tree Diagram)

```mermaid
flowchart LR
    Root(["Chapter 5: Queues 佇列結構與應用<br>📄 Slide 1 ~ 80 (PDF P.1 ~ P.40)"])

    Root --> Sec1["5-1 佇列抽象資料型態與基本操作<br>(Queue Operations)<br>📄 Slide 3 ~ 12 (PDF P.2 ~ P.6)"]
    Sec1 --> Sub1_1["FIFO 原理與雙端指標<br>(First-In First-Out / Front & Rear)"]
    Sec1 --> Sub1_2["四大核心操作與異常狀態<br>(Enqueue, Dequeue, Front, Rear / Overflow & Underflow)"]

    Root --> Sec2["5-2 佇列之鏈結串列設計與實作<br>(Queue Linked List Design)<br>📄 Slide 13 ~ 37 (PDF P.7 ~ P.19)"]
    Sec2 --> Sub2_1["頭節點與資料節點雙結構<br>(Queue Head Metadata & Data Node)"]
    Sec2 --> Sub2_2["插入與刪除邊界指標處理<br>(Empty Enqueue & Single-Node Dequeue)"]
    Sec2 --> Sub2_3["檢視、記憶體探測與銷毀<br>(Front/Rear, FullQueue Probe, DestroyQueue)"]

    Root --> Sec3["5-3 排隊理論基礎與效能預測<br>(Queuing Theory)<br>📄 Slide 38 ~ 44 (PDF P.19 ~ P.22)"]
    Sec3 --> Sub3_1["單伺服器與多伺服器模型<br>(Single-Server vs. Multi-Server Queues)"]
    Sec3 --> Sub3_2["兩大輸入與關鍵預測指標<br>(Arrival Rate, Service Time & Response Time)"]

    Root --> Sec4["5-4 佇列經典應用：模擬與資料分類<br>(Queue Applications)<br>📄 Slide 45 ~ 80 (PDF P.23 ~ P.40)"]
    Sec4 --> Sub4_1["單伺服器離散事件模擬<br>(Taffy Store Simulation & Off-by-One End Time)"]
    Sec4 --> Sub4_2["多佇列穩定資料分類<br>(Categorizing Data without Destroying Order)"]

    click Sec1 href "#sec-1" "👉 點擊前往 5-1 佇列抽象資料型態與基本操作"
    click Sec2 href "#sec-2" "👉 點擊前往 5-2 佇列之鏈結串列設計與實作"
    click Sec3 href "#sec-3" "👉 點擊前往 5-3 排隊理論基礎與效能預測"
    click Sec4 href "#sec-4" "👉 點擊前往 5-4 佇列經典應用：模擬與資料分類"
```

<a id="tree-diagram"></a>

### 🎯 本章學習進度檢核 (完成後打勾，建立成就反饋)

- [ ] [5-1 佇列抽象資料型態與基本操作 (FIFO, Enqueue, Dequeue, QueueFront, QueueRear) 📄 (Slide 3 ~ 12 / PDF P.2 ~ P.6)](#sec-1)
- [ ] [5-2 佇列之鏈結串列設計與實作演算法 (Head Metadata, Alg 5-1 ~ 5-8, Dangling Pointer) 📄 (Slide 13 ~ 37 / PDF P.7 ~ P.19)](#sec-2)
- [ ] [5-3 排隊理論基礎與效能預測 (Single/Multi-Server, Arrival Rate, Service Time, Response Time) 📄 (Slide 38 ~ 44 / PDF P.19 ~ P.22)](#sec-3)
- [ ] [5-4 佇列經典應用：單伺服器離散模擬與資料分類 (Alg 5-9 ~ 5-15, End-Time Formula, Categorizing) 📄 (Slide 45 ~ 80 / PDF P.23 ~ P.40)](#sec-4)

---

## 📖 知識點教材

<a id="sec-1"></a>

### 5-1 佇列抽象資料型態與基本操作 (Queue Operations) 📄 [Slide 3 ~ 12 / PDF P.2 ~ P.6]

> 📍 **講義對應範圍**：[DS_Ch5.pdf](./../../Reference/NCU_Classes/資料結構/DS_Ch5.pdf) 5-1 Queue Operations — Slide 3 ~ 12 (PDF P.2 ~ P.6)  
> 🔗 **關聯**：[Chapter 4](./Chapter_4_教材.md)（堆疊 Stack 與單端 LIFO 操作對比）

#### 📌 核心概念

**佇列（Queue）**是一種受限的線性串列（Restricted Linear List），與我們在商店櫃檯排隊的直覺完全一致（Slide 3）：
- **資料插入（Insertion）**只能發生在串列的尾端，稱為 **Rear（尾端）**。
- **資料刪除（Deletion）**只能發生在串列的另一端（前端），稱為 **Front（前端）**。
- 此雙端限制賦予了佇列**先進先出（FIFO, First-In First-Out）**的核心特性：最先排入佇列的元素，必定最早離開佇列。

##### Queue 與 Stack 的結構性差異（Slide 4）

- **Stack（堆疊）**只需要追蹤單一端點（`top`），所有 Push/Pop 都發生在同一個位置。
- **Queue（佇列）**則必須同時維護兩個端點指標：**`front`**（出隊口）與 **`rear`**（入隊口），否則無法達成頭尾 $O(1)$ 操作！

#### 📐 關鍵公式 / 定理

**四大基本佇列操作（Four Basic Queue Operations, Slide 4 ~ 12）**：
1. **`enqueue(queue, item)`（入隊，Slide 5 ~ 6）**：將新元素插入至 `rear` 端，該新元素立刻成為新的 `rear`；若原本為空佇列，新元素同時身兼 `front` 與 `rear`。若空間已滿無法容納新元素，則引發 **Queue Overflow（佇列溢位）**。
2. **`dequeue(queue, itemOut)`（出隊，Slide 7 ~ 8）**：將位於 `front` 端的元素從佇列中移出並回傳給呼叫端，原本的第二個元素遞補成為新的 `front`。若嘗試對空佇列執行 `dequeue`，則引發 **Queue Underflow（佇列下溢）**。
3. **`queueFront(queue, dataOut)`（檢視前端，Slide 9）**：讀取並回傳目前 `front` 端元素的值，**但絕不刪除或更動佇列內的任何元素與長度**。
4. **`queueRear(queue, dataOut)`（檢視尾端，Slide 10）**：與 `queueFront` 對稱的唯讀操作，讀取並回傳目前 `rear` 端最後放入的元素值，同樣**不更動佇列內容**。

#### 💡 重要觀念提醒

| 比較維度 | 堆疊 (Stack) | 佇列 (Queue) |
| :--- | :--- | :--- |
| **存取法則** | **LIFO**（後進先出） | **FIFO**（先進先出） |
| **需要維護的端點** | 僅需 1 個指標：`top` | 須維護 2 個端點：**`front` 與 `rear`** |
| **唯讀檢視操作** | `stackTop()` | `queueFront()` 與 **`queueRear()`**（共有兩個檢視操作） |
| **常見異常狀況** | Overflow / Underflow | Overflow / Underflow |
| **典型輸出順序** | 輸入 `1, 2, 3` 可出 `3, 2, 1` 等多種序列 | 輸入 `1, 2, 3` 唯一輸出順序必為 **`1, 2, 3`** |

> 💡 **考點提示**：在單純的線性佇列（不允許中間插隊或提前出隊）中，只要輸入順序固定，元素出隊順序是**唯一確定**的，不像堆疊有卡特蘭數多種排列。

#### 📊 範例

**【題目】** 一個空的任務佇列依序收到以下指令（每次操作成功皆印出輔助資訊）：
1. `Enqueue("Task1")`
2. `Enqueue("Task2")`
3. `QueueRear()`
4. `Dequeue()`
5. `Enqueue("Task3")`
6. `QueueFront()`
7. `Dequeue()`
8. `Dequeue()`
9. `Dequeue()`

請追蹤每一步完成後的佇列內容、`front` 與 `rear` 所在元素，以及各檢視/出隊步驟的回傳結果或狀態。

**【逐步解題】**

1. `Enqueue("Task1")` ➔ 佇列：`["Task1"]`，`front = "Task1"`，`rear = "Task1"`。
2. `Enqueue("Task2")` ➔ 佇列：`["Task1", "Task2"]`，`front = "Task1"`，`rear = "Task2"`。
3. `QueueRear()` ➔ 回傳 **`"Task2"`**；佇列不變：`["Task1", "Task2"]`。
4. `Dequeue()` ➔ 移出並回傳 **`"Task1"`**；佇列：`["Task2"]`，`front = "Task2"`，`rear = "Task2"`。
5. `Enqueue("Task3")` ➔ 佇列：`["Task2", "Task3"]`，`front = "Task2"`，`rear = "Task3"`。
6. `QueueFront()` ➔ 回傳 **`"Task2"`**；佇列不變：`["Task2", "Task3"]`。
7. `Dequeue()` ➔ 移出並回傳 **`"Task2"`**；佇列：`["Task3"]`，`front = "Task3"`，`rear = "Task3"`。
8. `Dequeue()` ➔ 移出並回傳 **`"Task3"`**；佇列為空：`[]`（`front = null`, `rear = null`）。
9. `Dequeue()` ➔ 佇列已空，觸發 **Underflow（回傳 `false`）**。

<a id="q-sec-1"></a>

#### ✏️ 練習題

**Q1.** `[Medium]` 某個最初為空的佇列依序執行以下操作：`Enqueue(10)`、`Enqueue(20)`、`QueueFront()`、`Dequeue()`、`Enqueue(30)`、`QueueRear()`、`Enqueue(40)`、`Dequeue()`。請問最後一次 `Dequeue()` 彈出的數值，以及最後留在佇列中的 `front` 與 `rear` 分別為何？
(A) 彈出 `20`；`front = 30, rear = 40`  
(B) 彈出 `10`；`front = 20, rear = 40`  
(C) 彈出 `30`；`front = 10, rear = 40`  
(D) 彈出 `20`；`front = 40, rear = 30`  

**Q2.** `[Medium]` 關於佇列（Queue）與堆疊（Stack）的比較，下列敘述何者**錯誤**？
(A) 兩者皆屬於受限線性串列，佇列須追蹤 `front` 與 `rear` 兩端，堆疊僅須追蹤 `top` 一端  
(B) 執行 `queueFront()` 與 `queueRear()` 時皆不得修改佇列中的元素數量  
(C) 若元素 `A, B, C` 依序進入空佇列，即使中途穿插 `Dequeue()`，其出隊順序仍可能排出 `C, B, A`  
(D) 在空佇列上執行 `dequeue()` 會產生 Underflow 錯誤  

👉 [查看本節練習題答案與詳細解析](#ans-sec-1)

---

<a id="sec-2"></a>

### 5-2 佇列之鏈結串列設計與實作演算法 (Queue Linked List Design) 📄 [Slide 13 ~ 37 / PDF P.7 ~ P.19]

> 📍 **講義對應範圍**：[DS_Ch5.pdf](./../../Reference/NCU_Classes/資料結構/DS_Ch5.pdf) 5-2 Queue Linked List Design — Slide 13 ~ 37 (PDF P.7 ~ P.19)  
> 🔗 **關聯**：[Chapter 3](./Chapter_3_教材.md)（單向鏈結串列指標維護、Head Node 元資料與記憶體回收防漏）

#### 📌 核心概念

佇列 ADT 可使用**鏈結串列（Linked List）**或**陣列（Array，實務常採環狀陣列避免假性溢位）**實作（Slide 13）。本節重頭戲是動態記憶體下的**鏈結串列佇列（Linked Queue）**設計，它由兩種結構組成（Slide 14 ~ 18, `Figure 5-7` & `Figure 5-8`）：

1. **佇列頭節點（Queue Head / Metadata Structure）**：即使佇列為空，此結構依然存在！裡面包含：
   - **`front` 指標**：指向最前端等待出隊的資料節點。
   - **`rear` 指標**：指向最後端剛加入的資料節點（這讓單向串列的尾端插入能從 $O(n)$ 降至 **$O(1)$**！）。
   - **`count` 整數**：紀錄當前佇列中的節點個數（另有時可加存歷來最大長度、總處理件數等統計資訊，Slide 16）。
2. **佇列資料節點（Queue Data Node）**：每個節點包含 `data` 欄位與指向下一個節點的 `next` 指標（`rear` 節點的 `next` 永遠為 `null`）。

##### 核心演算法邏輯與兩大生死關鍵邊界（Slide 19 ~ 37, `Algorithm 5-1` ~ `5-8`）

1. **`createQueue` (`Alg 5-1`, Slide 22)**：將 Head 的 `front = null`、`rear = null`、`count = 0`。
2. **`enqueue` (`Alg 5-2`, Slide 23 ~ 28, `Figure 5-10`)**：必須區分三種情境：
   - **記憶體耗盡（Full）**：`if (queue full) return false`；否則動態配置 `allocate(newPtr)`，設定 `newPtr->data = dataIn`、`newPtr->next = null`。
   - **Case 1：插入空佇列（`queue.count == 0`）**：除了讓 `rear` 指向 `newPtr` 外，**`queue.front` 也必須同時指向 `newPtr`**！（Slide 28 註記：空佇列也可用 `front == null` 或 `rear == null` 判斷，本教材選用 `count == 0`。）
   - **Case 2：插入非空佇列**：先將舊尾端的指標接上新節點 `queue.rear->next = newPtr`（若漏寫這行整條鏈就斷開了！），再於共通步驟更新 `queue.rear = newPtr` 與 `queue.count++`。
3. **`dequeue` (`Alg 5-3`, Slide 29 ~ 31, `Figure 5-11`)**：
   - 若 `queue.count == 0` ➔ Underflow，回傳 `false`。
   - 取出 `item = queue.front->data`，暫存即將刪除的節點指標 `deleteLoc = queue.front`。
   - **⚠️ 極易寫錯的關鍵邊界（刪除最後一個節點）**：
     **`if (queue.count == 1) queue.rear = null`**！
     若刪掉唯一節點時只更新 `queue.front = queue.front->next`（變成 `null`）卻忘了清掉 `queue.rear`，`rear` 將會變成指向已回收記憶體的**懸空指標（Dangling Pointer）**！
   - 接著 `queue.front = queue.front->next`、`queue.count--`、`recycle(deleteLoc)`。
4. **`queueFront` (`Alg 5-4`, Slide 32 ~ 33) 與 `queueRear`**：檢查 `count == 0` 若空回傳 `false`，否則直接寫出 `front->data`（或 `rear->data`）並回傳 `true`，**不移動指標、不 `recycle`**。
5. **`emptyQueue` (`Alg 5-5`, Slide 34)**：直接回傳 `(queue.count == 0)`，$O(1)$。
6. **`fullQueue` (`Alg 5-6`, Slide 35)**：**鏈結實作的獨特寫法！**因為沒有固定陣列上限，函式會嘗試 `allocate(tempPtr)` 配置一個新節點空間；若配置成功代表記憶體尚未耗盡，立刻 **`recycle(tempPtr)`** 並回傳 `false`（未滿）；若配置失敗才回傳 `true`（已滿）。
7. **`queueCount` (`Alg 5-7`, Slide 36)**：直接回傳 `queue.count`，$O(1)$。
8. **`destroyQueue` (`Alg 5-8`, Slide 37)**：使用走訪指標 `pWalker = queue.front` 逐一釋放：
   ```text
   loop (pWalker not null)
       deletePtr = pWalker
       pWalker   = pWalker->next   // 必須先存下一節點位址，才能回收 deletePtr！
       recycle(deletePtr)
   end loop
   queue.front = null; queue.rear = null; queue.count = 0
   ```

#### 📐 關鍵公式 / 定理

1. **鏈結佇列八大操作時間複雜度**：
   - `createQueue` / `enqueue` / `dequeue` / `queueFront` / `queueRear` / `emptyQueue` / `fullQueue` / `queueCount`：全部皆為 **$O(1)$**（歸功於 Head 同時儲存 `front`、`rear` 與 `count`）。
   - `destroyQueue`：必須走訪並釋放所有 $n$ 個節點，時間複雜度為 **$O(n)$**。
2. **節點連結方向不可逆原則**：
   單向鏈結串列的鏈結方向必須是 **`front ──▶ ... ──▶ rear ──▶ NULL`**。
   *為什麼不能反過來指向 `front`？* 因為若指標從 `rear` 指向 `front`，`dequeue` 刪除 `front` 時會找不到後繼節點，將退化為 $O(n)$！

#### 💡 重要觀念提醒

| 常見指標錯誤 | 發生位置 | 後果 | 正確寫法 |
| :--- | :--- | :--- | :--- |
| 空佇列 `enqueue` 忘設 `front = newPtr` | `Alg 5-2` Statement 6 | `front` 維持 `null`，後續 `dequeue` 永遠失敗或取錯 | `if (count == 0) queue.front = newPtr;` |
| 非空 `enqueue` 漏掉 `rear->next = newPtr` | `Alg 5-2` Statement 7 | 舊串列與新節點斷裂，`front` 看不到新入隊資料 | 必須先 `queue.rear->next = newPtr` 再移 `rear` |
| 單一節點 `dequeue` 忘設 `rear = null` | `Alg 5-3` Statement 5 | **`rear` 成為懸空指標（Dangling Pointer）** | `if (queue.count == 1) queue.rear = null;` |
| `destroyQueue` 先 `recycle(pWalker)` 再取 `next` | `Alg 5-8` Loop | 讀取已釋放記憶體（Use-After-Free）崩潰 | 先暫存 `deletePtr = pWalker; pWalker = pWalker->next;` 再回收 |

#### 📊 範例

**【題目】** 某工程師參考課本 `Algorithm 5-2` 與 `Algorithm 5-3` 實作 C++ 鏈結佇列的 `enqueue` 與 `dequeue`（如下），但程式內刻意埋入了 **2 個致命指標錯誤**。請找出這兩個錯誤並說明它們在什麼操作順序下會引爆故障，最後寫出正確修正版。

```cpp
bool buggyDequeue(QueueHead* q, int& dataOut) {
    if (q->count == 0) return false;
    Node* delPtr = q->front;
    dataOut = delPtr->data;
    q->front = q->front->next;
    // [位置 A]
    delete delPtr;
    q->count--;
    return true;
}

bool buggyEnqueue(QueueHead* q, int dataIn) {
    Node* newPtr = new (std::nothrow) Node{dataIn, nullptr};
    if (!newPtr) return false;
    if (q->count == 0) {
        q->front = newPtr;
    } else {
        q->rear = newPtr;       // [位置 B]
    }
    q->rear = newPtr;
    q->count++;
    return true;
}
```

**【逐步解題】**

1. **錯誤 1（位置 A — `buggyDequeue`）**：
   - **問題**：當佇列原本**只有 1 個節點**（`q->count == 1`，此時 `front` 與 `rear` 指向同一節點）並執行 `buggyDequeue` 後，`q->front` 變成 `nullptr`，但 `q->rear` **仍然指向已被 `delete delPtr` 釋放的記憶體位址**（懸空指標）。若此時立刻再呼叫 `queueRear()` 或查看 `rear`，會讀取無效記憶體。
   - **修正**：在 `delete delPtr` 前加上 `if (q->count == 1) q->rear = nullptr;`。
2. **錯誤 2（位置 B — `buggyEnqueue` 的 `else` 分支）**：
   - **問題**：當佇列**已有資料**（例如 `front -> [10] <- rear`）再 `enqueue(20)` 時，原本應該把舊尾端節點的 `next` 指標接上新節點，該程式卻只寫了 `q->rear = newPtr;`，漏掉了 `q->rear->next = newPtr;`！這會造成 `[10]->next` 永遠為 `nullptr`，新節點 `[20]` 完全脫離串列，成為**記憶體洩漏（Memory Leak）**，之後不管怎麼 `dequeue` 都永遠取不到 `20`！
   - **修正**：將位置 B 改為 `q->rear->next = newPtr;`。

<a id="q-sec-2"></a>

#### ✏️ 練習題

**Q1.** `[Hard]` 檢視鏈結串列實作的 `dequeue` 演算法（`Algorithm 5-3`, Slide 31）。假設佇列中目前只有一個元素 `plum`，此時 `front` 與 `rear` 皆指向 `plum` 且 `count = 1`。若某程式在執行 `dequeue` 時省略了 `if (queue.count == 1) queue.rear = null;` 這一行判斷，會直接造成什麼後果？
(A) `queue.front` 將無法更新為 `null`，導致無法檢測空佇列  
(B) `plum` 節點的 `data` 會無法傳回給呼叫端  
(C) 該節點被 `recycle` 釋放後，`queue.rear` 成為指向已釋放記憶體的懸空指標（Dangling Pointer）  
(D) 佇列會自動轉變為環狀串列（Circular Linked List）  

**Q2.** `[Medium]` 關於以單向鏈結串列實作佇列的「節點連結方向」與「`enqueue` 動作」，下列何者正確？
(A) 必須將節點指標由 `rear` 一路串連指回 `front`，才能確保 `enqueue` 與 `dequeue` 同為 $O(1)$  
(B) 當佇列原本為空（`count == 0`）並插入第一筆新節點時，`front` 與 `rear` 指標都必須被更新指向該新節點  
(C) 當佇列非空時，只需要修改 `queue.front` 指標即可完成 `enqueue`  
(D) 鏈結佇列之所以需要 `Queue Head`，是因為每個資料節點不能儲存 `next` 指標  

**Q3.** `[Hard]` 觀察講義中的 `fullQueue`（`Algorithm 5-6`, Slide 35）與 `destroyQueue`（`Algorithm 5-8`, Slide 37），下列敘述何者正確？
(A) `fullQueue` 直接檢查 `queue.count == MAX_SIZE` 來判斷鏈結佇列是否已滿  
(B) `fullQueue` 會實際呼叫 `allocate(tempPtr)` 測試能否配置新節點，若成功則直接回傳 `true`（且不釋放 `tempPtr` 以留給下次 `enqueue` 使用）  
(C) `destroyQueue` 在迴圈中必須先透過 `pWalker = pWalker->next` 記住下一個節點，才能執行 `recycle(deletePtr)`，並在清空所有資料節點後重設 `front = null, rear = null, count = 0`  
(D) `destroyQueue` 的時間複雜度與 `emptyQueue` 同為 $O(1)$  

👉 [查看本節練習題答案與詳細解析](#ans-sec-2)

---

<a id="sec-3"></a>

### 5-3 排隊理論基礎與效能預測 (Queuing Theory) 📄 [Slide 38 ~ 44 / PDF P.19 ~ P.22]

> 📍 **講義對應範圍**：[DS_Ch5.pdf](./../../Reference/NCU_Classes/資料結構/DS_Ch5.pdf) 5-3 Queuing Theory — Slide 38 ~ 44 (PDF P.19 ~ P.22)  
> 🔗 **關聯**：作業系統 CPU 排程（Ready Queue、Waiting Time 與 Response Time 分析）、統計學機率分配

#### 📌 核心概念

**排隊理論（Queuing Theory, Slide 38）**是一門專門預測排隊系統運作效能的應用數學領域，目標是在「**伺服器閒置浪費（Idle Servers）**」與「**顧客漫長等待成本（Waiting Customers）**」之間取得最佳平衡（Slide 42）。

##### 排隊系統兩大類型與基本詞彙（Slide 38 ~ 39）

1. **單伺服器佇列（Single-Server Queue）**：同一時間只能服務一位顧客（例如單一窗口結帳櫃檯、單核 CPU 非並行排程）。
2. **多伺服器佇列（Multi-Server Queue）**：同一條（或多條）佇列後方有多個櫃檯可同時服務多位顧客（例如銀行多個行員窗口、多核心處理器）。
3. **顧客（Customer）**：任何需要接受服務的人或物件（例如銀行客人、待列印文件、待處理封包）。
4. **服務（Service）**：完成該顧客請求所需的任何處理動作。

##### 決定排隊表現的兩大核心輸入因子（Slide 40 ~ 42, `Figure 5-12`）

1. **到達率（Arrival Rate）**：顧客進入佇列的頻率；實務上可能是固定規律到達（Regular），也可能是隨機到達（Random）。
2. **平均服務時間（Average Service Time）**：單一顧客從開始接受服務到完成離開平均需要的處理時間。

只要掌握這兩項輸入因子，排隊理論便可預測三項核心效能指標（Slide 42 ~ 43）：
- **排隊等待時間（Queue Time / Wait Time）**：顧客待在佇列裡枯等輪到自己的時間。
- **平均與最大佇列長度（Average / Maximum Queue Size）**：系統同時排隊人數的期望值與高峰所需緩衝空間大小。
- **回應時間（Response Time, Slide 43）**：顧客**從踏入佇列那一刻起，一直到完成服務離開伺服器為止**的總耗時！

> ⚠️ **隨機到達的直覺陷阱（Slide 41）**：即使「平均到達率」剛好完美等於「平均服務率」，由於現實顧客常常**隨機群聚到達**，系統仍然會在某些時段**伺服器完全閒置沒客人**，又在另一些時段**瞬間大排長龍**！

#### 📐 關鍵公式 / 定理

1. **單一顧客與系統平均回應時間（Response Time, Slide 43）**：
   $$\text{Response Time} = \text{Queue Time (Wait Time)} + \text{Service Time}$$
2. **佇列惡化單調律（Slide 41）**：
   當 **到達率上升（顧客來得越快）** 或 **平均服務時間拉長（處理越慢）** 時，佇列長度與等待時間皆會上升；在實務應用上（Slide 43），排隊模型可用來評估系統改善提案（例如：「若把平均服務時間縮短 15%，銀行可以減少幾位行員？」）。

#### 💡 重要觀念提醒

| 指標名詞 | 計算起訖點 | 關係式 |
| :--- | :--- | :--- |
| **Queue Time (Wait Time)** | 進入佇列 $\longrightarrow$ 輪到伺服器開始服務 | $\text{Start Time} - \text{Arrival Time}$ |
| **Service Time** | 開始服務 $\longrightarrow$ 服務完成離開 | 依顧客任務複雜度決定 |
| **Response Time (Turnaround)** | **進入佇列 $\longrightarrow$ 服務完成離開** | **$\text{Wait Time} + \text{Service Time}$** |

#### 📊 範例

**【題目】** 某單一窗口郵局櫃檯目前依序來了三位顧客：
- **顧客 A**：第 0 分鐘到達，需服務 4 分鐘。
- **顧客 B**：第 1 分鐘到達，需服務 3 分鐘。
- **顧客 C**：第 6 分鐘到達，需服務 2 分鐘。

假設系統採連續分鐘邊界（完成時刻即為下位開始時刻），請計算每位顧客的「開始服務時刻」、「排隊等待時間（Queue Time）」與「回應時間（Response Time）」，並求全體平均等待時間與平均回應時間。

**【逐步解題】**

1. **顧客 A**：第 0 分鐘到達時櫃檯閒置 ➔ 立即開始（`Start = 0`），於第 $0 + 4 = 4$ 分鐘完成。
   - $\text{Wait}_A = 0 - 0 = 0$ 分鐘；$\text{Response}_A = 0 + 4 = 4$ 分鐘。
2. **顧客 B**：第 1 分鐘到達時 A 還在服務 ➔ 排隊等到第 4 分鐘開始（`Start = 4`），於第 $4 + 3 = 7$ 分鐘完成。
   - $\text{Wait}_B = 4 - 1 = 3$ 分鐘；$\text{Response}_B = 3 + 3 = 6$ 分鐘。
3. **顧客 C**：第 6 分鐘到達時 B 還在服務（至第 7 分鐘）➔ 排隊等到第 7 分鐘開始（`Start = 7`），於第 $7 + 2 = 9$ 分鐘完成。
   - $\text{Wait}_C = 7 - 6 = 1$ 分鐘；$\text{Response}_C = 1 + 2 = 3$ 分鐘。
4. **整體平均**：
   - **平均等待時間** $= (0 + 3 + 1) / 3 = \mathbf{4/3 \approx 1.33\text{ 分鐘}}$。
   - **平均回應時間** $= (4 + 6 + 3) / 3 = \mathbf{13/3 \approx 4.33\text{ 分鐘}}$（可驗算：平均等待 $4/3$ ＋ 平均服務 $(4+3+2)/3 = 3$ ＝ $13/3$！）。

<a id="q-sec-3"></a>

#### ✏️ 練習題

**Q1.** `[Medium]` 依據排隊理論（`DS_Ch5.pdf` Slide 40 ~ 43），若欲預測系統的「回應時間（Response Time）」、「平均佇列長度」與「最大佇列長度」，最核心的兩個輸入變數以及回應時間定義為何？
(A) 輸入：最大容量與節點大小；回應時間＝服務時間－到達時間  
(B) 輸入：到達率（Arrival Rate）與平均服務時間（Average Service Time）；回應時間＝排隊等待時間＋服務時間  
(C) 輸入：佇列指標數與計數器；回應時間＝平均到達時間＋伺服器閒置時間  
(D) 輸入：多伺服器數量與成本；回應時間＝僅計算排隊等待時間（不含服務時間）  

**Q2.** `[Hard]` 某單伺服器客服中心平均每 5 分鐘會處理完 1 通電話，而客戶也剛好平均每 5 分鐘打進 1 通電話（兩者平均速率完全相等，但到達與通話長度皆為隨機變動）。下列敘述何者最符合排隊理論的預測結果？
(A) 因為平均到達率剛好等於平均服務率，系統中永遠不會出現等待排隊的顧客，且客服人員永遠不會閒置  
(B) 系統偶爾會因連續好幾分鐘無來電而閒置，偶爾又會因多通電話隨機連續打入而累積排隊等待顧客  
(C) 若客服人員只有一位（Single-Server），不可能發生任何顧客等待時間超過 0 的情況  
(D) 只有將平均到達率提升至高於平均服務率的兩倍，系統才會開始出現顧客排隊  

👉 [查看本節練習題答案與詳細解析](#ans-sec-3)

---

<a id="sec-4"></a>

### 5-4 佇列經典應用：單伺服器離散事件模擬與資料分類 (Queue Applications) 📄 [Slide 45 ~ 80 / PDF P.23 ~ P.40]

> 📍 **講義對應範圍**：[DS_Ch5.pdf](./../../Reference/NCU_Classes/資料結構/DS_Ch5.pdf) 5-4 Queue Applications — Slide 45 ~ 80 (PDF P.23 ~ P.40)（Simulation: Slide 45 ~ 73 / PDF P.23 ~ P.37；Categorizing Data: Slide 74 ~ 80 / PDF P.37 ~ P.40）  
> 🔗 **關聯**：演算法工程中的**離散事件模擬（Discrete-Event Simulation）**與**基數排序（Radix Sort）**前身概念

#### 📌 核心概念

佇列在作業系統、電腦網路封包緩衝、模擬建模中無所不在（Slide 45）。課本第 5-4 節深入展示兩個經典實作案例：

##### 應用一：海濱太妃糖商店單伺服器模擬 (`taffySimulation`, Slide 46 ~ 73, `Figure 5-13` ~ `5-14`, `Alg 5-9` ~ `5-13`)

一家只有單一結帳窗口的太妃糖店（每日營業 8 小時 ＝ **480 分鐘**），每位客人購買與郵寄處理時間介於 1～10 分鐘。模擬系統使用每 1 分鐘跳動一次的數位時鐘，並維護 **4 個資料結構**（Slide 52 ~ 56, `Figure 5-13`）：
1. **`head`**：包含 `front`, `rear`, `count`。
2. **`node`**：存放 `custNum`（客人編號）、`arriveTime`（到達分鐘）與 `next`。
3. **`custStatus`**：紀錄當前（或上一位）正在櫃檯服務的客人狀態：`custNum`, `arriveTime`, `startTime`, `svcTime`。
4. **`simStats`**：累計模擬結束報表：`numCust`, `totSvcTime`, `totWaitTime`, `maxQueueSize`。

**主迴圈驅動架構（`Alg 5-9`, Slide 60 ~ 64）**：
```text
clock = 1; endTime = 8 * 60; custNum = 0
loop (clock <= endTime OR moreCusts)
    newCustomer (queue, clock, custNum)              // 1. 亂數模擬 (rand%4)+1 == 4 -> 25% 機率新客入隊
    serverFree  (queue, clock, custStatus, moreCusts)// 2. 若櫃檯閒置且隊列非空 -> 出隊開始服務並設 moreCusts=true
    svcComplete (queue, clock, custStatus, runStats, moreCusts) // 3. 若本分鐘剛好服務結束 -> 印單筆/更新統計/設 moreCusts=false
    if (not emptyQueue(queue)) moreCusts = true      // 4. 關店後若仍有人排隊，強制繼續跑直到清空！
    clock = clock + 1
end loop
```
- **為什麼需要 `OR moreCusts`？（Slide 63 ~ 64）**
  因為商店開門到第 480 分鐘才關門，如果第 479 分鐘來的客人還在服務或還在隊伍排隊，模擬不能在 `clock = 481` 硬生生砍斷！注意：**關店後（`clock > 480`），嚴格來說已關門停止新客進入**，而 `moreCusts` 在 `serverFree` 開始服務時設 `true`、在 `svcComplete` 結束時設 `false`，再由第 4 行檢查 `!emptyQueue(queue)` 補設 `true`，確保已進店排隊的人全部服務完才結束模擬。

- **⚠️ 極重要計時邊界公式（`Alg 5-11` & `5-12`, Slide 69 ~ 72）**：
  因為一位顧客佔用的時間是「包含起始分鐘在內的整數分鐘區間」（例如第 1 分鐘開始、服務 2 分鐘 ➔ 佔用第 1 與第 2 分鐘，於**第 2 分鐘結束**！），所以結束時刻公式為：
  $$\text{Complete Time} = \text{startTime} + \text{svcTime} - 1$$
  - **`svcComplete` (`Alg 5-12`) 判斷式**：`if (clock == status.startTime + status.svcTime - 1)` ➔ 完成服務！此時計算等待時間 `waitTime = status.startTime - status.arriveTime`（注意不是 `clock - arriveTime`！），並記錄當下尚在排隊的人數 `queueCount(queue)` 更新 `maxQueueSize`。
  - **`serverFree` (`Alg 5-11`) 判斷式**：`if (clock > status.startTime + status.svcTime - 1)` ➔ 表示上一位已經在更早的分鐘結束了，現在櫃檯為閒置（Idle），可以讓下一位顧客開始！
  - **第一筆客人為何能自動啟動？（Slide 69）**：初始化時 `status.startTime = 0, status.svcTime = 0`，代入公式得 $0 + 0 - 1 = -1$；在 `clock = 1` 時滿足 $1 > -1$，因此系統立刻判定櫃檯閒置而啟動第一位客人！

##### 應用二：保留原始相對順序的資料分類 (`categorize`, Slide 74 ~ 80, `Alg 5-14` ~ `5-15`)

將混雜數列 `{3, 22, 12, 6, 10, 34, 65, 29, 9, 30, 81, 4, 5, 19, 20, 57, 44, 99}` 依區間分成四組（`<10`、`10~19`、`20~29`、`>=30`），但**不進行大小排序、必須維持各組內部原本的出現順序**（Slide 74 ~ 75）：
- 建立 4 條獨立佇列（`q0to9`, `q10to19`, `q20to29`, `qOver29`）。
- 讀入每個數字，用 `if / elseif / else` 判斷歸屬並 `enqueue` 進對應佇列（`Alg 5-15`）。
- 由於佇列的 **FIFO 特性**，每組輸出依舊精準保留輸入時的先後順序（例如 `q0to9` 依序印出 `3 6 9 4 5`，這也是 **穩定分類／Radix Sort** 仰賴佇列的原因！）。
- **記憶體釋放細節（Slide 77）**：若程式分類印完即立刻終止，課本程式將記憶體回收交給作業系統；但若程式之後還有其他工作要執行，**務必呼叫 `destroyQueue` 釋放四條佇列**以免造成記憶體洩漏。

#### 📐 關鍵公式 / 定理

1. **離散分鐘模擬起訖與閒置檢查公式（Slide 69 ~ 72）**：
   - 服務完成條件：$\text{clock} = \text{startTime} + \text{svcTime} - 1$
   - 伺服器閒置條件：$\text{clock} > \text{startTime} + \text{svcTime} - 1$
   - 等待時間：`waitTime = status.startTime - status.arriveTime`
   - 統計輸出平均值：`avrgSvcTime = totSvcTime / numCust`、`avrgWaitTime = totWaitTime / numCust`
2. **多佇列分類穩定性（Stability）**：
   對於同一區間內的任兩元素 $x, y$，若 $x$ 在輸入中先於 $y$，因皆投入同一 FIFO 佇列，輸出必保持 $x$ 先於 $y$。

#### 💡 重要觀念提醒

| 模擬變數／判斷式 | 課本正確設計 | 常見誤寫陷阱 |
| :--- | :--- | :--- |
| **完成時刻判斷** | `clock == startTime + svcTime - 1` | 誤寫 `startTime + svcTime`（會多佔用 1 分鐘！） |
| **閒置可接新客判斷** | `clock > startTime + svcTime - 1` | 誤寫 `>=`（會在上一位剛完成的那一分鐘末搶先接人） |
| **等待時間計算** | `startTime - arriveTime` | 誤寫 `clock - arriveTime`（把服務時間也算成等待時間） |
| **迴圈終止條件** | `clock <= endTime OR moreCusts` | 只寫 `clock <= endTime`（關門時隊伍中的客人會被遺棄） |

#### 📊 範例

**【題目】** 依照課本 `Algorithm 5-9` ~ `5-13` 的 1 分鐘離散模擬規則（`status` 初始為 `startTime = 0, svcTime = 0`），假設系統在各分鐘依序發生以下事件：
- 第 1 分鐘：顧客 `C1` 到達，需要服務 **3 分鐘**。
- 第 2 分鐘：顧客 `C2` 到達，需要服務 **2 分鐘**。
- 第 5 分鐘：顧客 `C3` 到達，需要服務 **2 分鐘**。
（其餘分鐘皆無新客到達，且模擬進行到所有客人都完成服務為止。）

請逐分鐘追蹤 `C1, C2, C3` 的開始分鐘、完成分鐘、等待時間，以及系統最終 `simStats` 的四個欄位值（`numCust`, `totSvcTime`, `totWaitTime`, `maxQueueSize`）。

**【逐步解題】**

- **Minute 1**：
  - `newCustomer`：`C1` 入隊（`arrive=1`），`queue=[C1]`。
  - `serverFree`：`1 > 0+0-1 (-1)` 成立 ➔ 出隊 `C1`，`start=1, svc=3, moreCusts=true`。`queue=[]`。
  - `svcComplete`：`1 == 1+3-1 (3)` 不成立。
- **Minute 2**：
  - `newCustomer`：`C2` 入隊（`arrive=2`），`queue=[C2]`。
  - `serverFree`：`2 > 3` 不成立（忙碌中）。`svcComplete`：`2 == 3` 不成立。
- **Minute 3**：
  - 無新客；`serverFree` 不成立（`3 > 3` 為偽）。
  - `svcComplete`：`3 == 1+3-1 (3)` 成立！`C1` 完成！
    - `waitTime = 1 - 1 = 0`，`numCust=1, totSvcTime=3, totWaitTime=0`；
    - 此刻 `queueCount = 1`（`C2` 在等）➔ `maxQueueSize = 1`；`moreCusts = false`。
  - 迴圈尾端檢查 `!emptyQueue` ➔ `C2` 仍在，故重設 `moreCusts = true`！
- **Minute 4**：
  - `serverFree`：`4 > 3` 成立 ➔ 出隊 `C2`，`start=4, svc=2, moreCusts=true`。`queue=[]`。
  - `svcComplete`：`4 == 4+2-1 (5)` 不成立。
- **Minute 5**：
  - `newCustomer`：`C3` 入隊（`arrive=5`），`queue=[C3]`。
  - `serverFree`：`5 > 5` 不成立。
  - `svcComplete`：`5 == 4+2-1 (5)` 成立！`C2` 完成！
    - `waitTime = 4 - 2 = 2`，`numCust=2, totSvcTime=5, totWaitTime=2`；`queueCount=1` (`C3`)。
  - 迴圈尾端檢查 `!emptyQueue` ➔ 重設 `moreCusts = true`。
- **Minute 6**：
  - `serverFree`：`6 > 5` 成立 ➔ 出隊 `C3`，`start=6, svc=2, moreCusts=true`。`queue=[]`。
- **Minute 7**：
  - `svcComplete`：`7 == 6+2-1 (7)` 成立！`C3` 完成！
    - `waitTime = 6 - 5 = 1`，`numCust=3, totSvcTime=7, totWaitTime=3`；`queueCount=0`；`moreCusts = false`。
  - 迴圈尾端佇列已空，`moreCusts` 保持 `false` ➔ 模擬結束！

**最終 `simStats` 報表結果**：
- `numCust = 3`、`totSvcTime = 7`（平均 `2.33` 分）、`totWaitTime = 3`（平均 `1.00` 分）、`maxQueueSize = 1`。

<a id="q-sec-4"></a>

#### ✏️ 練習題

**Q1.** `[Hard]` 在課本單伺服器模擬程式 `Algorithm 5-11 (serverFree)` 與 `Algorithm 5-12 (svcComplete)` 中，某位顧客於第 `10` 分鐘開始接受服務（`startTime = 10`），系統亂數配給他的服務時間為 `4` 分鐘（`svcTime = 4`）。請問這位顧客會在第幾分鐘被判定「服務完成（`svcComplete`）」？下一位正在排隊的顧客最快會在第幾分鐘由 `serverFree` 接手開始服務？
(A) 第 `13` 分鐘完成；下一位最快第 `14` 分鐘開始  
(B) 第 `14` 分鐘完成；下一位最快第 `14` 分鐘開始  
(C) 第 `14` 分鐘完成；下一位最快第 `15` 分鐘開始  
(D) 第 `13` 分鐘完成；下一位最快第 `13` 分鐘開始  

**Q2.** `[Medium]` 檢視模擬主迴圈 `Algorithm 5-9`（Slide 62）：為何迴圈條件必須寫成 `loop (clock <= endTime OR moreCusts)`，且要在執行完 `svcComplete` 後補上 `if (not emptyQueue(queue)) moreCusts = true`？
(A) 因為沒有這個旗標的話，`newCustomer` 函式無法使用取模運算 `% 4`  
(B) 為確保第 480 分鐘閉店時刻到來時，已經在櫃檯服務中或仍在佇列排隊的顧客全部都能處理完畢後才結束模擬，且不遺漏在最後一位完成瞬間仍在隊伍中等待的客人  
(C) 為了讓 `clock` 可以無限倒數計時直到記憶體耗盡  
(D) 因為佇列在閉店後會自動轉換成堆疊（Stack）結構  

**Q3.** `[Medium]` 若使用課本 `Algorithm 5-14` 與 `5-15`（四個分類佇列：`<10`、`10~19`、`20~29`、`>=30`）依序處理輸入序列 `[25, 8, 17, 32, 3, 12, 21]`，則依序印出四條佇列後的完整輸出序列為何？若該分類程式只是大型系統中的一個子函式（結束後系統仍須長時間運行），應注意什麼？
(A) `[3, 8, 12, 17, 21, 25, 32]`；必須由大到小反轉  
(B) `[8, 3, 17, 12, 25, 21, 32]`；子函式結束前應明確呼叫 `destroyQueue` 釋放四條佇列以免記憶體洩漏  
(C) `[8, 3, 12, 17, 21, 25, 32]`；不須釋放記憶體，因 C++ 會自動回收  
(D) `[32, 25, 21, 17, 12, 8, 3]`；必須檢查 `stackTop`  

👉 [查看本節練習題答案與詳細解析](#ans-sec-4)

---

## 📋 本章重點速記表

| # | 觀念 / 演算法 | 講義出處 | 一句話定義 | 核心條件 / 複雜度 |
| :-- | :--- | :---: | :--- | :--- |
| 1 | **Queue FIFO 核心** | 5-1 / Slide 3~12 (P.2~6) | 尾端（Rear）插入，前端（Front）刪除之線性結構 | 同時維護 `front` 與 `rear`；出隊順序唯一 |
| 2 | **Linked Queue 結構** | 5-2 / Slide 14~18 (P.7~9) | Head 頭節點存 metadata，Data Node 串連成鏈 | Head 必備 `front`、`rear`、`count` 三欄位 |
| 3 | **Enqueue 邊界** | 5-2 / Slide 23~28 (P.12~14) | 插入空佇列與非空佇列指標更新截然不同 | 空：`front=rear=newPtr`；非空：`rear->next=newPtr` |
| 4 | **Dequeue 懸空陷阱** | 5-2 / Slide 29~31 (P.15~16) | 刪除唯一剩餘元素時必須同步重設 `rear` | **`if (count == 1) rear = null`**；否則產生 Dangling Pointer |
| 5 | **FullQueue 探測** | 5-2 / Slide 35 (P.18) | 鏈結無固定上限，動態試配置節點檢查記憶體 | `allocate(temp)` 成功立即 `recycle` 並回傳 `false` |
| 6 | **DestroyQueue** | 5-2 / Slide 37 (P.19) | 逐節點走訪釋放並歸零 Metadata | 須先存 `pWalker->next` 再 `recycle`；$O(n)$ |
| 7 | **Queuing Theory** | 5-3 / Slide 38~44 (P.19~22) | 用到達率與平均服務時間預測排隊效能 | **$\text{Response Time} = \text{Wait Time} + \text{Service Time}$** |
| 8 | **模擬結束時間公式** | 5-4 / Slide 69~72 (P.35~36) | 包含起始分鐘的整數時間區間結束點計算 | 完成：`clock == start + svc - 1`；閒置：`>` |
| 9 | **多佇列穩定分類** | 5-4 / Slide 74~80 (P.37~40) | 依區間入各 FIFO 佇列，保留原始相對順序 | `if / elseif / else` 分桶；長期程式須銷毀佇列 |

---

## 🃏 考前速查卡片

| 正面 (問題) | 背面 (答案) |
| :--- | :--- |
| 為什麼單向鏈結佇列中，所有資料節點的 `next` 指標一定要從 `front` 指向 `rear`，而不能倒過來指？ | 若 `front` 指向 `rear`，刪除 `front` 時直接把 `front = front->next` 即可，與在 `rear` 插入同樣是 **$O(1)$**；若指標倒指，刪除 `front` 時將必須從 `rear` 一路走訪找前驅節點，複雜度退化成 $O(n)$。 |
| 刪除 Linked Queue 中最後一筆資料時，忘了將 `queue.rear` 設為 `null` 會怎樣？ | 該節點記憶體隨即被 `recycle` 釋放，`queue.rear` 將變成指向垃圾記憶體的**懸空指標（Dangling Pointer）**，若立即呼叫 `queueRear()` 或後續誤用便會引發未定義錯誤。 |
| 單伺服器模擬中，若客人從第 1 分鐘開始且服務時間為 2 分鐘，為何在第 2 分鐘（而非第 3 分鐘）就算完成？ | 因為模型以「佔用完整 1 分鐘格子」計時：第 1 分鐘與第 2 分鐘共佔了兩格，因此於第 $1 + 2 - 1 = 2$ 分鐘末完成服務，第 3 分鐘起（`3 > 2`）櫃檯就空出來接下一位！ |
| 為什麼「平均到達率 ＝ 平均服務率」的系統，還是經常出現顧客排隊？ | 因為顧客到達與服務時間往往是**隨機變動**（有時一連幾分鐘沒人讓伺服器閒置，有時幾位客人緊接著湧入），無法像生產線輸送帶般完全均勻對齊。 |

---

## ⚠️ 本章常見考試陷阱

1. **混淆空佇列與單一節點刪除的指標處理**：
   - 陷阱：`enqueue` 時忘了處理空佇列 `front = newPtr`；或 `dequeue` 刪最後一個節點時忘了把 `rear` 歸 `null`。
   - 正確口訣：**從 0 變 1 雙指標同指新節點；從 1 變 0 雙指標同步歸 `null`**。
2. **模擬系統的「加減 1」Off-by-One 錯誤**：
   - 陷阱：看到「第 5 分鐘開始、服務 3 分鐘」，直覺回答第 8 分鐘完成（多算 1 分鐘）。
   - 正確做法：套用課本定義 **`complete = startTime + svcTime - 1`** $= 5 + 3 - 1 = 7$（佔用第 5、6、7 分鐘），下一位第 8 分鐘開始！
3. **`waitTime` 與 `responseTime` 混淆**：
   - 陷阱：把總耗時 `responseTime` 當成 `waitTime`。
   - 正確做法：`waitTime = startTime - arriveTime`（純枯等時間）；`responseTime = waitTime + svcTime`（含服務時間）。
4. **誤把「資料分類」當作「資料排序」**：
   - 陷阱：以為 4-queue 分類程式會將每個區間裡面的數字也由小到大排好。
   - 正確做法：同一個桶子裡的數字只會依照 FIFO **保留原本輸入先後順序**，並不會重新排序內部大小（Slide 75 明確強調！）。

---

## 📊 本章練習題統計

| 難度 | 題數 |
| :--- | :---: |
| Easy | 0 |
| Medium | 6 |
| Hard | 4 |
| **合計** | **10** |

---

## 🔑 本章練習題答案與詳細解析 (Answer Key)

<a id="ans-sec-1"></a>

### 5-1 練習題解析

**Q1 答案：(A)**  

- **詳細解析**：
  - 1. `Enqueue(10)` ➔ `[10]`
  - 2. `Enqueue(20)` ➔ `[10, 20]`
  - 3. `QueueFront()` ➔ 回傳 `10`（不移除），佇列仍為 `[10, 20]`
  - 4. `Dequeue()` ➔ 彈出 `10`，佇列變為 `[20]`
  - 5. `Enqueue(30)` ➔ `[20, 30]`
  - 6. `QueueRear()` ➔ 回傳 `30`（不移除），佇列仍為 `[20, 30]`
  - 7. `Enqueue(40)` ➔ `[20, 30, 40]`
  - 8. `Dequeue()` ➔ 彈出 **`20`**，剩餘 **`[30, 40]`**（故 `front = 30, rear = 40`）。
  - (B) 誘答解析：誤把唯讀的 `QueueFront()` 當作會刪除元素，或搞錯步驟數。故選 (A)。
- ↩️ [返回 Section 1 題目](#q-sec-1) ｜ 🗺️ [返回知識架構圖](#tree-diagram)

**Q2 答案：(C)**  

- **詳細解析**：
  - (C) 錯誤：由於佇列嚴格遵守**先進先出（FIFO）**，即使中途穿插任意次 `Dequeue()`（只要合法不觸發 Underflow），`A` 一定先於 `B`、`B` 一定先於 `C` 出隊，唯一可能的出隊序列只有 `A, B, C`（反序輸出 `C, B, A` 是 Stack 的 LIFO 特性）。
  - (A)、(B)、(D) 皆正確。故選 (C)。
- ↩️ [返回 Section 1 題目](#q-sec-1) ｜ 🗺️ [返回知識架構圖](#tree-diagram)

---

<a id="ans-sec-2"></a>

### 5-2 練習題解析

**Q1 答案：(C)**  

- **詳細解析**：
  - (C) 正確：對應 `DS_Ch5.pdf` Slide 29 ~ 31 (`Algorithm 5-3`)。當 `count == 1` 時，`front` 與 `rear` 指向同一節點 `deleteLoc`。執行 `front = front->next` 會讓 `front` 自動成為 `null`，但 `rear` 不會自動改變；節點被 `recycle(deleteLoc)` 釋放後，`rear` 便成為指向無效記憶體的懸空指標！
  - (A) 誘答解析：`front` 原本指向最後一個節點的 `next` 就是 `null`，所以 `front` 本身會自動變成 `null`，真正沒跟著歸零的是 `rear`。故選 (C)。
- ↩️ [返回 Section 2 題目](#q-sec-2) ｜ 🗺️ [返回知識架構圖](#tree-diagram)

**Q2 答案：(B)**  

- **詳細解析**：
  - (B) 正確：對應 `DS_Ch5.pdf` Slide 25 ~ 28 (`Algorithm 5-2`)。插入空佇列時 `front` 和 `rear` 原本皆為 `null`，兩者都必須指往第一個新節點；非空佇列時則只需將舊 `rear->next` 與 `queue.rear` 指向新節點即可，`front` 不動。
  - (A) 誘答解析：剛好說反，必須從 `front` 指向 `rear` 才能頭刪尾插皆為 $O(1)$。
  - (C) 誘答解析：入隊是在 `rear` 端進行，非空時不更動 `front`。故選 (B)。
- ↩️ [返回 Section 2 題目](#q-sec-2) ｜ 🗺️ [返回知識架構圖](#tree-diagram)

**Q3 答案：(C)**  

- **詳細解析**：
  - (C) 正確：對應 `DS_Ch5.pdf` Slide 37 (`Algorithm 5-8`)。釋放當前節點前必須先把 `pWalker` 推往下一個節點，全數回收完再把 Head metadata 重設為空佇列狀態。
  - (A)/(B) 誘答解析：對應 Slide 35 (`Algorithm 5-6`)，鏈結佇列無固定 `MAX_SIZE`，是靠嘗試 `allocate(tempPtr)` 檢查是否還有 Heap 記憶體；若配置成功必須**立刻 `recycle(tempPtr)`**（否則每次檢查都漏洩一個節點！）並回傳 `false`（未滿）。
  - (D) 誘答解析：`destroyQueue` 必須逐一走訪釋放所有 $n$ 個節點，複雜度為 $O(n)$。故選 (C)。
- ↩️ [返回 Section 2 題目](#q-sec-2) ｜ 🗺️ [返回知識架構圖](#tree-diagram)

---

<a id="ans-sec-3"></a>

### 5-3 練習題解析

**Q1 答案：(B)**  

- **詳細解析**：
  - (B) 正確：對應 `DS_Ch5.pdf` Slide 40 ~ 43 (`Figure 5-12`)。排隊理論兩大輸入為到達率與平均服務時間，而回應時間（Response Time）衡量顧客從進入系統排隊到服務完成離開的總耗時（等待時間＋服務時間）。
  - (D) 誘答解析：混淆了「Wait Time（純排隊時間）」與「Response Time（總回應時間）」。故選 (B)。
- ↩️ [返回 Section 3 題目](#q-sec-3) ｜ 🗺️ [返回知識架構圖](#tree-diagram)

**Q2 答案：(B)**  

- **詳細解析**：
  - (B) 正確：對應 `DS_Ch5.pdf` Slide 41。只有在到達與服務時間皆為「完全固定無變異的規律排程」時才不會積壓；一旦具有隨機性，即使長期平均速率相等，短期波動仍會交替產生伺服器閒置與佇列排隊等待。
  - (A) 誘答解析：誤把「長期平均值相等」當作「每一瞬間都不會重疊到達」。故選 (B)。
- ↩️ [返回 Section 3 題目](#q-sec-3) ｜ 🗺️ [返回知識架構圖](#tree-diagram)

---

<a id="ans-sec-4"></a>

### 5-4 練習題解析

**Q1 答案：(A)**  

- **詳細解析**：
  - 套用課本完成時間公式（`DS_Ch5.pdf` Slide 69 ~ 72）：
    $$\text{Complete Time} = \text{startTime} + \text{svcTime} - 1 = 10 + 4 - 1 = \mathbf{13}$$
    代表這位顧客佔用了第 `10, 11, 12, 13` 共四個完整分鐘，因此在第 **`13`** 分鐘的 `svcComplete` 判定完成。
  - 檢視下一位啟動條件 `clock > startTime + svcTime - 1`（`clock > 13`）：第 `13` 分鐘內櫃檯仍在完成前一位的作業，因此最快在 **`clock = 14`** 時條件成立，由 `serverFree` 接手下一位顧客！
  - (C) 誘答解析：忘了減 1（誤算 `10 + 4 = 14`），這正是本節最經典的 Off-by-One 陷阱！故選 (A)。
- ↩️ [返回 Section 4 題目](#q-sec-4) ｜ 🗺️ [返回知識架構圖](#tree-diagram)

**Q2 答案：(B)**  

- **詳細解析**：
  - (B) 正確：對應 `DS_Ch5.pdf` Slide 62 ~ 64 (`Algorithm 5-9`)。`moreCusts` 追蹤「是否仍有顧客在服務中或隊伍裡」。當最後一位正在服務的客人完成時，`svcComplete` 會把 `moreCusts` 設為 `false`；緊接著第 4 行的 `if (not emptyQueue(queue)) moreCusts = true` 就是為了捕捉「隊伍裡還有人等著進下一輪 `serverFree`」的狀況，防止模擬提早跳出！
- ↩️ [返回 Section 4 題目](#q-sec-4) ｜ 🗺️ [返回知識架構圖](#tree-diagram)

**Q3 答案：(B)**  

- **詳細解析**：
  - 1. 將 `[25, 8, 17, 32, 3, 12, 21]` 分別入 4 條 FIFO 佇列：
     - `q0to9 (<10)`：`[8, 3]`
     - `q10to19 (10~19)`：`[17, 12]`
     - `q20to29 (20~29)`：`[25, 21]`
     - `qOver29 (>=30)`：`[32]`
     - 依序印出為 **`[8, 3, 17, 12, 25, 21, 32]`**（各組內保持原有順序，不會排序成 `3, 8` 或 `12, 17`！）。
  - 2. 對應 Slide 77：若為長期運行的系統子函式，結束前應呼叫 `destroyQueue` 釋放記憶體，否則每次分類都會洩漏節點。
  - (A)/(C) 誘答解析：誤以為分類佇列會把同組元素從小到大排序。故選 (B)。
- ↩️ [返回 Section 4 題目](#q-sec-4) ｜ 🗺️ [返回知識架構圖](#tree-diagram)
