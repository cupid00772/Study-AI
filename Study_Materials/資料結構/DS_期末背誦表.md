# DS 期末背誦表 (Data Structures Final Exam Active Recall Sheet)

> 📚 **課程名稱**：資料結構 (Data Structures) — 蘇昆良 教授 (NCU IM)  
> 🗓️ **考試時間**：**2026-12-18 (五) 09:00**（禁帶計算機／字典、不可用鉛筆作答）  
> 🎯 **期末考範圍**：**Ch3 (`3-4~3-6`)、Ch4、Ch5、Ch7** 全覆蓋（共 **58 題**核心考點；⛔ **Ch6 Recursion 不列入範圍**）  
> 💡 **互動模式**：建議於瀏覽器開啟互動刷題網頁：[DS_期末背誦表.html](./DS_期末背誦表.html)  

---

## 📌 使用方法與考前衝刺策略

1. **核心原則**：只收錄「**考卷上要寫出來與最易扣分**」的內容——指標操作、講義勘誤、必背公式、算式推演、離散模擬邊界與蘇教授講義專屬定義。
2. **優先級刷題法**：由上到下依優先級複習；**第一優先（P1）21 題**為最高頻必考大題與扣分陷阱，未完全熟練前切勿跳題。
3. **主動回想 (Active Recall)**：所有答案預設摺疊於 `<details>` 中，務必先在腦中默背或紙上默寫，再展開對照。
4. **精準頁碼對照**：每題皆附 `DS_Ch*.pdf` 的精確投影片與 PDF 頁碼（`📍 講義出處`），隨時回查原文。

---

## 📑 目錄導覽 (Table of Contents)

### ⚡ 快速跳轉分區

