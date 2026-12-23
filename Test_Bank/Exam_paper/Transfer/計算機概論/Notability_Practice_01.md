# 116 台聯大 A4 計算機概論 Notability 題庫實戰卷 #01 (全 47 份高頻陷阱與錯題本實測)

## 測驗說明區
- **科目**：計算機概論（清大資工 A4 加權 $\times 2$）
- **測驗時間**：80 分鐘
- **總分**：100 分｜**116 目標分數**：90+ 分
- **出題模式**：`mock`（全題源精選自 Google Drive Notability 全量 47 份計概 PDF 題庫＋分類錯題與考前筆記，鎖定 🔴 四大高危弱項模組：C/C++/OOP、資料結構、演算法、網路原理，並混編 6 題高風險原筆記勘誤回馬槍）
- **雙階段無提示作答規範**：
  1. 作答期間**嚴禁查閱筆記、程式碼編譯器或詳解**；所有題幹均已移除提示與解答。
  2. 共 20 題單選（每題 5 分，答錯不倒扣）；交卷前請於每題旁標註信心狀態（`會寫` / `靠猜` / `忘記公式/定義`），建議直接於 **Task Commander「刷題戰情室」** 計時互動開寫！

---

## 單選題（共 20 題，每題 5 分，答錯不倒扣）
> 每題僅有一個最佳答案，請特別注意 Excess-127 偏移、指標優先順序、樹旋轉過繼、非連續子網遮罩與 SQL 欄位/子查詢語意。

### 第 1 題（5 分） `[🔁 間隔複習回馬槍]`

What is the IEEE-754 single-precision (32-bit: 1-bit Sign, 8-bit Exponent in Excess-127, 23-bit Mantissa) floating-point representation of $(11.0101)_2$?

- **(A)** `1 10000000 10101000000000000000000`
- **(B)** `1 00000001 11010100000000000000000`
- **(C)** `0 00000001 10101000000000000000000`
- **(D)** `0 10000000 11010100000000000000000`
- **(E)** None of the above

> **信心標記**：`[ ] 會寫`　`[ ] 靠猜`　`[ ] 忘記公式/定義`

---

### 第 2 題（5 分）

Minimize the 4-variable Boolean function
$$F(A, B, C, D) = \sum m(1, 3, 8, 9, 10, 12) + \sum d(0, 11, 13, 14)$$
into its minimal **Sum-of-Products (SOP)** expression.

- **(A)** $\overline{B}\overline{D} + AD$
- **(B)** $\overline{B}D + A\overline{D}$
- **(C)** $\overline{B}D + \overline{A}\overline{D}$
- **(D)** $BD + A\overline{D}$
- **(E)** $\overline{A}\overline{B}D + AB\overline{D}$

> **信心標記**：`[ ] 會寫`　`[ ] 靠猜`　`[ ] 忘記公式/定義`

---

### 第 3 題（5 分） `[🔁 間隔複習回馬槍]`

A byte-addressable 32-bit computer uses a **$2^2$-way (4-way) Set-Associative Cache**. Given that the byte-within-block **Offset** is `6 bits` and the set **Index** is `10 bits`, what is the total **data capacity** of this cache (excluding Tag and valid bits)?

- **(A)** $64\text{ KiB}$
- **(B)** $128\text{ KiB}$
- **(C)** $256\text{ KiB}$
- **(D)** $512\text{ KiB}$
- **(E)** $1\text{ MiB}$

> **信心標記**：`[ ] 會寫`　`[ ] 靠猜`　`[ ] 忘記公式/定義`

---

### 第 4 題（5 分）

A computer has **$2048\text{ MB}$** of main memory ($1\text{ MB} = 1024\text{ KB}$, $1\text{ KB} = 1024\text{ Bytes}$), and the smallest addressable unit (one **word**) is **$4\text{ bytes}$**. At least how many bits are required for the address bus to address every word in memory?

- **(A)** $19$
- **(B)** $25$
- **(C)** $28$
- **(D)** $29$
- **(E)** $31$

> **信心標記**：`[ ] 會寫`　`[ ] 靠猜`　`[ ] 忘記公式/定義`

---

### 第 5 題（5 分）

Four processes arrive as follows: $P_1(\text{AT}=0, \text{BT}=8)$, $P_2(\text{AT}=1, \text{BT}=4)$, $P_3(\text{AT}=2, \text{BT}=2)$, $P_4(\text{AT}=3, \text{BT}=1)$. Using standard **Round-Robin (RR)** CPU scheduling with time quantum $TQ = 2\text{ ms}$ (if a new arrival and a time-quantum expiration happen at the same timestamp, the newly arrived process enters the FIFO Ready Queue **before** the preempted process), what are the **Average Waiting Time (AWT)** and **Average Turnaround Time (ATT)**?

