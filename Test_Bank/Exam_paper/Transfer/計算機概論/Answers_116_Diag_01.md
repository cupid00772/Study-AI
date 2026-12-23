# 116 台聯大 A4 計算機概論喚醒診斷卷 #01 (八大核心＋防遺忘回馬槍) — 詳解與考點分析

## 考點分佈與間隔複習總表

| 題號 | 章節 | 核心考點 | 難度 | 回馬槍 | 配分 | 標準答案 |
| :-: | :--- | :--- | :-: | :-: | :-: | :--- |
| Q1 | 1. 資料表示與數位邏輯 (Data Rep & Logic) | IEEE 754 單精度特殊值 (Inf vs NaN) | [Medium] | — | 5 | C |
| Q2 | 1. 資料表示與數位邏輯 (Data Rep & Logic) | 8-bit 2's Complement 整數溢位判定 | [Medium] | — | 5 | C |
| Q3 | 2. 計組與記憶體階層 (COA, Cache & Addressing) | 4-way Set-Associative Cache Tag Bits 計算（114 Q10 變形） | [Hard] | — | 5 | C |
| Q4 | 2. 計組與記憶體階層 (COA, Cache & Addressing) | 2D Array Column-Major Cache Misses（114 Q18 同型） | [Hard] | — | 5 | D |
| Q5 | 2. 計組與記憶體階層 (COA, Cache & Addressing) | Single-Level Page Table Size 計算 | [Medium] | — | 5 | C |
| Q6 | 3. 作業系統 (OS: Process, Deadlock, VM) | Process 狀態轉移與中斷處理 | [Medium] | — | 5 | D |
| Q7 | 3. 作業系統 (OS: Process, Deadlock, VM) | Deadlock 破壞條件與 Banker's Algorithm | [Medium] | — | 5 | D |
| Q8 | 3. 作業系統 (OS: Process, Deadlock, VM) | Belady's Anomaly 與 Page Replacement | [Medium] | — | 5 | C |
| Q9 | 4. C/C++ 程式追蹤與 OOP (Pointers, Static, Virtual) | C 指標算術與陣列原地修改追蹤 | [Medium] | 🔁 是 | 5 | B |
| Q10 | 4. C/C++ 程式追蹤與 OOP (Pointers, Static, Virtual) | C++ virtual 動態綁定與靜態綁定對比（113 Q25 變形） | [Hard] | 🔁 是 | 5 | C |
| Q11 | 4. C/C++ 程式追蹤與 OOP (Pointers, Static, Virtual) | static 區域變數跨呼叫保留與遞迴（114 Q25 變形） | [Hard] | — | 5 | C |
| Q12 | 4. C/C++ 程式追蹤與 OOP (Pointers, Static, Virtual) | C volatile 關鍵字語意（113 Q2 深水核心） | [Medium] | — | 5 | B |
| Q13 | 5. 資料結構 (Linked List, BST, Heap, Hash) | Linked List 插入指標語法陷阱（115 Q8 回馬槍） | [Medium] | 🔁 是 | 5 | C |
| Q14 | 5. 資料結構 (Linked List, BST, Heap, Hash) | BST 刪除雙子節點：Inorder Successor（115 Q11 回馬槍） | [Hard] | 🔁 是 | 5 | B |
| Q15 | 5. 資料結構 (Linked List, BST, Heap, Hash) | Hash Table Linear Probing 與 Max-Heap BuildHeap | [Medium] | — | 5 | D |
| Q16 | 6. 演算法與複雜度 (Sorting, Master Thm, P vs NP) | P, NP, NP-Complete 核心定義與推論（115 Q19 最高優先回馬槍！） | [Hard] | 🔁 是 | 5 | C |
| Q17 | 6. 演算法與複雜度 (Sorting, Master Thm, P vs NP) | 圖論最短路徑與最小生成樹演算法比較 | [Medium] | — | 5 | D |
| Q18 | 7. 網路原理 (TCP/UDP, NAT, CIDR, Ethernet) | NAT 封包出網與回傳 IP:Port 轉換（115 Q18 回馬槍） | [Medium] | 🔁 是 | 5 | B |
| Q19 | 7. 網路原理 (TCP/UDP, NAT, CIDR, Ethernet) | Ethernet Preamble、TCP 3-Way Handshake 與 CIDR（115 Q7 回馬槍） | [Medium] | — | 5 | B |
| Q20 | 8. 資安與資料庫 (Crypto, SQL, SE) | Digital Signature 安全屬性與 Hybrid Encryption | [Medium] | — | 5 | D |

