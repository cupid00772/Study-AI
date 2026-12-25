# Chapter 6: 演算法、複雜度與計算理論 (Algorithms, Complexity & P vs NP)

> 📅 生成日期：2026-12-24
> 🎯 目標考試：116 台聯大 A4 清大資工（90–95+ 頂標｜權重 $\times 2$，1 題單選 5 分＝加權 10 分）
> 📄 核心來源檔案：
> - Notability 題庫與勘誤：[Notability_CS_Question_Bank.md](./../../Reference/Transfer/Notability_PDF_計概/Notability_CS_Question_Bank.md)（`NB-CS-243`～`NB-CS-273`、`NB-CS-CON-171, 172, 178, 181`～`197`、`NB-CS-ERR-010`～`016, 129`～`131, 137`～`141, 165, 168`）
> - 台聯大歷屆考古題：[歷屆計算機概論_OCR_cache.md](./../../Reference/Transfer/台聯大考古題/計算機概論/歷屆計算機概論_OCR_cache.md)（105–115 年 A4｜已額外核對 106 Q14、108 Q9 原始 PDF 影像與 112 Q17 視覺驗證規則）
> - 105 詳解：[105_Computer_Science_A4_804.md](./../../Test_Bank/Solutions/105_Computer_Science_A4_804.md)
> - 個人學習狀態與 115 實考診斷：[Learning_Status.md](./../../Test_Bank/Exam_paper/Transfer/計算機概論/Learning_Status.md)、[116_台聯大A4_清大資工_近六年考情評估與個人診斷報告.md](./../../Reference/Transfer/台聯大考古題/116_台聯大A4_清大資工_近六年考情評估與個人診斷報告.md)
> - 考前復盤：[CS_Review.md](./../../Review_Dashboard/CS_Review.md)
>
> ⚠️ **個人戰略警戒（半衰期：3 天｜目前狀態：🔴 優先修補）**：本章在 115 實考中 **Q19（P vs NP）致命失分**（考前 10 天標記 🟢 卻仍誤選 `NP = non-polynomial`），同時原手寫筆記存在 17 處高／中／低風險勘誤（含 `A(2,3)`/`A(3,2)` 寫反、Floyd-Warshall `k` 放最內層、Binary Search 誤用 `ln`、`NP-Complete` 誤寫「驗證久」等）。請務必先完成 [第 8 節：終極抗遺忘專章](#sec-8) 的 3 秒防爆反射訓練。

---

## 🗺️ 知識架構總覽 (Tree Diagram)

```mermaid
flowchart LR
    Root(["Chapter 6: 演算法、複雜度與計算理論"])

    Root --> Sec1["1. 演算法定義與漸近表示法 (O, Ω, Θ)"]
    Sec1 --> S1A["五大準則 (Input ≥ 0, Output ≥ 1)"]
    Sec1 --> S1B["Worst vs Average: A(n) = O(W(n))"]
    Sec1 --> S1C["巢狀迴圈時間與空間分析"]

    Root --> Sec2["2. 經典遞迴案例與追蹤"]
    Sec2 --> S2A["Fibonacci 遞迴 O(2^n) vs 迭代 O(n)"]
    Sec2 --> S2B["GCD/LCM 與 Binomial C(n,m)"]
    Sec2 --> S2C["Ackermann 必背值與 Hanoi 2^n - 1"]

    Root --> Sec3["3. 遞迴複雜度分析與主定理"]
    Sec3 --> S3A["展開法與遞迴樹 (Recursion Tree)"]
    Sec3 --> S3B["Master Theorem 三大情況與延伸 k"]
    Sec3 --> S3C["Divide & Conquer 與失效邊界"]

    Root --> Sec4["4. 搜尋演算法與比較次數"]
    Sec4 --> S4A["Linear vs Sentinel Search"]
    Sec4 --> S4B["Binary Search 前提 (已排序+隨機存取)"]
    Sec4 --> S4C["Decision Tree 高度 ceil(log2(n+1))"]

    Root --> Sec5["5. 比較型與非比較型排序全攻略"]
    Sec5 --> S5A["初等排序 (Bubble/Selection/Insertion/Shell)"]
    Sec5 --> S5B["高等排序 (Merge/Quick/Heap) 與追蹤"]
    Sec5 --> S5C["非比較排序 (Counting/Bucket/Radix) 與下界"]

    Root --> Sec6["6. 圖論演算法：MST 與最短路徑"]
    Sec6 --> S6A["DFS vs BFS 空間複雜度與限制"]
    Sec6 --> S6B["MST 雙雄 (Kruskal vs Prim)"]
    Sec6 --> S6C["SSSP/APSP (Dijkstra/Bellman-Ford/Floyd)"]

    Root --> Sec7["7. 貪婪壓縮：霍夫曼編碼"]
    Sec7 --> S7A["Prefix-Free 前綴碼與 Greedy 建樹"]
    Sec7 --> S7B["WPL (M.W.E.P.L.) 與壓縮率"]
    Sec7 --> S7C["RLE / Dictionary / Arithmetic 對比"]

    Root --> Sec8["8. 終極抗遺忘：P / NP / NPC / NP-Hard"]
    Sec8 --> S8A["NP = Nondeterministic Polynomial"]
    Sec8 --> S8B["歸約方向、NPC 與 NP-Hard 區分"]
    Sec8 --> S8C["115 Q19 急救卡與研究界已解問題"]

    Root --> Sec9["9. 計算理論：圖靈機與停機問題"]
    Sec9 --> S9A["圖靈機組成 (Tape/Head/Controller)"]
    Sec9 --> S9B["狀態轉移規則追蹤 (5-tuple)"]
    Sec9 --> S9C["Halting Problem 不可判定與對角線證法"]

    click Sec1 href "#sec-1" "👉 點擊前往 1. 演算法定義與漸近表示法"
    click Sec2 href "#sec-2" "👉 點擊前往 2. 經典遞迴案例與追蹤"
    click Sec3 href "#sec-3" "👉 點擊前往 3. 遞迴複雜度分析與主定理"
    click Sec4 href "#sec-4" "👉 點擊前往 4. 搜尋演算法與比較次數"
    click Sec5 href "#sec-5" "👉 點擊前往 5. 比較型與非比較型排序全攻略"
    click Sec6 href "#sec-6" "👉 點擊前往 6. 圖論演算法：MST 與最短路徑"
    click Sec7 href "#sec-7" "👉 點擊前往 7. 貪婪壓縮：霍夫曼編碼"
    click Sec8 href "#sec-8" "👉 點擊前往 8. 終極抗遺忘：P / NP / NPC / NP-Hard"
    click Sec9 href "#sec-9" "👉 點擊前往 9. 計算理論：圖靈機與停機問題"
```

<a id="tree-diagram"></a>

### 🎯 本章學習進度檢核 (完成後打勾，建立成就反饋)

- [ ] [1. 演算法定義與漸近表示法 (五大準則, O/Ω/Θ, 巢狀迴圈) — 106 Q14, 108 Q10, 113 Q14, 113 Q23](#sec-1)
- [ ] [2. 經典遞迴案例與追蹤 (Fib, GCD/LCM, Binomial, Ackermann, Hanoi) — 105 Q18–20, 111 Q23](#sec-2)
- [ ] [3. 遞迴複雜度分析與主定理 (展開法, Master Theorem 延伸) — 106 Q2, 108 Q17, 113 Q11, 115 Q15](#sec-3)
- [ ] [4. 搜尋演算法與比較次數 (Sentinel Search, Binary Search 決策樹) — 113 Q21, 114 Q1](#sec-4)
- [ ] [5. 比較型與非比較型排序全攻略 (追蹤辨識, Shell/Hoare/Radix) — 105 Q17, 106 Q3, 107 Q24, 108 Q28, 109 Q19, 112 Q11, 114 Q13, 115 Q10](#sec-5)
- [ ] [6. 圖論演算法：MST 與最短路徑 (DFS/BFS, Kruskal/Prim, Dijkstra/Bellman-Ford/Floyd) — 113 Q8](#sec-6)
- [ ] [7. 貪婪壓縮：霍夫曼編碼 (Prefix-Free, WPL, 壓縮方法對比) — 107 Q12, 107 Q26](#sec-7)
- [ ] [8. 🔥 終極抗遺忘專章：P、NP、NP-Complete 與 NP-Hard — 108 Q25, 113 Q13, 115 Q19](#sec-8)
- [ ] [9. 計算理論：圖靈機與停機問題 (組成, 轉移追蹤, 不可判定性) — 105 Q22, 107 Q25, 108 Q9, 112 Q17](#sec-9)

---

## 📖 知識點教材

<a id="sec-1"></a>

### 1. 演算法定義與漸近表示法 (Definition & Asymptotic Notations $O, \Omega, \Theta$)

> 📍 **對應考點**：`NB-CS-243`～`245`、`NB-CS-CON-181, 182, 195`｜**歷屆真題**：106 Q14、108 Q10、113 Q14、113 Q23

#### 📌 核心概念

**演算法（Algorithm）**是指利用**有限個明確指令**在有限步驟內解決特定問題的計算程序。依據 Knuth 與 Horowitz 的經典定義，任何合法演算法都必須滿足**五大必要條件（Five Criteria）**：

1. **輸入（Input）**：有 **0 個或多個（$\ge 0$）**外部輸入。允許無輸入（例如固定列印九九乘法表的演算法）。
2. **輸出（Output）**：至少產生 **1 個（$\ge 1$）**輸出結果。完全無輸出的程式無法觀察其工作成果，不算演算法。
3. **明確性（Definiteness）**：每一道指令都必須清晰、無歧義（Unambiguous）。如「將 $x$ 加上一個適當的數」就違反明確性。
4. **有限性（Finiteness）**：對任何合法輸入，演算法追蹤有限步驟後**必須終止（Terminate）**。注意：作業系統（OS）本身常設計為無限迴圈等待事件，嚴格來說屬於程序（Procedure / System）而非單次終止演算法。
5. **有效性（Effectiveness）**：每個指令都足夠基本（Basic），原則上可用紙筆在有限時間內逐步模擬執行完成。

為了在不依賴特定 CPU 時脈、編譯器與程式語言的前提下評估效能，我們以**漸近表示法（Asymptotic Notations）**描述執行時間或額外空間隨輸入規模 $n$ 趨近無窮大時的**成長率（Growth Rate）**：
- **Big-O（$O$）**：漸近**上界（Upper Bound）**，表示「不會比這個函數成長得更快」（$\le$）。
- **Big-Omega（$\Omega$）**：漸近**下界（Lower Bound）**，表示「至少會像這個函數一樣快地成長」（$\ge$）。
- **Big-Theta（$\Theta$）**：漸近**緊確界（Tight Bound）**，同時是上界也是下界（$=$），為描述問題或演算法複雜度最精確的分類（對應 **108 Q10**：相較於僅給出 $O(n^2)$、$P$ 或 $NP$，**$\Theta(n^2)$** 是最精確的分類）。

#### 📐 關鍵公式 / 定理

設 $f(n), g(n)$ 為定義於非負整數上的漸近非負函數：

1. **嚴格數學定義**：
   - **上界**：$f(n) = O(g(n)) \iff \exists\, c > 0,\ n_0 \ge 0$，使得 $\forall n \ge n_0,\ 0 \le f(n) \le c \cdot g(n)$。
   - **下界**：$f(n) = \Omega(g(n)) \iff \exists\, c > 0,\ n_0 \ge 0$，使得 $\forall n \ge n_0,\ 0 \le c \cdot g(n) \le f(n)$。
   - **緊確界**：$f(n) = \Theta(g(n)) \iff f(n) = O(g(n)) \text{ 且 } f(n) = \Omega(g(n))$。
2. **常見成長率遞增排序（`NB-CS-CON-195`）**：
   $$O(1) < O(\log \log n) < O(\log n) < O(\sqrt{n}) < O(n) < O(n \log n) < O(n^2) < O(n^3) < O(2^n) < O(n!) < O(n^n)$$
   - *簡化規則*：忽略低次項與常數係數（如 $\frac{1}{2}n^2 + \frac{1}{2}n = \Theta(n^2)$）；且 $\log_a n = \Theta(\log_b n)$，故漸近符號中常數對數底數可省略。
3. **最佳、平均與最差情況的關係（Best / Average / Worst Case）**：
   令 $B(n), A(n), W(n)$ 分別代表輸入規模為 $n$ 時的最佳、平均（加權期望）與最差執行時間。因為任意輸入的執行時間皆不會超過最差情況 $W(n)$，平均值必然小於等於最大值：
   $$B(n) \le A(n) \le W(n) \implies \mathbf{A(n) = O(W(n))} \quad \text{且} \quad W(n) = \Omega(A(n))$$
   > 對應 **113 Q14**：唯一恆真的選項即為 **(B) $A(n) = O(W(n))$**。
4. **常用級數公式（迴圈分析必備）**：
   - 等差級數：$\sum_{i=1}^{n} i = \frac{n(n+1)}{2} = \Theta(n^2)$；$\sum_{i=1}^{n} i^3 = \left[\frac{n(n+1)}{2}\right]^2 = \Theta(n^4)$。
   - 等比級數：$\sum_{k=0}^{\lfloor \log_2 n \rfloor} 2^k = 2^{\lfloor \log_2 n \rfloor + 1} - 1 = \Theta(n)$。
   - 調和級數（Harmonic Series）：$\sum_{i=1}^{n} \frac{1}{i} = \ln n + \gamma + o(1) = \Theta(\log n)$。

#### 💡 重要觀念提醒

| 易混淆配對 | 錯誤直覺 | 正確理解 |
| :--- | :--- | :--- |
| **Input 與 Output 個數** | 必須有輸入，可以無輸出 | **`Input ≥ 0`、`Output ≥ 1`**（`NB-CS-ERR-010`！） |
| **Big-O vs Worst-case** | $O(\cdot)$ 永遠等於 Worst-case | $O/\Omega/\Theta$ 是**數學界限工具**，Best/Avg/Worst 是**輸入分布情境**；例如 Insertion Sort 的 Best-case 也能寫成 $\Theta(n)$ 或 $O(n)$。 |
| **條件式巢狀迴圈** | 三層迴圈直接把上限相乘 | 須檢查 `if` 篩選或倍增步長！如 **106 Q14** 原始 PDF（注意 OCR 誤將 `i*i` 識為 `t*i`）：`for(i=1;i<M;i++) for(j=1;j<i*i;j++) if(j%i==0) for(k=0;k<j;k++) r++;`。固定 `i` 時僅 $i-1$ 個倍數 $j=m\cdot i$ 進入內層，故總次數 $\sum_{i=1}^{M-1} \sum_{m=1}^{i-1} mi = \sum_{i=1}^{M-1}\frac{i^2(i-1)}{2} = \Theta(M^4) = O(N^4)$，絕非 $O(N^5)$！ |
| **時間 vs 空間複雜度** | 雙層迴圈的空間也是 $O(n^2)$ | **113 Q23**：雙層迴圈只宣告常數個純量變數 `a, i, j`，時間為 $\Theta(n^2)$（不在選項中），但**空間複雜度為 $O(1)$**！ |
| **`NB-CS-243`～`245` 邊界陷阱** | `0..<=n` 與 `0..<n` 相同 | `i=0; i<n` 跑 $n$ 次；`i=0; i<=n` 跑 $n+1$ 次；若題目問「精確執行次數」差 1 就全錯。 |

> ⚠️ **原筆記勘誤引用 — `NB-CS-ERR-010`（🔴 高風險）**：`CH1 時間複雜度與遞迴 (2).pdf` p.1 將演算法條件寫成 `>= 0 個 Output / >= 1 個 Input`，**恰好寫反**！正確必為 **Input $\ge 0$、Output $\ge 1$**。記憶口訣：「**可以白手起家（0 輸入），不能交白卷（≥ 1 輸出）**」。

> 🔗 **關聯**：Chapter 4（C 指標陣列與常數空間判斷）、Chapter 5（Array vs Linked List 存取複雜度）

#### 📊 範例

**【範例 1：幾何倍增雙層迴圈的精確計數與緊確界】**
追蹤以下 C 程式片段（假設 $n = 2^k$ 為 2 的正整數次冪）：
```c
int x = 0;
for (int i = 1; i <= n; i *= 2) {
    for (int j = 1; j <= i; j++) {
        x++;
    }
}
```
1. 求 `x` 的精確最終值。
2. 求此程式片段的**緊確時間複雜度（Tight Bound, $\Theta$）**與**輔助空間複雜度（Space Complexity）**。

**逐步解析**：
1. 外層變數 `i` 的取值依序為 $1, 2, 4, 8, \dots, 2^k = n$。
2. 對每個 `i`，內層 `j` 由 $1$ 跑到 `i`，執行 `i` 次 `x++`。
3. 總次數為等比級數：
   $$x = 1 + 2 + 4 + \dots + 2^k = \sum_{t=0}^{k} 2^t = 2^{k+1} - 1 = 2n - 1$$
   （數值驗算：$n=16 \Rightarrow 31$；$n=64 \Rightarrow 127$；$n=256 \Rightarrow 511$；$n=1024 \Rightarrow 2047$。）
4. **陷阱突破**：切勿機械式將「外層 $O(\log n)$ × 內層 $O(n)$」相乘誤判為 $O(n\log n)$！因為等比級數和由最後一項主導，精確值為 $2n - 1$，故**時間複雜度為 $\Theta(n)$**。
5. 僅使用 `x, i, j` 三個純量變數，故**空間複雜度為 $O(1)$**。

<a id="q-sec-1"></a>

#### ✏️ 練習題

**Q1.** 已知某演算法在輸入規模為 $n$ 時，最佳情況 $B(n) = \Theta(n)$、最差情況 $W(n) = \Theta(n^2)$，但平均情況 $A(n)$ 尚未求出精確分布。下列敘述何者**必定正確**？ `[Medium]`
(A) $A(n) = \Theta(n^2)$
(B) $W(n) = O(A(n))$
(C) $A(n) = O(n^2)$ 且 $A(n) = \Omega(n)$
(D) 由於 $B(n) \ne W(n)$，該演算法一定不具備 $\Theta$ 標記來描述其任何單一情況
(E) 若某演算法沒有任何輸入（0 input），則它違反 Knuth 五大條件而不能稱為演算法

**Q2.** 分析下列 C 程式片段（$n \ge 2$）執行 `x++` 的**緊確時間複雜度（$\Theta$）**為何？ `[Medium]`
```c
int x = 0;
for (int i = 1; i <= n; i++) {
    for (int j = 1; j <= n; j += i) {
        x++;
    }
}
```
(A) $\Theta(n \log n)$
(B) $\Theta(n)$
(C) $\Theta(n \sqrt{n})$
(D) $\Theta(n^2)$
(E) $\Theta(n^2 \log n)$

**Q3.** 考慮以下含整除過濾的三層巢狀迴圈（$n \ge 1$），請問 `r` 的成長階數（緊確時間複雜度）與額外空間複雜度分別為何？ `[Hard]`
```c
long long r = 0;
for (int i = 1; i <= n; i++) {
    for (int j = 1; j <= n; j++) {
        if (j % i == 0) {
            for (int k = 0; k < j; k++) {
                r++;
            }
        }
    }
}
```
(A) 時間 $\Theta(n^3)$，空間 $O(1)$
(B) 時間 $\Theta(n^2)$，空間 $O(1)$
(C) 時間 $\Theta(n^2 \log n)$，空間 $O(1)$
(D) 時間 $\Theta(n^2 \log n)$，空間 $O(n)$
(E) 時間 $\Theta(n \log^2 n)$，空間 $O(1)$

👉 [查看本節練習題答案與詳細解析](#ans-sec-1)

---

<a id="sec-2"></a>

### 2. 經典遞迴案例與追蹤 (Classic Recursion: Fibonacci, GCD, Ackermann, Hanoi)

> 📍 **對應考點**：`NB-CS-249`～`256`、`NB-CS-CON-183`～`188`｜**歷屆真題**：105 Q18、105 Q19、105 Q20、111 Q23

#### 📌 核心概念

**遞迴（Recursion）**是指函式在定義中直接或間接呼叫自身，藉此將大問題縮減為同構的小問題，並透過**基底條件（Base Case）**終止。依呼叫結構分為三類：
1. **直接遞迴（Direct Recursion）**：`F()` 內部直接呼叫 `F()`。
2. **間接遞迴（Indirect Recursion）**：`F()` 呼叫 `G()`，`G()` 再呼叫 `F()`。
3. **尾端遞迴（Tail Recursion）**：遞迴呼叫位於函式的**最後一步**且回傳結果不再做額外運算（例如 `return GCD(B, A % B);`）。尾端遞迴不需保存舊層堆疊狀態，編譯器可進行尾呼最佳化（Tail Call Optimization）改寫為迴圈以達 $O(1)$ 空間。

> 記憶注意：普通遞迴相當耗費記憶體，因為先前呼叫尚未返回時，其**活化紀錄（Activation Record / Stack Frame）**仍佔據 **Call Stack**（對應 108 Q18、109 Q9）。

筆記紅筆標記必背的**七大經典遞迴案例**（`NB-CS-CON-183`）：連加、階乘、費氏數列（Fibonacci）、GCD/LCM、二項式係數、Ackermann 函式、河內塔（Tower of Hanoi）。

#### 📐 關鍵公式 / 定理

| 經典問題 | 遞迴定義 / 基底 | 數值 / 呼叫次數通式 | 時間複雜度（遞迴 vs 迭代） |
| :--- | :--- | :--- | :--- |
| **連加 `sum(n)`**（105 Q18） | $S(0)=0,\ S(n)=n+S(n-1)$ | 值 $\frac{n(n+1)}{2}$；呼叫 **$n+1$ 次**（含 $S(0)$） | 遞迴 $O(n)$ 空間 $O(n)$｜迭代 $O(n)$ 空間 $O(1)$ |
| **階乘 `fact(n)`** | $0!=1,\ n!=n\cdot (n-1)!$ | 值 $n!$；呼叫 **$n+1$ 次**（含 $0!$） | 遞迴 $O(n)$ 空間 $O(n)$｜迭代 $O(n)$ 空間 $O(1)$ |
| **費氏數列 `fib(n)`** | $F_0=0, F_1=1, F_n=F_{n-1}+F_{n-2}$ | 總呼叫數 $= \mathbf{2F_{n+1}-1}$ | **純遞迴 $O(2^n)$**（精確 $\Theta(\phi^n), \phi\approx 1.618$）｜**滾動迭代 $O(n)$ 空間 $O(1)$** |
| **GCD 與 LCM**（105 Q19, 20） | $\gcd(A,0)=A;\ \gcd(A,B)=\gcd(B, A\bmod B)$ | $\operatorname{lcm}(A,B) = \frac{A \cdot B}{\gcd(A,B)}$ | $O(\log(\min(A,B)))$（尾端遞迴） |
| **二項式係數 $\binom{n}{m}$** | $\binom{n}{0}=\binom{n}{n}=1;\ \binom{n}{m}=\binom{n-1}{m}+\binom{n-1}{m-1}$ | 總呼叫數 $= \mathbf{2\binom{n}{m}-1}$ | 純遞迴指數級（DP 填表 $O(nm)$） |
| **Ackermann $A(m,n)$**（111 Q23） | $A(0,n)=n+1$；$A(m,0)=A(m-1,1)$；$A(m,n)=A(m-1,A(m,n-1))$ | $A(1,n)=n+2$；$A(2,n)=2n+3$；$A(3,n)=2^{n+3}-3$ | **非原始遞迴（Non-primitive recursive）**，成長超越任何指數塔 |
| **河內塔 `Hanoi(n)`** | $T(1)=1,\ T(n)=2T(n-1)+1$ | 最少移動次數 $= \mathbf{2^n - 1}$ | $O(2^n)$ |

#### 💡 重要觀念提醒

1. **Ackermann 高頻必背數值表（`NB-CS-ERR-014` & `NB-CS-ERR-165` 🔴 高風險勘誤！）**

| 呼叫 | 閉合公式代入 | 正確值（Python 驗證） | 原筆記錯誤值（絕對禁止背錯！） |
| :---: | :---: | :---: | :---: |
| $A(1,2)$ | $2+2$ | **`4`** | — |
| $A(2,1)$ | $2(1)+3$ | **`5`** | — |
| $A(2,2)$ | $2(2)+3$ | **`7`**（111 Q23 正解！） | — |
| **$A(2,3)$** | **$2(3)+3$** | **`9`** | ❌ 原筆記誤寫 **`29`** |
| $A(2,4)$ | $2(4)+3$ | **`11`** | — |
| $A(3,0)$ | $2^{3}-3$ | **`5`** | — |
| $A(3,1)$ | $2^{4}-3$ | **`13`** | — |
| **$A(3,2)$** | **$2^{5}-3$** | **`29`** | ❌ 原筆記誤寫 **`9`** |
| $A(3,3)$ | $2^{6}-3$ | **`61`** | — |

   > 💡 **記憶防反口訣**：「$m$ 是火箭級數，$n$ 只是燃料」——**$m$ 越大成長越暴力**，所以 $A(3,2) = 29$ 遠大於 $A(2,3) = 9$！

2. **原筆記其他遞迴勘誤總匯（必檢！）**
   - **`NB-CS-ERR-011`（🟡 中）**：追蹤 `sum(4)` 或 `fact(4)` 時原筆記跳過 `1+F(0)` / `1*F(0)` 呼叫層。正確應完整展開至 `F(0)`，故呼叫總次數為 **$n+1 = 5$ 次**（非 $n=4$ 次）。
   - **`NB-CS-ERR-012`（🟢 低）**：費氏遞迴式應寫為 $F(n)=F(n-1)+F(n-2)$（不可漏掉 `F(...)`）；階乘函式須宣告參數 `int fact(int n)` 而非 `int main()` 內用未宣告的 `n`。
   - **`NB-CS-ERR-013`（🟡 中）**：遞迴 GCD 函式宣告名（`F`）與內部呼叫名（`GCD`）不一致，且未處理 **`B == 0`** 會引發除以零（Divide-by-zero）。實作應先判 `if (B == 0) return A; else return GCD(B, A % B);`（**105 Q20** 即採 `n == 0` 回傳 `m` 的標準寫法；**105 Q19** 則再以 `(x*y)/GCD(x,y)` 求 LCM）。
   - **`NB-CS-ERR-015`（🟡 中）**：河內塔展開第 4 行誤寫 `8T(n-2)+7`（應為 **`8T(n-3)+7`**），且基底 `T(1)=1` 時應展開 $k=n-1$ 層得 $2^{n-1}T(1)+(2^{n-1}-1)=2^n-1$，漸近記法應寫 **$O(2^n)$** 而非保留 `-1`。
3. **非遞迴 Fibonacci 邊界陷阱（`NB-CS-252`）**：迴圈 `for (int i = 2; i <= n; i++)` 若錯寫成 `i < n`，會少算一輪而回傳 $F_{n-1}$！

> 🔗 **關聯**：Chapter 4（Call Stack 與函式活化紀錄、`static` 變數在遞迴中的跨呼叫殘留 — 114 Q25）

#### 📊 範例

**【範例 2：遞迴呼叫樹計數與 Ackermann 展開】**
(1) 若純遞迴計算 `fib(5)`（$F_0=0, F_1=1$），回傳值與函式總呼叫次數各為何？
(2) 若純遞迴計算二項式係數 `C(6, 2)`，回傳值與總呼叫次數各為何？
(3) 不背公式，直接依定義展開 `A(3, 1)`。

**逐步解析**：
1. **`fib(5)`**：費氏序列為 $F_0=0, F_1=1, F_2=1, F_3=2, F_4=3, F_5=5, F_6=8$。
   - 回傳值為 $F_5 = \mathbf{5}$。
   - 總呼叫次數通式 $= 2F_{n+1} - 1 = 2F_6 - 1 = 2(8) - 1 = \mathbf{15}$ 次（驗算：`fib(5)` = 1 + `calls(4)` + `calls(3)` = $1 + 9 + 5 = 15$）。
2. **`C(6, 2)`**：
   - 回傳值 $\binom{6}{2} = \frac{6 \times 5}{2} = \mathbf{15}$。
   - 每個基底葉節點回傳 1，共有 15 個葉節點；滿二元樹（每個內部節點恰好 2 子節點）的內部節點數為葉數減 1（$15 - 1 = 14$），故總呼叫次數 $= 15 + 14 = 2\binom{6}{2} - 1 = \mathbf{29}$ 次。
3. **`A(3, 1)`**：
   - $A(3,1) = A(2, A(3,0))$
   - 先算 $A(3,0) = A(2,1) = A(1, A(2,0)) = A(1, A(1,1)) = A(1, A(0, A(1,0))) = A(1, A(0, A(0,1))) = A(1, A(0,2)) = A(1,3) = 5$
   - 代回得 $A(2, 5)$；依 $A(2,n) = 2n+3$ 得 $2(5)+3 = \mathbf{13}$（與 $2^{1+3}-3 = 13$ 一致）。

<a id="q-sec-2"></a>

#### ✏️ 練習題

**Q4.** 追蹤標準純遞迴費氏函式（$F_0=0, F_1=1$）：若主程式呼叫 `fib(6)`，下列關於「總呼叫次數（含 `fib(6)` 本身）」與「迭代版改寫」的敘述，何者正確？ `[Medium]`
(A) `fib(6)` 回傳 8，總呼叫次數為 15 次
(B) 若將迭代版迴圈條件由 `i <= n` 誤改為 `i < n`（`n = 6`），仍會正確回傳 8
(C) `fib(6)` 回傳 13，總呼叫次數為 25 次
(D) `fib(6)` 回傳 8，總呼叫次數為 25 次
(E) 純遞迴 `fib(n)` 的時間複雜度為 $O(n^2)$

**Q5.** 結合 Ackermann 函式與二項式係數遞迴定義，求 $A(3, 2) - A(2, 3) + \text{Calls}(\text{C}(5, 3))$ 的值為何？（其中 $\text{Calls}(\text{C}(5,3))$ 為純遞迴函式總呼叫次數，含最初呼叫本身） `[Hard]`
(A) 1
(B) 19
(C) 30
(D) 39
(E) 51

**Q6.** 關於河內塔（Tower of Hanoi）與歐幾里得輾轉相除法（GCD/LCM），下列敘述何者**正確**？ `[Medium]`
(A) 執行 `GCD(84, 30)` 時，遞迴版（`if (B==0) return A; else return GCD(B, A%B);`）最後回傳 `6`，且由此得 `LCM(84, 30) = 420`
(B) 8 個圓盤的標準三柱河內塔最少需移動 256 次
(C) 河內塔的標準遞迴寫法屬於尾端遞迴（Tail Recursion），故可達 $O(n)$ 時間複雜度
(D) `GCD(A, B)` 遞迴版若改寫 `if (A % B == 0) return B;` 且不檢查 `B == 0`，當 `A = 12, B = 0` 時會正常回傳 `12`
(E) 河內塔展開至 $T(1)=1$ 時，總步數為 $2^{n-1} - 1$

👉 [查看本節練習題答案與詳細解析](#ans-sec-2)

---

<a id="sec-3"></a>

### 3. 遞迴複雜度分析與主定理 (Recurrences & Master Theorem)

> 📍 **對應考點**：`NB-CS-246`～`248, 257, 258`｜**歷屆真題**：106 Q2、108 Q17、113 Q11、115 Q15

#### 📌 核心概念

**分治法（Divide and Conquer）**的核心精神是「將一個大問題拆解成數個結構相同的子問題，遞迴解決後再合併答案」（**106 Q2**：Binary Search、Merge Sort、Quick Sort 皆屬此範式）。這類演算法的執行時間通常寫為**遞迴關係式（Recurrence Relation）**：
$$T(n) = a T\!\left(\frac{n}{b}\right) + f(n)$$
其中 $a \ge 1$ 為子問題個數、$b > 1$ 為問題縮小倍率（$n/b$）、$f(n)$ 為分割（Divide）與合併（Combine）的非遞迴工作量。

求解遞迴式有三大武器：
1. **展開法 / 遞迴樹法（Iteration / Recursion Tree Method）**：適用於所有型態（含減法型如 $T(n)=T(n-1)+n$ 與主定理失效邊界）。關鍵是比較**葉節點總成本**（$n^{\log_b a}$）與**根節點成本**（$f(n)$）。
2. **主定理（Master Theorem）**：直接套用解決標準除治型遞迴。
3. **變數代換法（Substitution / Change of Variable）**：處理 $T(\sqrt{n})$ 等非線性縮小遞迴。

#### 📐 關鍵公式 / 定理

**主定理完整版（Master Theorem + Extended Case 2）**：
對於 $T(n) = a T(n/b) + f(n)$（$a \ge 1,\ b > 1$），設臨界指數函數為 $n^{\log_b a}$：

| 情況 | 條件（比較 $f(n)$ 與 $n^{\log_b a}$） | 漸近解 $T(n)$ | 直覺（誰主導成本） |
| :--- | :--- | :--- | :--- |
| **Case 1** | $f(n) = O(n^{\log_b a - \epsilon})$（存在 $\epsilon > 0$，**多項式級更小**） | $\Theta(n^{\log_b a})$ | **葉節點主導** |
| **Case 2（標準）** | $f(n) = \Theta(n^{\log_b a})$ | $\Theta(n^{\log_b a} \log n)$ | **每層均等**（$\times \log n$ 層） |
| **Case 2（延伸必背！）** | $f(n) = \Theta(n^{\log_b a} \log^k n)$，其中 $k \ge 0$ | **$\Theta(n^{\log_b a} \log^{k+1} n)$** | **每層同階但對數累加**（$\log$ 次方 $+1$！） |
| **Case 3** | $f(n) = \Omega(n^{\log_b a + \epsilon})$（存在 $\epsilon > 0$，**多項式級更大**）且滿足正則條件 $a f(n/b) \le c f(n)$（$c < 1$） | $\Theta(f(n))$ | **根節點主導** |

**四大常見台聯大真題對照**：
- **115 Q15**：外層 `for i=1..n`，內層 `j=2*j` 至 `n`（成本 $f(n) = \Theta(n\log n)$），再呼兩次 `F(n/2)` $\implies T(n) = 2T(n/2) + \Theta(n\log n)$。此時 $n^{\log_2 2} = n$，$k=1$，套用**延伸 Case 2** 得 **$\Theta(n \log^2 n)$**！
- **108 Q17**：$T(n) = T(n/2) + \Theta(n^2)$。$n^{\log_2 1} = n^0 = 1$，$f(n) = n^2$ 明顯多項式級更大（Case 3），故得 **$\Theta(n^2)$**！
- **113 Q11**：`func(n)` 呼叫兩次 `func(n-1)` $\implies T(n) = 2T(n-1) + O(1)$。**這是減法型，不可套主定理！** 展開得 $O(2^n)$！
- **`NB-CS-258`**：$T(n) = 4T(n/2) \implies T(n) = 4^{\log_2 n}T(1) = n^{\log_2 4} = \Theta(n^2)$。

#### 💡 重要觀念提醒

| 陷阱類型 | 常見錯法 | 正確做法 |
| :--- | :--- | :--- |
| **減法型誤套主定理** | 把 $T(n)=2T(n-1)+1$ 亂代 $a, b$ | 主定理僅適用 $n/b$；減法型（$n-c$）用展開法：$a \ge 2 \implies O(a^{n/c})$；$a=1$ 且 $f(n)=\Theta(n^d) \implies \Theta(n^{d+1})$（如 `NB-CS-246`: $T(n-1)+n = \Theta(n^2)$）。 |
| **非多項式間隙（Gap）** | 見 $T(n)=2T(n/2)+n/\log n$ 就套 Case 1 說 $\Theta(n)$ | $n / (n/\log n) = \log n$，**不是**多項式 $n^\epsilon$！故主定理不適用，改用遞迴樹相加調和級數得 $\Theta(n \log \log n)$！ |
| **指數化簡筆誤（`NB-CS-ERR-016` 🟡）** | 將 $4^{\log_2 n}$ 誤看成 $2^{\log_2 n} = n$ | 應先轉底數：$a^{\log_b n} = n^{\log_b a}$，故 $4^{\log_2 n} = n^{\log_2 4} = n^2$。 |
| **展開步數變數混用（`NB-CS-ERR-015` 🟡）** | 將對數遞迴展開寫成 $T(n/2^n)+n$ | 須引入**獨立步數變數 $k$** 寫為 $T(n/2^k)+k$，再令 $n/2^k = 1 \Rightarrow k = \log_2 n$。 |
| **延伸 Case 2 忘記 $+1$** | 把 $2T(n/2) + n\log n$ 錯答為 $\Theta(n\log n)$ | 必背口訣：「**同階相撞，$\log$ 次方多一階！**」 |

> 🔗 **關聯**：[第 1 節](#sec-1)（迴圈成本 $f(n)$ 推算）、[第 5 節](#sec-5)（Merge Sort $T(n)=2T(n/2)+n$、Quick Sort 平均/最差遞迴）

#### 📊 範例

**【範例 3：延伸主定理 vs 主定理失效的雙題對比】**
求解以下兩個遞迴式（假設 $T(1) = \Theta(1)$）：
- **(a)** $T(n) = 4T(n/2) + n^2 \log_2 n$
- **(b)** $T(n) = 2T(n/2) + \dfrac{n}{\log_2 n}$

**逐步解析**：
- **(a)** $a = 4,\ b = 2 \implies n^{\log_b a} = n^{\log_2 4} = n^2$。
  - $f(n) = n^2 \log_2 n = \Theta(n^2 \log^1 n)$，符合**延伸 Case 2（$k = 1$）**。
  - 直接得 $T(n) = \Theta(n^2 \log^{1+1} n) = \mathbf{\Theta(n^2 \log^2 n)}$。
  - *數值驗算（Python）*：$n=2^{10}$ 時 $\frac{T(n)}{n^2 \log_2^2 n} = 0.5600$；$n=2^{12}$ 時為 $0.5486$，穩定收斂至常數 $0.5$！
- **(b)** $a = 2,\ b = 2 \implies n^{\log_b a} = n$。
  - $f(n) = \frac{n}{\log_2 n}$ 雖小於 $n$，但比值 $\frac{n}{f(n)} = \log_2 n$ 成長慢於任何 $n^\epsilon\ (\epsilon > 0)$，因此**不滿足 Case 1，主定理失效！**
  - 改用**遞迴樹展開**（設 $n = 2^k$）：第 $j$ 層（$j=0, 1, \dots, k-1$）有 $2^j$ 個節點，每節點規模 $\frac{n}{2^j}$，成本 $\frac{n/2^j}{\log_2(n/2^j)}$。該層總成本：
    $$2^j \cdot \frac{n/2^j}{k - j} = \frac{n}{k - j}$$
  - 加總所有 $k$ 層（令 $m = k-j$）：
    $$T(n) = n \sum_{m=1}^{k} \frac{1}{m} + \Theta(n) = n \cdot \Theta(\log k) = \mathbf{\Theta(n \log \log n)}$$
  - *數值驗算（Python）*：$n=2^{12}$ 時 $\frac{T(n)}{n\log_2\log_2 n} = 1.1446$；$n=2^{16}$ 時為 $1.0952$，朝常數 $1$ 收斂！

<a id="q-sec-3"></a>

#### ✏️ 練習題

**Q7.** 下列四個遞迴關係式（皆設 $T(1)=1$）的漸近緊確解配對，何者**完全正確**？ `[Medium]`
- (i) $T(n) = 8T(n/2) + n^3 \log n$
- (ii) $T(n) = 9T(n/3) + n$
- (iii) $T(n) = 3T(n/2) + n^2$
- (iv) $T(n) = T(n-1) + n^2$

(A) (i) $\Theta(n^3 \log n)$；(ii) $\Theta(n^2)$；(iii) $\Theta(n^2)$；(iv) $\Theta(n^2)$
(B) (i) $\Theta(n^3 \log^2 n)$；(ii) $\Theta(n^2 \log n)$；(iii) $\Theta(n^2)$；(iv) $\Theta(n^3)$
(C) (i) $\Theta(n^3 \log^2 n)$；(ii) $\Theta(n^2)$；(iii) $\Theta(n^2)$；(iv) $\Theta(n^3)$
(D) (i) $\Theta(n^3 \log^2 n)$；(ii) $\Theta(n^2)$；(iii) $\Theta(n^{\log_2 3})$；(iv) $\Theta(n^3)$
(E) (i) $\Theta(n^4)$；(ii) $\Theta(n)$；(iii) $\Theta(n^2)$；(iv) $\Theta(n^3)$

**Q8.** 觀察下列演算法：
```text
procedure G(n):
    if n <= 1: return
    for i = 1 to n:
        j = 1
        while j <= n:
            perform O(1) work
            j = 3 * j
    G(n / 3)
    G(n / 3)
    G(n / 3)
```
假設 $n$ 為 3 的次冪，請問 `G(n)` 的緊確時間複雜度為何？又若把 `G(n/3)` 呼叫改為 **9 次**（迴圈不變），複雜度會變成什麼？ `[Hard]`
(A) 原版 $\Theta(n \log n)$；改版 $\Theta(n^2 \log n)$
(B) 原版 $\Theta(n \log^2 n)$；改版 $\Theta(n^2)$
(C) 原版 $\Theta(n \log^2 n)$；改版 $\Theta(n^2 \log n)$
(D) 原版 $\Theta(n \log n)$；改版 $\Theta(n^2)$
(E) 原版 $\Theta(n^2)$；改版 $\Theta(n^2 \log^2 n)$

**Q9.** 針對下列兩個非標準遞迴式（假設 $T(2)=1, T(1)=1$）：
- (I) $T_1(n) = T_1(\sqrt{n}) + 1$
- (II) $T_2(n) = 3T_2(n - 1) + 1$

請問兩者的漸近緊確解分別為何？ `[Hard]`
(A) $T_1(n) = \Theta(\log n)$；$T_2(n) = \Theta(3^n)$
(B) $T_1(n) = \Theta(1)$；$T_2(n) = \Theta(2^n)$
(C) $T_1(n) = \Theta(\sqrt{n})$；$T_2(n) = \Theta(n \cdot 3^n)$
(D) $T_1(n) = \Theta(\log \log n)$；$T_2(n) = \Theta(n^3)$
(E) $T_1(n) = \Theta(\log \log n)$；$T_2(n) = \Theta(3^n)$

👉 [查看本節練習題答案與詳細解析](#ans-sec-3)

---

<a id="sec-4"></a>

### 4. 搜尋演算法與比較次數 (Linear, Sentinel & Binary Search)

> 📍 **對應考點**：`NB-CS-259`～`261`、`NB-CS-CON-189, 190`｜**歷屆真題**：107 Q27(B)、113 Q21、114 Q1

#### 📌 核心概念

1. **線性搜尋（Linear / Sequential Search）**：不要求資料排序，由頭到尾逐一比對，時間複雜度 $O(n)$。
   - **崗哨搜尋（Sentinel Search）**：將目標鍵值 $k$ 預先置於陣列邊界哨兵位（如 `F[0] = k`，真實資料放 `F[1..n]`），從尾端 `i = n` 往回掃描。迴圈只需檢查 **`while (F[i] != k) i--;`**，每輪省去一次邊界判斷 `i >= 1`（常數加速），代價是多佔用 1 格哨兵空間，漸近複雜度仍為 $O(n)$。
2. **二分搜尋（Binary Search）**：利用每次將搜尋區間砍半的特性達成 $O(\log n)$，但有**兩大不可違反的先決條件**：
   - **資料必須已排序（Sorted）**（對應 **114 Q1**：正解 `(C) Data must be sorted`）。
   - **必須支援隨機存取（Random Access）**：因此只能用在陣列（Array / Sequential List）等結構，**不能有效率地用在 Linked List 上**（對應 107 Q27(B)）。
   - *細節*：當陣列中有重複鍵值時，標準 Binary Search **不保證**回傳第一個出現的位置（114 Q1(D) 為錯）。

#### 📐 關鍵公式 / 定理

對含 $n$ 個已排序相異元素的陣列建立 **Binary Search Decision Tree**（每次比較 `F[mid]` 分為 `<`, `=`, `>` 三向）：

1. **成功搜尋比較次數範圍**：
   - **最少**：$1$ 次（目標恰好位於根節點 `mid`）。
   - **最多（等於決策樹高度 $h$）**：
     $$h_{\max} = \mathbf{\lceil \log_2(n + 1) \rceil} = \lfloor \log_2 n \rfloor + 1$$
   - *為何是 $+1$？* 高為 $h$ 的二元樹最多容納 $2^h - 1$ 個節點；故 $2^h - 1 \ge n \iff 2^h \ge n + 1 \iff h \ge \log_2(n+1)$，取上高斯即得 $\lceil \log_2(n+1) \rceil$！
   - **113 Q21 驗證**：$n = 20$ 時，$h_{\max} = \lceil \log_2(21) \rceil = \lceil 4.39 \rceil = \mathbf{5}$。所以可能比較次數為 $1 \sim 5$ 次（選項 `5` 唯一合法，`6,7,8,9` 皆不可能）。
2. **失敗搜尋（Unsuccessful Search）比較次數**：落在樹的外部節點層，為 $\lfloor \log_2 n \rfloor$ 或 $\lfloor \log_2 n \rfloor + 1$（約 $\log_2 n$ 次）。
3. **平均成功搜尋比較次數**：內部路徑長度平均值約為 $\log_2 n - 1$（漸近 $\Theta(\log n)$）。

#### 💡 重要觀念提醒

| $n$（元素數） | 正確 $\lceil \log_2(n+1) \rceil$ | 錯誤 $\lceil \ln(n+1) \rceil$（`NB-CS-ERR-138` 陷阱！） | 是否會答錯？ |
| :---: | :---: | :---: | :---: |
| 7 | $\lceil \log_2 8 \rceil = \mathbf{3}$ | $\lceil \ln 8 \rceil = \lceil 2.08 \rceil = 3$ | 湊巧相同（極易沒發現錯！） |
| **8** | $\lceil \log_2 9 \rceil = \mathbf{4}$ | $\lceil \ln 9 \rceil = \lceil 2.20 \rceil = \mathbf{3}$ | **💥 必錯** |
| **15** | $\lceil \log_2 16 \rceil = \mathbf{4}$ | $\lceil \ln 16 \rceil = \lceil 2.77 \rceil = \mathbf{3}$ | **💥 必錯** |
| **16** | $\lceil \log_2 17 \rceil = \mathbf{5}$ | $\lceil \ln 17 \rceil = \lceil 2.83 \rceil = \mathbf{3}$ | **💥 差 2 次** |
| **20**（113 Q21） | $\lceil \log_2 21 \rceil = \mathbf{5}$ | $\lceil \ln 21 \rceil = \lceil 3.04 \rceil = \mathbf{4}$ | **💥 必錯** |
| **32** | $\lceil \log_2 33 \rceil = \mathbf{6}$ | $\lceil \ln 33 \rceil = \lceil 3.50 \rceil = \mathbf{4}$ | **💥 差 2 次** |

> ⚠️ **原筆記勘誤引用（高風險！）**：
> - **`NB-CS-ERR-137`（🔴 高）**：原筆記 `CH7` p.1 將 Non-Sentinel 寫成 `void` 卻 `return k;`（應回傳 `int` 索引 `i`，找不到回傳 `-1`）；p.2 將 Sentinel 寫成 `while (i < n) { if (F[i] != k) i = i - 1; }`，找到 `k` 時 `i < n` 仍成立而造成**無窮迴圈**！正確寫法必為：
>   ```c
>   int sentinelSearch(int F[], int n, int k) { // 資料放 F[1..n], F[0] 保留作哨兵
>       F[0] = k;
>       int i = n;
>       while (F[i] != k) i--;
>       return i; // 回傳 0 代表「未找到」；1..n 代表索引
>   }
>   ```
> - **`NB-CS-ERR-138`（🔴 高）**：原筆記計算 `log(7+1)` 時旁註 `e ≈ 2.71` 算出 `2...`，**誤將以 2 為底的對數 $\log_2$ 算成自然對數 $\ln$**！決策樹是**二元**分支，底數必為 **2**！

> 🔗 **關聯**：Chapter 5（Array vs Linked List 隨機存取特性）

#### 📊 範例

**【範例 4：$n = 15$ 與 $n = 16$ 的決策樹臨界點與搜尋追蹤】**
已知兩個已排序陣列：`A` 含 15 個元素（滿二元樹規模）、`B` 含 16 個元素（`B = [2, 4, 6, ..., 32]`，索引 `0..15`），Binary Search 固定取 `mid = floor((l + r) / 2)`。
1. 分別求 `A`、`B` 的最大比較次數。
2. 在 `B` 中搜尋不存在的目標值 `k = 33`，逐步寫出 `l, r, mid, B[mid]` 與總比較次數。

**逐步解析**：
1. - `A`（$n=15$）：$\lceil \log_2(15+1) \rceil = \lceil \log_2 16 \rceil = \mathbf{4}$ 次（滿 4 層二元樹共 $2^4 - 1 = 15$ 個節點）。
   - `B`（$n=16$）：$\lceil \log_2(16+1) \rceil = \lceil \log_2 17 \rceil = \mathbf{5}$ 次（第 16 個節點被擠到第 5 層！）。
   - *警覺*：若誤用 $\ln$ 會錯算 `ceil(ln(17)) = 3`，完全低估了 2 次！
2. 在 `B` 搜尋 `k = 33`（`B[i] = 2*(i+1)`）：
   - 第 1 次：`l=0, r=15, mid=7, B[7]=16 < 33` $\to$ `l=8`
   - 第 2 次：`l=8, r=15, mid=11, B[11]=24 < 33` $\to$ `l=12`
   - 第 3 次：`l=12, r=15, mid=13, B[13]=28 < 33` $\to$ `l=14`
   - 第 4 次：`l=14, r=15, mid=14, B[14]=30 < 33` $\to$ `l=15`
   - 第 5 次：`l=15, r=15, mid=15, B[15]=32 < 33` $\to$ `l=16 > r` 結束！
   - 共比較 **5 次**（達到樹高上限 5）。

<a id="q-sec-4"></a>

#### ✏️ 練習題

**Q10.** 在一個已排序、含 **32 個相異元素** 的陣列中執行標準 Binary Search。下列關於比較次數的敘述，何者**正確**？ `[Medium]`
(A) 最差情況下最多比較 4 次（因為 $\lceil \ln 33 \rceil = 4$）
(B) 最差情況下最多比較 5 次（因為 $\log_2 32 = 5$）
(C) 最差情況下最多比較 6 次；而若元素數降為 31 個，最多只需比較 5 次
(D) 若目標鍵值重複出現多次，標準 Binary Search 保證回傳最左側的索引
(E) 只要資料先排序好，將陣列改為單向 Linked List 仍能維持 $O(\log n)$ 時間複雜度

**Q11.** 檢視以下同學撰寫的 Sentinel Search（資料存於 `F[1..n]`，`F[0]` 保留作哨兵）與陳述，請問下列哪一項診斷**完全正確**？ `[Hard]`
```c
int search(int F[], int n, int k) {
    F[0] = k;
    int i = n;
    while (i >= 0) {
        if (F[i] != k) i = i - 1;
    }
    return i;
}
```
(A) 此程式能正確在 $O(n)$ 時間回傳找到的索引或 0，且比 Non-Sentinel 少一次邊界檢查
(B) 若將哨兵 `F[0]` 改成放 `INT_MAX` 並保留 `while (F[i] != k) i--;`，當搜尋小於 `INT_MAX` 的不存在鍵值時仍會正確停在索引 `0`
(C) Sentinel Search 的漸近時間複雜度優於 Non-Sentinel Search，為 $O(\log n)$
(D) 此程式在目標存在於 `F[1..n]` 或不存在時皆會陷入無窮迴圈；修正方式是改為 `while (F[i] != k) i--;` 並回傳 `i`
(E) 若陣列長度僅 100 且目標不存在，Sentinel Search 所需額外空間複雜度為 $O(n)$

👉 [查看本節練習題答案與詳細解析](#ans-sec-4)

---

<a id="sec-5"></a>

### 5. 比較型與非比較型排序全攻略 (Sorting Algorithms & Trace)

> 📍 **對應考點**：`NB-CS-262`～`273`、`NB-CS-CON-191`～`195`｜**歷屆真題**：105 Q17、106 Q3、107 Q24、108 Q28、109 Q19、112 Q11、114 Q13、115 Q10

#### 📌 核心概念

排序演算法分為兩大家族：
1. **比較型排序（Comparison-based Sorting）**：僅透過兩兩元素比較（`a < b?`）決定順序。任何比較型排序都可對應到一棵具 $n!$ 個葉節點的決策樹，因此**最差／平均比較次數的理論下界為 $\Omega(n \log n)$**（即 $\lceil \log_2(n!) \rceil$）。
2. **非比較型排序（Non-comparison Sorting）**：不靠兩兩比較，而是利用鍵值本身的整數範圍或數位結構（Digit / Bucket）直接定位，在條件受限時（如值域 $k$ 或位數 $d$ 為常數）可突破 $\Omega(n\log n)$ 下界達線性時間 $O(n)$。

#### 📐 關鍵公式 / 定理

**八大＋三大排序全景對照表（台聯大每年必考！）**：

| 演算法 | Best | Average | Worst | Extra Space | Stable? | 核心特性與台聯大考點 |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Bubble Sort**（含早停 `flag`） | **$O(n)$** | $O(n^2)$ | $O(n^2)$ | $O(1)$ | ✅ Stable | 相鄰兩兩交換（105 Q17, 107 Q24, 109 Q19, 112 Q11）；無 `flag` 時 Best 亦為 $O(n^2)$ |
| **Selection Sort** | $O(n^2)$ | $O(n^2)$ | $O(n^2)$ | $O(1)$ | ❌ Unstable | 固定比較 $\frac{n(n-1)}{2}$ 次，但**交換次數最少 $O(n)$**（107 Q24） |
| **Insertion Sort** | **$O(n)$** | $O(n^2)$ | $O(n^2)$ | $O(1)$ | ✅ Stable | **幾乎已排序資料近乎 $O(n)$！（115 Q10 正解！）** |
| **Shell Sort** | 視 Gap | 視 Gap（約 $O(n^{1.3})$） | $O(n^2)$（標準 2 的冪次 Gap） | $O(1)$ | ❌ Unstable | 分組做 Insertion Sort，最後 `gap=1` 收尾；**欄優先讀回！（`ERR-141`）** |
| **Merge Sort** | **$O(n\log n)$** | **$O(n\log n)$** | **$O(n\log n)$** | **$O(n)$** | ✅ Stable | **外部排序（External Sort）主力**（106 Q3, 108 Q28）；每次拆分兩半各自排好再合併 |
| **Quick Sort** | $O(n\log n)$ | $O(n\log n)$ | **$O(n^2)$** | $O(\log n)$（Worst $O(n)$） | ❌ Unstable | Divide & Conquer（112 Q11）；**取首元素為 pivot 時正序與逆序皆退化 $O(n^2)$！（`ERR-140`）**；114 Q13 doubling test |
| **Heap Sort** | **$O(n\log n)$** | **$O(n\log n)$** | **$O(n\log n)$** | **$O(1)$** | ❌ Unstable | **原地且最差 $O(n\log n)$**（108 Q28）；Bottom-up 建堆 $O(n)$、逐筆 Insert 建堆 $O(n\log n)$ |
| **Counting Sort** | $O(n+k)$ | $O(n+k)$ | $O(n+k)$ | $O(n+k)$ | ✅ Stable | 值域 $k$ 過大／無界時不可行（對應 **115 Q10(E)** 陷阱） |
| **Bucket Sort** | $O(n+k)$ | $O(n+k)$ | $O(n^2)$ | $O(n+k)$ | ✅（視桶內排序） | 假設資料均勻分布 |
| **Radix Sort** | $O(d(n+r))$ | $O(d(n+r))$ | $O(d(n+r))$ | $O(n+r)$ | ✅ Stable | $d$ 為位數、$r$ 為基底；**LSD 必由右至左且桶內須 FIFO 穩定（`ERR-140`）** |

**關鍵數學推導**：
1. **比較型排序資訊論下界**：$\log_2(n!) = \Theta(n \log n)$（Stirling 近似：$\log_2(n!) \approx n \log_2 n - 1.44 n$）。例：$n=5$ 最少需 $\lceil \log_2(5!) \rceil = \lceil \log_2 120 \rceil = \mathbf{7}$ 次比較。
2. **Doubling Test 倍率公式（114 Q13 關鍵！）**：若 $T(n) = c \cdot n \log_2 n$，則資料量加倍 $n \to 2n$ 時：
   $$\frac{T(2n)}{T(n)} = \frac{2n(\log_2 n + 1)}{n \log_2 n} = 2 + \frac{2}{\log_2 n}$$
   代入 $n = 2\text{M} \approx 2^{21}$ 得倍率 $2 + \frac{2}{21} \approx \mathbf{2.095}$ 倍！在大尺度實測中幾乎等同「兩倍（doubles）」，與 QuickSort 平均 **$O(n\log n)$** 完全吻合（勿誤選 $O(n)$！）。

#### 💡 重要觀念提醒

1. **原筆記四大排序勘誤（必防！）**
   - **`NB-CS-ERR-139`（🔴 高 — Hoare Quick Sort 四處致命錯誤）**：原筆記 `CH7` p.8 標註「必背」的程式碼有以下 4 處 Bug，請換記正確版本：
     1. 初始 `j = r + 1`（原寫 `j = r` 會漏檢 `list[r]`）。
     2. 未交會交換條件應為 **`if (i < j)`**（原寫 `i > j`）。
     3. **`do { ... } while (i < j);`** 結尾必有分號，後續 `swap(list[l], list[j])` 與遞迴在迴圈**外**。
     4. 遞迴參數只有 3 個 **`qsort(list, l, j - 1)`** 與 **`qsort(list, j + 1, r)`**（原誤多傳 `n`）。
     ```c
     void qsort_hoare(int list[], int l, int r) {
         if (l < r) {
             int i = l, j = r + 1, pivot = list[l];
             do {
                 do { i++; } while (i <= r && list[i] < pivot);
                 do { j--; } while (j >= l && list[j] > pivot);
                 if (i < j) swap(&list[i], &list[j]);
             } while (i < j);
             swap(&list[l], &list[j]); // pivot 與較小指標 j 交換！
             qsort_hoare(list, l, j - 1);
             qsort_hoare(list, j + 1, r);
         }
     }
     ```
   - **`NB-CS-ERR-140`（🟡 中）**：
     - (1) 首元素為 pivot 時，**正序（已排好）與逆序（反排）皆為 Quick Sort 最差情況 $O(n^2)$**（原總表誤寫「正 $O(n\log n)$」）。
     - (2) 對 `371` 做 **LSD Radix Sort（Least Significant Digit）** 必須**由最右（個位數）往左**：**`1 → 7 → 3`**（原筆記誤寫 `3 → 7 → 1`）。
   - **`NB-CS-ERR-141`（🟡 中 — Shell Sort 表格讀回方向）**：若將相距 `Gap` 的元素填成一列並各自排好，放回一維陣列時**必須依「欄優先（Column-by-column）」讀回**！以 `NB-CS-273` `[8,5,2,7,1,3,4]`（`Gap=3`）為例：
     - 分組：`(8,7,4)→(4,7,8)`、`(5,1)→(1,5)`、`(2,3)→(2,3)`
     - ✅ 欄優先讀回：`[4, 1, 2, 7, 5, 3, 8]`
     - ❌ 原筆記列優先錯讀：`[4, 7, 8, 1, 5, 2, 3]`
2. **109 Q19 經典辨識陷阱（已用 Python 驗證！）**：
   - 初始：`[26, 24, 3, 17, 25, 24, 13, 60, 47, 1]`
   - 4 回合後：`[1, 3, 13, 17, 26, 24, 24, 25, 47, 60]`
   - 許多考生見前 4 格是 `1, 3, 13, 17` 就秒選 Selection Sort — **錯！** Python 實測 Selection Sort 4 回合後為 `[1, 3, 13, 17, 25, 24, 24, 60, 47, 26]`；真正完全吻合的是由右往左把最小值冒到最左的 **Bubble Sort**！
3. **112 Q11 錯誤敘述辨識**：Merge Sort 必須先將資料分割並排序為「兩個**已排序（sorted）**子序列」再合併，選項 (B) 說「直接將**任意** 2 個陣列合併」是錯的！
4. **穩定性速記口訣**：初等三雄中 **Insertion、Bubble 穩定**，Selection 不穩定；高等三雄中 **Merge 穩定**，Quick、Heap 不穩定（`NB-CS-271` 說明長距離與 Last Node 交換破壞穩定性）。

> 🔗 **關聯**：Chapter 5（Complete Binary Tree / Max Heap 插入刪除操作：`NB-CS-267`～`270`）

#### 📊 範例

**【範例 5：Shell Sort、Hoare Partition 與 LSD Radix Sort 全實戰追蹤】**
1. 對 `[42, 18, 55, 11, 29, 8, 37]` 執行 Shell Sort（Gap 序列 `3 → 2 → 1`），寫出各 Gap 後陣列狀態。
2. 對 `[31, 12, 48, 7, 52, 25, 19]` 執行修正版 Hoare Quick Sort 第 1 次 partition（`pivot = 31`）。
3. 對 `[170, 45, 75, 90, 802, 24, 2, 66]` 執行 LSD Radix Sort（基底 $r=10$），寫出三回合結果。

**逐步解析（已由 Python 驗證）**：
1. **Shell Sort**：
   - `Gap = 3`：三組為 `(idx 0,3,6): (42,11,37) → (11,37,42)`、`(idx 1,4): (18,29) → (18,29)`、`(idx 2,5): (55,8) → (8,55)`。依**欄優先**放回得 **`[11, 18, 8, 37, 29, 55, 42]`**（若誤用列優先會得 `[11, 37, 42, 18, 29, 8, 55]`）。
   - `Gap = 2`：兩組為 `(idx 0,2,4,6): (11,8,29,42) → (8,11,29,42)`、`(idx 1,3,5): (18,37,55) → (18,37,55)`。放回得 **`[8, 18, 11, 37, 29, 55, 42]`**。
   - `Gap = 1`（Insertion Sort 收尾）：**`[8, 11, 18, 29, 37, 42, 55]`**。
2. **Hoare Partition（`pivot = 31`, `i=0, j=7`）**：
   - `i` 停在 `idx=2 (48 ≥ 31)`，`j` 停在 `idx=6 (19 ≤ 31)`；`i < j` 交換得 `[31, 12, 19, 7, 52, 25, 48]`。
   - `i` 停在 `idx=4 (52 ≥ 31)`，`j` 停在 `idx=5 (25 ≤ 31)`；`i < j` 交換得 `[31, 12, 19, 7, 25, 52, 48]`。
   - `i` 前進停在 `idx=5 (52)`，`j` 退至 `idx=4 (25)`；此時 `i > j` 跳出迴圈，將 `pivot` 與 `list[j=4]` 交換，最終得 **`[25, 12, 19, 7, 31, 52, 48]`**（`31` 歸位於索引 `4`）。
3. **LSD Radix Sort（`r = 10`）**：
   - Round 1（個位數 $10^0$）：`[170, 90, 802, 2, 24, 45, 75, 66]`
   - Round 2（十位數 $10^1$，`2` 補零視作 `002`）：`[802, 2, 24, 45, 66, 170, 75, 90]`
   - Round 3（百位數 $10^2$）：`[2, 24, 45, 66, 75, 90, 170, 802]`

<a id="q-sec-5"></a>

#### ✏️ 練習題

**Q12.** 已知初始陣列 `[34, 18, 45, 9, 27, 31, 52, 6, 40]`，經過某排序演算法 **3 個完整回合（Pass / Iteration）** 後變成 `[6, 9, 18, 34, 27, 45, 31, 40, 52]`。請問最可能是哪一種排序演算法？ `[Medium]`
(A) Bubble Sort（由右向左相鄰比較，將最小值逐回合冒泡至左側）
(B) Insertion Sort（由左向右插入）
(C) Selection Sort（每回合挑最小值移至左側）
(D) Bubble Sort（由左向右相鄰比較，將最大值逐回合冒泡至右側）
(E) Merge Sort（Bottom-up 兩兩合併）

**Q13.** 下列關於 Shell Sort 與 Hoare Quick Sort 的敘述，何者**正確**？ `[Hard]`
(A) 對 `[19, 12, 7, 25, 4, 15, 9, 2]` 執行 Shell Sort（`Gap = 3`）後，結果為 `[9, 19, 25, 2, 4, 15, 7, 12]`
(B) `do { ... } while (i < j)` 中若要交換 `i, j` 兩元素，判斷條件應為 `if (i > j)`
(C) 以最左元素作為 pivot 的經典 Hoare Quick Sort，在輸入為「已由小到大正序排列」時時間複雜度為 $O(n\log n)$，僅在逆序時退化為 $O(n^2)$
(D) Hoare Quick Sort 指標交會跳出迴圈後，應將 pivot 與較大指標 `i` 位置的元素交換
(E) 對 `[19, 12, 7, 25, 4, 15, 9, 2]` 執行 Shell Sort（`Gap = 3`）後，結果為 `[9, 2, 7, 19, 4, 15, 25, 12]`

**Q14.** 關於排序演算法下界與非比較型排序的評估，下列敘述何者**錯誤**？ `[Hard]`
(A) 任何僅靠元素兩兩比較的排序演算法，對 $n = 5$ 個相異元素在最差情況下至少需要 7 次比較
(B) 若資料量從 $2\text{M}$ 增加至 $4\text{M}$ 時實測執行時間變為約 $2.095$ 倍，此行為與平均 $O(n\log n)$ 的 Quick Sort 一致
(C) Merge Sort 與 Heap Sort 的最差時間複雜度皆為 $O(n \log n)$，但只有 Merge Sort 屬於穩定排序
(D) 執行 LSD Radix Sort 時，若每個桶子（Bucket）未維持 FIFO 穩定順序，最終排序結果將可能錯誤
(E) 若輸入為任意無界限（Unbounded range）的整數資料且已幾乎排序好，應優先選擇 Counting Sort 而非 Insertion Sort

👉 [查看本節練習題答案與詳細解析](#ans-sec-5)

---

<a id="sec-6"></a>

### 6. 圖論演算法：MST 與最短路徑 (Graph Algorithms & DP/Greedy)

> 📍 **對應考點**：`NB-CS-CON-171, 172, 197`、`CS_Review.md`｜**歷屆真題**：113 Q8

#### 📌 核心概念

圖論搜尋與最佳化是台聯大極高頻的觀念比較區（尤其愛考「**設計典範、負權重邊限制、資料結構複雜度、空間大小**」）：

1. **DFS（深度優先）vs BFS（廣度優先）**：
   - DFS 使用 **Stack（或遞迴 Call Stack）**，BFS 使用 **Queue**。
   - **空間複雜度對比（113 Q8 正解 `(A) Depth-First search`！）**：在樹狀或分支因子為 $b$、目標深度為 $d$ 的搜尋空間中，**DFS 僅需保存單一路徑 $O(b \cdot d)$（樹高 $O(h)$）**；**BFS 必須保存整個邊界層（Frontier）$O(b^d)$**，故一般而言 **DFS 較省記憶體**！
   - **限制警示**：BFS 只能保證在**無權重圖（Unweighted Graph）**中找到最少邊數的最短路徑與 Spanning Tree，**無法處理加權圖的最小生成樹（MST）或加權最短路徑！**
2. **貪婪法（Greedy）vs 動態規劃（Dynamic Programming, DP）**：
   - **Greedy**：每一步做當下看似最優的選擇且**不回溯**（須具 *Greedy Choice Property* + *Optimal Substructure*）。如 Kruskal、Prim、Dijkstra、Huffman。
   - **DP**：存在**最佳子結構（Optimal Substructure）**與**重疊子問題（Overlapping Subproblems）**，以表格記憶避免重複計算。如 Bellman-Ford、Floyd-Warshall、LCS（Longest Common Subsequence）。

#### 📐 關鍵公式 / 定理

**五大經典圖論演算法全景比較表**：

| 演算法 | 解決問題 | 設計典範 | 可處理負權邊？ | 負環偵測？ | 時間複雜度 | 適用圖形 |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **Kruskal** | **MST**（最小生成樹） | Greedy | ✅（無向圖 MST 可） | — | $O(E \log E)$（排序邊 + Union-Find） | **稀疏圖（Sparse）** |
| **Prim** | **MST**（最小生成樹） | Greedy | ✅（無向圖 MST 可） | — | 陣列 $O(V^2)$｜二元堆積 $O((V+E)\log V)$ | **稠密圖（Dense）** |
| **Dijkstra** | **SSSP**（單源最短路徑） | Greedy | **❌ 嚴禁負邊！** | ❌ | 陣列 $O(V^2)$｜二元堆積 **$O((V+E)\log V)$**｜費氏堆積 $O(V\log V + E)$ | 非負權重圖 |
| **Bellman-Ford** | **SSSP**（單源最短路徑） | DP | **✅ 可！** | **✅ 第 $V$ 輪檢查** | **$O(V \cdot E)$** | 含負邊或需偵測負環 |
| **Floyd-Warshall** | **APSP**（全點對最短路徑） | DP | **✅ 可！**（無負環） | ✅ 查對角線 $D[i][i]<0$ | **$O(V^3)$**（空間 $O(V^2)$） | 小型／稠密全點對 |

**核心鬆弛與狀態轉移式**：
- **Bellman-Ford Relaxation**：重複 $V-1$ 輪，每輪掃描所有邊 $(u, v, w)$：若 $d[u] + w < d[v]$，則更新 $d[v] \leftarrow d[u] + w$。**第 $V$ 輪若仍有任何邊可更新，代表存在可達的負權迴圈（Negative-weight Cycle）！**
- **Floyd-Warshall 轉移式（`k` 必為最外層迴圈！）**：
  ```c
  for (int k = 0; k < V; k++)          // ✅ 中介點 k 必須在最外層！
      for (int i = 0; i < V; i++)
          for (int j = 0; j < V; j++)
              D[i][j] = min(D[i][j], D[i][k] + D[k][j]);
  ```

#### 💡 重要觀念提醒

> ⚠️ **原筆記三大圖論高風險勘誤（全 🔴 等級！）**：
> 1. **`NB-CS-ERR-129`（🔴 高）**：原筆記 `CH6` p.6 旁註「BFS 也能解 MST」。**完全錯誤！** BFS 僅能求**無權重圖**的 Spanning Tree，對加權圖 MST 必須使用 Kruskal 或 Prim。
> 2. **`NB-CS-ERR-130`（🔴 高）**：(1) 原筆記將 Dijkstra 複雜度誤寫為 `O(n(m+log n))`，正確應為 **$O(V^2)$**（陣列）或 **$O((V+E)\log V)$**（Binary Heap）；(2) 鬆弛（Relaxation）是比較 `d[u] + w < d[v]`，**絕不可用減法**（原筆記算出 `1500 - 250 = 1250` 致全表連鎖錯，正確最終為 `V4=1500, V3=2700, V2=3500`）；(3) Prim 例 1 第 7 步應選 `BD(18)` 而非 `DE(18)`。
> 3. **`NB-CS-ERR-131`（🔴 高）**：原筆記 `CH6` p.9 將 Floyd-Warshall 寫成 `for(i) { for(j) { for(k) ... } }`。將中介點 **`k` 放最內層會漏掉多跳最短路徑的鬆弛更新**！（見 [範例 6](#sec-6) 與 Q17 具體反例）。

- **補充細節**：一般圖論上若圖是一條深達 $V$ 的長鏈、且目標就在起點旁 depth=1，DFS 遞迴可能比 BFS 耗更多堆疊空間；但在搜尋樹/分支圖比較（台聯大 113 Q8 語境）標準答案必選 **DFS 空間較小**。
- **Kruskal vs Prim 辨環差異（`NB-CS-CON-171`）**：Kruskal 挑邊可能造成跨連通分量成環，故需 **Union-Find（Disjoint Set）** 驗環；Prim 從單一成長樹向外拉連接「未訪頂點」的最短邊，天然不會成環！

> 🔗 **關聯**：Chapter 5（Graph 結構、Adjacency Matrix vs List、Union-Find、Priority Queue/Heap）

#### 📊 範例

**【範例 6：負權邊如何擊潰 Dijkstra？Bellman-Ford 四輪追蹤與負環偵測】**
考慮 5 個頂點（`0:S, 1:A, 2:B, 3:C, 4:D`）的有向圖，邊集依序如下（**刻意採用反序以呈現多輪鬆弛**）：
`(C,D,1), (B,C,3), (A,B,-5), (A,D,2), (S,C,10), (S,B,2), (S,A,4)`。
1. 說明標準貪婪 Dijkstra（彈出即鎖定 `visited`）從 `S` 出發會算出什麼錯誤距離？
2. 執行 Bellman-Ford 演算法（共 $V-1=4$ 輪），逐輪寫出 `dist[S,A,B,C,D]`。

**逐步解析（已由 Python 驗證）**：
1. **Dijkstra 失敗追蹤**：
   - 初始 `d = [0, ∞, ∞, ∞, ∞]`。彈出 `S(0)`，鬆弛得 `A=4, B=2, C=10`。
   - 貪婪彈出最小 **`B(2)` 並鎖定（Finalized）**，鬆弛 `B→C` 得 `C=5`。
   - 彈出 `A(4)` 並鎖定：看到負邊 `A→B(-5)` 可得 `4+(-5)=-1 < 2`，但因 **`B` 已被鎖定跳過不更新！** 僅更新 `A→D` 得 `D=6`。
   - 最終 Dijkstra 誤報：`[0, 4, 2, 5, 6]`（**B, C, D 全部算錯！**）。
2. **Bellman-Ford 逐輪追蹤（依上述邊序掃描）**：
   - 初始：`[0, ∞, ∞, ∞, ∞]`
   - **Round 1**：僅 `(S,C,10), (S,B,2), (S,A,4)` 可更新 $\to$ **`[0, 4, 2, 10, ∞]`**
   - **Round 2**：`(C,D,1)→D=11`, `(B,C,3)→C=5`, `(A,B,-5)→B=-1`, `(A,D,2)→D=6` $\to$ **`[0, 4, -1, 5, 6]`**
   - **Round 3**：`(B,C,3)→C=2` $\to$ **`[0, 4, -1, 2, 6]`**
   - **Round 4**：`(C,D,1)→D=3` $\to$ **`[0, 4, -1, 2, 3]`**（正解！第 5 輪檢查無任何邊可更新，無負環。）

<a id="q-sec-6"></a>

#### ✏️ 練習題

**Q15.** 下列關於圖論走訪與最小生成樹（MST）的敘述，何者**正確**？ `[Medium]`
(A) 在分支因子為 $b$、目標深度為 $d$ 的搜尋樹中，BFS 的記憶體需求通常顯著小於 DFS
(B) 對任何正權重連通無向圖，直接執行 BFS 並依探索樹選取邊，即可保證得到最小生成樹（MST）
(C) Prim 演算法在每次加入最短邊時，也必須使用 Union-Find 來防止形成迴圈（Cycle）
(D) 若圖非常稠密（$|E| = \Theta(|V|^2)$），採用相鄰矩陣搭配陣列實作的 Prim 演算法（$O(V^2)$）通常比 Kruskal（$O(E\log E)$）更合適
(E) Kruskal 演算法屬於動態規劃（DP），因為它必須記錄所有子集的最佳生成樹

**Q16.** 給定 4 個頂點（`S, A, B, C`）的有向圖與邊權重：`S→A (3)`、`S→B (1)`、`A→B (-4)`、`B→C (2)`、`A→C (5)`。請問標準貪婪 Dijkstra（彈出鎖定版）與 Bellman-Ford 從起點 `S` 算出的 `dist[S, A, B, C]` 分別為何？ `[Hard]`
(A) Dijkstra：`[0, 3, -1, 1]`；Bellman-Ford：`[0, 3, -1, 1]`
(B) Dijkstra：`[0, 3, 1, 3]`；Bellman-Ford：`[0, 3, -1, 1]`
(C) Dijkstra：`[0, 3, 1, 3]`；Bellman-Ford：`[0, 3, 1, 3]`
(D) Dijkstra：`[0, 3, 1, 5]`；Bellman-Ford：`[0, 3, -1, 1]`
(E) 由於圖中含負權重邊，Bellman-Ford 會回報存在負權迴圈（Negative-weight Cycle）而無解

**Q17.** 針對 Floyd-Warshall 全點對最短路徑演算法與 Dijkstra 複雜度，下列敘述何者**完全正確**？ `[Hard]`
- 考慮 4 頂點有向圖：`0→3 (1)`、`3→2 (1)`、`2→1 (1)`（其餘無邊，距離初始為 $\infty$）。
(A) 若將三層迴圈誤寫為 `for(i) for(j) for(k)`，`D[0][1]` 仍會正確更新為 `3`，因為所有三元組都會被拜訪
(B) 若將三層迴圈誤寫為 `for(i) for(j) for(k)`，`D[0][1]` 最終會停留在 `∞`；正確的 `for(k) for(i) for(j)` 才會得出 `3`
(C) Dijkstra 搭配 Adjacency List 與 Binary Heap 的總時間複雜度為 $O(V(E + \log V))$
(D) Dijkstra 搭配 Adjacency List 與 Fibonacci Heap 的總時間複雜度為 $O(V^2 + E)$
(E) Floyd-Warshall 只要遇到任何一條負權重邊就會失效，必須改用 Bellman-Ford

👉 [查看本節練習題答案與詳細解析](#ans-sec-6)

---

<a id="sec-7"></a>

### 7. 貪婪壓縮：霍夫曼編碼 (Huffman Coding & Data Compression)

> 📍 **對應考點**：`NB-CS-CON-178`｜**歷屆真題**：107 Q12、107 Q26

#### 📌 核心概念

**霍夫曼編碼（Huffman Coding）**是一種基於**貪婪策略（Greedy Algorithm）**的**無失真資料壓縮（Lossless Data Compression）**演算法。其核心原則是：**出現頻率越高的符號分配越短的二進位編碼，出現頻率越低的符號分配越長的編碼**（對應 **107 Q12** 正解 `(D) Huffman coding`），藉此最小化總編碼位元數。

為了在解碼時不必額外插入分隔符號，Huffman 編碼滿足**前綴碼性質（Prefix-free Property）**：**任何符號的編碼都不是另一個符號編碼的前綴**。在樹狀結構中，這意味著**所有符號都必須放在葉節點（Leaf Nodes）上**，從樹根走左分支標 `0`、右分支標 `1`，就能實現即時且唯一的解碼。

**常見無失真壓縮方法簡要對比（涵蓋 107 Q12 全部選項）**：

| 壓縮方法 | 核心原理 | 典型適用場景 |
| :--- | :--- | :--- |
| **Huffman Coding** | 高頻短碼、低頻長碼的 Prefix-free 可變長度編碼 | 符號頻率分布不均勻的文字／檔案 |
| **Run-Length Coding (RLE)** | 將連續重複出現的相同字元記為 `(字元, 次數)` | 大量連續色塊的簡單點陣圖、傳真 |
| **Dictionary Coding（LZ77/LZW）** | 將重複出現的詞組／子字串存入字典，以短索引取代 | ZIP、PNG（DEFLATE）、GIF |
| **Arithmetic Coding** | 將整段訊息映射為 $[0, 1)$ 區間內的單一實數區間 | 逼近 Shannon Entropy，用於 JPEG 2000 / H.264 |
| **Predictive Coding** | 利用先前樣本預測目前值，僅編碼預測誤差（殘差） | 音訊、影像連續訊號 |

#### 📐 關鍵公式 / 定理

1. **Huffman 建樹步驟（求最小加權外部路徑長度 M.W.E.P.L.，`NB-CS-CON-178`）**：
   - 將 $n$ 個符號依頻率 $f_i$ 放進 Min-Heap（優先權佇列）。
   - 重複 $n - 1$ 回合：取出頻率**最小的兩個節點** $x, y$，建立新父節點（頻率 $f_x + f_y$）作為其雙親，並將新父節點插回集合。
   - 直到僅剩 1 個樹根為止。總建樹時間複雜度為 **$O(n \log n)$**。
2. **加權外部路徑長度（WPL / 總編碼位元數）**：
   $$\text{WPL} = \sum_{i=1}^{n} f_i \cdot \ell_i$$
   其中 $\ell_i$ 為符號 $i$ 的深度（亦即編碼位元長度）。**另一等價算法**：WPL 也等於建樹過程中**所有非葉節點（每次合併之和）的總和**！
3. **平均編碼長度（Average Codeword Length）與固定長度壓縮率**：
   $$\bar{L} = \frac{\text{WPL}}{\sum_{i=1}^{n} f_i}, \qquad \text{固定長度編碼位元數/符號} = \lceil \log_2 n \rceil$$
   $$\text{節省比例（壓縮率定義之一）} = 1 - \frac{\text{WPL}}{\left(\sum f_i\right) \cdot \lceil \log_2 n \rceil}$$

#### 💡 重要觀念提醒

1. **編碼不唯一，但 WPL 必定唯一！**：若建樹過程中出現頻率平手（Tie-breaking），不同合併順序或左右 `0`/`1` 互換可能導致個別符號的碼字甚至碼長不同，但**最佳總位元數 WPL 絕對唯一且最小**！
2. **107 Q26 真題核驗**：頻率 `A(20), B(8), C(9), D(2), E(14)`（總頻率 53）：
   - `D(2)+B(8)=10` $\to$ `C(9)+BD(10)=19` $\to$ `E(14)+BCD(19)=33` $\to$ `A(20)+BCDE(33)=53`。
   - 正確長度：**`A: 1`、`E: 2`、`C: 3`、`B: 4`、`D: 4`**（WPL $= 20(1)+14(2)+9(3)+8(4)+2(4) = 115$）。
   - 多選題正解：**(A) A: 1 bit、(D) D: 4 bits、(E) E: 2 bits**（陷阱選項 B 誤寫 3、C 誤寫 2）。
3. **易忘的「內部節點加總驗算術」**：考場寫完 Huffman 樹後，立刻把每次合併的數字加一遍（107 Q26：$10 + 19 + 33 + 53 = 115$），若等於 $\sum f_i \ell_i$ 即可 100% 確認無計算失誤！

> 🔗 **關聯**：Chapter 1（資料壓縮 Lossless vs Lossy、109 Q21 MP3/JPEG/MPEG 失真壓縮）、Chapter 5（進階樹結構與 Min-Heap）

#### 📊 範例

**【範例 7：6 符號 Huffman 建樹、WPL 雙重驗算與壓縮節省率】**
某訊息僅包含 6 種符號，頻率如下：`P(35), Q(12), R(18), S(5), T(10), U(20)`（總數 100）。
1. 依 Huffman 演算法建樹，求各符號編碼長度。
2. 以兩種方法計算並驗算總位元數（WPL）與平均編碼長度。
3. 相較於固定長度編碼，節省了多少百分比的空間？

**逐步解析（已由 Python 驗證）**：
1. **Greedy 合併過程（每步取最小兩項）**：
   - 第 1 步：`S(5) + T(10) = 15`（剩餘：`{12, 15, 18, 20, 35}`）
   - 第 2 步：`Q(12) + ST(15) = 27`（剩餘：`{18, 20, 27, 35}`）
   - 第 3 步：`R(18) + U(20) = 38`（剩餘：`{27, 35, 38}`）
   - 第 4 步：`QST(27) + P(35) = 62`（剩餘：`{38, 62}`）
   - 第 5 步：`RU(38) + PQST(62) = 100`
   - 依樹深度讀取各符號編碼長度：
     - `P`: **2 bits**（位於 `PQST→P`）
     - `R`: **2 bits**（位於 `RU→R`）
     - `U`: **2 bits**（位於 `RU→U`）
     - `Q`: **3 bits**（位於 `PQST→QST→Q`）
     - `S`: **4 bits**（位於 `PQST→QST→ST→S`）
     - `T`: **4 bits**（位於 `PQST→QST→ST→T`）
2. **WPL 雙重驗算**：
   - 方法一（$\sum f_i \ell_i$）：$35(2) + 18(2) + 20(2) + 12(3) + 5(4) + 10(4) = 70 + 36 + 40 + 36 + 20 + 40 = \mathbf{242}$ bits。
   - 方法二（合併內部節點總和）：$15 + 27 + 38 + 62 + 100 = \mathbf{242}$ bits！（100% 吻合！）
   - 平均編碼長度：$\bar{L} = 242 / 100 = \mathbf{2.42}$ bits/symbol。
3. **空間節省率**：6 個符號採固定長度需 $\lceil \log_2 6 \rceil = 3$ bits/symbol，共 $300$ bits。節省率 $= (300 - 242) / 300 = \mathbf{19.33\%}$。

<a id="q-sec-7"></a>

#### ✏️ 練習題

**Q18.** 已知 5 個符號的頻率為 `A(2), B(3), C(5), D(5), E(10)`（總計 25）。下列關於其最佳 Huffman 編碼的敘述，何者**正確**？ `[Medium]`
(A) 無論平手時如何選擇，最佳 WPL 必定為 `55` bits，且可能出現 `{E:1, D:2, C:3, A:4, B:4}` 或 `{E:1, A:3, B:3, C:3, D:3}` 兩種合法長度分布
(B) 若合併時遇到平手而採取不同選擇，最終的 WPL 可能會在 `55` 與 `57` 之間浮動
(C) 任何合法的 Huffman 合併策略都會強制使 `A, B, C, D` 四個符號的長度皆為 3 bits
(D) `E` 的編碼長度可能是 2 bits，且依然能達成最佳 WPL
(E) 平均編碼長度大於 2.5 bits/symbol

**Q19.** 下列哪一組編碼為合法的 **Prefix-free 編碼**？且關於壓縮演算法的敘述，何者正確？ `[Hard]`
(A) `{A:0, B:10, C:101, D:11}` 為 Prefix-free；RLE 最適合高熵值的隨機英文段落
(B) `{A:0, B:10, C:110, D:111}` 為 Prefix-free；Huffman 編碼保證所有編碼結果都是無失真且解碼唯一的
(C) `{A:01, B:10, C:011, D:00}` 為 Prefix-free；Arithmetic Coding 會替每個符號配整數個 bit
(D) Huffman 編碼可透過將符號置於樹的內部節點（Internal Nodes）來進一步縮短平均編碼長度
(E) 若連續 1,000 個 `'A'` 字元出現，Huffman 編碼的壓縮效率必定嚴格優於 Run-Length Coding（RLE）

👉 [查看本節練習題答案與詳細解析](#ans-sec-7)

---

<a id="sec-8"></a>

### 8. 🔥 終極抗遺忘專章：P、NP、NP-Complete 與 NP-Hard

> 📍 **對應考點**：`NB-CS-CON-196`、`NB-CS-ERR-168`｜**歷屆真題**：**108 Q25**、**113 Q13**、**115 Q19（個人致命失分！）**

> [!CAUTION]
> **🚨 115 Q19 個人失誤根因解剖 + `NB-CS-ERR-168` 雙重爆雷警示**
> 1. **發生了什麼事？** 你在 `2026-06-20` 復盤時已將 `P vs NP` 標記為 **🟢 已克服**；然而僅僅 **10 天後** 上考場考 **115 Q19**（價值加權 **10 分**！），你依然在題目問「P 與 NP 哪項正確？」時誤選了 **`(A) NP stands for "non-polynomial"`**（正解為 **`(B) Every problem in P is also in NP`**）！
> 2. **為什麼會反覆答錯？（雙重記憶毒源）**
>    - **毒源 ①（英文縮寫假朋友）**：大腦在高壓下看到 `NP` 自動展開為 *Non-Polynomial*（非多項式），忘記真正的全名是 **`Nondeterministic Polynomial`**（非確定性多項式時間）！
>    - **毒源 ②（原筆記 `NB-CS-ERR-168` 🔴 致命錯誤！）**：你的 [考前看.pdf](./../../Reference/Transfer/Notability_PDF_計概/Notability_CS_Question_Bank.md) p.7 第 3 點竟然親手寫著 **`"NP-Complete = 找的時間 + 驗證久"`**！這直接把「**找解久、驗證快**」記成「驗證久」，與整個 NP 定義完全相悖！
> 3. **考場 3 秒防爆反射卡（以後看到 `P / NP / NPC` 強迫默唸！）**：
>    - 劃掉縮寫默寫：**`N` = `Nondeterministic`（猜對之後驗證超快！）≠ `Non-polynomial`**。
>    - 一句話定生死：**`P` = 找解快 + 驗證快｜`NP` = 驗證快（找解未必快）｜`NPC` = 在 `NP` 裡面（所以驗證一定快！）＋ 最難｜`NP-Hard` = 至少和 `NP` 一樣難（可能連驗證都不快，甚至不可解！）**。
>    - 檢查包含式：**`P ⊆ NP`（對！）｜`NPC ⊆ NP`（對！）｜`NPC ⊆ NP-Hard`（對！）｜`NP-Hard ⊆ NP`（錯！）**。

#### 📌 核心概念

複雜度理論討論的核心是**判定問題（Decision Problem，答案為 Yes / No）**——例如「圖 $G$ 中是否存在總長 $\le K$ 的漢米爾頓迴圈？」（其對應的最佳化問題則是求最短迴圈長度）。

1. **P（Polynomial Time）**：存在**確定性圖靈機（Deterministic TM）**能在輸入規模 $n$ 的多項式時間 $O(n^k)$ 內**直接解出**的問題集合（例：排序的判定版、最短路徑、MST、質數判定 AKS）。
2. **NP（Nondeterministic Polynomial Time）**：滿足以下**兩個等價定義**之一的問題集合：
   - **驗證器定義（最直覺！）**：對於任何「Yes」實例，若給你一個候選解（Certificate / Witness），存在確定性演算法能在**多項式時間內驗證**它是否正確。
   - **非確定性機器定義**：存在**非確定性圖靈機（Nondeterministic TM）**能在多項式時間內判定該問題。
   - *關鍵澄清*：**`NP` 並未排除多項式時間可解的問題！** 因為能直接快速算出答案，當然就能快速驗證（忽略提示重算一次即可），所以 **`P ⊆ NP` 必然成立！**
3. **多項式時間歸約（Polynomial-time Reduction, $A \le_p B$）**：
   - 意思是在多項式時間內能把問題 $A$ 的任何輸入轉換成問題 $B$ 的輸入，且答案相同。
   - 直覺：**「$B$ 至少和 $A$ 一樣難！」** 如果 $B$ 有快速解法（$B \in P$），那麼 $A$ 也就有快速解法（$A \in P$）。
4. **NP-Hard（NP 困難）**：滿足「**所有 $L \in NP$ 都能多項式時間歸約至 $H$**」（$\forall L \in NP,\ L \le_p H$）的問題集合。**`NP-Hard` 不要求 $H$ 本身屬於 `NP`！** 因此它甚至包含**不可判定問題（如 Halting Problem 停機問題）**。
5. **NP-Complete（NPC，NP 完全）**：同時滿足兩個條件：
   - **(1) $L \in NP$**（因此**驗證一定很快！** 徹底粉碎 `NB-CS-ERR-168` 誤解！）
   - **(2) $L \in \text{NP-Hard}$**（$NP$ 中所有問題都能多項式歸約到它，是 $NP$ 中**最難**的問題）。
   - *經典代表*：SAT（第一個被 Cook-Levin 定理證明為 NPC）、3-SAT、Vertex Cover、Clique、Hamiltonian Cycle、TSP（Decision 版）、Subset Sum、0/1 Knapsack（Decision 版）。

#### 📐 關鍵公式 / 定理

```mermaid
flowchart LR
    subgraph W1["世界 A: P ≠ NP (普遍猜想)"]
        direction LR
        NP1["NP (驗證皆在多項式時間)"]
        P1["P (直接求解也快)"]
        NPC1["NPC = NP ∩ NP-Hard (最難且驗證快)"]
        NPH1["NP-Hard (含 Halting Problem 不可判定)"]
        P1 ---|"P ⊆ NP"| NP1
        NPC1 ---|"交集空: NPC ∩ P = ∅"| NP1
        NPC1 ---|"NPC ⊆ NP-Hard"| NPH1
    end
```

1. **已證明的四大鐵律**：
   - $P \subseteq NP$（**108 Q25(C)、115 Q19(B)**）
   - $\text{NPC} = NP \cap \text{NP-Hard}$
   - $\forall L \in NP$，皆可在**指數時間（暴力枚舉）**內被圖靈機解出（**所以 `NP` 內所有問題都「可解 Solvable」，對應 108 Q25(D) & 115 Q19(C)！**）
   - 若 $A \le_p B$ 且 $B \in P$，則 $A \in P$；等價逆否命題：若 $A \le_p B$ 且 $A$ 為 NP-Hard，則 $B$ 亦為 NP-Hard。
2. **113 Q13 定理（若 $P \ne NP$ 則 $\text{NPC} \cap P = \emptyset$）**：
   - *反證法 3 行搞定*：假設存在某個問題 $X \in \text{NPC} \cap P$。因 $X \in \text{NPC} \subseteq \text{NP-Hard}$，對任意 $L \in NP$ 皆有 $L \le_p X$；又因 $X \in P$，故所有 $L \in NP$ 皆可在多項式時間內求解，導致 $NP \subseteq P$，與 $P \subseteq NP$ 合併得 **$P = NP$**，矛盾！故若 $P \ne NP$，**$\text{NPC} \cap P = \emptyset$** 必成立！
3. **108 Q25 多選題全景剖析（Which questions have been answered by researchers?）**：
   - (A) 排序問題的時間複雜度為何？**✅ 已解決！**（比較型排序緊確界為 $\Theta(n\log n)$）
   - (B) Is $NP \subseteq P$? **❌ 尚未解決！**（即千禧年難題 $P \stackrel{?}{=} NP$）
   - (C) Is $P \subseteq NP$? **✅ 已解決！**（恆真）
   - (D) Are all problems in $NP$ solvable? **✅ 已解決！**（是！可透過指數時間窮舉所有候選證書並多項式驗證）
   - (E) Are all problems in $P$ solvable? **✅ 已解決！**（當然是！）

#### 💡 重要觀念提醒

| 類別 | 找解快（多項式）？ | 驗證快（多項式）？ | 是否保證可解（Decidable）？ | 必背代表例題 |
| :--- | :---: | :---: | :---: | :--- |
| **`P`** | ✅ **快** | ✅ **快** | ✅ 可解 | 排序判定、最短路徑、MST |
| **`NP`** | ❓ 未知（部分快，如 P） | ✅ **快** | ✅ 可解（至多指數時間） | P 的全部 + NPC + 整數分解（未知是否 NPC） |
| **`NP-Complete`** | ❓ 未知（普遍認慢） | **✅ 快！（`ERR-168`！）** | ✅ 可解（至多指數時間） | SAT、3-SAT、Clique、TSP 判定版 |
| **`NP-Hard`** | ❌/❓（至少如 NPC 難） | **❓ 未必快（可能極慢或不可驗證）** | **❌ 未必！（可不可判定）** | **Halting Problem（不可判定）**、TSP 最佳化版 |

> **常見假選項排雷（對應 115 Q19 全部選項）**：
> - `(A) NP = non-polynomial` $\to$ ❌ **頭號陷阱！** 永遠是 **Nondeterministic Polynomial**！
> - `(C) NPC cannot be solved by any algorithm` $\to$ ❌ NPC 可用指數時間演算法求解；「任何演算法都無法解」是 **Undecidable（如停機問題）**！
> - `(D) If in NP, solving must take exponential time` $\to$ ❌ 因為 $P \subseteq NP$，P 內問題在 NP 內卻只需多項式時間！
> - `(E) P and NP are disjoint` $\to$ ❌ $P \subseteq NP$，除非 $P=\emptyset$（荒謬），兩者絕不互斥！

> 🔗 **關聯**：[第 9 節](#sec-9)（Halting Problem 不可判定性與為何不在 NP 卻在 NP-Hard）

#### 📊 範例

**【範例 8：多項式歸約方向與複雜度類別推論】**
假設目前仍未知 $P \stackrel{?}{=} NP$。已知以下 4 個判定問題的條件，請逐一判斷每個問題的類別與推論真偽：
1. 問題 $X$ 滿足 `X ≤p 3-SAT`。請問能斷言 $X$ 是 NP-Complete 嗎？
2. 問題 $Y$ 滿足 `3-SAT ≤p Y`，且另外證明存在多項式時間驗證器可驗證 $Y$ 的 Yes 解。$Y$ 屬於哪些類別？
3. 問題 $Z$ 滿足 `3-SAT ≤p Z`，但目前無人知道 $Z$ 是否有驗證器（甚至可能不可判定）。$Z$ 屬於哪些類別？
4. 若某天有人證明 `3-SAT` 可在 $O(n^{100})$ 時間內解決，會發生什麼事？

**逐步解析**：
1. **`X ≤p 3-SAT`**：歸約方向說的是「`3-SAT` 至少跟 $X$ 一樣難」，只代表 **$X \in NP$**（因為 `3-SAT ∈ NP` 且多項式歸約下封閉）。**不能**斷言 $X$ 是 NP-Complete（連 `2+2=4` 這種 $P$ 內簡單問題都能歸約到 `3-SAT`！）。
2. **`3-SAT ≤p Y` + 多項式驗證器**：由歸約得 **$Y \in \text{NP-Hard}$**；由多項式驗證器得 **$Y \in NP$**。兩者兼備，故 **$Y \in \text{NP-Complete}$**（亦屬 NP 與 NP-Hard）。
3. **`3-SAT ≤p Z`（未知驗證器）**：因所有 NP 問題可先歸約至 `3-SAT` 再遞移歸約至 $Z$，故**確定 $Z \in \text{NP-Hard}$**；但因不確定是否屬於 NP，**不能**宣稱 $Z$ 是 NP-Complete（例如 $Z$ 可能像停機問題一樣不可判定）。
4. **若 `3-SAT ∈ O(n^100)`**：因為 $O(n^{100})$ 仍屬**多項式時間**，且所有 $L \in NP$ 都能多項式歸約至 `3-SAT`，則所有 NP 問題都能在多項式時間內求解，即證得 **$P = NP$**（注意：此時所有 NPC 同時落入 P！）。

<a id="q-sec-8"></a>

#### ✏️ 練習題

**Q20.** 針對 P、NP、NP-Complete 與 NP-Hard 的核心定義（不假設 $P = NP$），下列敘述何者**正確**？ `[Medium]`
(A) 若某問題屬於 NP-Complete，代表「找解的時間很長，且驗證一個候選解是否正確也必須花費指數時間」
(B) NP 代表 "Non-polynomial"，因此所有已知能在 $O(n^3)$ 解決的演算法都不屬於 NP
(C) 所有 NP-Hard 問題必定都能在多項式時間內驗證其 Yes 解答
(D) 若存在多項式演算法能解決某一個 NP-Hard 問題，且該問題也屬於 NP，則可推得 $P = NP$
(E) 由於 NP-Complete 是 NP 中最難的問題，沒有任何圖靈機或演算法能在有限時間內求出它的解答

**Q21.** 假設目前 $P \ne NP$ 成立，且已知多項式時間歸約關係 $A \le_p B$。下列五項推論中，何者**必定正確**？ `[Hard]`
(A) 若 $A \in P$，則 $B \in P$
(B) 若 $B \in \text{NP-Complete}$，則 $A$ 必定為 NP-Complete
(C) 若 $B$ 屬於 NP-Hard，則 $A$ 也必定屬於 NP-Hard
(D) 若 $A$ 是不可判定問題（Undecidable），則 $B$ 有可能屬於 $P$
(E) $\text{NP-Complete} \cap P = \emptyset$，但 Halting Problem 仍屬於 $\text{NP-Hard} \setminus NP$

**Q22.** 回顧研究界目前對於複雜度理論的已知結論（參考台聯大 108 Q25 邏輯）：下列哪一組問題是**目前計算機科學界「皆已解決（已知確定答案）」**的集合？ `[Hard]`
- (i) 比較型排序問題的漸近時間複雜度為何？
- (ii) $NP \subseteq P$ 是否成立？
- (iii) $P \subseteq NP$ 是否成立？
- (iv) 是否所有 NP 內的問題皆為可解（Solvable / Decidable）？
- (v) 是否存在一個多項式演算法能解決 SAT？

(A) (i), (iii), (iv)
(B) (i), (ii), (iii)
(C) (ii), (iii), (v)
(D) (i), (iii) only（因為 NP 內含不可解問題）
(E) (iii), (iv), (v)

👉 [查看本節練習題答案與詳細解析](#ans-sec-8)

---

<a id="sec-9"></a>

### 9. 計算理論：圖靈機與停機問題 (Turing Machine & Halting Problem)

> 📍 **對應考點**：`105 Q22`、`107 Q25`、`108 Q9`、`112 Q17`｜跨章連結：[第 8 節 NP-Hard](#sec-8)

#### 📌 核心概念

**圖靈機（Turing Machine, TM）**由 Alan Turing 於 1936 年提出，是一個**抽象理論計算模型**（絕非 IBM 製造的實體超級電腦，**105 Q22(C)**！）。依據 **Church–Turing Thesis（邱奇–圖靈論題）**，任何直覺上「可計算（Computable）」的函數或演算法，都等價於某台圖靈機的計算能力。

**圖靈機的核心組成元件（105 Q22、107 Q25 必背！）**：
1. **紙帶（Tape）**：理論上雙向無限延伸、分割成無窮多個儲存格（Cells），存放輸入與工作符號，空白處以 `b`（blank）表示。
2. **讀寫頭（Read/Write Head）**：可讀取與改寫目前格子的符號，並且**可向左（L）或向右（R）雙向移動**（**105 Q22(B)** 錯誤點：宣稱「只能往右移」是錯的！）。
3. **控制器（Controller / Finite State Control）**：依目前狀態與讀到的符號，查閱狀態轉移規則（Transition Function）決定下一步。

> ❌ **非圖靈機組成（107 Q25 干擾項）**：鍵盤（Keyboard）、計算機（Calculator）。

**停機問題（Halting Problem）**：給定任意程式 $P$ 與其輸入 $I$，能否設計一個通用演算法 $H(P, I)$ 在有限時間內正確判定「$P$ 在輸入 $I$ 上最終會停機（Halt），還是會陷入無窮迴圈」？
- **結論**：圖靈證明停機問題是**不可判定問題（Undecidable Problem）**——**不存在任何演算法／圖靈機能對所有 $(P, I)$ 做出正確判定**（對應 **105 Q22(E)**）。

#### 📐 關鍵公式 / 定理

1. **轉移規則五元組（5-tuple）標準語意（112 Q17 格式）**：
   $$(i,\ j,\ k,\ s,\ d)$$
   - `i`：目前狀態（Current State）
   - `j`：目前讀寫頭讀到的符號（Read Symbol）
   - `k`：寫入目前格子的符號（Write Symbol）
   - `s`：轉換後的新狀態（Next State）
   - `d`：讀寫頭移動方向（`L` 左 / `R` 右 / `S` 不動）
   - 若當前 `(state, symbol)` 在規則表中查無對應轉移，或進入指定 `HALT` 狀態，機器即停止（Halt）。

2. **台聯大雙真題精確追蹤**：
   - **112 Q17（已對照原始 PDF 影像 + Python 模擬驗證！）**：
     規則：`(1,1,1,2,L), (2,b,0,3,L), (3,b,1,4,R), (4,0,1,4,R)`；初始紙帶 `...b1b...`，狀態 `1`，頭指在 `1` 上：
     - Step 0：`(1, 1) → 寫 1, 狀態 2, 左移` $\to$ `...bb[b]1b...`
     - Step 1：`(2, b) → 寫 0, 狀態 3, 左移` $\to$ `...b[b]01b...`
     - Step 2：`(3, b) → 寫 1, 狀態 4, 右移` $\to$ `...b1[0]1b...`
     - Step 3：`(4, 0) → 寫 1, 狀態 4, 右移` $\to$ `...b11[1]b...`
     - Step 4：`(4, 1)` **無對應規則，停機！** 紙帶結果：**`...b111b...`**（選項 C）！
   - **108 Q9（已核對原始 PDF 表格 + Python 模擬驗證！）**：
     規則：`START,* → *,L,X`；`X,1 → 0,L,X`；`X,0 → 0,R,Y`；`Y,0 → 0,R,Y`；`Y,* → *,S,HALT`。
     功能：從 `*` 左移遇到連續的 `1` 全部改寫成 `0`，直到遇見 `0` 後右移回 `*` 並停機 $\to$ **正解 (A)**：「將 `*` 左側連續出現的 `1` 串列替換成 `0`」。

3. **停機問題對角線反證法（Diagonalization Proof by Contradiction）**：
   假設存在總能停機並正確判定的演算法 `H(P, I)`（回傳 `HALTS` 或 `LOOPS`）。構造悖論程式 `D(P)`：
   ```text
   function D(P):
       if H(P, P) == "HALTS":
           while true: pass   // 故意進入無窮迴圈！
       else:
           return             // 故意立刻停機！
   ```
   接著將 `D` 自己當輸入執行 **`D(D)`**：
   - 若 `H(D, D) == "HALTS"`（預測會停）$\implies$ `D(D)` 卻走入無窮迴圈！**矛盾！**
   - 若 `H(D, D) == "LOOPS"`（預測不停）$\implies$ `D(D)` 卻立刻停機！**矛盾！**
   - 因此假設的萬能判定機 `H` **不可能存在**！停機問題為 **Undecidable**（更精確地說，它是 **Turing-recognizable / 半可判定** 的：你可模擬執行它，若它停機就能確認 YES；但若它不停機就永遠等不到結果！）。

#### 💡 重要觀念提醒

| 問題層級 | 定義 | 是否可由圖靈機保證停機判定？ | 例子 |
| :--- | :--- | :---: | :--- |
| **Decidable（可判定 / Recursive）** | 存在總能停機回答 Yes/No 的 TM | ✅ **是** | P、NP、**NPC**（皆可判定！） |
| **Recognizable（半可判定 / RE）** | Yes 會停機確認；No 可能永不停機 | ❌ 否 | **Halting Problem（停機問題）** |
| **Non-recognizable（非半可判定）** | 連 Yes 都不保證能停機確認 | ❌ 否 | 停機問題的補集（$\overline{\text{HALT}}$） |

- **跨節關鍵橋接**：因為任意 NP 問題都能被多項式歸約至 Halting Problem（將 NP 驗證器包成「若驗證成功就停機，否則進入無窮迴圈」的圖靈機），所以 **Halting Problem 是 `NP-Hard`，但它不可判定因此絕對不在 `NP`（也非 NPC）！**
- **讀寫頭追蹤防呆**：每一步**先改寫目前格子 → 切換狀態 → 移動讀寫頭**，且若紙帶移動超出邊界，自動補上空白符號 `b`（切勿覆蓋掉相鄰資料！）。

#### 📊 範例

**【範例 9：二進位加一（Binary Incrementer）圖靈機設計與追蹤】**
考慮一台執行「無號二進位數 $+1$」的圖靈機，規則如下（`b` 表空白，`S` 表不動）：
- `(q0, 1) → (0, q0, L)`（逢 1 變 0 並向左進位）
- `(q0, 0) → (1, q1, R)`（逢 0 變 1，進位結束切換掃回）
- `(q0, b) → (1, q1, R)`（最高位溢位進位，補 1）
- `(q1, 0) → (0, q1, R)`、`(q1, 1) → (1, q1, R)`、`(q1, b) → (b, HALT, S)`

若紙帶為 `...bb1011bb...`，初始狀態 `q0`、讀寫頭位於**最右側的 `1`** 上，逐步追蹤最終紙帶結果；並說明若輸入為 `1111` 結果為何。

**逐步解析（已由 Python 驗證）**：
- Step 0：`q0` 讀 `1`（最右）→ 寫 `0`, 轉 `q0`, `L` $\to$ `bb10[1]0bb`
- Step 1：`q0` 讀 `1` → 寫 `0`, 轉 `q0`, `L` $\to$ `bb1[0]00bb`
- Step 2：`q0` 讀 `0` → 寫 `1`, 轉 `q1`, `R` $\to$ `bb11[0]0bb`
- Step 3：`q1` 讀 `0` → 寫 `0`, 轉 `q1`, `R` $\to$ `bb110[0]bb`
- Step 4：`q1` 讀 `0` → 寫 `0`, 轉 `q1`, `R` $\to$ `bb1100[b]b`
- Step 5：`q1` 讀 `b` → 寫 `b`, 轉 `HALT`, `S` $\to$ **停機！**
- 最終結果：**`...b1100b...`**（驗算：$1011_2 = 11$，$11 + 1 = 12 = 1100_2$）。
- 若輸入為 `1111`：連續四個 `1` 皆被改為 `0`，左移讀到空白 `b` 時觸發 `(q0, b) → (1, q1, R)` 補上最高位 `1`，再右移至尾端停機，得 **`...b10000b...`**（$15+1=16$）。

<a id="q-sec-9"></a>

#### ✏️ 練習題

**Q23.** 已知某圖靈機的五元組規則 `(i, j, k, s, d)` 如下（狀態 `1` 為初始狀態、狀態 `5` 為停機狀態、`S` 表不動）：
- `(1, 1, 0, 2, R)`
- `(2, 1, 1, 2, R)`
- `(2, 0, 1, 3, L)`
- `(3, 1, 1, 3, L)`
- `(3, 0, 0, 4, R)`
- `(4, 1, 0, 4, R)`
- `(4, b, 1, 5, S)`

若初始紙帶為 `...bb110bb...`，且讀寫頭一開始位於**最左側的 `1`** 上，執行至停機後，紙帶上的非空白內容為何？ `[Medium]`
(A) `0111`
(B) `0001`
(C) `0101`
(D) `1001`
(E) 陷入無窮迴圈不會停機

**Q24.** 下列關於圖靈機與停機問題（Halting Problem）的敘述，何者**完全正確**？ `[Hard]`
(A) 停機問題屬於 NP-Complete，因為目前找不到多項式演算法，且若給定一個程式與停機證明步驟也無法在有限時間驗證
(B) 由於停機問題不可判定，因此也沒有任何演算法能解決 3-SAT 或判斷特定程式在最多 100 步內是否會停機
(C) 在對角線反證法中，構造程式 `D(P)` 時只要讓 `D` 在 `H(P, P)` 回傳「會停機」時也立刻停機，即可推翻 `H` 的存在
(D) 圖靈機的讀寫頭只能向右移動，因此其計算能力嚴格小於現代具備 RAM 隨機存取能力的電腦
(E) 停機問題是不可判定問題（Undecidable），但在複雜度分類上仍屬於 NP-Hard（且不在 NP 內）

**Q25.** 某學生在準備台聯大計概時寫下以下筆記，請問其中有幾項敘述是**正確**的？ `[Medium]`
1. 圖靈機由 IBM 製造，包含 Keyboard、Read/Write Head 與 Calculator。
2. 即使加上無限記憶體，現代高階程式語言（如 Python/C++）的可計算能力上限仍與標準單帶圖靈機等價（Church–Turing Thesis）。
3. 停機問題屬於半可判定（Turing-recognizable），因為我們可以模擬執行該程式；若它停機就能回答 Yes，但若它無窮迴圈可能永遠無法得知 No。
4. 若 `(state, symbol)` 查無對應轉移規則，某些題型會將其定義為直接停機（Halt），例如台聯大 112 Q17。

(A) 1 項
(B) 2 項
(C) 3 項
(D) 4 項
(E) 0 項

👉 [查看本節練習題答案與詳細解析](#ans-sec-9)

---

## 📋 本章重點速記表

| # | 觀念 | 一句話定義 | 核心公式 / 結論 |
|:--|:-----|:----------|:----------------|
| 1 | **演算法五大準則** | 輸入、輸出、明確、有限、有效 | **`Input ≥ 0`、`Output ≥ 1`**（`ERR-010`） |
| 2 | **漸近符號與案例關係** | $O$ 上界、$\Omega$ 下界、$\Theta$ 緊確界 | $\Theta$ 最精確（108 Q10）；**$A(n) = O(W(n))$**（113 Q14） |
| 3 | **Fibonacci 雙實作** | 純遞迴重複算子問題；迭代滾動省時省空間 | 呼叫數 $= 2F_{n+1}-1$；$O(2^n)$ vs $O(n), O(1)$ |
| 4 | **Ackermann 必背值** | 成長超越指數塔的非原始遞迴函數 | **`A(2,2)=7, A(2,3)=9, A(3,2)=29, A(3,3)=61`** |
| 5 | **河內塔與二項式係數** | 經典二元展開遞迴 | Hanoi $= 2^n - 1$；`C(n,m)` 呼叫數 $= 2\binom{n}{m}-1$ |
| 6 | **主定理延伸 Case 2** | 除治型遞迴的對數同階累加 | $f(n)=\Theta(n^{\log_b a}\log^k n) \Rightarrow \Theta(n^{\log_b a}\log^{k+1} n)$ |
| 7 | **Binary Search 決策樹** | 已排序＋隨機存取；對數底數必為 **2** | $h_{\max} = \lceil \log_2(n+1) \rceil$（`ERR-138` 禁誤用 `ln`！） |
| 8 | **排序穩定性與退化** | Insertion 近有序近 $O(n)$；Quick 正反序皆退化 | 穩定：Bubble/Insertion/Merge；最差 $O(n\log n)$：Merge/Heap |
| 9 | **Doubling Test** | $n \to 2n$ 時 $O(n\log n)$ 倍率公式 | $T(2n)/T(n) = 2 + 2/\log_2 n \approx 2.095$（114 Q13） |
| 10 | **比較排序下界與 Radix** | 決策樹下界 $\Omega(n\log n)$；Radix 非比較 | $\lceil \log_2(n!) \rceil$；LSD 由右至左且桶須 FIFO |
| 11 | **DFS vs BFS 與圖論** | DFS 省空間；BFS 不可解加權 MST | Dijkstra 禁負邊｜Bellman-Ford $O(VE)$｜Floyd **`k` 最外層** |
| 12 | **Huffman 編碼** | 高頻短碼、低頻長碼的 Prefix-free 貪婪樹 | WPL $= \sum f_i\ell_i =$ 合併內部節點總和 |
| 13 | **P / NP / NPC / NP-Hard** | **NP = Nondeterministic Polynomial** | $P \subseteq NP$；NPC 驗證快且在 NP；NP-Hard 可不可判定 |
| 14 | **圖靈機與停機問題** | Tape + 雙向 Head + Controller；Halting 不可判定 | 5-tuple `(i, j, k, s, d)`；Halting ∈ NP-Hard $\setminus$ NP |

---

## 🃏 考前速查卡片

| 正面 (問題) | 背面 (答案) |
|:-----------|:-----------|
| **115 Q19 急救**：`NP` 的英文全名是什麼？`P` 與 `NP` 有何關係？ | **`Nondeterministic Polynomial time`**（絕非 Non-polynomial！）；**$P \subseteq NP$**。 |
| `NP-Complete` 的驗證速度是快還是慢？（破除 `ERR-168`！） | **非常快（多項式時間）！** 因為 `NPC ⊆ NP`，NP 的核心就是驗證快！ |
| 若 $P \ne NP$，$\text{NPC} \cap P$ 等於什麼？（113 Q13） | **空集合 $\emptyset$**（否則整個 NP 都會塌縮進 P，導致 $P=NP$ 矛盾）。 |
| $A(2, 3)$ 與 $A(3, 2)$ 分別是多少？（破除 `ERR-014, 165`！） | **$A(2, 3) = 9$**、**$A(3, 2) = 29$**（$m$ 越大越暴力！）。 |
| $T(n) = 2T(n/2) + \Theta(n\log n)$ 的解是什麼？（115 Q15） | **$\Theta(n \log^2 n)$**（延伸 Master Theorem Case 2，$k=1 \to k+1=2$）。 |
| $n = 20$ 與 $n = 32$ 的 Binary Search 最多比較幾次？ | $n=20$: $\lceil \log_2 21 \rceil =$ **5 次**；$n=32$: $\lceil \log_2 33 \rceil =$ **6 次**。 |
| 幾乎已排序（Almost sorted）資料最適合哪種簡單比較排序？（115 Q10） | **Insertion Sort**（接近線性 $O(n)$）。 |
| Quick Sort 取首元素當 pivot，正序與逆序各自複雜度為何？ | **皆為最差 $O(n^2)$**（`ERR-140`）！ |
| Shell Sort 將相距 `Gap` 的元素填列排序後，應如何讀回？ | **欄優先（Column-by-column）**（`ERR-141`）！ |
| DFS 與 BFS 哪一個比較節省記憶體？（113 Q8） | **DFS**（$O(h)$ vs BFS 的 $O(b^d)$）。 |
| Floyd-Warshall 三層迴圈的最外層變數必為何者？（`ERR-131`） | **中介點 `k`**（`for k → for i → for j`）！ |
| 哪一種演算法「高頻短碼、低頻長碼」且保證唯一解碼？ | **Huffman Coding**（Prefix-free 貪婪編碼）。 |
| 圖靈機的三大組成與讀寫頭移動方向？（105 Q22, 107 Q25） | **Tape + Read/Write Head（可左右雙向移）+ Controller**。 |
| 停機問題（Halting Problem）是否屬於 `NP` 或 `NPC`？ | **否！** 它**不可判定（Undecidable）**，但屬於 **`NP-Hard`**！ |

---

## ⚠️ 本章常見考試陷阱（含原筆記勘誤總清冊）

1. **`NB-CS-ERR-010`（🔴 高）— 演算法 Input/Output 個數寫反**：筆記寫 `Output ≥ 0, Input ≥ 1` $\to$ 正確必為 **`Input ≥ 0`、`Output ≥ 1`**。
2. **`NB-CS-ERR-011`（🟡 中）— 遞迴追蹤跳過 `F(0)` 呼叫層**：展開 `sum(4)` / `fact(4)` 不可漏 `1+F(0)` / `1*F(0)` $\to$ 總呼叫次數為 **$n+1 = 5$ 次**。
3. **`NB-CS-ERR-012`（🟢 低）— 費氏定義與階乘函式標頭筆誤**：費氏應為 `F(n) = F(n-1) + F(n-2)`；階乘函式需宣告參數 `n` 而非塞在 `int main()`。
4. **`NB-CS-ERR-013`（🟡 中）— 遞迴 GCD 名稱不一致與 `B==0` 除零**：須統一函式名並在 `A % B` 前先檢查 **`if (B == 0) return A;`**。
5. **`NB-CS-ERR-014` & `NB-CS-ERR-165`（🔴 高）— Ackermann `A(2,3)` 與 `A(3,2)` 雙重寫反**：`CH1` p.9 與 `考前看.pdf` p.1 皆誤寫 `A(2,3)=29, A(3,2)=9` $\to$ 正確必為 **`A(2,3) = 9`、`A(3,2) = 29`**！
6. **`NB-CS-ERR-015`（🟡 中）— 河內塔展開步數與對數變數誤用**：河內塔基底 `T(1)=1` 展開 $n-1$ 層得 $2^n-1 = O(2^n)$（不可寫 `8T(n-2)+7`）；對數遞迴步數須用獨立變數 $k$（`T(n/2^k)+k`）。
7. **`NB-CS-ERR-016`（🟡 中）— $4^{\log_2 n}$ 化簡筆誤**：不可誤抄成 $2^{\log_2 n}=n$ $\to$ 正確為 $n^{\log_2 4} = n^2$。
8. **`NB-CS-ERR-129`（🔴 高）— 誤認 BFS 能解加權 MST**：BFS 僅解**無權重圖** Spanning Tree $\to$ 加權 MST 必用 **Kruskal / Prim**。
9. **`NB-CS-ERR-130`（🔴 高）— Dijkstra 複雜度與減法鬆弛錯誤**：複雜度必為 **$O(V^2)$** 或 **$O((V+E)\log V)$**（非 `O(n(m+log n))`）；鬆弛只做加法比較，不可減法（正確 `V4=1500, V3=2700, V2=3500`）；Prim 例 1 第 7 步應為 `BD(18)`。
10. **`NB-CS-ERR-131`（🔴 高）— Floyd-Warshall `k` 放最內層**：`for(i) for(j) for(k)` 會漏更新多跳路徑 $\to$ **`k` 必放最外層！**
11. **`NB-CS-ERR-137`（🔴 高）— Linear/Sentinel Search 回傳與無窮迴圈**：Non-Sentinel 回傳型態為 `int`（索引或 `-1`）；Sentinel 必寫 **`while (F[i] != k) i--;`** 並讓 `F[0]=k` 作哨兵。
12. **`NB-CS-ERR-138`（🔴 高）— Binary Search 決策樹誤用自然對數 `ln`**：`ceil(ln(9))=3` 錯！必須用**底數為 2 的 $\lceil \log_2(n+1) \rceil$**（`n=8 → 4`）。
13. **`NB-CS-ERR-139`（🔴 高）— Hoare Quick Sort 四處致命 Bug**：必記 `j = r + 1`、`if (i < j)`、`do {...} while (i < j);`（有分號）、遞迴僅 3 參數 `(list, l, j-1)`。
14. **`NB-CS-ERR-140`（🟡 中）— Quick Sort 正序誤判與 LSD 方向寫反**：首元素為 pivot 時**正序、反序皆 $O(n^2)$**；LSD 對 `371` 處理順序為 **`1 → 7 → 3`**（由右至左）。
15. **`NB-CS-ERR-141`（🟡 中）— Shell Sort 表格列優先誤讀**：各列排好後必須依**欄優先（Column-by-column）**寫回原陣列。
16. **`NB-CS-ERR-168`（🔴 高）— `NP-Complete` 誤寫「驗證久」＋ 115 Q19 誤選 Non-polynomial**：**NP = Nondeterministic Polynomial（驗證快！）**，NPC 在 NP 內因此驗證同樣**快**！
17. **106 Q14 OCR 陷阱提醒**：原 OCR 將 `j < i*i` 誤識為 `j < t*i`，實際 PDF 為 `j < i*i` 配 `if (j % i == 0)`，正確複雜度為 **$\Theta(N^4)$**（非 $O(N^5)$）！
18. **109 Q19 排序辨識陷阱**：前 4 個元素最小就定位**不等於**一定是 Selection Sort！必須核對後方元素位移，本題正解為 **Bubble Sort**。

---

## 🔑 本章練習題答案與詳細解析 (Answer Key)

> 🔙 [返回頂部知識樹](#tree-diagram)

<a id="ans-sec-1"></a>

### Sec 1 解答：演算法定義與漸近表示法（[跳回題目](#q-sec-1)）

- **Q1. 答案：(C)** `[Medium]`
  - **解析**：任意輸入規模 $n$ 下，執行時間恆滿足 $B(n) \le A(n) \le W(n)$。因 $B(n)=\Theta(n)$ 且 $W(n)=\Theta(n^2)$，故 $A(n)$ 必定有上界 $O(n^2)$（同 113 Q14 之 $A(n)=O(W(n))$）與下界 $\Omega(n)$。
  - **干擾項解析**：
    - (A) 錯：例如 Quick Sort 也是 $B=\Theta(n\log n), W=\Theta(n^2)$，但平均是 $\Theta(n\log n)$ 而非 $\Theta(n^2)$。
    - (B) 錯：方向寫反（應為 $A(n)=O(W(n))$ 或 $W(n)=\Omega(A(n))$）。
    - (D) 錯：即使最佳與最差不同，單一情況（如 $W(n)$ 本身）仍可用 $\Theta$ 精確描述（如 Insertion Sort 的 $W(n)=\Theta(n^2)$）。
    - (E) 錯：反轉了 `NB-CS-ERR-010`，演算法允許 `Input ≥ 0`，真正要求 `≥ 1` 的是 `Output`。

- **Q2. 答案：(A)** `[Medium]`
  - **解析**：外層 `i` 由 $1$ 到 $n$，內層 `j` 每次加 `i`，故內層執行次數為 $\lfloor (n-1)/i \rfloor + 1 \approx n/i$。總次數為**調和級數**：
    $$\sum_{i=1}^{n} \frac{n}{i} = n \sum_{i=1}^{n} \frac{1}{i} = \Theta(n \log n)$$
    *數值驗算*：$n=1000 \Rightarrow 8053$（$n \ln n \approx 6908$，比值 $1.17$）；$n=10000 \Rightarrow 103643$（比值 $1.13$），穩定收斂至 1。
  - **干擾項解析**：(D) $\Theta(n^2)$ 是最常見直覺錯誤——看到雙層 `1..n` 迴圈沒檢查步長 `j += i` 而直接相乘。

- **Q3. 答案：(C)** `[Hard]`
  - **解析**：固定 `i` 時，`j` 需滿足 $1 \le j \le n$ 且 $i \mid j$，即 $j = mi$（$m = 1, 2, \dots, q$，其中 $q = \lfloor n/i \rfloor$）。每次進入內層 `k` 執行 `j = mi` 次 `r++`，故固定 `i` 時內層總次數為：
    $$\sum_{m=1}^{q} m i = i \cdot \frac{q(q+1)}{2} \approx i \cdot \frac{(n/i)^2}{2} = \frac{n^2}{2i}$$
    對 $i=1 \dots n$ 加總：$\sum_{i=1}^{n} \frac{n^2}{2i} = \frac{n^2}{2} H_n = \mathbf{\Theta(n^2 \log n)}$（外層 `j` 迴圈判斷次數僅 $\Theta(n^2)$，被主導）。*數值驗算*：$n=100 \Rightarrow r=26879,\ r/(n^2\ln n)=0.584$；$n=200 \Rightarrow r=120497,\ r/(n^2\ln n)=0.569$，收斂至 $0.5$。僅宣告純量 `r, i, j, k`，故**空間複雜度 $O(1)$**。
  - **干擾項解析**：(A) 忽略了 `if (j % i == 0)` 過濾；(B) 忽略了 `k` 迴圈上限 `j` 的加總（類似 106 Q14 變體）；(D) 誤將計算量與空間量混淆（113 Q23 陷阱）。

---

<a id="ans-sec-2"></a>

### Sec 2 解答：經典遞迴案例與追蹤（[跳回題目](#q-sec-2)）

- **Q4. 答案：(D)** `[Medium]`
  - **解析**：$F_0=0, F_1=1, F_2=1, F_3=2, F_4=3, F_5=5, F_6=8, F_7=13$。回傳值為 **`8`**；總呼叫次數 $= 2F_{n+1}-1 = 2F_7 - 1 = 2(13) - 1 = \mathbf{25}$ 次（驗算：`1 + calls(5) + calls(4) = 1 + 15 + 9 = 25`）。
  - **干擾項解析**：(A) 15 次是 `fib(5)` 的呼叫數；(C) 誤把 `F_7=13` 當 `fib(6)`；(B) `i < n` 少算一輪會錯回傳 `F_5=5`（`NB-CS-252` 陷阱）；(E) 純遞迴是指數級 $O(2^n)$（精確 $\Theta(\phi^n)$）非 $O(n^2)$。

- **Q5. 答案：(D)** `[Hard]`
  - **解析**：
    - $A(3, 2) = 2^{2+3} - 3 = 32 - 3 = \mathbf{29}$（**絕非 9！**）
    - $A(2, 3) = 2(3) + 3 = \mathbf{9}$（**絕非 29！**）
    - $\text{C}(5, 3) = 10$，純遞迴呼叫數 $= 2\binom{5}{3} - 1 = 2(10) - 1 = \mathbf{19}$
    - 總和 $= 29 - 9 + 19 = \mathbf{39}$。
  - **干擾項解析**：(A) `1` 是把 `A(3,2)` 與 `A(2,3)` 寫反（`ERR-014, 165`）且計算 `9 - 29 + 19 = -1` 並漏負號誤猜 `1`；(B) `19` 是將兩項錯消為 0；(C) `30` 是漏掉 `C(5,3)` 的內部節點只加了葉節點數 `10`（`29 - 9 + 10 = 30`）；(E) `51` 是誤將 `29 + 9` 而非相減（`29 + 9 + 13` 等錯算）。

- **Q6. 答案：(A)** `[Medium]`
  - **解析**：`GCD(84, 30) → GCD(30, 24) → GCD(24, 6) → GCD(6, 0) → 6`。再得 `LCM(84, 30) = (84 × 30) / 6 = 420`。
  - **干擾項解析**：
    - (B) 錯：$2^8 - 1 = \mathbf{255}$ 次（忘了減 1）。
    - (C) 錯：河內塔呼叫兩次自身且中間還有移動步驟，不是 Tail Recursion，時間必為 $O(2^n)$。
    - (D) 錯：`A % 0` 會觸發除以零錯誤（`NB-CS-ERR-013`）。
    - (E) 錯：基底 `T(1)=1` 時總步數是 $2^n - 1$，而非 $2^{n-1}-1$（`NB-CS-ERR-015`）。

---

<a id="ans-sec-3"></a>

### Sec 3 解答：遞迴複雜度分析與主定理（[跳回題目](#q-sec-3)）

- **Q7. 答案：(C)** `[Medium]`
  - **解析**：
    - (i) $a=8, b=2 \Rightarrow n^{\log_2 8} = n^3$，$f(n) = n^3 \log^1 n \Rightarrow$ 延伸 Case 2 ($k=1$)：**$\Theta(n^3 \log^2 n)$**。
    - (ii) $a=9, b=3 \Rightarrow n^{\log_3 9} = n^2$，$f(n) = n = O(n^{2-1}) \Rightarrow$ Case 1：**$\Theta(n^2)$**。
    - (iii) $a=3, b=2 \Rightarrow n^{\log_2 3} \approx n^{1.585}$，$f(n) = n^2 = \Omega(n^{1.585+0.4}) \Rightarrow$ Case 3：**$\Theta(n^2)$**。
    - (iv) 減法型展開 $\sum_{i=1}^n i^2 = \mathbf{\Theta(n^3)}$。
  - **干擾項解析**：(A) 在 (i) 忘記 $\log$ 次方 $+1$；(B) 把 (ii) 誤判為 Case 2；(D) 在 (iii) 誤以為 $\log_2 3 > 2$。

- **Q8. 答案：(B)** `[Hard]`
  - **解析**：外層 `i` 執行 $n$ 次，內層 `j` 乘以 3 執行 $\lfloor \log_3 n \rfloor + 1 = \Theta(\log n)$ 次，故合併工作量 $f(n) = \Theta(n \log n)$。
    - 原版：$T(n) = 3T(n/3) + \Theta(n\log n)$。$n^{\log_3 3} = n$，與 $f(n)$ 屬**延伸 Case 2 ($k=1$)** $\implies$ **$\Theta(n \log^2 n)$**（115 Q15 的三進位雙生版！）。
    - 改版 9 次：$T(n) = 9T(n/3) + \Theta(n\log n)$。$n^{\log_3 9} = n^2$，此時 $n\log n = O(n^{2-\epsilon})$（Case 1，葉節點主導！）$\implies$ **$\Theta(n^2)$**。
  - **干擾項解析**：(C) 誤以為 `n log n` 還會在葉節點層乘上一個 `log n`；(A)(D) 忘記延伸 Case 2 要將 $\log$ 次方 $+1$；(E) 誤判原版與改版的臨界指數。

- **Q9. 答案：(E)** `[Hard]`
  - **解析**：
    - (I) 令 $n = 2^m$，則 $\sqrt{n} = 2^{m/2}$。定義 $S(m) = T_1(2^m)$ 得 $S(m) = S(m/2) + 1 = \Theta(\log m) = \mathbf{\Theta(\log \log n)}$（*驗算*：$n=2^{256} \Rightarrow T_1 \approx 9$，$\log_2(256)=8$）。
    - (II) 減法型直接展開：$T_2(n) = 3T_2(n-1)+1 = 3^2 T_2(n-2) + 3 + 1 = \dots = 3^{n-1} + \frac{3^{n-1}-1}{2} = \mathbf{\Theta(3^n)}$。
  - **干擾項解析**：(A) 把 $T_1(\sqrt{n})$ 誤當 $T_1(n/2)$；(C) 誤將減法型每層常數工作量多乘一個 $n$；(D) 把 $3^n$ 寫成多項式 $n^3$。

---

<a id="ans-sec-4"></a>

### Sec 4 解答：搜尋演算法與比較次數（[跳回題目](#q-sec-4)）

- **Q10. 答案：(C)** `[Medium]`
  - **解析**：$n=32$ 時，$h_{\max} = \lceil \log_2(32+1) \rceil = \lceil \log_2 33 \rceil = \lceil 5.044 \rceil = \mathbf{6}$ 次；$n=31$ 時，$\lceil \log_2(31+1) \rceil = \lceil \log_2 32 \rceil = \mathbf{5}$ 次（正好填滿 5 層二元樹 $2^5-1=31$）。
  - **干擾項解析**：(A) 中了 `NB-CS-ERR-138` 誤用自然對數 `ln` 的陷阱；(B) 漏算 $+1$（只算 $\log_2 32 = 5$，忽略 $2^5-1=31 < 32$）；(D) 標準 Binary Search 遇重複鍵值不保證回傳第一個（114 Q1(D)）；(E) Linked List 不支援 $O(1)$ 隨機存取，找 `mid` 需 $O(n)$ 退化為線性（107 Q27(B)）。

- **Q11. 答案：(D)** `[Hard]`
  - **解析**：原程式 `while (i >= 0)` 只有在 `i` 變成 `-1` 時才停止；當 `F[i] == k` 時 **`i` 不再遞減**，因此不論找得到或退到哨兵 `F[0] == k`，皆會**卡死在無窮迴圈**！（對應 `NB-CS-ERR-137`）。正確寫法為 `while (F[i] != k) i--; return i;`。
  - **干擾項解析**：(C) Sentinel 仍為 $O(n)$（僅減常數指令）；(B) 若哨兵放 `INT_MAX` 而不是目標 `k`，搜小於 `INT_MAX` 的不存在值會直接越界讀到 `F[-1]` 記憶體錯誤；(E) Sentinel 只多佔 1 格變數，額外空間為 $O(1)$。

---

<a id="ans-sec-5"></a>

### Sec 5 解答：比較型與非比較型排序全攻略（[跳回題目](#q-sec-5)）

- **Q12. 答案：(A)** `[Medium]`
  - **解析**：（109 Q19 變體！）逐一模擬 3 回合（已由 Python 驗證）：
    - Selection Sort 3 回合：`[6, 9, 18, 45, 27, 31, 52, 34, 40]`（不符！）
    - Insertion Sort 3 回合：`[9, 18, 34, 45, 27, 31, 52, 6, 40]`（不符！）
    - Bubble Sort（最小往左）3 回合：Pass 1→`[6, 34, 18, 45, 9, 27, 31, 52, 40]`；Pass 2→`[6, 9, 34, 18, 45, 27, 31, 40, 52]`；Pass 3→**`[6, 9, 18, 34, 27, 45, 31, 40, 52]`**（**完全吻合！**）
    - Bubble Sort（最大往右）3 回合：`[9, 18, 27, 31, 6, 34, 40, 45, 52]`（不符！）
  - **干擾項解析**：(C) 最具誘惑力！因為學生看到前 3 格剛好是最小的 `6, 9, 18` 就誤選 Selection Sort，忽略了 `34, 45, 31, 40, 52` 的相對位置已被相鄰交換改變。

- **Q13. 答案：(E)** `[Hard]`
  - **解析**：對 `[19, 12, 7, 25, 4, 15, 9, 2]`（索引 `0..7`）做 `Gap = 3` 分組：
    - `idx 0, 3, 6`: `(19, 25, 9) → (9, 19, 25)`
    - `idx 1, 4, 7`: `(12, 4, 2) → (2, 4, 12)`
    - `idx 2, 5`: `(7, 15) → (7, 15)`
    - 依**欄優先**讀回：`(idx0=9, idx1=2, idx2=7, idx3=19, idx4=4, idx5=15, idx6=25, idx7=12)` = **`[9, 2, 7, 19, 4, 15, 25, 12]`**！
  - **干擾項解析**：(A) 是 `NB-CS-ERR-141` 的列優先錯讀陷阱；(C)(D)(B) 全是 `NB-CS-ERR-139, 140` 的經典原筆記錯誤——正/反序皆退化 $O(n^2)$、交換條件為 `if (i < j)`、pivot 應與較小指標 `j` 交換。

- **Q14. 答案：(E)** `[Hard]`
  - **解析**：題目要求選出**錯誤**敘述。(E) 中若整數範圍無界限（Unbounded range），Counting Sort 所需計數陣列空間與時間 $O(n+k)$ 會爆炸甚至無法配置；反而在「幾乎已排序好」的情況下應優先選 **Insertion Sort**（近 $O(n)$，對應 **115 Q10**！）。
  - **干擾項解析**：(A) 正確，$\lceil \log_2(5!) \rceil = \lceil \log_2 120 \rceil = 7$；(B) 正確，$2+2/\log_2(2\text{M})\approx 2.095$（114 Q13）；(D) 正確，桶內不穩定會破壞低位數排好的順序；(C) 正確（108 Q28）。

---

<a id="ans-sec-6"></a>

### Sec 6 解答：圖論演算法：MST 與最短路徑（[跳回題目](#q-sec-6)）

- **Q15. 答案：(D)** `[Medium]`
  - **解析**：稠密圖 $|E| = \Theta(V^2)$ 時，Prim 陣列版為 $O(V^2)$，而 Kruskal 排序所有邊需 $O(E\log E) = O(V^2 \log V)$，故 Prim 較優。
  - **干擾項解析**：(A) 違反 113 Q8：BFS 空間 $O(b^d)$ 遠大於 DFS 的 $O(bd)$；(B) 違反 `NB-CS-ERR-129`：BFS 只能解無權重圖，不能解加權 MST；(C) Prim 從已選樹拉邊連向未訪點，不會成環，不需 Union-Find；(E) Kruskal 屬 **Greedy** 非 DP。

- **Q16. 答案：(B)** `[Hard]`
  - **解析**：（已由 Python 驗證）
    - Dijkstra：彈出 `S(0)` $\to$ `A=3, B=1`；貪婪彈出並鎖定 **`B(1)`** $\to$ `C=3`；再彈出 `A(3)` 時負邊 `A→B(-4)` 雖能將 `B` 降至 `-1`，卻因 `B` 已鎖定而忽略，最終誤得 **`[0, 3, 1, 3]`**。
    - Bellman-Ford：執行鬆弛可正確經過 `S→A→B→C` 得到 `B = 3 + (-4) = -1` 與 `C = -1 + 2 = 1`，即 **`[0, 3, -1, 1]`**，且圖無負環（無環路）。
  - **干擾項解析**：(A) 誤以為 Dijkstra 也能重覆鬆弛已鎖定點（註：若改成可重複入隊的變形 SPFA-like Dijkstra，遇負環會無窮迴圈，非標準貪婪版）；(E) 圖為 DAG（有向無環圖），絕不可能有負權迴圈！

- **Q17. 答案：(B)** `[Hard]`
  - **解析**：在有向鏈 `0→3(1)→2(1)→1(1)` 中，若誤寫 `for(i) for(j) for(k)`（`NB-CS-ERR-131`），當外層 `(i=0, j=1)` 執行時，內層枚舉 `k=0,1,2,3` 需要用到 `D[0][2]` 與 `D[2][1]` 或 `D[0][3]` 與 `D[3][1]`，但這兩對當時尚未經過 `k=2, 3` 更新（皆為 `∞`），導致 **`D[0][1]` 永遠停留在 `∞`！** 正確 `for(k) for(i) for(j)` 在 `k=2` 時先建出 `D[3][1]=2`，再於 `k=3` 時建出 `D[0][2]=2` 與 `D[0][1]=3`！
  - **干擾項解析**：(A) 常見錯誤直覺（以為全掃一遍順序沒差）；(C) 是 `NB-CS-ERR-130` 的錯誤公式（正確為 $O((V+E)\log V)$）；(D) Fibonacci Heap 正確複雜度為 $O(V\log V + E)$；(E) Floyd-Warshall **可處理負權邊**，只要**沒有負權迴圈**。

---

<a id="ans-sec-7"></a>

### Sec 7 解答：貪婪壓縮：霍夫曼編碼（[跳回題目](#q-sec-7)）

- **Q18. 答案：(A)** `[Medium]`
  - **解析**：先合併最小 `A(2)+B(3)=5`，此時集合剩下 `{AB:5, C:5, D:5, E:10}`，出現三方平手！
    - 策略一（`AB + C = 10` $\to$ `D + ABC = 15` $\to$ `E + ABCD = 25`）：長度 `{E:1, D:2, C:3, A:4, B:4}`，WPL $= 10(1)+5(2)+5(3)+2(4)+3(4) = \mathbf{55}$。
    - 策略二（`C + D = 10` $\to$ `AB + CD = 15` $\to$ `E + ABCD = 25`）：長度 `{E:1, A:3, B:3, C:3, D:3}`，WPL $= 10(1)+15(3) = \mathbf{55}$。
    - 兩者 WPL 完全相等（最佳解唯一），平均長度 $= 55/25 = 2.20 < 2.5$。
  - **干擾項解析**：(C) 漏了策略一也是合法最佳樹；(B) 誤認平手會改變最佳 WPL；(D) `E` 占 40% 頻率，放於深度 2 會使總和變差。

- **Q19. 答案：(B)** `[Hard]`
  - **解析**：`{A:0, B:10, C:110, D:111}` 中無任何碼字是另一碼字的前綴，屬於合法 Prefix-free 編碼（所有符號位於滿二元樹葉節點），解碼即時唯一且無失真。
  - **干擾項解析**：
    - (A) 錯：`B:10` 是 `C:101` 的前綴（非 Prefix-free！），且 RLE 最適合連續重複字元而非隨機英文。
    - (C) 錯：`A:01` 是 `C:011` 的前綴；且 Arithmetic Coding 可將整串訊息映射到小數區間，平均單符號可達**非整數**位元。
    - (D) 錯：符號放內部節點會破壞 Prefix-free 性質，無法唯一解碼。
    - (E) 錯：1,000 個 `'A'` 用 RLE 僅需記 `(A, 1000)` 幾個位元組；Huffman 單符號至少需 1 bit（1,000 bits 起跳），反而遠不如 RLE。

---

<a id="ans-sec-8"></a>

### Sec 8 解答：終極抗遺忘專章：P、NP、NP-Complete 與 NP-Hard（[跳回題目](#q-sec-8)）

- **Q20. 答案：(D)** `[Medium]`
  - **解析**：若某問題 $X \in \text{NP-Hard} \cap NP$，則 $X$ 就是 **NP-Complete**。若找到它的多項式時間演算法（$X \in P$），因所有 $L \in NP$ 皆可歸約至 $X$，全部 NP 問題都能在多項式時間求解，從而證明 **$P = NP$**！
  - **干擾項解析**：
    - (A) 錯：**直接對應 `NB-CS-ERR-168` 原筆記致命錯誤！** NPC 屬於 NP，**驗證一定快（多項式時間）**！
    - (B) 錯：**直接對應 115 Q19 個人失誤！** NP = **Nondeterministic** Polynomial（絕非 Non-polynomial），且 $P \subseteq NP$。
    - (C) 錯：NP-Hard 未必屬於 NP（例如停機問題），未必有多項式驗證器。
    - (E) 錯：NPC 問題皆可用指數時間暴力枚舉所有候選證書求解（Decidable）。

- **Q21. 答案：(E)** `[Hard]`
  - **解析**：(1) 若 $P \ne NP$，則 $\text{NPC} \cap P = \emptyset$（**113 Q13**，反證法已證）；(2) Halting Problem 是不可判定問題，不在 NP 內（若在 NP 就必可用指數時間停機求解），但任何 NP 問題都能歸約至 Halting Problem，故屬於 **$\text{NP-Hard} \setminus NP$**。
  - **干擾項解析**：
    - (A) 錯：方向寫反！$A \le_p B$ 表示 $B$ 較難；應是「若 $B \in P$，則 $A \in P$」。
    - (B) 錯：就算 $A \le_p \text{3-SAT}$，$A$ 也可能只是 $P$ 內的簡單問題（例：排序）。
    - (D) 錯：若 $B \in P$，透過歸約可推出 $A \in P$，與 $A$ 不可判定矛盾！
    - (C) 錯：同理，說「更難的問題 $B$ 是 NP-Hard」無法推出「較簡單的問題 $A$ 也是 NP-Hard」。

- **Q22. 答案：(A)** `[Hard]`
  - **解析**：逐一檢視（對應 **108 Q25**）：
    - (i) **已解**：比較型排序緊確複雜度為 $\Theta(n\log n)$。
    - (ii) **未解**：$NP \subseteq P$（即 $P \stackrel{?}{=} NP$）仍是開放難題。
    - (iii) **已解**：$P \subseteq NP$ 恆真。
    - (iv) **已解**：答案為「是」，所有 NP 問題都能在指數時間內暴力解出，皆為 Decidable。
    - (v) **未解**：SAT 是 NPC，是否存在多項式演算法等價於 $P \stackrel{?}{=} NP$。
    - 故僅 **(i), (iii), (iv)** 確定已解決！
  - **干擾項解析**：(D) 最具誤導性——容易把 NP-Hard（含不可解的停機問題）誤當成 NP 本身而錯排掉 (iv)。

---

<a id="ans-sec-9"></a>

### Sec 9 解答：計算理論：圖靈機與停機問題（[跳回題目](#q-sec-9)）

- **Q23. 答案：(B)** `[Medium]`
  - **解析**：逐步模擬（已由 Python 驗證，`[ ]` 表讀寫頭位置）：
    - 初始：`bb[1]10bb`，狀態 `1`
    - Step 0：`(1, 1) → 寫 0, 狀態 2, R` $\to$ `bb0[1]0bb`
    - Step 1：`(2, 1) → 寫 1, 狀態 2, R` $\to$ `bb01[0]bb`
    - Step 2：`(2, 0) → 寫 1, 狀態 3, L` $\to$ `bb0[1]1bb`
    - Step 3：`(3, 1) → 寫 1, 狀態 3, L` $\to$ `bb[0]11bb`
    - Step 4：`(3, 0) → 寫 0, 狀態 4, R` $\to$ `bb0[1]1bb`
    - Step 5：`(4, 1) → 寫 0, 狀態 4, R` $\to$ `bb00[1]bb`
    - Step 6：`(4, 1) → 寫 0, 狀態 4, R` $\to$ `bb000[b]b`
    - Step 7：`(4, b) → 寫 1, 狀態 5 (HALT), S` $\to$ `bb000[1]b`
    - 最終非空白內容為 **`0001`**！
  - **干擾項解析**：(A) `0111` 是錯把狀態 4 的掃描方向想成不覆寫 `1`；(C) `0101` 是漏算狀態 3 停回最左 `0` 後右移重寫第一個 `1`；(E) 狀態 4 向右必會碰到空白 `b` 而停機。

- **Q24. 答案：(E)** `[Hard]`
  - **解析**：停機問題經對角線法證明為 **Undecidable（不可判定）**，因此不可能屬於 NP（NP 必可判定）；但所有 NP 問題皆可歸約至停機問題，故屬於 **NP-Hard**（具體在 $\text{NP-Hard} \setminus NP$）。
  - **干擾項解析**：(A) 誤把不可判定的停機問題歸為 NPC（同 `ERR-168` 混亂）；(C) 反證法必須**反著做**（預測停機就故意無窮迴圈，預測不停就停機）才能產生矛盾；(D) 圖靈機讀寫頭可**雙向左右移動**（105 Q22），且與現代電腦計算能力等價；(B) 「最多 100 步內是否停機」是**有限步數可判定**（直接模擬 100 步即可！），與無限制步數的停機問題本質不同。

- **Q25. 答案：(C)** `[Medium]`
  - **解析**：逐句核對：
    - 陳述 1：❌ **錯誤**（105 Q22, 107 Q25：圖靈機是理論模型非 IBM 硬體，且不含 Keyboard 與 Calculator）。
    - 陳述 2：✅ **正確**（Church–Turing Thesis）。
    - 陳述 3：✅ **正確**（Halting Problem 為半可判定 / Turing-recognizable）。
    - 陳述 4：✅ **正確**（112 Q17 規則表無明確 HALT 狀態，查無 `(4, 1)` 即停機）。
    - 共 **3 項正確**，故選 **(C)**。
  - **干擾項解析**：(B) 容易懷疑陳述 3（誤以為不可判定等於連 Yes 都不能確認）或懷疑陳述 4（以為一定要寫 `HALT` 字樣才能停）。

---

## 📊 本章練習題統計

| 難度 | 題數 | 題號清單 |
|:-----|:----:|:---------|
| Easy | **0** | —（本章依台聯大 A4 90+ 頂標設計，全卷 Medium–Hard） |
| Medium | **12** | Q1, Q2, Q4, Q6, Q7, Q10, Q12, Q15, Q18, Q20, Q23, Q25 |
| Hard | **13** | Q3, Q5, Q8, Q9, Q11, Q13, Q14, Q16, Q17, Q19, Q21, Q22, Q24 |
| **合計** | **25** | 覆蓋全 9 大節（含 17 項原筆記勘誤與 115 Q19 個人失誤根治） |

---

> 💡 **下一步複習建議（間隔重複 3 天半衰期防線）**：
> 1. **立刻閉卷檢驗**：觸發 **Mock Exam Generator** 出題「台聯大 A4 演算法與 P vs NP 抗遺忘微訓練卷」（重點混編 115 Q19、113 Q13、Ackermann、Floyd-Warshall `k` 順序與 Hoare Quick Sort）。
> 2. **逐節掃題強化**：觸發 **Question Sweeper** 針對標記 `[Hard]` 的 Q3, Q5, Q8, Q9, Q13, Q16, Q17, Q21, Q22, Q24 做二刷。
> 3. **考前 3 分鐘專區**：只背「`#sec-8` 紅框 3 秒防爆卡」＋「`⚠️ 原筆記勘誤總清冊`」。