- **(A)** $\text{AWT} = 5.0\text{ ms},\; \text{ATT} = 8.75\text{ ms}$
- **(B)** $\text{AWT} = 4.5\text{ ms},\; \text{ATT} = 8.25\text{ ms}$
- **(C)** $\text{AWT} = 5.5\text{ ms},\; \text{ATT} = 9.25\text{ ms}$
- **(D)** $\text{AWT} = 4.75\text{ ms},\; \text{ATT} = 8.5\text{ ms}$
- **(E)** $\text{AWT} = 6.0\text{ ms},\; \text{ATT} = 9.75\text{ ms}$

> **信心標記**：`[ ] 會寫`　`[ ] 靠猜`　`[ ] 忘記公式/定義`

---

### 第 6 題（5 分） `[🔁 間隔複習回馬槍]`

Which of the following statements regarding Operating Systems (Virtual Memory, Deadlock, and Memory Allocation) is **TRUE**?

- **(A)** The Second-Chance (Clock) page replacement algorithm is a stack algorithm, so it can never exhibit Belady's Anomaly.
- **(B)** In a Resource Allocation Graph (RAG) where resource types may have multiple instances, the existence of a cycle is a sufficient condition for deadlock.
- **(C)** Pure Segmentation suffers from internal fragmentation inside variable-sized segments, whereas pure Paging suffers from external fragmentation.
- **(D)** Under the Page-Fault Frequency (PFF) allocation strategy, when a process's page-fault rate exceeds the upper threshold, the OS allocates additional frames to it (or suspends a process if no free frames are available).
- **(E)** In a single-instance RAG, a cycle is a necessary but insufficient condition for deadlock.

> **信心標記**：`[ ] 會寫`　`[ ] 靠猜`　`[ ] 忘記公式/定義`

---

### 第 7 題（5 分）

What is the output of the following C++ program fragment?

```cpp
#include <iostream>
int main() {
    int A[5];
    int *p;
    for (int i = 0; i <= 4; i++) { A[i] = 5 - i; }
    p = A;
    std::cout << *p << " ";
    std::cout << *(p++) << " ";
    std::cout << *++p << " ";
    std::cout << ++*p << " ";
    std::cout << (*p)++ << " ";
    std::cout << *(--p);
    return 0;
}
```

- **(A)** `5 4 3 4 4 3`
- **(B)** `5 5 4 4 5 4`
- **(C)** `5 5 3 4 4 4`
- **(D)** `5 5 3 4 5 5`
- **(E)** `5 4 3 3 4 4`

> **信心標記**：`[ ] 會寫`　`[ ] 靠猜`　`[ ] 忘記公式/定義`

---

### 第 8 題（5 分） `[🔁 間隔複習回馬槍]`

What is the exact output printed by the following C++ program?

```cpp
#include <iostream>
class A {
public:
    int oid;
    A(int i) { oid = i; }
    ~A() { std::cout << oid; }
};
void fun1() {
    A a2(2);
    static A a3(3);
}
int main() {
    A a1(1);
    fun1();
    return 0;
}
```

- **(A)** `321`
- **(B)** `213`
- **(C)** `231`
- **(D)** `123`
- **(E)** `312`

> **信心標記**：`[ ] 會寫`　`[ ] 靠猜`　`[ ] 忘記公式/定義`

---

### 第 9 題（5 分）

Consider the following imperative pseudocode with global variable `i` and array `A`:

```c
int i = 0;
int A[3] = {10, 20, 30};

void swap_test(int x, int y) {
    x = x + 1;
    i = i + 1;
    y = y + 5;
}

int main() {
    swap_test(i, A[i]);
}
```

What are the values of `(i, A[0], A[1], A[2])` immediately after `swap_test(i, A[i])` returns under **(I) Call-by-value-result** (copy-in/copy-out, L-values evaluated at call time) and **(II) Call-by-name**, respectively?

- **(A)** `(I) (1, 15, 20, 30)`；`(II) (2, 10, 20, 35)`
- **(B)** `(I) (2, 10, 20, 35)`；`(II) (2, 10, 20, 35)`
- **(C)** `(I) (2, 15, 20, 30)`；`(II) (1, 15, 20, 30)`
- **(D)** `(I) (1, 15, 20, 30)`；`(II) (2, 15, 20, 30)`
- **(E)** `(I) (2, 10, 25, 30)`；`(II) (2, 10, 20, 35)`

> **信心標記**：`[ ] 會寫`　`[ ] 靠猜`　`[ ] 忘記公式/定義`

---

### 第 10 題（5 分）

What is the output of the following Java program?