---

## 逐題詳解與防呆口訣

### Q1. IEEE 754 單精度特殊值 (Inf vs NaN) `[Medium]`（5 分）
- **標準答案**：C
- **所屬章節**：1. 資料表示與數位邏輯 (Data Rep & Logic)

**解題步驟與剖析：**

IEEE-754 單精度特殊編碼規定：
- Exponent 全 `0` + Fraction 全 `0` → $\pm 0$
- Exponent 全 `0` + Fraction 非 `0` → Denormalized (Subnormal) 數
- Exponent 全 `1` (255) + Fraction 全 `0` → $\pm\infty$
- Exponent 全 `1` (255) + Fraction 非 `0` → **`NaN` (Not a Number)**。

- 📌 **核心公式／定義**：IEEE 754：`Exp=255, Frac=0 => ±∞`；`Exp=255, Frac≠0 => NaN`。
- ⚠️ **易錯陷阱**：常與 $\pm\infty$ 或 Subnormal 搞混。
- ⚡ **一句話速記口訣**：指數全 1 看尾數：全 0 無限大、非 0 就是 NaN。

---

### Q2. 8-bit 2's Complement 整數溢位判定 `[Medium]`（5 分）
- **標準答案**：C
- **所屬章節**：1. 資料表示與數位邏輯 (Data Rep & Logic)

**解題步驟與剖析：**

二補數加法只有「同號相加產生異號結果」才會發生 Signed Overflow：
- (A) $(-2) + (+3) = +1$（異號相加絕不溢位）
- (B) $65 + 62 = 127 \le 127$（正數範圍 $[-128, 127]$ 內，無溢位）
- **(C)** `10000010` ($-126$) + `10000001` ($-127$) = $-253 < -128$，兩負數相加最高位變 `0`（`00000011`），發生 **Signed Overflow**！
- (D) $(-64) + (+64) = 0$（異號無溢位）。

- 📌 **核心公式／定義**：8-bit 二補數範圍 $[-128, +127]$；溢位充要條件：$C_{in}(\text{MSB}) \neq C_{out}(\text{MSB})$（同號相加得異號）。
- ⚠️ **易錯陷阱**：把最高位進位 (Carry-out) 誤認為 Signed Overflow（如 A 與 D 都有 Carry-out，但皆非 Signed Overflow）。
- ⚡ **一句話速記口訣**：二補數溢位只看「同號相加變異號」，異號相加永遠不溢位。

---

### Q3. 4-way Set-Associative Cache Tag Bits 計算（114 Q10 變形） `[Hard]`（5 分）
- **標準答案**：C
- **所屬章節**：2. 計組與記憶體階層 (COA, Cache & Addressing)

**解題步驟與剖析：**

1. Block Offset bits：每塊 $64\text{ B} = 2^6\text{ B} \implies \mathbf{6\text{ bits}}$。
2. 總快取塊數 (Lines)：$\frac{64\text{ KB}}{64\text{ B}} = 1024 = 2^{10}$。
3. 組數 (Sets)：4-way 表示每組 4 塊 $\implies \frac{1024}{4} = 256 = 2^8$ 組 $\implies \text{Index} = \mathbf{8\text{ bits}}$。
4. Tag bits $= 32 - 8 - 6 = \mathbf{18\text{ bits}}$。

- 📌 **核心公式／定義**：$\text{Tag} = \text{Address Bits} - \log_2(\text{Sets}) - \log_2(\text{Block Size})$。
- ⚠️ **易錯陷阱**：忘記把總 Lines 除以 Associativity (4-way)，直接拿 $2^{10}$ 當組數會誤算成 $32-10-6=16$。
- ⚡ **一句話速記口訣**：快取組數先除以 Way 數，再算 Index；Tag = 總位元 - Index - Offset。

