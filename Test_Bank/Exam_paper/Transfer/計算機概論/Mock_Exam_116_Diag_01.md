# 116 台聯大 A4 計算機概論喚醒診斷卷 #01 (八大核心＋防遺忘回馬槍)

## 測驗說明區
- **科目**：計算機概論（清大資工 A4 加權 $\times 2$）
- **測驗時間**：70 分鐘
- **總分**：100 分｜**116 目標分數**：90+ 分
- **出題模式**：`diagnostic`（含 6 題間隔複習回馬槍）
- **作答規範**：共 20 題單選（每題 5 分，答錯不倒扣），涵蓋台聯大八大核心模組與 113–114 深水實務題，並強制混編 6 題 115 實考與易忘高危回馬槍。作答期間不查表，每題必標註信心標籤。
- **雙階段無提示與信心標記**：作答期間嚴禁查閱公式表或詳解；交卷前請於每題旁標註信心狀態（`會寫` / `靠猜` / `忘記公式`）。建議直接於 **Task Commander「刷題戰情室」** 計時互動開寫！

---

## 單選題（共 20 題，每題 5 分，答錯不倒扣）
> 每題僅有一個最佳答案，請特別注意指標語法、名詞定義與邊界條件。

### 第 1 題（5 分）

In the IEEE-754 single-precision (32-bit) floating-point standard, what does a bit pattern represent when the **exponent field is all 1s (`11111111`)** and the **fraction (mantissa) field is non-zero**?

- **(A)** Positive or negative infinity ($\pm\infty$)
- **(B)** Denormalized (subnormal) number
- **(C)** Not a Number (`NaN`)
- **(D)** Signed zero ($\pm 0$)
- **(E)** Arithmetic underflow

> **信心標記**：`[ ] 會寫`　`[ ] 靠猜`　`[ ] 忘記公式/定義`

---

### 第 2 題（5 分）

Assume 8-bit **two's-complement** signed integers. Which of the following additions causes a **signed overflow**?

- **(A)** `11111110 + 00000011`
- **(B)** `01000001 + 00111110`
- **(C)** `10000010 + 10000001`
- **(D)** `11000000 + 01000000`
- **(E)** `00010000 + 00100000`

> **信心標記**：`[ ] 會寫`　`[ ] 靠猜`　`[ ] 忘記公式/定義`

---

### 第 3 題（5 分）

A byte-addressable system uses **32-bit physical addresses**. Its **64 KB** L1 cache is **4-way set-associative** with a cache line (block) size of **64 bytes**. How many bits are required for the **Tag** field?

- **(A)** 16 bits
- **(B)** 17 bits
- **(C)** 18 bits
- **(D)** 20 bits
- **(E)** 22 bits

> **信心標記**：`[ ] 會寫`　`[ ] 靠猜`　`[ ] 忘記公式/定義`

---

### 第 4 題（5 分）

A C program declares `int A[512][512];` (row-major storage, each `int` is 4 bytes). The L1 cache is initially empty with **64-byte cache lines** and sufficient capacity so no eviction occurs during a single column scan. If the program reads the **first column** (`A[0][0], A[1][0], ..., A[511][0]`), how many cache misses occur?

- **(A)** 32
- **(B)** 64
- **(C)** 256
- **(D)** 512
- **(E)** 2048

> **信心標記**：`[ ] 會寫`　`[ ] 靠猜`　`[ ] 忘記公式/定義`

---

### 第 5 題（5 分）

A byte-addressable computer uses **32-bit virtual addresses** and **4 KB pages**. Each page-table entry (PTE) is **4 bytes**. What is the size of a single-level page table covering the entire virtual address space?

- **(A)** 1 MB
- **(B)** 2 MB
- **(C)** 4 MB
- **(D)** 8 MB
- **(E)** 16 MB

> **信心標記**：`[ ] 會寫`　`[ ] 靠猜`　`[ ] 忘記公式/定義`

---

### 第 6 題（5 分）

Which of the following process state transitions is **NOT** valid in a standard operating system process model (`New`, `Ready`, `Running`, `Waiting`, `Terminated`)?

- **(A)** `Running` $\to$ `Ready` (due to a timer interrupt / time slice expiration)
- **(B)** `Running` $\to$ `Waiting` (due to an I/O request)
- **(C)** `Waiting` $\to$ `Ready` (when the requested I/O completes)
- **(D)** `Waiting` $\to$ `Running` (directly acquiring the CPU upon I/O completion)
- **(E)** `Ready` $\to$ `Running` (selected by the CPU scheduler)

> **信心標記**：`[ ] 會寫`　`[ ] 靠猜`　`[ ] 忘記公式/定義`

---

### 第 7 題（5 分）

An operating system imposes a strict **total ordering** on all resource types (e.g., $R_1 < R_2 < R_3$) and requires every process to request resources only in **strictly increasing order** of enumeration. Which necessary condition for deadlock does this protocol directly break?