```java
import java.util.PriorityQueue;

class Execute {
    public static void main(String[] args) {
        PriorityQueue<String> pq = new PriorityQueue<>();
        pq.add("elephant");
        pq.add("tiger");
        pq.add("monkey");
        System.out.print(pq.poll() + pq.peek());
    }
}
```

- **(A)** `tigermonkey`
- **(B)** `tigerelephant`
- **(C)** `monkeyelephant`
- **(D)** `elephantmonkey`
- **(E)** `elephanttiger`

> **信心標記**：`[ ] 會寫`　`[ ] 靠猜`　`[ ] 忘記公式/定義`

---

### 第 11 題（5 分） `[🔁 間隔複習回馬槍]`

In a 2D array $A$, each element occupies size $d = 1$ memory unit, and the storage order (Row-Major or Column-Major) is **not** explicitly specified. Given that $\text{Loc}(A[3, 3]) = 121$ and $\text{Loc}(A[6, 4]) = 159$, what is $\text{Loc}(A[4, 9])$?

- **(A)** $27$
- **(B)** $272$
- **(C)** $310$
- **(D)** $325$
- **(E)** $332$

> **信心標記**：`[ ] 會寫`　`[ ] 靠猜`　`[ ] 忘記公式/定義`

---

### 第 12 題（5 分）

Insert the keys `29, 28, 27, 26, 1, 2, 19` sequentially into an initially empty **AVL Tree**. What is the **Preorder** traversal sequence of the resulting balanced tree?

- **(A)** `26, 1, 2, 19, 28, 27, 29`
- **(B)** `26, 2, 1, 19, 28, 27, 29`
- **(C)** `27, 2, 1, 26, 19, 28, 29`
- **(D)** `26, 2, 1, 19, 27, 28, 29`
- **(E)** `28, 26, 2, 1, 19, 27, 29`

> **信心標記**：`[ ] 會寫`　`[ ] 靠猜`　`[ ] 忘記公式/定義`

---

### 第 13 題（5 分）

Which of the following statements about Linked Lists and Binary Search Trees (BST) is **TRUE**?

- **(A)** When deleting a node with two children from a BST, it should be replaced with the **maximum** node in its **right** subtree (`Max(right subtree)`).
- **(B)** Merging two non-empty circular singly linked lists (each pointed to by its tail node) requires $\Theta(n)$ time.
- **(C)** When inserting a new node `t` immediately after node `X` in a non-circular doubly linked list (assuming `X->Rlink != NULL`), `(X->Rlink)->Llink = t` must be updated **before** `X->Rlink = t` overwrites the successor pointer.
- **(D)** In C/C++, testing whether pointer `y` is null should be written as `if (y = NULL)`.
- **(E)** A standard singly linked list supports $O(1)$ random access to the $k$-th element.

> **信心標記**：`[ ] 會寫`　`[ ] 靠猜`　`[ ] 忘記公式/定義`

---

### 第 14 題（5 分）

Given an 8-vertex directed weighted graph with edges:
$5 \to 4\,(1500)$, $5 \to 6\,(250)$, $6 \to 7\,(900)$, $6 \to 8\,(1400)$, $7 \to 8\,(1000)$, $4 \to 3\,(1200)$, $3 \to 2\,(800)$, $3 \to 1\,(1000)$, $2 \to 1\,(300)$, $8 \to 1\,(1700)$.
Running **Dijkstra's single-source shortest path algorithm** starting from vertex $V_5$, what are the shortest distances $\text{dist}[V_1]$ and $\text{dist}[V_2]$?

- **(A)** $\text{dist}[V_1] = 3350,\; \text{dist}[V_2] = 3500$
- **(B)** $\text{dist}[V_1] = 3350,\; \text{dist}[V_2] = 3250$
- **(C)** $\text{dist}[V_1] = 3450,\; \text{dist}[V_2] = 3250$
- **(D)** $\text{dist}[V_1] = 3700,\; \text{dist}[V_2] = 3500$
- **(E)** $\text{dist}[V_1] = 3350,\; \text{dist}[V_2] = 3800$

> **信心標記**：`[ ] 會寫`　`[ ] 靠猜`　`[ ] 忘記公式/定義`

---

### 第 15 題（5 分）

Apply standard **Shell Sort** (ascending) to the array `[8, 5, 2, 7, 1, 3, 4]` using the gap sequence `3 -> 2 -> 1`. What is the array state **immediately after** completing the `Gap = 2` pass?

- **(A)** `[4, 1, 2, 7, 5, 3, 8]`
- **(B)** `[1, 2, 3, 4, 5, 7, 8]`
- **(C)** `[2, 1, 4, 3, 5, 7, 8]`
- **(D)** `[2, 4, 1, 3, 5, 7, 8]`
- **(E)** `[1, 3, 2, 4, 5, 7, 8]`