---

### Q4. 2D Array Column-Major Cache Misses（114 Q18 同型） `[Hard]`（5 分）
- **標準答案**：D
- **所屬章節**：2. 計組與記憶體階層 (COA, Cache & Addressing)

**解題步驟與剖析：**

1. C 語言陣列採 **Row-major** 連續存放，每列 `512` 個 `int` 佔 $512 \times 4 = 2048\text{ bytes}$。
2. 同一行相鄰元素 `A[i][0]` 與 `A[i+1][0]` 在記憶體中相距 $2048\text{ bytes}$，遠大於 Cache line 大小 $64\text{ bytes}$。
3. 因此每次讀取 `A[i][0]` 都落在全新的 Cache line，毫無空間局部性 (Spatial Locality)，512 次讀取產生 **512 次 Cache Miss**。

- 📌 **核心公式／定義**：Row-major 跨列跳距 Stride $= N_{\text{col}} \times \text{sizeof}(T)$；當 Stride $\ge$ Line Size 時每次存取皆 Miss。
- ⚠️ **易錯陷阱**：誤把 512 除以每塊 16 個 int 算成 32（那是 Row-major 讀「第一列」的 Miss 數！）。
- ⚡ **一句話速記口訣**：C 陣列列優先：橫讀享空間局部性，直讀步距大每步皆 Miss。

---

### Q5. Single-Level Page Table Size 計算 `[Medium]`（5 分）
- **標準答案**：C
- **所屬章節**：2. 計組與記憶體階層 (COA, Cache & Addressing)

**解題步驟與剖析：**

1. Page size $= 4\text{ KB} = 2^{12}\text{ bytes} \implies$ Page offset $= 12\text{ bits}$。
2. Virtual Page Number (VPN) $= 32 - 12 = 20\text{ bits} \implies$ 共有 $2^{20}$ 個分頁項目。
3. Page Table Size $= 2^{20} \times 4\text{ bytes} = 2^{22}\text{ bytes} = \mathbf{4\text{ MB}}$。

- 📌 **核心公式／定義**：$\text{Page Table Size} = \frac{2^{\text{VA bits}}}{\text{Page Size}} \times \text{PTE Size}$。
- ⚠️ **易錯陷阱**：誤把實體記憶體大小拿來算 Page Table 項目數（單層分頁表大小由**虛擬位址空間**決定）。
- ⚡ **一句話速記口訣**：分頁表項目數看虛擬位址除以頁大小，再乘 PTE 位元組數。

---

### Q6. Process 狀態轉移與中斷處理 `[Medium]`（5 分）
- **標準答案**：D
- **所屬章節**：3. 作業系統 (OS: Process, Deadlock, VM)

**解題步驟與剖析：**

I/O 完成後，Process 必須先進入 **`Ready` Queue** 等待 CPU Scheduler 排程分派，**不可能直接從 `Waiting` 跳到 `Running`**。

- 📌 **核心公式／定義**：狀態圖鐵律：`Waiting -> Ready -> Running`，不存在 `Waiting -> Running` 直接邊。
- ⚠️ **易錯陷阱**：誤以為高優先權或 I/O 完成就能繞過 Ready 狀態直接上 CPU。
- ⚡ **一句話速記口訣**：等完 I/O 先排隊進 Ready，絕不能從 Waiting 直飛 Running。

---

### Q7. Deadlock 破壞條件與 Banker's Algorithm `[Medium]`（5 分）
- **標準答案**：D
- **所屬章節**：3. 作業系統 (OS: Process, Deadlock, VM)

**解題步驟與剖析：**

對資源強制編號並規定只能依遞增順序申請，能保證資源等待圖中不可能形成環狀依賴，即直接破壞 **Circular wait（循環等待）**。
- 複習對照：要求「執行前一次申請全部資源」→ 破壞 **Hold and wait**（115 Q6）。

- 📌 **核心公式／定義**：Deadlock 四必要條件：Mutual exclusion / Hold and wait / No preemption / Circular wait（不含 Starvation）。
- ⚠️ **易錯陷阱**：將「依序編號申請（破 Circular wait）」與「一次全拿否則全不拿（破 Hold and wait）」搞混。
- ⚡ **一句話速記口訣**：編號遞增申請破 Circular wait；開工前一次全拿破 Hold and wait。