- [🔥 第一優先：高頻必考大題、核心演算法與指標／名詞陷阱 (Q1 ~ Q21)](#第一優先高頻必考大題核心演算法與指標名詞陷阱)
- [⭐ 第二優先：簡答定義題、必背英文關鍵詞與核心規格 (Q22 ~ Q41)](#第二優先簡答定義題必背英文關鍵詞與核心規格)
- [💡 第三優先：列舉題、結構對比、邊界細節與是非題常客 (Q42 ~ Q58)](#第三優先列舉題結構對比邊界細節與是非題常客)

### 📋 全 58 題總覽索引表

| 題號 | 優先級 | 章節 | 核心問題 / 考點摘要 | 講義出處 (Slide / Page) |
|:---:|:---:|:---:|:---|:---|
| [Q1](#q1) | P1 | Ch3 | 雙向鏈結串列插入四部曲為何？蘇教授對 Algorithm 3-22 的兩處講義勘誤與... | DS_Ch3.pdf Slide 98~104 (PDF P.49~52) |
| [Q2](#q2) | P1 | Ch3 | 雙向鏈結串列刪除節點 pCur 的指標重接步驟？若未做空指標防禦會引發什麼崩潰？ | DS_Ch3.pdf Slide 105~109 (PDF P.53~55) |
| [Q3](#q3) | P1 | Ch3 | 單向環狀鏈結串列從「中間開始搜尋」會遇到的兩大問題與解法？為何實務常只保留 rear... | DS_Ch3.pdf Slide 93~94 (PDF P.47) |
| [Q4](#q4) | P1 | Ch3 | 驗證鏈結串列演算法正確性的「4 + 4 標準測試案例 (Testing Insert... | DS_Ch3.pdf Slide 80~81 (PDF P.40~41) |
| [Q5](#q5) | P1 | Ch4 | 中序轉後序 (Infix to Postfix, Alg 4-12) 的演算法完整規... | DS_Ch4.pdf Slide 53~62 (PDF P.27~31) |
| [Q6](#q6) | P1 | Ch4 | 後序算式求值 (Postfix Evaluation, Alg 4-13) 的演算法... | DS_Ch4.pdf Slide 63~66 (PDF P.32~33) |
| [Q7](#q7) | P1 | Ch4 | Linked Stack 的 Push (Alg 4-2) 與 Pop (Alg 4... | DS_Ch4.pdf Slide 14~31 (PDF P.7~16) |
| [Q8](#q8) | P1 | Ch4 | 括號對稱檢查 (Parse Parentheses, Alg 4-11) 的兩種不匹... | DS_Ch4.pdf Slide 45~48 (PDF P.23~24) |
| [Q9](#q9) | P1 | Ch4 | Backtracking 回溯搜尋：Goal Seeking 與八皇后問題 (Eig... | DS_Ch4.pdf Slide 67~77 (PDF P.34~39) |
| [Q10](#q10) | P1 | Ch5 | Linked Queue 的 Enqueue 演算法 (Alg 5-2) 必須區分哪... | DS_Ch5.pdf Slide 23~28 (PDF P.12~14) |
| [Q11](#q11) | P1 | Ch5 | Linked Queue 的 Dequeue 演算法 (Alg 5-3) 指標步驟？... | DS_Ch5.pdf Slide 29~31 (PDF P.15~16) |
| [Q12](#q12) | P1 | Ch5 | 單向 Linked Queue 的節點 next 指標為何必須從 front 指向 ... | DS_Ch5.pdf Slide 14~18, 37 (PDF P.7~9, P.19) |
| [Q13](#q13) | P1 | Ch5 | 單伺服器離散模擬 (taffySimulation, Alg 5-11 & 5-12... | DS_Ch5.pdf Slide 69~72 (PDF P.35~36) |
| [Q14](#q14) | P1 | Ch5 | 單伺服器模擬主迴圈 (Alg 5-9) 條件為何必須寫成 clock <= endT... | DS_Ch5.pdf Slide 60~64 (PDF P.30~32) |
| [Q15](#q15) | P1 | Ch7 | 二元樹的高度上下界公式 (給定 N 個節點) 與節點數上下界公式 (給定高度 H)？ | DS_Ch7.pdf Slide 21~22 (PDF P.11) |
| [Q16](#q16) | P1 | Ch7 | 平衡因子 (Balance Factor) 公式與平衡二元樹定義？Slide 24 ... | DS_Ch7.pdf Slide 23~24 (PDF P.12) |
| [Q17](#q17) | P1 | Ch7 | 【講義超高頻名詞陷阱】蘇教授講義的 Complete Tree 與 Nearly C... | DS_Ch7.pdf Slide 25~26 (PDF P.13) |
| [Q18](#q18) | P1 | Ch7 | 二元樹四大走訪 (Preorder, Inorder, Postorder, Bre... | DS_Ch7.pdf Slide 28~48 (PDF P.14~24) |
| [Q19](#q19) | P1 | Ch7 | 運算式樹 (Expression Tree) 四大性質為何？三種走訪對應哪三種算式？... | DS_Ch7.pdf Slide 49~59 (PDF P.25~30) |
| [Q20](#q20) | P1 | Ch7 | 一般樹轉二元樹「左長子右兄弟法 (LCRS)」的三步驟為何？必考哪兩大結構特徵／陷阱？ | DS_Ch7.pdf Slide 60~61 (PDF P.30~31) |
| [Q21](#q21) | P1 | Ch7 | 霍夫曼編碼 (Huffman Code) 貪婪建樹三步驟、0/1 編碼指派規則、總節... | DS_Ch7.pdf Slide 68~76 (PDF P.34~38) |
| [Q22](#q22) | P2 | Ch3 | 3-4 整合式串列處理系統新增的 6 個應用程式演算法為何？Add Node (Al... | DS_Ch3.pdf Slide 68~74 (PDF P.34~37) |
| [Q23](#q23) | P2 | Ch3 | 3-4 Print List (Alg 3-15) 第一次呼叫 traverse (... | DS_Ch3.pdf Slide 77~79 (PDF P.39~40) |
| [Q24](#q24) | P2 | Ch3 | 3-5 串列附加 (Append Lists, Alg 3-18) 的演算法 5 步... | DS_Ch3.pdf Slide 82~88 (PDF P.41~44) |
| [Q25](#q25) | P2 | Ch3 | 3-6 多重鏈結串列 (Multilinked Lists) 的設計哲學、兩大優勢與... | DS_Ch3.pdf Slide 110~115 (PDF P.55~58) |
| [Q26](#q26) | P2 | Ch4 | 堆疊 (Stack) 的定義、LIFO 原理、3 大基本操作 (Basic Stac... | DS_Ch4.pdf Slide 3~13 (PDF P.2~7) |
| [Q27](#q27) | P2 | Ch4 | Linked Stack 的 Stack Head 包含哪 2 個屬性 (Metad... | DS_Ch4.pdf Slide 15~18, 80 (PDF P.8~9, P.40) |
| [Q28](#q28) | P2 | Ch4 | 講義 4-3 列舉的「4 大類 Stack Applications」名稱及其對應的... | DS_Ch4.pdf Slide 38~77 (PDF P.19~39) |
| [Q29](#q29) | P2 | Ch4 | 十進位轉二進位 (Convert Decimal to Binary, Alg 4-... | DS_Ch4.pdf Slide 42~44 (PDF P.21~22) |
| [Q30](#q30) | P2 | Ch4 | 算術運算式三種格式 (Infix / Postfix / Prefix)：中序的缺點... | DS_Ch4.pdf Slide 49~50 (PDF P.25) |
| [Q31](#q31) | P2 | Ch4 | 何時應該使用 Array 來實作 Stack？Array Implementatio... | DS_Ch4.pdf Slide 81~84 (PDF P.41~42) |
| [Q32](#q32) | P2 | Ch5 | 佇列 (Queue) 的核心定義、FIFO 原理以及講義定義的「4 大基本操作」為何？ | DS_Ch5.pdf Slide 3~12 (PDF P.2~6) |
| [Q33](#q33) | P2 | Ch5 | Linked Queue 的頭節點 (Queue Head) 必備哪 3 個元數據欄... | DS_Ch5.pdf Slide 14~22, 32~37 (PDF P.7~11, P.16~19) |
| [Q34](#q34) | P2 | Ch5 | Linked Queue 沒有固定容量上限，那麼 fullQueue (Alg 5-... | DS_Ch5.pdf Slide 35 (PDF P.18) |
| [Q35](#q35) | P2 | Ch5 | 排隊理論 (Queuing Theory) 的核心目標、2 大輸入因子與 3 項預測... | DS_Ch5.pdf Slide 38~44 (PDF P.19~22) |
| [Q36](#q36) | P2 | Ch5 | 在排隊理論中，如果「平均到達率」剛好等於「平均服務率」，為什麼系統仍會時而閒置、時而... | DS_Ch5.pdf Slide 41 (PDF P.21) |
| [Q37](#q37) | P2 | Ch5 | 多佇列資料分類 (Categorizing Data, Alg 5-14~5-15)... | DS_Ch5.pdf Slide 74~80 (PDF P.37~40) |
| [Q38](#q38) | P2 | Ch7 | 非空樹的節點入度 (Indegree)、分支總數 E 與節點數 N 關係？以及「蘇教... | DS_Ch7.pdf Slide 3~6, 10 (PDF P.2~3, P.5) |
| [Q39](#q39) | P2 | Ch7 | 7-1 樹術語精準定義：Leaf、Internal Node (講義版)、Level... | DS_Ch7.pdf Slide 7~11 (PDF P.4~6) |
| [Q40](#q40) | P2 | Ch7 | 樹的是非題常客：同一層級 (Level) 的節點一定是兄弟 (Siblings) 嗎... | DS_Ch7.pdf Slide 8~14 (PDF P.4~7) |
| [Q41](#q41) | P2 | Ch7 | 7-5 一般樹 (General Tree) 的三種插入規則 (FIFO / LIF... | DS_Ch7.pdf Slide 62~67 (PDF P.31~34) |
| [Q42](#q42) | P3 | Ch3 | 3-5 串列陣列 (Array of Lists) 的結構定義、與二維稀疏陣列的對應... | DS_Ch3.pdf Slide 89~92 (PDF P.45~46) |
| [Q43](#q43) | P3 | Ch3 | 3-6 雙向環狀鏈結串列 (Doubly Circularly Linked Lis... | DS_Ch3.pdf Slide 97 (PDF P.49) |
| [Q44](#q44) | P3 | Ch3 | 雙向鏈結串列相較單向串列的 2 大優點與 2 大缺點？其 Head Structur... | DS_Ch3.pdf Slide 95~98 (PDF P.48~49) |
| [Q45](#q45) | P3 | Ch3 | 3-4 Remove Node (Alg 3-14) 的執行步驟與先執行 searc... | DS_Ch3.pdf Slide 75~76 (PDF P.38) |
| [Q46](#q46) | P3 | Ch4 | 如何快速判斷一組出棧序列是否合法？n 個相異元素的合法出棧排列總數公式 (Catal... | DS_Ch4.pdf Slide 3~13 延伸核心考題 |
| [Q47](#q47) | P3 | Ch4 | Array Stack vs. Linked Stack 的 5 大維度全方位比較？... | DS_Ch4.pdf Slide 14~37, 81~84 (PDF P.7~19, P.41~42) |
| [Q48](#q48) | P3 | Ch4 | 系統呼叫堆疊 (Call Stack) 中，每次呼叫函式動態配置的活動紀錄 (Act... | DS_Ch4.pdf 4-3 延伸系統觀念 |
| [Q49](#q49) | P3 | Ch4 | 講義列舉 Backtracking 回溯法常見於哪 3 大應用領域？次方運算子 ^ ... | DS_Ch4.pdf Slide 67 (PDF P.34) |
| [Q50](#q50) | P3 | Ch5 | Stack (堆疊) 與 Queue (佇列) 在 5 大維度上的全方位差異比較？ | DS_Ch5.pdf Slide 3~12 (PDF P.2~6) |
| [Q51](#q51) | P3 | Ch5 | 排隊理論中「單伺服器佇列 (Single-Server)」vs.「多伺服器佇列 (M... | DS_Ch5.pdf Slide 38~43 (PDF P.19~22) |
| [Q52](#q52) | P3 | Ch5 | taffySimulation 單伺服器模擬維護哪 4 個資料結構？初始設 star... | DS_Ch5.pdf Slide 52~56, 69 (PDF P.26~28, P.35) |
| [Q53](#q53) | P3 | Ch5 | taffySimulation 中 newCustomer 的顧客到達機率如何以亂數... | DS_Ch5.pdf Slide 65~68, 73 (PDF P.33~34, P.37) |
| [Q54](#q54) | P3 | Ch7 | 7-1 樹的括號標記法 (Parenthetical Listing, Alg 7-... | DS_Ch7.pdf Slide 16~17 (PDF P.8~9) |
| [Q55](#q55) | P3 | Ch7 | 二元樹 DFS 與 BFS 走訪的時間複雜度、輔助空間複雜度差異 (O(H) vs.... | DS_Ch7.pdf Slide 28~48 (PDF P.14~24) |
| [Q56](#q56) | P3 | Ch7 | 為什麼僅給定「前序 (Preorder) + 後序 (Postorder)」序列，無... | DS_Ch7.pdf Slide 31~44 延伸核心定理 |
| [Q57](#q57) | P3 | Ch7 | 定長編碼 (ASCII / EBCDIC) 各佔幾位元、有何缺點？為何霍夫曼「前綴碼... | DS_Ch7.pdf Slide 68~70 (PDF P.34~35) |
| [Q58](#q58) | P3 | Ch7 | 霍夫曼樹三大是非題必考性質：(1) 編碼字串是否唯一？(2) 最小 WPL 是否唯一... | DS_Ch7.pdf Slide 71~76 (PDF P.36~38) |

---

## 第一優先：高頻必考大題、核心演算法與指標／名詞陷阱
> 配分最高、必考手寫／計算大題、蘇教授特別強調之勘誤與邊界陷阱

<a id="q1"></a>
### Q1. [Ch3] 雙向鏈結串列插入四部曲為何？蘇教授對 Algorithm 3-22 的兩處講義勘誤與 3 種回傳值規定？
> 📍 **講義出處**：DS_Ch3.pdf Slide 98~104 (PDF P.49~52) [Doubly Linked Insert / Figure 3-23 / Algorithm 3-22]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

**【雙向鏈結串列插入四部曲（前驅 `pPre`、後繼 `pSucc` 間插入 `pNew`）】**

```cpp
// 1. 新節點向右連後繼
pNew->next = pSucc;
// 2. 新節點向左連前驅
pNew->prev = pPre;
// 3. 前驅向右連新節點（含首端邊界判斷）
if (pPre != NULL)
    pPre->next = pNew;
else
    list->head = pNew;   // 插入空串列或首節點前
// 4. 後繼向左連新節點（含尾端邊界判斷）
if (pSucc != NULL)
    pSucc->prev = pNew;
else
    list->rear = pNew;   // 插入尾端特例
```

**【蘇教授講義特別勘誤 (Slide 103)】**

- 原 Algorithm 3-22 第 **4.9 行調至 4.4.3 行**。

- 第 **4.6 行改為 `if (pSucc null)`**（修正尾端插入分支）。

**【Algorithm 3-22 三種回傳狀態 (Slide 104)】**

- `0`：動態記憶體已滿（**Memory Overflow**）。

- `1`：插入成功（**Success**）。

- `2`：欲插入資料已存在（**Duplicate Key**）。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q2"></a>
### Q2. [Ch3] 雙向鏈結串列刪除節點 pCur 的指標重接步驟？若未做空指標防禦會引發什麼崩潰？
> 📍 **講義出處**：DS_Ch3.pdf Slide 105~109 (PDF P.53~55) [Doubly Linked Delete / Figure 3-24 / Algorithm 3-23]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

**【雙向鏈結串列刪除三部曲】**

```cpp
// 防禦檢查：絕不可傳入 NULL 刪除指標，偵測到立即中止 (Slide 109)
if (pCur == NULL) abort();

// 1. 前驅跨過 pCur 向右指（處理刪除首節點特例）
if (pCur->prev != NULL)
    pCur->prev->next = pCur->next;
else
    list->head = pCur->next;

// 2. 後繼跨過 pCur 向左指（處理刪除尾節點特例）
if (pCur->next != NULL)
    pCur->next->prev = pCur->prev;
else
    list->rear = pCur->prev;

// 3. 減少計數並釋放記憶體
list->count--;
delete pCur;
```

⚠️ **常見致命陷阱**：若被刪節點為**最後一個節點**（`pCur->next == NULL`）卻直接執行 `pCur->next->prev = pCur->prev`，會觸發 **Null Pointer Dereference (Segmentation Fault)**！

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q3"></a>
### Q3. [Ch3] 單向環狀鏈結串列從「中間開始搜尋」會遇到的兩大問題與解法？為何實務常只保留 rear 指標？
> 📍 **講義出處**：DS_Ch3.pdf Slide 93~94 (PDF P.47) [Circularly Linked Lists / Figure 3-21]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

**【從串列中間開始搜尋的兩大特殊問題 (Slide 94)】**

- **目標位在目前節點之前**：搜尋必須繞過尾端，自動**從串列開頭繼續往下搜**（Continue from the beginning）。

- **目標根本不存在於串列中**：因環狀串列沒有 `NULL`，出發前必須**先記住起始節點的位址**，當指標繞一圈回到起點時立即停止搜尋，避免陷入無限死迴圈！

**【只保留尾指標 `rear` 的 O(1) 雙端優勢】**

- 存取尾節點：`rear` → **O(1)**。

- 存取首節點：`rear->next` → **O(1)**。

- 首端插入與尾端插入皆為 **O(1)**（插入或刪除尾節點時，記得同步更新 `rear` 與尾節點指回首節點的指標）。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q4"></a>
### Q4. [Ch3] 驗證鏈結串列演算法正確性的「4 + 4 標準測試案例 (Testing Insert and Delete Logic)」為何？
> 📍 **講義出處**：DS_Ch3.pdf Slide 80~81 (PDF P.40~41) [3-4 Testing Insert and Delete Logic]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

驗證鏈結串列指標邏輯是否零漏洞，必須系統化測試以下 **4 種 Insert + 4 種 Delete** 情境：

**【Insert 4 大測試情境 (Slide 80)】**

- 插入至**空串列**（Insert into a `null list`）。

- 插入於**第一個資料節點之前**（Insert before the first node）。

- 插入於**兩個資料節點之間**（Insert between two nodes）。

- 插入於**最後一個資料節點之後**（Insert after the last node）。

**【Delete 4 大測試情境 (Slide 81)】**

- 對**空串列**執行刪除（Delete from a `null list`）。

- 刪除**第一個資料節點**（Delete the first node）。

- 刪除**兩個資料節點之間的節點**（Delete a node between two nodes）。

- 刪除**最後一個資料節點**（Delete the last node）。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q5"></a>
### Q5. [Ch4] 中序轉後序 (Infix to Postfix, Alg 4-12) 的演算法完整規則、括號處理與優先權比較 (ICP / ISP)？
> 📍 **講義出處**：DS_Ch4.pdf Slide 53~62 (PDF P.27~31) [Algorithm 4-12 Convert Infix to Postfix & Table 4-1]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

**【掃描每個 Token 的 4 大規則（使用運算子堆疊 Operator Stack）】**

- **遇運算元 (Operand)**：**直接輸出**至後序結果字串。

- **遇左括號 `(`**：**直接 Push** 入堆疊（進入優先權 ICP 最高，入棧後優先權 ISP 最低為 0，讓後續運算子壓在上方）。

- **遇右括號 `)`**：不斷 Pop 並輸出堆疊頂端運算子，**直到遇見左括號 `(` 為止**；將左括號 Pop 丟棄（**左右括號皆絕不輸出！**）。

- **遇運算子 (Operator)**：

  - 若堆疊為空，或新運算子優先權**嚴格大於 (>)** 棧頂運算子：直接 Push 入堆疊。

  - 若新運算子優先權**小於或等於 (≤)** 棧頂運算子：不斷 Pop 棧頂運算子輸出，直到棧頂優先權低於新運算子（或堆疊為空），再將新運算子 Push 入堆疊。

- **掃描結束**：將堆疊中剩餘的所有運算子依序 Pop 輸出。

**【優先權與結合律速查】**

- `+`, `-`：優先權 1（左結合，ICP = ISP = 1）。

- `*`, `/`：優先權 2（左結合，ICP = ISP = 2）。

- `^`（次方）：**右結合**（`ICP = 4 > ISP = 3`，連續次方時先不 Pop）。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q6"></a>
### Q6. [Ch4] 後序算式求值 (Postfix Evaluation, Alg 4-13) 的演算法步驟？遇減法/除法順序與 Slide 64 關鍵註記？
> 📍 **講義出處**：DS_Ch4.pdf Slide 63~66 (PDF P.32~33) [Evaluating Postfix Expressions / Figure 4-13 / Algorithm 4-13]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

**【核心觀念】**後序求值延後處理的是**運算元 (Operands)**（與中序轉後序延後運算子相反）。

**【演算法步驟】**

- 由左至右掃描後序運算式的每個 Token：

- 若為**運算元**：將其**數值 (Value)** Push 入數值堆疊。

- 若為**運算子 `θ`**：

  - 第 1 次 Pop 出的數為**右運算元 `B`**（`operand2`）。

  - 第 2 次 Pop 出的數為**左運算元 `A`**（`operand1`）。

  - 計算 `R = A θ B`，再將結果 `R` **Push 回堆疊**。

- 掃描完畢後，堆疊中僅剩的單一數值即為最終答案。

⚠️ **兩大必考重點**：

- **減/除法順序陷阱**：先 Pop 出的是**減數/除數（右運算元）**！例：`6 3 /` 先 Pop `3`、後 Pop `6`，算 `6 / 3 = 2`。

- **Slide 64 紅字註記**：壓入堆疊的是**運算元的數值（operand values）**，不是變數名稱（operand names）！

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q7"></a>
### Q7. [Ch4] Linked Stack 的 Push (Alg 4-2) 與 Pop (Alg 4-3) 指標步驟？為何必須以鏈首 (Head) 當 Top？
> 📍 **講義出處**：DS_Ch4.pdf Slide 14~31 (PDF P.7~16) [4-2 Stack Linked List Implementation / Alg 4-2 & Alg 4-3]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

**【Push Stack 三大分析情境 (Slide 21) 與程式碼】**
需考慮：(1) 插入空堆疊、(2) 插入已有資料的堆疊、(3) 系統動態記憶體耗盡（Overflow）。

```cpp
// Push (首端插入，O(1))
Node* newPtr = allocate(Node);
if (newPtr == NULL) return false; // Overflow
newPtr->data = dataIn;
newPtr->next = stack->top;   // 1. 先連原頂端（空堆疊時自然接 NULL）
stack->top   = newPtr;       // 2. 更新 top 指向新節點
stack->count++;
return true;
```

**【Pop Stack 防禦程式碼 (O(1))】**

```cpp
if (stack->count == 0) return false; // Underflow
Node* dltPtr = stack->top;   // 1. 暫存頂端節點
dataOut = dltPtr->data;      // 2. 取出資料
stack->top = dltPtr->next;   // 3. top 往下移至次頂端
stack->count--;
recycle(dltPtr);             // 4. 釋放記憶體防 Memory Leak
return true;
```

**【為何一定要把 Head 當 Top、不能把 Tail 當 Top？】**

單向鏈結串列在 Head 插入與刪除皆為 **O(1)**；若以 Tail 當 Top，`Pop` 時無法直接取得倒數第二個節點，必須重頭走訪，複雜度暴跌至 **O(n)**！

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q8"></a>
### Q8. [Ch4] 括號對稱檢查 (Parse Parentheses, Alg 4-11) 的兩種不匹配錯誤情境與完整演算法判定邏輯？
> 📍 **講義出處**：DS_Ch4.pdf Slide 45~48 (PDF P.23~24) [4-3 Parsing / Figure 4-11 / Algorithm 4-11]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

**【Unmatched Parentheses 兩大錯誤型態 (Slide 45~46)】**

- **Missing opening parenthesis（缺少左括號／右括號多出）**：掃描到右括號 `)` 時，堆疊已經是空的。

- **Missing closing parenthesis（缺少右括號／左括號未閉合）**：整個算式掃描完畢到達結尾 (EOF) 時，堆疊內仍有殘留的左括號 `(`。

**【演算法判定邏輯】**

- 由左至右掃描字元：

  - 遇**左括號** `(` / `[` / `{` → Push 入堆疊。

  - 遇**右括號** `)` / `]` / `}` → 若堆疊為空，報錯「缺少左括號」；否則 Pop 棧頂檢查是否為同類配對，不符即報錯。

- 掃描結束時：若 `emptyStack()` 為 **true** 則合法對稱；若非空則報錯「缺少右括號」。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q9"></a>
### Q9. [Ch4] Backtracking 回溯搜尋：Goal Seeking 與八皇后問題 (Eight Queens, Alg 4-15) 的通用 4 步驟？
> 📍 **講義出處**：DS_Ch4.pdf Slide 67~77 (PDF P.34~39) [Backtracking / Goal Seeking Alg 4-14 / Eight Queens Alg 4-15]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

**【Goal Seeking (迷宮／路徑尋徑，Slide 68~71)】**

- 每次抵達一個**決策點（Decision Point / 分岔路口）**時，將其座標/狀態 **Push** 入堆疊記住。

- 若當前路徑走入死胡同（Dead End），執行 **Pop** 退回上一個決策點，嘗試另一分支；抵達目標時，堆疊內保留的即是從起點到終點的有效路徑。

**【Eight Queens Problem 通用 4 步驟 (Slide 77 必背)】**

目標：在 8×8 棋盤放 8 個皇后，使任兩皇后不在同行、同列、同對角線（互不攻擊）：

- 在目前這一列（Row）的合法位置放置一個皇后，並將位置壓入堆疊。

- 檢查下一列（Next Row）的所有位置，尋找可安全放置皇后的欄位。

- 若下一列**找不到任何合法位置**：從堆疊 **Backtrack（回溯）**到上一個已放置的皇后，嘗試將她移動到該列的下一個欄位（Next Column）。

- 重複回到 Step 2 繼續推進，直到 8 列全部成功放滿為止。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q10"></a>
### Q10. [Ch5] Linked Queue 的 Enqueue 演算法 (Alg 5-2) 必須區分哪三種情境？漏寫哪一行會造成整條鏈斷裂？
> 📍 **講義出處**：DS_Ch5.pdf Slide 23~28 (PDF P.12~14) [Algorithm 5-2 Enqueue / Figure 5-10]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

**【Enqueue 三大情境 (Slide 23~28)】**

- **記憶體已滿 (Full)**：無法 `allocate(newPtr)`，直接回傳 `false`。

- **插入空佇列 (`queue.count == 0`)**：新節點同時成為前端與尾端，**必須設定 `queue.front = newPtr`**！

- **插入非空佇列 (`queue.count > 0`)**：必須先將舊尾端的 `next` 接上新節點 `queue.rear->next = newPtr`。

```cpp
// Algorithm 5-2 Enqueue (O(1))
if (fullQueue(queue)) return false;
allocate(newPtr);
newPtr->data = dataIn;
newPtr->next = null;

if (queue.count == 0)
    queue.front = newPtr;       // 空佇列特例（0 變 1）
else
    queue.rear->next = newPtr;  // ⚠️ 關鍵連線！漏寫則新舊鏈斷裂

queue.rear = newPtr;            // 共通：更新尾指標
queue.count = queue.count + 1;
return true;
```

⚠️ **斷鏈陷阱**：若非空佇列漏寫 `queue.rear->next = newPtr` 而只寫 `queue.rear = newPtr`，舊串列尾端永遠指向 `null`，新節點會與前方脫鉤並造成資料遺失！

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q11"></a>
### Q11. [Ch5] Linked Queue 的 Dequeue 演算法 (Alg 5-3) 指標步驟？刪除唯一節點時若漏寫 rear = null 會發生什麼致命問題？
> 📍 **講義出處**：DS_Ch5.pdf Slide 29~31 (PDF P.15~16) [Algorithm 5-3 Dequeue / Figure 5-11]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

**【Algorithm 5-3 Dequeue 完整步驟 (O(1))】**

```cpp
if (queue.count == 0)
    return false;               // Underflow
itemOut   = queue.front->data;
deleteLoc = queue.front;        // 1. 暫存即將刪除的前端節點

if (queue.count == 1)           // ⚠️ 生死關鍵邊界（1 變 0）！
    queue.rear = null;          //    同步將 rear 歸 null

queue.front = queue.front->next;// 2. front 後移（單節點時自然變 null）
queue.count = queue.count - 1;
recycle(deleteLoc);             // 3. 安全釋放節點記憶體
return true;
```

⚠️ **致命後果（懸空指標 Dangling Pointer）**：

當佇列原本只有 1 個節點時，`front` 與 `rear` 指向同一塊記憶體。執行 `front = front->next` 會使 `front` 自動變 `null`，但若漏寫 `if (queue.count == 1) queue.rear = null`，該節點被 `recycle` 釋放後，**`queue.rear` 將成為指向已回收垃圾記憶體的懸空指標（Dangling Pointer）**！

💡 **口訣**：**從 0 變 1 雙指標同指新節點；從 1 變 0 雙指標同步歸 `null`**。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q12"></a>
### Q12. [Ch5] 單向 Linked Queue 的節點 next 指標為何必須從 front 指向 rear（不可倒指）？DestroyQueue (Alg 5-8) 正確寫法？
> 📍 **講義出處**：DS_Ch5.pdf Slide 14~18, 37 (PDF P.7~9, P.19) [Linked Queue Direction & Algorithm 5-8 Destroy Queue]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

**【節點連結方向不可逆原則：`front ──▶ ... ──▶ rear ──▶ NULL`】**

- **正確方向（`front → rear`）**：`enqueue` 接在 `rear->next` 為 **O(1)**；`dequeue` 直接 `front = front->next` 也為 **O(1)**。

- **若倒過來指（`rear → front`）**：`dequeue` 刪掉 `front` 後，無法直接得知前一個節點是誰，必須從 `rear` 一路走訪到底才能更新新 `front`，複雜度直接退化成 **O(n)**！

**【Algorithm 5-8 Destroy Queue (O(n))】**

```cpp
pWalker = queue.front;
loop (pWalker not null)
    deletePtr = pWalker;
    pWalker   = pWalker->next;  // 必須先存下一個節點，防 Use-After-Free
    recycle(deletePtr);
end loop
queue.front = null;
queue.rear  = null;
queue.count = 0;
```

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q13"></a>
### Q13. [Ch5] 單伺服器離散模擬 (taffySimulation, Alg 5-11 & 5-12) 的服務完成時刻、伺服器閒置條件與等待時間三大必考公式？
> 📍 **講義出處**：DS_Ch5.pdf Slide 69~72 (PDF P.35~36) [Algorithm 5-11 serverFree & Algorithm 5-12 svcComplete]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

**【三大離散分鐘模擬黃金公式（必防 Off-by-One 陷阱！）】**

- **服務完成判定（`svcComplete`, Alg 5-12）**：

`clock == status.startTime + status.svcTime - 1`

*原理*：服務佔用包含起始分鐘在內的整數格子。例如第 10 分鐘開始、服務 4 分鐘 → 佔用第 10, 11, 12, 13 分鐘，故於**第 `10 + 4 - 1 = 13` 分鐘完成**！

- **伺服器閒置可接新客判定（`serverFree`, Alg 5-11）**：

`clock > status.startTime + status.svcTime - 1`

*注意*：必須是嚴格大於 **`>`**（不可寫 `>=`），上述例子的下一位顧客最快於**第 14 分鐘**開始服務。

- **顧客等待時間（Wait Time）**：

`waitTime = status.startTime - status.arriveTime`

⚠️ 絕不可誤寫成 `clock - arriveTime`（那會把服務時間也算進去變成 Response Time）。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q14"></a>
### Q14. [Ch5] 單伺服器模擬主迴圈 (Alg 5-9) 條件為何必須寫成 clock <= endTime OR moreCusts？關店後如何確保所有排隊顧客都服務完畢？
> 📍 **講義出處**：DS_Ch5.pdf Slide 60~64 (PDF P.30~32) [Algorithm 5-9 Taffy Store Simulation Driver]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

**【主迴圈結構 (Alg 5-9)】**

```cpp
loop (clock <= endTime OR moreCusts)
    newCustomer (queue, clock, custNum)              // 1. 營業內亂數決定新客入隊
    serverFree  (queue, clock, custStatus, moreCusts)// 2. 閒置且隊非空→出隊服務，設 moreCusts=true
    svcComplete (queue, clock, custStatus, runStats, moreCusts) // 3. 完成服務→統計並設 moreCusts=false
    if (not emptyQueue(queue)) moreCusts = true      // 4. 關鍵補設！
    clock = clock + 1
end loop
```

**【兩大設計理由 (Slide 63~64)】**

- **為何要有 `OR moreCusts`**：商店營業 8 小時（`endTime = 480` 分鐘）。若只寫 `clock <= endTime`，第 480 分鐘閉店瞬間仍在接受服務或仍在排隊的顧客會直接被強制砍斷遺棄。

- **為何第 4 步要補 `if (not emptyQueue(queue)) moreCusts = true`**：當一位顧客服務結束時，`svcComplete` 會把 `moreCusts` 設為 `false`；此時若關店後佇列裡還有其他等待中的客人，必須立刻將 `moreCusts` 補回 `true`，迴圈才會繼續執行直到最後一位客人也服務完畢！

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q15"></a>
### Q15. [Ch7] 二元樹的高度上下界公式 (給定 N 個節點) 與節點數上下界公式 (給定高度 H)？
> 📍 **講義出處**：DS_Ch7.pdf Slide 21~22 (PDF P.11) [7-2 Binary Trees: Properties / Height & Node Bounds]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

（依蘇教授講義定義：單一節點樹的高度 `H = 1`）

**【給定節點總數 N，求二元樹高度 H 範圍】**

- **最大高度（偏斜樹 Skewed Tree，退化成鏈結串列）**：`H_max = N`

- **最小高度（每層盡量填滿）**：`H_min = ⌊log₂ N⌋ + 1`

**【給定高度 H，求二元樹節點數 N 範圍】**

- **最少節點數**：`N_min = H`

- **最多節點數（Complete / 滿二元樹）**：`N_max = 2^H - 1`

**【考場速算範例】**

若 `N = 100`：因 `2⁶ = 64 ≤ 100 < 128 = 2⁷`，故 `H_min = 6 + 1 = 7`，`H_max = 100`。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q16"></a>
### Q16. [Ch7] 平衡因子 (Balance Factor) 公式與平衡二元樹定義？Slide 24 教授特別提問「What is "it"?」的答案為何？
> 📍 **講義出處**：DS_Ch7.pdf Slide 23~24 (PDF P.12) [7-2 Balance Factor & Balanced Binary Trees]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

**【平衡因子公式 (Slide 23)】**

> **B = H_L - H_R （左子樹高度 − 右子樹高度）**

**【平衡二元樹兩套定義 (Slide 24)】**

- **嚴格定義 (Definition 1)**：`B = 0` 且所有子樹亦平衡。

- **通用定義 (Definition 2 / AVL 標準)**：**`B ∈ {-1, 0, +1}`**，且**樹中的每一個子樹也都必須平衡**！

⚠️ **Slide 24 教授必考問答：`Question: What is "it"?`**

講義定義句中「if **it** is balanced and its subtrees are balanced」的 **"it"** 指的是**樹中的每一個節點（每一棵子樹）**！

**陷阱**：僅檢查根節點的 `B = 0` 絕不足以判定整棵樹平衡（例：根節點 `H_L=3, H_R=3`，但左子樹本身是一條歪斜鏈 `B=+2`，整棵樹仍為**不平衡**）。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q17"></a>
### Q17. [Ch7] 【講義超高頻名詞陷阱】蘇教授講義的 Complete Tree 與 Nearly Complete Tree 定義各為何？與其他教科書有何不同？
> 📍 **講義出處**：DS_Ch7.pdf Slide 25~26 (PDF P.13) [7-2 Complete vs. Nearly Complete Binary Trees]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

**【Forouzan / 蘇教授講義體系 vs. 一般教科書體系對照表】**

- **Complete Tree（蘇教授講義版）**：

  - **定義**：在給定高度 `H` 下擁有**最大節點數 `N = 2^H - 1`**，最後一層（Leaf level）完全填滿無空缺。

  - *對應其他教科書（Horowitz / CLRS）名詞*：**Full / Perfect Binary Tree（滿二元樹）**。

- **Nearly Complete Tree（蘇教授講義版）**：

  - **定義**：擁有給定節點數 `N` 的**最小高度**，且最後一層的所有節點必須**由左至右連續靠左排列**（中間不得跳空）。

  - *對應其他教科書名詞*：**Complete Binary Tree（完全二元樹）**。

💡 **必考關係**：每一棵 `Complete Tree` 同時也必然符合 `Nearly Complete Tree` 的條件；反之不成立。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q18"></a>
### Q18. [Ch7] 二元樹四大走訪 (Preorder, Inorder, Postorder, Breadth-First) 的順序、底層資料結構與「唯一還原二元樹定理」？
> 📍 **講義出處**：DS_Ch7.pdf Slide 28~48 (PDF P.14~24) [7-3 Binary Tree Traversals / Alg 7-2 ~ Alg 7-5]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

**【四大走訪速查（每個節點恰好拜訪一次，時間皆為 O(N)）】**

- **DFS 深度優先走訪（底層使用 Stack / 系統遞迴 Call Stack）**：

  - **Preorder 前序 (`NLR`)**：根 → 左 → 右（根在序列**最前面**；用途：複製樹、產生 Prefix）。

  - **Inorder 中序 (`LNR`)**：左 → 根 → 右（根在左右**正中間**；用途：BST 排序輸出、產生 Infix）。

  - **Postorder 後序 (`LRN`)**：左 → 右 → 根（根在序列**最後面**；用途：釋放/刪除整棵樹、產生 Postfix）。

- **BFS 廣度優先走訪（Breadth-First / Level-Order，底層必須使用 Queue FIFO，Alg 7-5）**：

  - 逐層由上而下、同層由左而右：每 `dequeue` 一個節點，即依序將其非空的**左子節點**、**右子節點** `enqueue` 入佇列，直到佇列為空。

**【唯一還原二元樹定理】**

給定「**Inorder + Preorder**」或「**Inorder + Postorder**」皆可**唯一還原**原二元樹；但僅給「Preorder + Postorder」無法唯一決定（缺中序無法區分單一子節點在左還是在右）。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q19"></a>
### Q19. [Ch7] 運算式樹 (Expression Tree) 四大性質為何？三種走訪對應哪三種算式？為何中序輸出 (Alg 7-6) 必須補括號？
> 📍 **講義出處**：DS_Ch7.pdf Slide 49~59 (PDF P.25~30) [7-4 Expression Trees / Alg 7-6 ~ Alg 7-8]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

**【Expression Tree 四大核心性質 (Slide 49~50)】**

- 必為**二元樹**（二元算術運算子）。

- 每個**葉節點 (Leaf)** 都是**運算元 (Operand)**。

- **根節點與所有內部節點**都是**運算子 (Operator)**。

- 每棵子樹代表一個子運算式；**越先計算（優先權越高）的在越底層，最後計算的運算子位於根節點**！

**【三種走訪對應算式】**

- **Inorder (`LNR`) → Infix (中序式)**：**必須補括號！**（否則 `(a+b)*c` 會失真變成 `a+b*c`）。

- **Postorder (`LRN`) → Postfix (後序式)**：不需括號。

- **Preorder (`NLR`) → Prefix (前序式)**：不需括號。

**【Algorithm 7-6 中序補括號核心邏輯 (Slide 53~55)】**

```cpp
algorithm infix(val tree)
  if (tree not null)
    if (tree->token is operator) print('(')
    infix(tree->left)
    print(tree->token)
    infix(tree->right)
    if (tree->token is operator) print(')')
end infix
```

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q20"></a>
### Q20. [Ch7] 一般樹轉二元樹「左長子右兄弟法 (LCRS)」的三步驟為何？必考哪兩大結構特徵／陷阱？
> 📍 **講義出處**：DS_Ch7.pdf Slide 60~61 (PDF P.30~31) [7-5 General Trees: Changing General Tree to Binary Tree]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

**【Left-Child Right-Sibling (LCRS) 指標定義】**

- **左指標 (`left`)**：指向該節點的**第一個子節點（Parent-to-First-Child）**。

- **右指標 (`right`)**：指向該節點的**下一個右兄弟（Sibling-to-Next-Sibling）**。

**【手繪轉換三步驟口訣】**

- **兄弟相連**：同一父節點的所有子節點之間畫水平連線。

- **只留長子**：每個父節點僅保留指向「最左邊長子」的連線，剪斷指向其餘子節點的舊父子線。

- **順轉 45°**：將圖形順時針旋轉 45 度，原父子線成左斜邊、原兄弟線成右斜邊。

⚠️ **兩大必考特徵與陷阱**：

- **根節點必無右子樹 (`root->right == null`)**：因為單一一般樹的根沒有兄弟（若有右子樹則代表原結構為「森林 Forest」）。

- **原葉節點轉完未必仍是葉節點**：若原葉節點有右兄弟，轉換後它的 `right` 指標會指向右兄弟，在二元樹中就不再是葉節點！

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q21"></a>
### Q21. [Ch7] 霍夫曼編碼 (Huffman Code) 貪婪建樹三步驟、0/1 編碼指派規則、總節點數公式與最小 WPL 速算法？
> 📍 **講義出處**：DS_Ch7.pdf Slide 68~76 (PDF P.34~38) [7-6 Huffman Code]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

**【霍夫曼樹貪婪建樹三步驟 (Slide 71~74)】**

- 將所有字元依權重（出現頻率/次數）排成一列。

- 從尚未合併的節點集合中，選出**權重最小的兩個節點**合併成一個新父節點，其權重 ＝ 兩子節點權重和。

- 將新節點放回集合中，重複 Step 2，直到合併成唯一一棵樹為止。

**【0 / 1 編碼規則 (Slide 75~76)】**

- **左分支標記 `0`**、**右分支標記 `1`**；由根走到各字元（必位於**葉節點**）的 0/1 路徑即為該字元霍夫曼碼。

- 高頻字元距根近（碼長短）；低頻字元距根遠（碼長長）。

**【必背公式與考場 5 秒驗算技巧】**

- **總節點數**：有 `k` 個不同字元（葉節點），合併出 `k - 1` 個內部節點，總節點數必為 **`2k - 1`**。

- **最小加權路徑長度 (WPL)**：`WPL = Σ (w_i × l_i)` ＝ **所有內部（合併產生的非葉）節點之權重總和**！

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

## 第二優先：簡答定義題、必背英文關鍵詞與核心規格
> 名詞解釋、演算法設計決策、操作清單與講義專屬定義

<a id="q22"></a>
### Q22. [Ch3] 3-4 整合式串列處理系統新增的 6 個應用程式演算法為何？Add Node (Alg 3-13) 的兩大關鍵設計決策？
> 📍 **講義出處**：DS_Ch3.pdf Slide 68~74 (PDF P.34~37) [3-4 Processing a Linked List / Figure 3-18 / Alg 3-13]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

**【6 個整合應用程式演算法 (Slide 68~71)】**（結合 3 個高階模組與 10 個低階演算法）：

- **Main Line Logic**（主控流程）

- **Menu Module**（互動選單）

- **Get Data**（讀取使用者輸入資料）

- **Add Node**（呼叫 `searchList` + `insertNode` 新增節點）

- **Remove Node**（呼叫 `searchList` + `deleteNode` 移除節點）

- **Print List**（列印整條串列內容）

**【Add Node (Alg 3-13) 兩大設計決策 (Slide 74)】**

- **是否允許重複鍵值 (Duplicate Key)**：若新鍵值與既有節點相等即判定重複。

- **記憶體溢位 (Memory Overflow) 處理**：當無法再配置節點時，中止程式並印出錯誤訊息。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q23"></a>
### Q23. [Ch3] 3-4 Print List (Alg 3-15) 第一次呼叫 traverse (getNext) 時 fromWhere 旗標必須設為多少？其餘安全與輸出設計？
> 📍 **講義出處**：DS_Ch3.pdf Slide 77~79 (PDF P.39~40) [Algorithm 3-15 Print List]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

**【Print List (Alg 3-15) 三大重點 (Slide 77~79)】**

- **`fromWhere` 旗標必須設為 `0`**（Slide 79）：代表第一次呼叫 `traverse (getNext)` 時要**從串列最開頭開始走訪**（後續呼叫設非 0 則接續下一個節點）。

- **前置空串列檢查**：進入走訪迴圈前，必須先檢查是否為空串列（Empty List）。

- **使用者友善輸出**：列印開始與結束訊息讓使用者確認輸出完整，並為每筆資料加上流水編號顯示總數。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q24"></a>
### Q24. [Ch3] 3-5 串列附加 (Append Lists, Alg 3-18) 的演算法 5 步驟、時間複雜度與為何最後要將 L2->head 設為 NULL？
> 📍 **講義出處**：DS_Ch3.pdf Slide 82~88 (PDF P.41~44) [3-5 List Applications: Append Lists / Alg 3-18]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

**【將串列 L2 附加至 L1 尾端的 5 步驟 (Alg 3-18)】**

- 若 `L1` 為空（`null`），直接將 `L1->head = L2->head`。

- 若 `L1` 非空，巡訪 `L1` 至最後一個節點（其 `next == NULL`）。

- 將該尾節點的指標改指向 `L2` 的首節點（`pLast->next = L2->head`）。

- 更新總計數：`L1->count = L1->count + L2->count`。

- 將 **`L2->head = NULL`**（並歸零 `L2->count`），防止未來銷毀 `L1` 與 `L2` 時對同一批節點**重複釋放 (Double Free)**！

**【時間複雜度】**：無尾指標為 **`O(length(L1))`**；有維護尾指標 `rear` 僅需 **`O(1)`**。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q25"></a>
### Q25. [Ch3] 3-6 多重鏈結串列 (Multilinked Lists) 的設計哲學、兩大優勢與插入時的兩大核心原則？
> 📍 **講義出處**：DS_Ch3.pdf Slide 110~115 (PDF P.55~58) [3-6 Multilinked Lists / Figure 3-25 & Figure 3-26]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

**【設計哲學】**

**單一資料實體在記憶體中只存放一份，但節點內包含多組獨立的指標欄位**（如美國總統依任期鏈 + 配偶姓名鏈，或學生依學號鏈 + GPA 鏈）。

**【兩大核心優勢】**

- **大幅節省記憶體**：不必為多種排序方式複製多份龐大資料。

- **維持資料一致性 (Data Consistency)**：修改單一實體即同步反映於所有排序鏈。

**【插入一筆新資料的兩大關鍵原則 (Slide 113~115)】**

- **記憶體配置與指標串接分離**：新節點在 `buildNode` 只**配置一次記憶體**（Allocate once），再依序接上各條邏輯排序鏈。

- **`count` 只加 1 次**：雖然串接在多條鏈中，實體只新增一個節點，故計數只加 1。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q26"></a>
### Q26. [Ch4] 堆疊 (Stack) 的定義、LIFO 原理、3 大基本操作 (Basic Stack Operations) 與兩種異常狀態？
> 📍 **講義出處**：DS_Ch4.pdf Slide 3~13 (PDF P.2~7) [4-1 Basic Stack Operations / Figure 4-1 ~ 4-5]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

**【核心定義】**

堆疊是一種**受限型線性串列 (Restricted Linear List)**，所有的插入與刪除都限制在同一端（**Top 頂端**）進行，遵循**後進先出 (LIFO, Last-In First-Out)** 原則。

**【三大基本操作 (Slide 5~11)】**

- **Push**：將新資料插入堆疊頂端（`O(1)`）。

- **Pop**：移除並回傳堆疊頂端資料（`O(1)`）。

- **Stack Top**：**複製並回傳**頂端資料，但**不刪除**堆疊內容（`O(1)`）。

**【兩種異常狀態】**

- **Stack Overflow**：堆疊已滿（或記憶體耗盡）時呼叫 `Push`。

- **Stack Underflow**：堆疊為空時呼叫 `Pop` 或 `Stack Top`。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q27"></a>
### Q27. [Ch4] Linked Stack 的 Stack Head 包含哪 2 個屬性 (Metadata)？完整的 8 大 Stack ADT 操作名稱為何？
> 📍 **講義出處**：DS_Ch4.pdf Slide 15~18, 80 (PDF P.8~9, P.40) [Figure 4-7 Stack Head & 4-4 Stack ADT Operations]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

**【Stack Head 兩大屬性 (Slide 16 / Figure 4-7)】**

- `top`：指向堆疊頂端資料節點的指標（Pointer to top of stack）。

- `count`：紀錄堆疊中目前元素總數的計數器（使求長度為 `O(1)`）。

**【8 大 Stack ADT 完整操作 (Slide 17 & Slide 80)】**

- `Create stack`（初始化 metadata：`top = null, count = 0`）

- `Push stack`（頂端插入）

- `Pop stack`（頂端移除並回傳）

- `Stack top`（唯讀檢視頂端）

- `Empty stack`（判斷是否為空）

- `Full stack`（鏈結版：試配置記憶體探測是否滿）

- `Stack count`（回傳 `count`）

- `Destroy stack`（逐節點回收並清空 head，`O(n)`）

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q28"></a>
### Q28. [Ch4] 講義 4-3 列舉的「4 大類 Stack Applications」名稱及其對應的代表實例為何？
> 📍 **講義出處**：DS_Ch4.pdf Slide 38~77 (PDF P.19~39) [4-3 Stack Applications]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

講義 4-3 將堆疊經典應用歸納為四大類別（Slide 38 必背列舉題）：

- **Reversing data（資料反轉）**：

  - Reverse a list (Alg 4-9)、Convert decimal to binary (Alg 4-10)。

- **Parsing data（語法解析）**：

  - Unmatched parentheses 括號對稱性檢查 (Alg 4-11)。

- **Postponing data usage（延後使用資料）**：

  - Infix to Postfix transformation (Alg 4-12)、Evaluating postfix expressions (Alg 4-13)。

- **Backtracking steps（回溯搜尋）**：

  - Goal seeking 尋徑 (Alg 4-14)、Eight queens problem 八皇后問題 (Alg 4-15)。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q29"></a>
### Q29. [Ch4] 十進位轉二進位 (Convert Decimal to Binary, Alg 4-10) 產生位元時有什麼問題？為何用 Stack 可完美解決？
> 📍 **講義出處**：DS_Ch4.pdf Slide 42~44 (PDF P.21~22) [Convert Decimal to Binary / Algorithm 4-10]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

- **問題成因 (Slide 42)**：使用「連除法（不斷除以 2 取餘數）」轉換十進位為二進位時，最先算出來的餘數其實是最低有效位元（LSB），**產生的二進位數字順序是反過來的（backward）**。

- **Stack 解法 (Slide 43~44)**：

  - 迴圈中每次將 `num % 2` 的餘數 **Push** 入堆疊，並令 `num = num / 2` 直到 `num == 0`。

  - 迴圈結束後，利用堆疊 **LIFO** 特性將所有位元依序 **Pop** 印出，即自動還原為由高位到低位的正確二進位數！

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q30"></a>
### Q30. [Ch4] 算術運算式三種格式 (Infix / Postfix / Prefix)：中序的缺點為何？前序與後序有哪兩大優點？
> 📍 **講義出處**：DS_Ch4.pdf Slide 49~50 (PDF P.25) [Infix to Postfix Transformation]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

**【三種格式範例】**

- **Infix (中序)**：運算子在兩運算元中間（如 `(A + B) * C`）。

- **Prefix (前序 / Polish)**：運算子在運算元前（如 `* + A B C`）。

- **Postfix (後序 / RPN)**：運算子在運算元後（如 `A B + C *`）。

**【中序的缺點 (Slide 50)】**

必須依賴**括號 (Parentheses)** 與繁雜的優先權規則來控制運算子的求值順序。

**【前序與後序的兩大優點 (Slide 50)】**

- **不需要任何括號**（Do not need parentheses）。

- **各自只需單一求值規則**（Each provides only one evaluation rule），極適合電腦編譯器與堆疊機器直接線性掃描計算。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q31"></a>
### Q31. [Ch4] 何時應該使用 Array 來實作 Stack？Array Implementation 與 Linked List 在資料結構上有哪 3 大差異？
> 📍 **講義出處**：DS_Ch4.pdf Slide 81~84 (PDF P.41~42) [4-5 Stack ADT ─ Array Implementation / Figure 4-20 / Alg 4-16]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

**【使用時機 (Slide 81 必背條件)】**

如果在程式撰寫之前，**堆疊的最大容量 (maximum size) 可以事先計算確定**，則使用陣列實作（Array Implementation）會更有效率！

**【Array Data Structure 與 Linked List 的三大結構差異 (Slide 81 & 83)】**

- **`top` 是陣列索引 (index)**，而非記憶體指標（pointer）。

- Head 必須額外儲存一個 Metadata 欄位：**陣列最大容量（`stackMax` / maximum number of elements）**以檢查 Overflow。

- 資料元素**不需要 `next` 指標欄位**（節省每筆資料的指標空間）。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q32"></a>
### Q32. [Ch5] 佇列 (Queue) 的核心定義、FIFO 原理以及講義定義的「4 大基本操作」為何？
> 📍 **講義出處**：DS_Ch5.pdf Slide 3~12 (PDF P.2~6) [5-1 Queue Operations / Figure 5-1 ~ 5-5]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

**【定義與原則】**

佇列是一種**受限型線性串列**，插入限制在尾端（**Rear**），刪除限制在前端（**Front**），遵循**先進先出 (FIFO, First-In First-Out)** 原則。

**【四大基本操作 (Slide 4~10)】**

- **`enqueue` (入隊)**：於 `rear` 端插入新元素（滿時觸發 Queue Overflow）。

- **`dequeue` (出隊)**：自 `front` 端移除並回傳元素（空時觸發 Queue Underflow）。

- **`queueFront` (檢視前端)**：讀取並回傳 `front` 元素值，**不刪除亦不修改佇列**。

- **`queueRear` (檢視尾端)**：讀取並回傳 `rear` 元素值，**不刪除亦不修改佇列**。

💡 注意：Stack 只有 1 個檢視操作（`stackTop`），Queue 則有 **2 個**（`queueFront` 與 `queueRear`）！

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q33"></a>
### Q33. [Ch5] Linked Queue 的頭節點 (Queue Head) 必備哪 3 個元數據欄位？八大操作的時間複雜度為何？
> 📍 **講義出處**：DS_Ch5.pdf Slide 14~22, 32~37 (PDF P.7~11, P.16~19) [5-2 Queue Linked List Design / Figure 5-7 ~ 5-8]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

**【Queue Head 三大必備 Metadata 欄位 (Slide 14~18)】**

- `front`：指向佇列最前端（下一個出隊）資料節點的指標。

- `rear`：指向佇列最後端（剛入隊）資料節點的指標（讓尾端插入達 `O(1)`）。

- `count`：紀錄目前佇列節點總數的整數（讓查詢長度達 `O(1)`；另有時可附加統計欄位如最大長度）。

**【Linked Queue 核心操作時間複雜度】**

- **`O(1)`（共 8 個）**：`createQueue`、`enqueue`、`dequeue`、`queueFront`、`queueRear`、`emptyQueue`、`fullQueue`、`queueCount`。

- **`O(n)`（共 1 個）**：**`destroyQueue`**（必須走訪釋放全部 `n` 個節點）。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q34"></a>
### Q34. [Ch5] Linked Queue 沒有固定容量上限，那麼 fullQueue (Alg 5-6) 是如何實作檢查「佇列已滿」的？
> 📍 **講義出處**：DS_Ch5.pdf Slide 35 (PDF P.18) [Algorithm 5-6 Full Queue]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

**【Linked Implementation 獨特探測寫法 (Alg 5-6)】**

鏈結串列受限於作業系統剩餘的動態記憶體（Heap），因此 `fullQueue` 採「**試配置探測法**」：

```cpp
if (allocate(tempPtr))          // 嘗試向系統動態配置一個節點
    recycle(tempPtr)            // ⚠️ 配置成功立刻回收！防止 Memory Leak
    return false                // 還有記憶體 → 佇列「未滿」
else
    return true                 // 配置失敗 → 記憶體耗盡，佇列「已滿」
```

⚠️ **必考細節**：試配置成功後**務必立刻 `recycle(tempPtr)`** 且回傳 **`false`**（未滿），切勿把 `true/false` 寫反或忘記釋放！

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q35"></a>
### Q35. [Ch5] 排隊理論 (Queuing Theory) 的核心目標、2 大輸入因子與 3 項預測指標（含 Response Time 公式）？
> 📍 **講義出處**：DS_Ch5.pdf Slide 38~44 (PDF P.19~22) [5-3 Queuing Theory / Figure 5-12]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

**【核心目標 (Slide 38 & 42)】**

預測排隊系統效能的應用數學領域，目標是在「**伺服器閒置浪費 (Idle Servers)**」與「**顧客漫長等待成本 (Waiting Customers)**」間取得平衡。

**【2 大輸入因子 (Slide 40~41)】**

- **到達率 (Arrival Rate)**：顧客進入佇列的頻率（規律或隨機）。

- **平均服務時間 (Average Service Time)**：伺服器處理單一顧客的平均耗時。

**【3 項核心預測指標 (Slide 42~43)】**

- **排隊等待時間 (Queue Time / Wait Time)**：進入佇列到開始服務的時間。

- **平均與最大佇列長度 (Average / Maximum Queue Size)**。

- **回應時間 (Response Time)**：從踏入佇列到完成服務離開的總時間：

> **Response Time = Queue Time (Wait Time) + Service Time**

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q36"></a>
### Q36. [Ch5] 在排隊理論中，如果「平均到達率」剛好等於「平均服務率」，為什麼系統仍會時而閒置、時而大排長龍？
> 📍 **講義出處**：DS_Ch5.pdf Slide 41 (PDF P.21) [5-3 Queuing Theory: Random Arrival & Service Time]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

**【隨機到達與隨機服務變動的直覺陷阱 (Slide 41)】**

- 現實世界中的顧客到達時間與服務耗時通常是**隨機變動 (Random)**，而非像工廠輸送帶般完美等距對齊。

- 因此即使長期平均值相等，短時間內仍會出現「連續幾分鐘沒客人 → **伺服器閒置**」以及「多位客人同時連續湧入 → **瞬間累積長隊伍**」的波動現象。

- 此外，只要**到達率上升**或**平均服務時間拉長**，排隊長度與等待時間皆會單調惡化。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q37"></a>
### Q37. [Ch5] 多佇列資料分類 (Categorizing Data, Alg 5-14~5-15) 的核心特性為何？它會把同組資料排序嗎？記憶體釋放有何注意？
> 📍 **講義出處**：DS_Ch5.pdf Slide 74~80 (PDF P.37~40) [5-4 Queue Applications: Categorizing Data]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

**【核心特性：保留原始相對順序（穩定分類，非排序！）】**

- 範例建立 4 條獨立佇列（`<10`、`10~19`、`20~29`、`≥30`），透過 `if / elseif / else` 將資料 `enqueue` 進對應佇列。

- **⚠️ 考試陷阱 (Slide 75)**：它**絕不會**將同一組內的數字由小到大排序！而是利用佇列的 **FIFO** 特性，**完整保留同組資料原本在輸入序列中的先後順序**（例如輸入 `3, 6, 9, 4, 5`，印出仍為 `3, 6, 9, 4, 5`，也是 Radix Sort 的基石）。

- **記憶體釋放原則 (Slide 77)**：若分類印完程式即終止，可由 OS 回收；但若該程式是大型系統的子函式（之後仍須運行），**必須呼叫 `destroyQueue` 釋放四條佇列**以防 Memory Leak。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q38"></a>
### Q38. [Ch7] 非空樹的節點入度 (Indegree)、分支總數 E 與節點數 N 關係？以及「蘇教授講義版」節點度數 (Degree) 公式？
> 📍 **講義出處**：DS_Ch7.pdf Slide 3~6, 10 (PDF P.2~3, P.5) [7-1 Basic Tree Concepts: Degree, Indegree, Outdegree]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

**【入度與分支總數定律】**

- **根節點 (Root)**：`Indegree = 0`。

- **其餘每一個非根節點**：`Indegree = 1`（保證從根到任意節點皆存在**唯一路徑 Unique Path**）。

- **分支（邊）數公式**：因除根外每個節點各對應 1 條入邊，故任一非空樹必滿足 **`E = N - 1`**。

**【⚠️ 蘇教授講義專用度數公式 (Slide 4)】**

> **Degree(v) = Indegree(v) + Outdegree(v)**

**考場防坑**：一般多數教材只算 `Outdegree`，但蘇教授 Slide 4 明寫 `Degree = Indegree + Outdegree`！因此非根葉節點依講義 `Outdegree = 0`，但總 `Degree = 1 + 0 = 1`（作答前看清題目問的是 Degree 還是 Outdegree）。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q39"></a>
### Q39. [Ch7] 7-1 樹術語精準定義：Leaf、Internal Node (講義版)、Level (起算值) 與 Height (高度公式)？
> 📍 **講義出處**：DS_Ch7.pdf Slide 7~11 (PDF P.4~6) [7-1 Leaf, Internal Node, Level, Height]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

- **Leaf (葉節點)**：`Outdegree = 0` 的節點（沒有任何子節點）。

- **Internal Node (內部節點，Slide 7 特別定義)**：**既非根節點 (Root) 也非葉節點 (Leaf)** 的中間節點！

- **Level (層級，Slide 10)**：節點距離根節點的邊數；**根節點規定在 `Level 0`**，其子節點在 `Level 1`，以此類推。

- **Height (高度，Slide 11)**：**最深葉節點的 Level + 1**（即最長路徑的節點數）。

  - 單一節點（只有 Root）的樹：`Level = 0` → **`Height = 1`**。

  - 空樹 (Null Tree)：講義標註 `Height = -1 (0)`。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q40"></a>
### Q40. [Ch7] 樹的是非題常客：同一層級 (Level) 的節點一定是兄弟 (Siblings) 嗎？單一節點算不算合法的子樹 (Subtree)？
> 📍 **講義出處**：DS_Ch7.pdf Slide 8~14 (PDF P.4~7) [7-1 Siblings & Recursive Definition of Subtree]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

- **兄弟節點 vs. 同層級 (Slide 10)**：

  - **兄弟 (Siblings) 必須擁有相同的父節點 (Same Parent)**。

  - **結論**：兄弟節點**必然**位於同一層（Level），但位於同一層的節點**不一定**是兄弟（可能是不同父節點的堂兄弟）。

- **子樹遞迴定義 (Slide 12~14)**：

  - 一棵樹要嘛是空樹，要嘛由一個根節點與零或多棵互不相交的子樹組成。

  - **單一孤立節點（如葉節點）本身也是一棵合法的子樹**！

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q41"></a>
### Q41. [Ch7] 7-5 一般樹 (General Tree) 的三種插入規則 (FIFO / LIFO / Key-Sequenced) 與唯一允許的刪除規則？
> 📍 **講義出處**：DS_Ch7.pdf Slide 62~67 (PDF P.31~34) [7-5 General Tree Insertions & Deletion]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

**【三種插入規則（給定目標父節點，以 LCRS 結構實作，Slide 62~66）】**

- **FIFO Insertion (Slide 63)**：將新節點插在該父節點之**兄弟串列的尾端**（沿 `right` 指標走到尾端接上，維持先後順序）。

- **LIFO Insertion (Slide 64)**：直接插在**兄弟串列的最前端**，成為父節點新的第一個子節點（`newNode->right = parent->left; parent->left = newNode;`），耗時 **`O(1)`**！

- **Key-Sequenced Insertion (Slide 65~66)**：從 `parent->left` 出發，沿 `right` 指標搜尋鍵值排序位置後插入。

**【一般樹刪除安全規則 (Slide 67)】**

**只有葉節點 (Leaf Node) 可以被直接刪除**！若欲刪除仍有子節點的節點，系統應回報錯誤並要求先刪除其所有子孫節點（或採後序遞迴先清空子樹再刪）。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

## 第三優先：列舉題、結構對比、邊界細節與是非題常客
> 全方位優缺點比較、複雜度對照與選擇／是非易錯細節

<a id="q42"></a>
### Q42. [Ch3] 3-5 串列陣列 (Array of Lists) 的結構定義、與二維稀疏陣列的對應關係及 3 大應用場景？
> 📍 **講義出處**：DS_Ch3.pdf Slide 89~92 (PDF P.45~46) [3-5 Array of Lists / Figure 3-20]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

- **定義**：元素型態為「鏈結串列表頭指標」的一維陣列（`Node* listArray[MAX];`），每格指向一條獨立串列。

- **二維陣列表示法 (Slide 90)**：陣列每一格代表二維陣列的**一列 (Row)**，該串列的每個節點代表該列中的**各欄 (Column)**，極度適合列長不均或大量零元素的稀疏矩陣。

- **三大典型應用**：

  - 二維稀疏矩陣 / 變長表格（Multi-file input build）。

  - 全校各班學生名冊（陣列索引＝班級代碼）。

  - 雜湊表鏈結法（Separate Chaining）。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q43"></a>
### Q43. [Ch3] 3-6 雙向環狀鏈結串列 (Doubly Circularly Linked List) 的指標對稱性與邊界處理優勢？
> 📍 **講義出處**：DS_Ch3.pdf Slide 97 (PDF P.49) [3-6 Doubly Circularly Linked List]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

- **首尾指標對稱性**：

  - 首節點的 `prev`（backward pointer）指向**尾節點 (rear)**。

  - 尾節點的 `next`（forward pointer）指向**首節點 (head)**。

- **優勢**：整個串列形成閉合對稱雙向環，**不存在任何 `NULL` 指標**，插入與刪除操作不需針對首尾端點做特殊 `NULL` 判斷。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q44"></a>
### Q44. [Ch3] 雙向鏈結串列相較單向串列的 2 大優點與 2 大缺點？其 Head Structure 中 rear 指標的角色？
> 📍 **講義出處**：DS_Ch3.pdf Slide 95~98 (PDF P.48~49) [3-6 Doubly Linked Lists / Figure 3-22]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

- **兩大優點**：

  - 支援**雙向走訪**（向前 `next` 與向後 `prev` 皆為 `O(1)`）。

  - 已知目標節點指標 `pCur` 時，可直接透過 `pCur->prev` 在 **`O(1)`** 完成刪除，無需重頭找前驅。

- **兩大缺點**：

  - 每個節點額外多消耗 1 個指標空間（`prev`）。

  - 插入與刪除需維護多達 4 個指標，邏輯較複雜且易出錯。

- **Head Structure 中 `rear` 的角色 (Slide 96)**：Head 含 `count`, `head`, `rear`；其中 `rear` 雖非強制必備，但能大幅簡化尾端操作與反向走訪效率。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q45"></a>
### Q45. [Ch3] 3-4 Remove Node (Alg 3-14) 的執行步驟與先執行 searchList 驗證存在性的回傳值意義？
> 📍 **講義出處**：DS_Ch3.pdf Slide 75~76 (PDF P.38) [Algorithm 3-14 Remove Node]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

**【Remove Node (Alg 3-14) 流程】**

- 輸入欲刪除的目標鍵值（Target Key）。

- 呼叫 `searchList` 定位目標節點（`pLoc`）及其前驅指標（`pPre`），並驗證目標是否確實存在於串列中（Statement 2）。

- 若存在：呼叫 `deleteNode` 執行指標重接與記憶體釋放，並回傳 **`true`**。

- 若不存在：不執行刪除，直接回傳 **`false`** 通知呼叫端查無此鍵值。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q46"></a>
### Q46. [Ch4] 如何快速判斷一組出棧序列是否合法？n 個相異元素的合法出棧排列總數公式 (Catalan Number)？
> 📍 **講義出處**：DS_Ch4.pdf Slide 3~13 延伸核心考題 [4-1 Stack LIFO & Catalan Number]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

**【快速判斷違法出棧序列口訣】**

當某個元素 `x` 出棧時，**所有比 `x` 更早入棧且尚未出棧的元素，之後出棧的順序必須嚴格「由大到小遞減」**！

*例*：輸入 `1, 2, 3, 4` → `4, 3, 1, 2` **非法**（4, 3 出棧後，2 必壓在 1 上面，絕不可能先出 1 再出 2）。

**【卡特蘭數公式 (Catalan Number)】**

> **C_n = [1 / (n + 1)] × C(2n, n)**

- `n = 3`：`C_3 = (1/4) × C(6,3) = 20 / 4 = 5` 種（唯一非法為 `3, 1, 2`）。

- `n = 4`：`C_4 = (1/5) × C(8,4) = 70 / 5 = 14` 種。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q47"></a>
### Q47. [Ch4] Array Stack vs. Linked Stack 的 5 大維度全方位比較？Array Stack 的 top = -1 慣例操作？
> 📍 **講義出處**：DS_Ch4.pdf Slide 14~37, 81~84 (PDF P.7~19, P.41~42) [4-2 & 4-5 Stack Implementations]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

**【5 大維度對比】**

- **Push / Pop 時間複雜度**：兩者皆為 **`O(1)`**。

- **容量限制**：Array 有固定上限易 **Overflow**；Linked 動態配置，RAM 未耗盡不溢位。

- **空間開銷**：Array 預配置可能閒置浪費；Linked 每節點多 1 個 `next` 指標。

- **Cache 局部性**：Array 記憶體連續，**CPU Cache 命中率高**；Linked 節點分散。

- **適用場合**：最大容量已知用 Array；大小未知或變動劇烈用 Linked。

**【Array Stack 慣例 `top = -1` 操作】**

- **空**：`top == -1`；**滿**：`top == MAX - 1`；**元素個數**：`top + 1`。

- **Push**：`data[++top] = item;`；**Pop**：`item = data[top--];`。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q48"></a>
### Q48. [Ch4] 系統呼叫堆疊 (Call Stack) 中，每次呼叫函式動態配置的活動紀錄 (Activation Record / Stack Frame) 包含哪 4 項核心內容？
> 📍 **講義出處**：DS_Ch4.pdf 4-3 延伸系統觀念 [Call Stack & Activation Record]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

活動紀錄（Stack Frame）是在**程式執行時期 (Run Time)** 呼叫函式瞬間動態配置於 Stack 段（絕非編譯期預先配置），包含 4 項內容：

- **函式傳入參數 (Parameters)**。

- **區域變數 (Local Variables)**（函式返回即自動銷毀）。

- **返回位址 (Return Address)**（指示函式結束後 CPU 應跳回哪一行指令繼續執行）。

- **前一個 Frame 的基底指標 (Saved Frame Pointer)**。

⚠️ 遞迴若缺少終止條件（Base Case），會無止盡壓入 Stack Frame 導致 **Stack Overflow** 崩潰。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q49"></a>
### Q49. [Ch4] 講義列舉 Backtracking 回溯法常見於哪 3 大應用領域？次方運算子 ^ 在中序轉後序中為何具特殊性？
> 📍 **講義出處**：DS_Ch4.pdf Slide 67 (PDF P.34) [Backtracking] & Slide 54~62 [Operator Associativity]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

**【Backtracking 三大常見應用領域 (Slide 67 列舉)】**

- **Computer gaming**（電腦遊戲／棋類 AI）

- **Decision analysis**（決策分析）

- **Expert systems**（專家系統）

**【次方運算子 `^` 的特殊性】**

加減乘除皆為**左結合 (Left-to-Right)**，故當棧頂與新進入運算子優先權相等時必須 Pop；但次方 `^` 是**右結合 (Right-to-Left)**（例：`2^3^2 = 2^(3^2) = 512`），因此 `^` 的進入優先權 `ICP` 必須高於棧內優先權 `ISP`，遇到連續 `^` 時**不 Pop 直接 Push**！

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q50"></a>
### Q50. [Ch5] Stack (堆疊) 與 Queue (佇列) 在 5 大維度上的全方位差異比較？
> 📍 **講義出處**：DS_Ch5.pdf Slide 3~12 (PDF P.2~6) [5-1 Queue vs. Stack]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

- **存取準則**：Stack 為 **LIFO**（後進先出）；Queue 為 **FIFO**（先進先出）。

- **維護端點數**：Stack 僅需 1 個端點（`top`）；Queue 必須同時維護 2 個端點（`front` 與 `rear`）。

- **唯讀檢視操作**：Stack 僅 `stackTop()`；Queue 同時提供 `queueFront()` 與 `queueRear()`。

- **輸出序列唯一性**：固定輸入 `1, 2, 3`，Stack 可排出 5 種合法序列（Catalan 數）；Queue **唯一**只能輸出 `1, 2, 3`。

- **典型樹走訪應用**：Stack 用於 **DFS**（前/中/後序）；Queue 用於 **BFS**（層序走訪）。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q51"></a>
### Q51. [Ch5] 排隊理論中「單伺服器佇列 (Single-Server)」vs.「多伺服器佇列 (Multi-Server)」差異與決策評估實例？
> 📍 **講義出處**：DS_Ch5.pdf Slide 38~43 (PDF P.19~22) [5-3 Single-Server vs. Multi-Server Queues]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

- **Single-Server Queue（單伺服器佇列）**：同一時間最多只能服務 1 位顧客（例：單一結帳窗口、單核 CPU 排程）。

- **Multi-Server Queue（多伺服器佇列）**：後方有多個服務窗口可同時並行服務多位顧客（例：銀行多行員窗口、多核心 CPU）。

- **管理決策實務應用 (Slide 43)**：可用排隊模型預測改善方案效益，例如評估「若導入自動化系統讓平均服務時間縮短 15%，銀行可以精簡幾位行員而不增加顧客等待時間？」

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q52"></a>
### Q52. [Ch5] taffySimulation 單伺服器模擬維護哪 4 個資料結構？初始設 startTime = 0, svcTime = 0 的啟動巧思為何？
> 📍 **講義出處**：DS_Ch5.pdf Slide 52~56, 69 (PDF P.26~28, P.35) [Figure 5-13 Simulation Data Structures & Alg 5-11]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

**【4 個核心資料結構 (Figure 5-13, Slide 52~56)】**

- `head`：佇列頭節點（`front, rear, count`）。

- `node`：排隊顧客節點（`custNum, arriveTime, next`）。

- `custStatus`：當前櫃檯服務中顧客狀態（`custNum, arriveTime, startTime, svcTime`）。

- `simStats`：累計報表統計（`numCust, totSvcTime, totWaitTime, maxQueueSize`）。

**【初始化 `startTime = 0, svcTime = 0` 的啟動巧思 (Slide 69)】**

代入 `serverFree` 閒置判斷式 `clock > startTime + svcTime - 1`，得 `0 + 0 - 1 = -1`。模擬從 `clock = 1` 開始，`1 > -1` 立即成立，使系統不必寫額外的「第一位客人特例」就能自動判定櫃檯閒置並開始服務！

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q53"></a>
### Q53. [Ch5] taffySimulation 中 newCustomer 的顧客到達機率如何以亂數實作？模擬結束報表如何計算兩大平均時間？
> 📍 **講義出處**：DS_Ch5.pdf Slide 65~68, 73 (PDF P.33~34, P.37) [Alg 5-10 newCustomer & Alg 5-13 printStats]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

- **新客到達亂數公式 (Alg 5-10, Slide 65~67)**：產生 `(rand() % 4) + 1`（1~4 均勻亂數），若等於 `4` 代表本分鐘有新客到來 → 每分鐘有 **25%（1/4）** 機率新客入隊（平均每 4 分鐘來 1 人）。

- **模擬報表兩大平均公式 (Alg 5-13, Slide 73)**：

  - `avrgSvcTime = totSvcTime / numCust`（平均服務時間）

  - `avrgWaitTime = totWaitTime / numCust`（平均等待時間）

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q54"></a>
### Q54. [Ch7] 7-1 樹的括號標記法 (Parenthetical Listing, Alg 7-1) 的編碼與還原規則？
> 📍 **講義出處**：DS_Ch7.pdf Slide 16~17 (PDF P.8~9) [7-1 Parenthetical Listing / Algorithm 7-1]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

**【括號標記規則】**

- 寫出父節點名稱後，以一對括號 `( ... )` 包住其所有子節點（與子樹）。

- **左括號 `(`**：代表進入**下一層（子樹）**。

- **右括號 `)`**：代表結束目前子樹，**退回上一層（父層）**。

**【快速還原範例】**

`A ( B ( E F ) C G ( H ) )` → 根 `A`（L0）有 3 子 `B, C, G`（L1）；`B` 有子 `E, F`（L2）；`G` 有子 `H`（L2）。葉節點為 `E, F, C, H`，高度 ＝ `2 + 1 = 3`。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q55"></a>
### Q55. [Ch7] 二元樹 DFS 與 BFS 走訪的時間複雜度、輔助空間複雜度差異 (O(H) vs. O(W)) 與各自實務用途？
> 📍 **講義出處**：DS_Ch7.pdf Slide 28~48 (PDF P.14~24) [7-3 Binary Tree Traversals]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

設節點數為 `N`、樹高為 `H`、最大層寬為 `W`：

- **時間複雜度**：DFS（Pre/In/Post）與 BFS 皆為 **`O(N)`**（每節點恰好拜訪一次）。

- **輔助空間複雜度**：

  - **DFS (Stack)**：**`O(H)`**（平衡樹僅 `O(log N)`；最差偏斜樹 `O(N)`）。

  - **BFS (Queue)**：**`O(W)`**（滿二元樹最後一層寬度約 `N/2`，最差 `O(N)`）。

- **經典實務用途對照**：

  - Preorder：複製樹結構；Inorder：BST 排序輸出；Postorder：安全刪除/釋放整棵樹（先刪子再刪父）；BFS：逐層印出、無權重最短路徑。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q56"></a>
### Q56. [Ch7] 為什麼僅給定「前序 (Preorder) + 後序 (Postorder)」序列，無法唯一還原一棵二元樹？請舉最小反例。
> 📍 **講義出處**：DS_Ch7.pdf Slide 31~44 延伸核心定理 [7-3 Binary Tree Reconstruction]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

**【核心原因】**

前序（`NLR`）與後序（`LRN`）都能鎖定根節點 `N`，但當某節點**只有一個子節點**時，兩者都無法判斷該子節點究竟是「左子」還是「右子」（必須靠中序 `LNR` 中根節點的位置把左右子樹切開）。

**【2 節點最小反例】**

- 樹 1：根 `A`，**左子** `B` → Preorder = `AB`、Postorder = `BA`。

- 樹 2：根 `A`，**右子** `B` → Preorder = `AB`、Postorder = `BA`。

兩棵不同結構的二元樹卻擁有完全相同的前序與後序序列！

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q57"></a>
### Q57. [Ch7] 定長編碼 (ASCII / EBCDIC) 各佔幾位元、有何缺點？為何霍夫曼「前綴碼 (Prefix Code)」解碼絕無歧義？
> 📍 **講義出處**：DS_Ch7.pdf Slide 68~70 (PDF P.34~35) [7-6 Huffman Code: Fixed-Length vs. Variable-Length]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

- **定長編碼 (Fixed-Length Code, Slide 68)**：

  - **ASCII**：固定 **7 bits** / 字元；**EBCDIC**：固定 **8 bits** / 字元。

  - **缺點**：高頻字母（如 `E`）與罕見字母（如 `Z`）耗費相同位元數，浪費儲存與傳輸頻寬。

- **霍夫曼前綴碼 (Prefix Code) 無歧義原因**：所有原始字元都嚴格位於霍夫曼樹的**葉節點**上，不會出現在通往其他字元的內部路徑上，因此**任一字元的編碼絕不會是另一字元編碼的前綴 (Prefix)**，解碼時由根往下走抵達葉子即可唯一切分還原，屬於**無失真壓縮 (Lossless Compression)**。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---

<a id="q58"></a>
### Q58. [Ch7] 霍夫曼樹三大是非題必考性質：(1) 編碼字串是否唯一？(2) 最小 WPL 是否唯一？(3) 樹中會不會出現出度為 1 的節點？
> 📍 **講義出處**：DS_Ch7.pdf Slide 71~76 (PDF P.36~38) [7-6 Huffman Tree Properties]

<details>
<summary>👉 點擊展開答案與詳細解析</summary>

- **編碼字串是否唯一？** → **不必然唯一！**（因左右子樹可互換，或相同權重節點的挑選順序不同，可能產生多種不同但等價的最佳編碼）。

- **最小加權路徑長度 (WPL) 是否唯一？** → **永遠唯一！**（任何合法建構出的霍夫曼樹皆具相同的最小總編碼位元數）。

- **會不會出現出度 (Outdegree) 為 1 的節點？** → **絕不會！**（因每次合併都恰好挑 2 個節點，所有內部節點出度必為 2，所有字元節點出度為 0，故總節點數恆為 `2k - 1`）。

</details>

[🔝 回到目錄](#-目錄導覽-table-of-contents)

---