> **信心標記**：`[ ] 會寫`　`[ ] 靠猜`　`[ ] 忘記公式/定義`

---

### 第 16 題（5 分）

A network `140.12.0.0` uses the **non-contiguous subnet mask** `255.255.24.192`. Which of the following IP addresses belongs to a **different** subnet from the others?

- **(A)** `140.12.26.72`
- **(B)** `140.12.23.71`
- **(C)** `140.12.48.96`
- **(D)** `140.12.80.80`
- **(E)** `140.12.16.65`

> **信心標記**：`[ ] 會寫`　`[ ] 靠猜`　`[ ] 忘記公式/定義`

---

### 第 17 題（5 分）

Using Cyclic Redundancy Check (**CRC**) with generator polynomial $G(x) = x^5 + x + 1$ and original data bitstring $T = \texttt{1101011111}$, what is the complete **transmitted bitstring** (Data + CRC remainder)?

- **(A)** `110101111101011`
- **(B)** `110101111110011`
- **(C)** `110101111101101`
- **(D)** `110101111110101`
- **(E)** `110101111111010`

> **信心標記**：`[ ] 會寫`　`[ ] 靠猜`　`[ ] 忘記公式/定義`

---

### 第 18 題（5 分） `[🔁 間隔複習回馬槍]`

Which of the following networking statements is **TRUE**?

- **(A)** A standard Ethernet (Layer 2) frame header directly stores Destination IP and Source IP addresses.
- **(B)** The IPv6 address `2002:0DB8:0000:0000:00C6:0000:49AB:0009` compresses cleanly to `2002:DB8::C6:0:49AB:9`, and an Ethernet frame carries Destination MAC and Source MAC addresses.
- **(C)** In the IPX/SPX protocol suite, IPX operates at Layer 4 (Transport) and SPX operates at Layer 3 (Network).
- **(D)** The host `192.168.2.24/26` and the address `192.168.2.128/26` belong to the exact same `/26` IPv4 subnet.
- **(E)** A single IPv6 address may contain two separate `::` zero-compression tokens when two non-adjacent groups of zeros exist.

> **信心標記**：`[ ] 會寫`　`[ ] 靠猜`　`[ ] 忘記公式/定義`

---

### 第 19 題（5 分）

Suppose relation `Supply(Sid, Sname)` contains 4 rows: `('S1','A'), ('S2','B'), ('S3','C'), ('S4','D')`, relation `R(A, B)` contains `{(a,1), (b,2), (c,3)}`, and relation `S(B, C)` contains `{(2,x), (3,y), (4,z)}`.
Consider two SQL queries:
- Query 1: `SELECT Sname FROM Supply WHERE EXISTS (SELECT * FROM Supply WHERE Sname = 'A');`
- Query 2: `SELECT * FROM R NATURAL JOIN S;`

What are the exact outputs of **Query 1** and **Query 2**?

- **(A)** Query 1 returns `1 row ('A')`; Query 2 has `4 columns (A, R.B, S.B, C)` with 2 rows.
- **(B)** Query 1 returns `4 rows ('A','B','C','D')`; Query 2 has `4 columns (A, R.B, S.B, C)` with 2 rows.
- **(C)** Query 1 returns `1 row ('A')`; Query 2 has `3 columns (A, B, C)` with 2 rows.
- **(D)** Query 1 returns `0 rows`; Query 2 has `3 columns (A, B, C)` with 3 rows.
- **(E)** Query 1 returns `4 rows ('A','B','C','D')`; Query 2 has `3 columns (A, B, C)` with 2 rows.

> **信心標記**：`[ ] 會寫`　`[ ] 靠猜`　`[ ] 忘記公式/定義`

---

### 第 20 題（5 分）

Which of the following statements about Information Security, Compression, and Distributed Systems is **TRUE**?

- **(A)** Both `.PNG` and `.GIF` use lossy compression algorithms, while `ZIP` can be either lossy or lossless.
- **(B)** A Zero-day attack refers specifically to an attack exploiting international timezone differences before a `batch file` can be distributed.
- **(C)** Verifying a digital signature with the sender's public key is an application of symmetric encryption.
- **(D)** According to the CAP theorem, every distributed database can simultaneously guarantee strong Consistency, full Availability, and Partition tolerance under network partitions.
- **(E)** A One-Time Pad (OTP) achieves perfect secrecy using a truly random single-use key at least as long as the plaintext; `.PNG` uses lossless compression; and a Certificate Authority (CA) signs certificates using asymmetric (PKI) cryptography.

> **信心標記**：`[ ] 會寫`　`[ ] 靠猜`　`[ ] 忘記公式/定義`