---

### Q8. Belady's Anomaly 與 Page Replacement `[Medium]`（5 分）
- **標準答案**：C
- **所屬章節**：3. 作業系統 (OS: Process, Deadlock, VM)

**解題步驟與剖析：**

**FIFO** 不具 Stack Property（包含性質），因此會發生 **Belady's Anomaly**。相對地，LRU 與 Optimal 屬於 Stack Algorithm，增加 Frame 數保證 Page Fault 次數不會上升。

- 📌 **核心公式／定義**：Stack Algorithm (LRU, Optimal) 免疫 Belady's Anomaly；FIFO 會發生。
- ⚠️ **易錯陷阱**：看到選項 (B) 帶有 Belady 名字就誤選（Belady 提出 Optimal 演算法，同時發現了 FIFO 的異常！）。
- ⚡ **一句話速記口訣**：FIFO 不守堆疊律會鬧 Belady 異常；LRU 與 OPT 永遠免疫。

---

### Q9. C 指標算術與陣列原地修改追蹤 `[Medium]`（5 分）
- **標準答案**：B
- **所屬章節**：4. C/C++ 程式追蹤與 OOP (Pointers, Static, Virtual)

**解題步驟與剖析：**

逐步追蹤記憶體（傳入 `p = a + 1`，指向 `a[1]`）：
1. `x = *p` → `x = a[1] = 20`。
2. `*(p + 1) -= x` → `a[2] = 30 - 20 = 10`。
3. `p++` → `p` 現在指向 `a[2]`。
4. `*p += *(p + 1)` → `a[2] = a[2] + a[3] = 10 + 40 = 50`。
5. 回傳 `*p = 50`，故印出 **`10 20 50 40 50`**。

- 📌 **核心公式／定義**：`a + 1` 指向 `&a[1]`；指標加減法自動以 `sizeof(int)` 為步距移動。
- ⚠️ **易錯陷阱**：在 `p++` 之後忘記 `*p` 已從 `a[1]` 移至 `a[2]`。
- ⚡ **一句話速記口訣**：指標追蹤畫陣列格子，每遇 p++ 就把箭頭往右移一格。

---

### Q10. C++ virtual 動態綁定與靜態綁定對比（113 Q25 變形） `[Hard]`（5 分）
- **標準答案**：C
- **所屬章節**：4. C/C++ 程式追蹤與 OOP (Pointers, Static, Virtual)

**解題步驟與剖析：**

1. `ptr` 的靜態型別是 `Base*`，實際指向 `Derived` 物件。
2. `f()` **沒有 `virtual`** → 採靜態綁定 (Static Binding)，看指標型別 `Base*`，印出 `B1 `。
3. `g()` **有 `virtual`** → 採動態綁定 (Dynamic Binding，執行期查 vtable)，看實際物件 `Derived`，印出 `D2 `。
4. 輸出 **`B1 D2`**。

- 📌 **核心公式／定義**：無 `virtual` 看宣告指標型別（編譯期決定）；有 `virtual` 看實際物件型別（執行期查 vtable）。
- ⚠️ **易錯陷阱**：誤以為只要指向子類別物件，所有同名函式都會呼叫子類別版本；另注意若要 `delete ptr`，`Base` 解構子必加 `virtual` 防 Memory Leak。
- ⚡ **一句話速記口訣**：沒 virtual 看指標型別，有 virtual 才查 vtable 找真身！

---

### Q11. static 區域變數跨呼叫保留與遞迴（114 Q25 變形） `[Hard]`（5 分）
- **標準答案**：C
- **所屬章節**：4. C/C++ 程式追蹤與 OOP (Pointers, Static, Virtual)

**解題步驟與剖析：**