- **(A)** Mutual exclusion
- **(B)** Hold and wait
- **(C)** No preemption
- **(D)** Circular wait
- **(E)** Starvation

> **信心標記**：`[ ] 會寫`　`[ ] 靠猜`　`[ ] 忘記公式/定義`

---

### 第 8 題（5 分）

Which of the following page replacement algorithms is susceptible to **Belady's Anomaly** (where allocating **more** physical memory frames can actually **increase** the number of page faults)?

- **(A)** LRU (Least Recently Used)
- **(B)** Optimal (Belady's MIN algorithm)
- **(C)** FIFO (First-In, First-Out)
- **(D)** All stack-based replacement algorithms
- **(E)** None of the above

> **信心標記**：`[ ] 會寫`　`[ ] 靠猜`　`[ ] 忘記公式/定義`

---

### 第 9 題（5 分） `[🔁 間隔複習回馬槍]`

What is the output of the following C program?
```c
#include <stdio.h>
int update(int *p) {
    int x = *p;
    *(p + 1) -= x;
    p++;
    *p += *(p + 1);
    return *p;
}
int main() {
    int a[4] = {10, 20, 30, 40};
    int r = update(a + 1);
    printf("%d %d %d %d %d", a[0], a[1], a[2], a[3], r);
    return 0;
}
```

- **(A)** `10 20 10 40 10`
- **(B)** `10 20 50 40 50`
- **(C)** `10 30 50 40 50`
- **(D)** `10 20 30 50 50`
- **(E)** `10 20 70 40 70`

> **信心標記**：`[ ] 會寫`　`[ ] 靠猜`　`[ ] 忘記公式/定義`

---

### 第 10 題（5 分） `[🔁 間隔複習回馬槍]`

What is the output of the following C++ program?
```cpp
#include <iostream>
using namespace std;
class Base {
public:
    void f() { cout << "B1 "; }
    virtual void g() { cout << "B2 "; }
};
class Derived : public Base {
public:
    void f() { cout << "D1 "; }
    void g() override { cout << "D2 "; }
};
int main() {
    Base *ptr = new Derived();
    ptr->f();
    ptr->g();
    return 0;
}
```

- **(A)** `B1 B2`
- **(B)** `D1 D2`
- **(C)** `B1 D2`
- **(D)** `D1 B2`
- **(E)** Compilation error

> **信心標記**：`[ ] 會寫`　`[ ] 靠猜`　`[ ] 忘記公式/定義`

---

### 第 11 題（5 分）

What is the output of the following C++ program?
```cpp
#include <iostream>
using namespace std;
int calc(int n) {
    static int acc = 0;
    if (n <= 0) return acc;
    acc += n;
    return n + calc(n - 1);
}
int main() {
    cout << calc(3) << " " << calc(2);
    return 0;
}
```

- **(A)** `6 3`
- **(B)** `12 9`
- **(C)** `12 12`
- **(D)** `6 9`
- **(E)** `12 15`

> **信心標記**：`[ ] 會寫`　`[ ] 靠猜`　`[ ] 忘記公式/定義`

---

### 第 12 題（5 分）

Which of the following statements about the `volatile` keyword in C is **TRUE**?

- **(A)** It guarantees thread-safe atomic read-modify-write operations.
- **(B)** It instructs the compiler not to optimize away or cache accesses to the variable in registers, because its value may change externally.
- **(C)** It has the same meaning as `const` and prevents modification by the program.
- **(D)** It forces the variable to be allocated in the CPU's L1 cache for faster access.
- **(E)** It automatically acquires a mutex lock whenever the variable is accessed.

> **信心標記**：`[ ] 會寫`　`[ ] 靠猜`　`[ ] 忘記公式/定義`

---

### 第 13 題（5 分） `[🔁 間隔複習回馬槍]`

A singly linked list is currently: `Head -> X -> Y -> Z -> NULL`. Pointer `p` points to node `X`, and pointer `newNode` points to a newly allocated node `W`. Which statement sequence correctly inserts `W` **between `X` and `Y`** without losing the rest of the list?

- **(A)** `p->next = newNode; newNode->next = p->next;`
- **(B)** `newNode = p->next; p->next = newNode;`
- **(C)** `newNode->next = p->next; p->next = newNode;`
- **(D)** `p = newNode; newNode->next = p->next;`
- **(E)** `newNode->next = p; p->next = NULL;`

> **信心標記**：`[ ] 會寫`　`[ ] 靠猜`　`[ ] 忘記公式/定義`

---

### 第 14 題（5 分） `[🔁 間隔複習回馬槍]`

Insert the keys `50, 30, 70, 20, 40, 35, 45, 80` in order into an initially empty Binary Search Tree (BST). Suppose we delete node **`30`** and replace it with its **inorder successor**. What is the **preorder traversal** of the resulting BST?

- **(A)** `50, 20, 40, 35, 45, 70, 80`
- **(B)** `50, 35, 20, 40, 45, 70, 80`
- **(C)** `50, 40, 20, 35, 45, 70, 80`
- **(D)** `50, 35, 40, 20, 45, 70, 80`
- **(E)** `35, 50, 20, 40, 45, 70, 80`

> **信心標記**：`[ ] 會寫`　`[ ] 靠猜`　`[ ] 忘記公式/定義`

---

### 第 15 題（5 分）

A hash table of size $M = 7$ (slots `0..6`) uses $h(k) = k \bmod 7$ with **linear probing**. Starting from an empty table, keys `10, 17, 24, 3, 18` are inserted in order. In which slot is key **`18`** stored?

- **(A)** Slot 4
- **(B)** Slot 5
- **(C)** Slot 6
- **(D)** Slot 0
- **(E)** Slot 1

> **信心標記**：`[ ] 會寫`　`[ ] 靠猜`　`[ ] 忘記公式/定義`

---

### 第 16 題（5 分） `[🔁 間隔複習回馬槍]`

Assuming $P \neq NP$, which of the following statements about complexity classes $P$, $NP$, and $NP$-complete is **TRUE**?

- **(A)** $NP$ stands for "Non-Polynomial," meaning no problem in $NP$ can be solved in polynomial time.
- **(B)** $P$ and $NP$ are disjoint sets ($P \cap NP = \emptyset$).
- **(C)** $P \subseteq NP$ and $P \cap \text{NP-complete} = \emptyset$.
- **(D)** No $NP$-complete problem can be solved by any algorithm, even in exponential time.
- **(E)** Every problem in $NP$ is also $NP$-complete.

> **信心標記**：`[ ] 會寫`　`[ ] 靠猜`　`[ ] 忘記公式/定義`

---

### 第 17 題（5 分）

Which of the following statements about graph algorithms is **FALSE**?

- **(A)** Dijkstra's algorithm with a binary min-heap runs in $O((V + E)\log V)$ time on graphs with non-negative edge weights.
- **(B)** Bellman-Ford algorithm can handle negative edge weights and detect negative-weight cycles reachable from the source.
- **(C)** Both Prim's and Kruskal's algorithms compute a Minimum Spanning Tree (MST) for a connected undirected weighted graph.
- **(D)** Dijkstra's algorithm always produces correct shortest paths even when the graph contains negative-weight edges (as long as there is no negative cycle).
- **(E)** Floyd-Warshall algorithm computes all-pairs shortest paths in $O(V^3)$ time.

> **信心標記**：`[ ] 會寫`　`[ ] 靠猜`　`[ ] 忘記公式/定義`

---

### 第 18 題（5 分） `[🔁 間隔複習回馬槍]`

An internal host `10.0.0.15:52000` connects to an external HTTPS server `198.51.100.42:443` through a NAT router. The NAT table maps `10.0.0.15:52000` to public `203.0.113.9:35001`. For the **outbound packet** traveling across the public Internet **toward the HTTPS server**, what are its source and destination IP:port?

- **(A)** source = `10.0.0.15:52000`, destination = `198.51.100.42:443`
- **(B)** source = `203.0.113.9:35001`, destination = `198.51.100.42:443`
- **(C)** source = `203.0.113.9:443`, destination = `10.0.0.15:52000`
- **(D)** source = `198.51.100.42:443`, destination = `203.0.113.9:35001`
- **(E)** source = `10.0.0.15:35001`, destination = `203.0.113.9:443`

> **信心標記**：`[ ] 會寫`　`[ ] 靠猜`　`[ ] 忘記公式/定義`

---

### 第 19 題（5 分）

Which of the following networking statements is **TRUE**?

- **(A)** An Ethernet frame's 7-byte preamble carries the destination MAC address to accelerate switch forwarding.
- **(B)** In a TCP 3-way handshake, the server responds to the client's `SYN` segment with a `SYN + ACK` segment.
- **(C)** An IPv4 `/26` subnet supports 64 usable host addresses.
- **(D)** IEEE 802.11 Wi-Fi uses Collision Detection (CSMA/CD) rather than Collision Avoidance.
- **(E)** The Network Layer (IP) guarantees reliable, in-order delivery of packets.

> **信心標記**：`[ ] 會寫`　`[ ] 靠猜`　`[ ] 忘記公式/定義`

---

### 第 20 題（5 分）

Which security service is **NOT** directly provided by a standard **Digital Signature** (signing a message digest with the sender's private key)?

- **(A)** Data integrity (detecting message tampering)
- **(B)** Sender authentication
- **(C)** Non-repudiation (sender cannot deny sending it)
- **(D)** Confidentiality (preventing eavesdroppers from reading the message)
- **(E)** Verification using the sender's public key

> **信心標記**：`[ ] 會寫`　`[ ] 靠猜`　`[ ] 忘記公式/定義`

---