`static int acc = 0;` 只初始化一次，跨呼叫持續保留：
1. `calc(3)`：`acc` 依序加上 $3, 2, 1$ 變為 `6`；終止 `calc(0)` 回傳 `acc = 6`。總回傳值 $= 3 + 2 + 1 + 6 = \mathbf{12}$。
2. `calc(2)`：`acc` 從 `6` 繼續加上 $2, 1$ 變為 `9`；終止 `calc(0)` 回傳 `acc = 9`。總回傳值 $= 2 + 1 + 9 = \mathbf{12}$。
3. 輸出 **`12 12`**。

- 📌 **核心公式／定義**：函式內 `static` 變數存放於靜態資料區，僅初次初始化，生命週期貫穿整個程式。
- ⚠️ **易錯陷阱**：只算 `acc` 卻漏加遞迴歸還時的 `n + ...`，或誤以為第二次呼叫 `acc` 會歸零。
- ⚡ **一句話速記口訣**：static 變數只生一次不歸零，遞迴展開要把回程的 n+ 也加完。

---

### Q12. C volatile 關鍵字語意（113 Q2 深水核心） `[Medium]`（5 分）
- **標準答案**：B
- **所屬章節**：4. C/C++ 程式追蹤與 OOP (Pointers, Static, Virtual)

**解題步驟與剖析：**

`volatile` 告訴編譯器該變數可能被硬體暫存器 (MMIO) 或中斷服務程序 (ISR) 在外部改變，因此**禁止編譯器對其進行讀取快取或省略最佳化**；但它**不保證原子性 (Atomicity) 或執行緒安全**。

- 📌 **核心公式／定義**：`volatile` = 禁止編譯器最佳化讀寫（每次直讀記憶體），$
eq$ thread-safe / atomic。
- ⚠️ **易錯陷阱**：常誤選 A（原子性/執行緒安全需用 `std::atomic` 或 mutex）。
- ⚡ **一句話速記口訣**：volatile 防編譯器偷懶快取，但不給執行緒安全與原子鎖。

---

### Q13. Linked List 插入指標語法陷阱（115 Q8 回馬槍） `[Medium]`（5 分）
- **標準答案**：C
- **所屬章節**：5. 資料結構 (Linked List, BST, Heap, Hash)

**解題步驟與剖析：**

正確順序為「先接住後段，再把前段改指新節點」：
1. `newNode->next = p->next;`（讓 `W` 指向 `Y`）
2. `p->next = newNode;`（讓 `X` 指向 `W`）
- 陷阱檢核：(A) 先覆寫 `p->next` 會造成自環斷鏈；**(B) 少了 `->next`**（115 Q8 真實失分陷阱！），直接把 `newNode` 指標覆蓋成 `Y`。

- 📌 **核心公式／定義**：單向鏈結串列插入：`newNode->next = p->next; p->next = newNode;`。
- ⚠️ **易錯陷阱**：115 Q8 真實失分！高壓下極易把 `newNode = p->next` 看成 `newNode->next = p->next`，務必逐字核對左值是否帶 `->next`。
- ⚡ **一句話速記口訣**：串列插入先接尾再斷頭，左邊沒看到 ->next 絕對是假陷阱！

---

### Q14. BST 刪除雙子節點：Inorder Successor（115 Q11 回馬槍） `[Hard]`（5 分）
- **標準答案**：B
- **所屬章節**：5. 資料結構 (Linked List, BST, Heap, Hash)

**解題步驟與剖析：**

1. 原始 BST：Root `50`；左子樹 `30`（左 `20`、右 `40`；`40` 左 `35`、右 `45`）；右子樹 `70`（右 `80`）。
2. 刪除 `30` 並以 **Inorder Successor（右子樹最小節點）**取代：`30` 的右子樹為 `{40, 35, 45}`，最左（最小）為 **`35`**！
3. 將 `35` 移至原 `30` 位置，原本 `40` 的左子指標變空；左子樹結構為 `35`（左 `20`，右 `40`，`40` 右 `45`）。
4. Preorder（中左右）：**`50, 35, 20, 40, 45, 70, 80`**。

- 📌 **核心公式／定義**：Inorder Successor = **右子樹最左（最小）**；Inorder Predecessor = **左子樹最右（最大）**。
- ⚠️ **易錯陷阱**：115 Q11 真實失分！選項 (A) 是誤用 Predecessor (`20`) 取代的誘答，務必牢記「後繼者＝右邊最小」。
- ⚡ **一句話速記口訣**：BST 刪雙子口訣：後右小（Successor 找右子樹最小）、前左大（Predecessor 找左子樹最大）。

---

### Q15. Hash Table Linear Probing 與 Max-Heap BuildHeap `[Medium]`（5 分）
- **標準答案**：D
- **所屬章節**：5. 資料結構 (Linked List, BST, Heap, Hash)

**解題步驟與剖析：**

依序插入追蹤：
- `10 % 7 = 3` → 放 Slot `3`
- `17 % 7 = 3`（滿）→ 探測 `4` → 放 Slot `4`
- `24 % 7 = 3`（3,4 滿）→ 探測 `5` → 放 Slot `5`
- `3 % 7 = 3`（3,4,5 滿）→ 探測 `6` → 放 Slot `6`
- `18 % 7 = 4`（4,5,6 皆滿）→ 繞回 `(6+1)%7 = 0` → 放 **Slot `0`**。

- 📌 **核心公式／定義**：Linear Probing：$h_i(k) = (h(k) + i) \bmod M$。
- ⚠️ **易錯陷阱**：探測到最後一格 `6` 後忘記 wrap-around 回到 `0`。
- ⚡ **一句話速記口訣**：線性探測撞牆往右挪一格，到底要 mod M 繞回 0。

---

### Q16. P, NP, NP-Complete 核心定義與推論（115 Q19 最高優先回馬槍！） `[Hard]`（5 分）
- **標準答案**：C
- **所屬章節**：6. 演算法與複雜度 (Sorting, Master Thm, P vs NP)

**解題步驟與剖析：**

1. $NP$ = **Nondeterministic Polynomial time**（可在多項式時間內**驗證**解的判定問題），因此所有 $P$ 問題必屬於 $NP$（**$P \subseteq NP$ 恆成立**），故 (A)(B) 必錯。
2. 若 $P \neq NP$，則**沒有任何 NP-complete 問題能在多項式時間解決**（否則所有 $NP$ 問題都可歸約成它而在多項式時間解出，導出 $P=NP$ 矛盾），因此 **$P \cap \text{NP-complete} = \emptyset$**，**(C) 正確**！
3. (D) 錯：NPC 可用指數時間窮舉解出，只是目前沒有多項式演算法。

- 📌 **核心公式／定義**：$NP$ = Nondeterministic Polynomial；$P \subseteq NP$ 恆成立；若 $P \neq NP \implies P \cap \text{NPC} = \emptyset$。
- ⚠️ **易錯陷阱**：115 Q19 反覆踩坑！選項 (A) 是台聯大與研究所最經典的文字誘導，看到 "Non-Polynomial" 直接劃掉！
- ⚡ **一句話速記口訣**：NP 不是非多項式！NP 是非確定多項式；P 永遠包在 NP 裡，若 P≠NP 則 P 與 NPC 零交集。

---

### Q17. 圖論最短路徑與最小生成樹演算法比較 `[Medium]`（5 分）
- **標準答案**：D
- **所屬章節**：6. 演算法與複雜度 (Sorting, Master Thm, P vs NP)

**解題步驟與剖析：**

Dijkstra 採貪婪策略，假設已確定最短距離的頂點不會再被後續邊縮短，因此**只要存在負權邊就可能出錯**（即便沒有負環！），故 **(D) 為假**。有負權邊時必須改用 Bellman-Ford。

- 📌 **核心公式／定義**：Dijkstra：非負權單源 $O((V+E)\log V)$；Bellman-Ford：容許負權 $O(VE)$；Floyd-Warshall：全點對 $O(V^3)$；Prim/Kruskal：MST。
- ⚠️ **易錯陷阱**：混淆「負權邊」與「負環」：Dijkstra 連單純負權邊都不能保證正確。
- ⚡ **一句話速記口訣**：Dijkstra 怕負邊，負邊找 Bellman；全點對 Floyd O(V³)；生成樹找 Prim/Kruskal。

---

### Q18. NAT 封包出網與回傳 IP:Port 轉換（115 Q18 回馬槍） `[Medium]`（5 分）
- **標準答案**：B
- **所屬章節**：7. 網路原理 (TCP/UDP, NAT, CIDR, Ethernet)

**解題步驟與剖析：**

封包由內網經 NAT 出發前往外部伺服器時：
- **Source** 必從私有位址 `10.0.0.15:52000` 被改寫為 NAT 公網映射 **`203.0.113.9:35001`**（私有 IP 不可在公網路由）。
- **Destination** 維持目標伺服器 **`198.51.100.42:443`** 不變。
（附帶記憶：伺服器回傳封包時則是 (D)：Source 為伺服器，Dest 為 NAT 公網，進 NAT 後再轉回內網私 IP。）

- 📌 **核心公式／定義**：Outbound NAT：Source 換 Public IP:Port，Dest 不變；Inbound NAT：Dest 換回 Private IP:Port。
- ⚠️ **易錯陷阱**：115 Q18 曾錯選保留 Private IP 的選項 (A)！公網封包絕不可能帶著 `192.168.x.x` 或 `10.x.x.x` 當 Source。
- ⚡ **一句話速記口訣**：出門換公家發件人 (Source = NAT Public)，收件人 (Server) 永遠不變。

---

### Q19. Ethernet Preamble、TCP 3-Way Handshake 與 CIDR（115 Q7 回馬槍） `[Medium]`（5 分）
- **標準答案**：B
- **所屬章節**：7. 網路原理 (TCP/UDP, NAT, CIDR, Ethernet)

**解題步驟與剖析：**

逐項驗證：
- (A) 錯（115 Q7 考點！）：Ethernet Preamble 用於**時鐘同步 (Clock Synchronization)**，不含 MAC 位址。
- **(B) 正確**：TCP 三向交握依序為 `SYN` → `SYN + ACK` → `ACK`。
- (C) 錯：`/26` 有 $2^6 = 64$ 個位址，扣除 Network ID 與 Broadcast 後僅 **62** 個可用主機位址。
- (D) 錯：802.11 Wi-Fi 使用 **CSMA/CA**（無法邊傳邊聽偵測碰撞）。
- (E) 錯：IP 為 Best-effort 不可靠傳輸，可靠性由 TCP 提供。

- 📌 **核心公式／定義**：TCP Handshake: `SYN -> SYN+ACK -> ACK`；CIDR 可用主機數 $= 2^{32-p} - 2$；Ethernet Preamble = 時鐘同步。
- ⚠️ **易錯陷阱**：一次封死你過去四個網路易錯盲點（Preamble、TCP Flags、/26 減 2、802.11 CA）。
- ⚡ **一句話速記口訣**：Preamble 同步時鐘；TCP 回 SYN+ACK；子網可用主機永遠減 2。

---

### Q20. Digital Signature 安全屬性與 Hybrid Encryption `[Medium]`（5 分）
- **標準答案**：D
- **所屬章節**：8. 資安與資料庫 (Crypto, SQL, SE)

**解題步驟與剖析：**

數位簽章是用**傳送者私鑰**加密訊息雜湊值，任何人皆可用傳送者公鑰驗證其來源（Authentication）、未被竄改（Integrity）與不可否認性（Non-repudiation）；但訊息本文仍是明文，**不提供機密性 (Confidentiality)**（機密性須靠對稱加密或接收者公鑰加密）。

- 📌 **核心公式／定義**：簽章 = 傳送者私鑰簽、傳送者公鑰驗（無保密）；加密 = 接收者公鑰鎖、接收者私鑰開（有保密）。
- ⚠️ **易錯陷阱**：誤把「用私鑰加密雜湊」當成能防止他人偷看原訊息。
- ⚡ **一句話速記口訣**：數位簽章保三樣（驗證、完整、不可否認），唯獨不保密！

---

## 配分與清大資工實力落點建議
- **滿分**：100 分｜**清大資工正取目標線**：$\ge 90$ 分
- **檢討規則**：凡屬「答錯」、「靠猜答對」或「忘記公式」，一律在 Task Commander「刷題戰情室」點擊同步寫回 `Learning_Status.md` 與 `Active_Recall_Flashcards.md`。
