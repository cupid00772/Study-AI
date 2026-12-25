# Chapter 4: C / C++ 程式追蹤、物件導向與 Java (Programming Languages & OOP)

> 📅 生成日期：2026-12-24
> 🎯 目標考試：116 台聯大 A4 清大資工（90–95+ 頂標）
> 📂 來源檔案：
> - [Notability_CS_Question_Bank.md](./../../Reference/Transfer/Notability_PDF_計概/Notability_CS_Question_Bank.md)（`NB-CS-CON-105`–`137`、`NB-CS-CON-275`–`276`、題庫 `NB-CS-139`–`183` 與相關勘誤）
> - [歷屆計算機概論_OCR_cache.md](./../../Reference/Transfer/台聯大考古題/計算機概論/歷屆計算機概論_OCR_cache.md)（105–115 台聯大 A4 計算機概論考古題）
> - [Learning_Status.md](./../../Test_Bank/Exam_paper/Transfer/計算機概論/Learning_Status.md)（計概記憶衰減狀態與 115 實戰紀錄）
>
> 🔗 **本章定位**：在 [Learning_Status.md](./../../Test_Bank/Exam_paper/Transfer/計算機概論/Learning_Status.md) 中，本章目前狀態為 **🔴 優先修補（半衰期 5 天）**。115 Q13（C 指標）雖已答對，但 C++ `virtual` 靜動態繫結、建構／解構順序、`volatile`、`const T&` 重載、`std::move`/RVO 與 Java 動態派發極易隨時間脆化。本章所有 C／C++ 範例與練習題皆已透過 `gcc`/`g++`（MinGW GCC 6.3.0）實際編譯執行驗證，Java 程式碼透過 `javac`/`java`（JDK 25.0.2）驗證，Scheme 與遞迴邏輯透過 Python 驗證。

---

## 🗺️ 知識架構總覽 (Tree Diagram)

```mermaid
flowchart LR
    Root(["Chapter 4: 程式追蹤、OOP 與 Java"])

    Root --> Sec1["1. C 基礎、型態、巨集與流程控制"]
    Sec1 --> S1A["型態大小、LP64 與 char 號誌"]
    Sec1 --> S1B["布林、整數除法、++ 與運算子"]
    Sec1 --> S1C["if-else、continue、break 與巨集陷阱"]
    Sec1 --> S1D["EOF 回傳：scanf vs fgets"]

    Root --> Sec2["2. 指標、陣列、雙重指標與函式指標"]
    Sec2 --> S2A["指標算術與陣列名稱常數性"]
    Sec2 --> S2B["*p++ vs *++p vs ++*p vs *--p"]
    Sec2 --> S2C["雙重指標、int (*pa)[N] 與 struct ->"]
    Sec2 --> S2D["函式指標、const 三兄弟與記憶體錯誤"]

    Root --> Sec3["3. C 字串函式與緩衝區風險"]
    Sec3 --> S3A["strlen vs sizeof 與 strcmp 號誌契約"]
    Sec3 --> S3B["strcpy 與 strncpy 缺 null 風險"]
    Sec3 --> S3C["strcat 緩衝區溢位與反轉追蹤"]

    Root --> Sec4["4. 作用域、static、volatile 與遞迴"]
    Sec4 --> S4A["記憶體五區段與 static 遞迴累加"]
    Sec4 --> S4B["volatile 語意與非 thread-safe"]
    Sec4 --> S4C["參數傳遞與 value-result vs name"]
    Sec4 --> S4D["Call Stack 追蹤與 Ackermann"]

    Root --> Sec5["5. C++ 物件生命週期、參考與移動語意"]
    Sec5 --> S5A["建構、拷貝初始化與解構順序"]
    Sec5 --> S5B["Reference、new[]/delete[] 與 Template"]
    Sec5 --> S5C["std::move 與 RVO / Copy Elision"]

    Root --> Sec6["6. C++ 函式重載與預設參數歧義"]
    Sec6 --> S6A["Overload vs Override 核心區別"]
    Sec6 --> S6B["預設參數引發模糊呼叫編譯錯誤"]
    Sec6 --> S6C["int& vs const int& 重載解析"]

    Root --> Sec7["7. OOP 核心、UML 與 virtual 多型"]
    Sec7 --> S7A["封裝、低耦合高內聚與 UML 符號"]
    Sec7 --> S7B["繼承、菱形問題與成員配置"]
    Sec7 --> S7C["靜態 vs 動態繫結與虛擬解構子"]
    Sec7 --> S7D["純虛擬函式與抽象類別"]

    Root --> Sec8["8. Java OOP、轉型、介面與例外"]
    Sec8 --> S8A["Java vs C++ 對照與物件配置"]
    Sec8 --> S8B["Override 權限與動態派發"]
    Sec8 --> S8C["Upcasting、Downcasting 與 Interface"]
    Sec8 --> S8D["try-catch-finally 與 PriorityQueue"]

    Root --> Sec9["9. 語言演進、四大典範與 Scheme"]
    Sec9 --> S9A["1GL-4GL 與三大控制結構"]
    Sec9 --> S9B["四大典範與 Java Hybrid 定位"]
    Sec9 --> S9C["Scheme car / cdr / cons / cond 追蹤"]

    %% 節點點擊跳轉事件
    click Sec1 href "#sec-1" "👉 點擊前往 1. C 基礎、型態、巨集與流程控制"
    click Sec2 href "#sec-2" "👉 點擊前往 2. 指標、陣列、雙重指標與函式指標"
    click Sec3 href "#sec-3" "👉 點擊前往 3. C 字串函式與緩衝區風險"
    click Sec4 href "#sec-4" "👉 點擊前往 4. 作用域、static、volatile 與遞迴"
    click Sec5 href "#sec-5" "👉 點擊前往 5. C++ 物件生命週期、參考與移動語意"
    click Sec6 href "#sec-6" "👉 點擊前往 6. C++ 函式重載與預設參數歧義"
    click Sec7 href "#sec-7" "👉 點擊前往 7. OOP 核心、UML 與 virtual 多型"
    click Sec8 href "#sec-8" "👉 點擊前往 8. Java OOP、轉型、介面與例外"
    click Sec9 href "#sec-9" "👉 點擊前往 9. 語言演進、四大典範與 Scheme"
```

<a id="tree-diagram"></a>

### 🎯 本章學習進度檢核 (完成後打勾，建立成就反饋)

- [ ] [1. C 語言基礎、型態、`char` 號誌與巨集陷阱](#sec-1)
- [ ] [2. 指標、陣列常數性、雙重指標與函式指標](#sec-2)
- [ ] [3. C 字串函式與緩衝區風險](#sec-3)
- [ ] [4. 作用域、生命週期、`static`/`volatile`、參數傳遞與遞迴追蹤](#sec-4)
- [ ] [5. C++ 建構子、解構子、拷貝、參考與 `std::move`/RVO](#sec-5)
- [ ] [6. C++ 函式重載、`const T&` 與預設參數歧義](#sec-6)
- [ ] [7. 物件導向核心：封裝、繼承、UML 與 `virtual` 多型](#sec-7)
- [ ] [8. Java OOP、轉型規則、介面與例外處理](#sec-8)
- [ ] [9. 程式語言演進、四大典範與 Scheme 追蹤](#sec-9)

---

## 📖 知識點教材

<a id="sec-1"></a>
### 1. C 語言基礎、型態、`char` 號誌與巨集陷阱 (C Basics, Types, Macros & Control Flow)

#### 📌 核心概念
> - **資料型態與平台相依性（Data Types & Platform Dependency）**：C 標準（ISO C）並未鎖死所有整數型態的精確位元數，僅保證最小範圍與相對大小（`sizeof(char) == 1 ≤ sizeof(short) ≤ sizeof(int) ≤ sizeof(long) ≤ sizeof(long long)`）。特別地：
>   1. **指標大小（Pointer Size）**：在同一目標架構下，**所有資料指標大小完全相等**（例如 `sizeof(int*) == sizeof(float****)`），因為指標儲存的是記憶體位址（32-bit 系統為 4 Bytes；64-bit 系統為 8 Bytes）〔**台聯 113 Q3**〕。
>   2. **`long` 在 64-bit 系統的差異**：Linux/macOS 採 **LP64**（`int`=4B, `long`=8B, pointer=8B）；Windows 採 **LLP64**（`int`=4B, `long`=4B, `long long`=8B, pointer=8B）。
>   3. **`char` 的預設號誌（Signedness of `char`）**：在標準 C 中，未加 `signed`/`unsigned` 修飾的 `char` 究竟是有號或無號，屬於 **實作定義（Implementation-defined）**（多數 x86 GCC 預設為 signed，ARM Linux 常見 unsigned）〔**台聯 114 Q11**〕。這也是為何 `getchar()` 必須回傳 `int` 而非 `char`（以區分 `0xFF` 與 `EOF = -1`）。
> - **布林判斷、整數除法與轉型**：C 語言條件判斷中，`0` 為 False，**任何非 `0` 值皆為 True**（不限於 `1`）；C89 無內建 `bool` 關鍵字，C99 起需引入 `<stdbool.h>`（或使用 `_Bool`）。整數間的 `/` 為**向零截斷（Truncation toward zero）**；若其中一運算元為浮點數（如 `int / float`），整數會先經一般算術轉換（Usual Arithmetic Conversions）升級為浮點數再相除，例如 `10 / 4.2` 得到浮點值，而 `(int)(10 / 4.2)` 則截斷為 `2`〔**台聯 105 Q14**〕。
> - **前／後置遞增遞減與運算子分類**：
>   - 前置式（Prefix `++a`, `--a`）：先更新變數，再以更新後的值參與求值。
>   - 後置式（Postfix `a++`, `a--`）：先以原值參與求值，再更新變數（側效應須於下個序列點 Sequence Point 前完成；**切忌在同一運算式內多次修改同一純量變數**，否則為未定義行為 UB）。
>   - **運算子分類**：`==, !=, <, <=, >, >=` 為關係運算子（Relational Operators）；`!, &&, ||` 為邏輯運算子（Logical Operators），具**短路求值（Short-circuit Evaluation）**特性；`&, |, ^, ~, <<, >>` 為位元運算子（Bitwise Operators）。
> - **流程控制與 Dangling Else**：`switch(expr)` 依整數常數跳轉對應 `case`（漏寫 `break;` 會發生 **Fall-through**）；迴圈內 `continue` 僅跳過本回合剩餘敘述並**繼續執行遞增更新式與下一輪條件檢查**〔**台聯 114 Q24**〕，`break` 則直接跳出最內層迴圈。無大括號時，`else` 永遠配對**最近且尚未配對的 `if`**（Dangling Else Rule）。
> - **前置處理器巨集（Preprocessor Macro）**：`#define` 僅進行**純文字替換（Textual Substitution）**，完全不理解運算子優先權。若參數或巨集整體未加括號（例如 `#define M1(a,b) a*b`），展開後會因優先權錯位產生完全錯誤的算術結果〔**台聯 107 Q16**〕。
> - **輸入函式 EOF 回傳規則**：`scanf`、`getchar`、`fgetc` 遇檔案結尾（EOF）或讀取錯誤時回傳 **`EOF`（通常為 `-1`）**；`fgets`、`gets`（C11 已移除）遇 EOF 或錯誤時回傳 **`NULL`**〔**台聯 113 Q3**〕。

#### 📐 語法規則 / 求值流程
> - **常見資料型態大小對照（Byte）**：
>
>   | 型態 | 32-bit (ILP32) | 64-bit Linux/macOS (LP64) | 64-bit Windows (LLP64) | 備註 |
>   |:-----|:--------------:|:-------------------------:|:----------------------:|:-----|
>   | `bool` / `_Bool` / `char` | 1 | 1 | 1 | `char` 號誌為 implementation-defined |
>   | `short` | 2 | 2 | 2 | 至少 16 bits |
>   | `int` / `float` | 4 | 4 | 4 | `float` 僅約 24-bit 尾數精度 |
>   | `long` | 4 | **8** | **4** | 跨平台考題高頻陷阱 |
>   | `long long` / `double` | 8 | 8 | 8 | 至少 64 bits |
>   | `T*`（任意指標） | **4** | **8** | **8** | `sizeof(int*) == sizeof(float****)` |
>
> - **位元移位等價關係（未溢位前提）**：
>   - 左移：$x \ll n \equiv x \times 2^n$（右補 0；對負有號數左移屬 UB）。
>   - 右移：算術右移（Arithmetic Right Shift）時正數左補 0、負數左補 1（例如 4-bit `-4 >> 2`: `1100 -> 1111 = -1`）。對負有號整數執行 `>>` 在 C 標準中屬 **implementation-defined**（x86/ARM 主流架構採算術右移）。
> - **巨集展開三步法**：
>   1. **原樣代換**：把引數文字直接貼入巨集定義（不先計算引數值！）。
>   2. **套用優先權**：依 C 運算子優先權（括號 → 單目 → `* / %` → `+ -` → 移位 → 關係 → 邏輯）重新斷句。
>   3. **防錯修正寫法**：每個參數與整體皆加括號，如 `#define PROD(a, b) ((a) * (b))`（仍需防引數帶 `++` 的重複求值副作用，C++/C99 優先改用 `inline` 函式）。
> - **短路求值規則**：
>   - `A && B`：若 `A == 0`（False），`B` **完全不執行**（包含 `++c` 等副作用）。
>   - `A || B`：若 `A != 0`（True），`B` **完全不執行**。

#### 💡 重要觀念提醒
> | 易混淆配對 | 錯誤認知（陷阱） | 正確理解 |
> |:-----------|:-----------------|:---------|
> | `if (n = 4)` vs `if (n == 4)` | 以為是在比較 `n` 是否等於 `4` | `=` 是**賦值**，運算式結果為 `4`（非 0 → True），改寫了 `n` 且短路跳過後續 `else if`！ |
> | `scanf` vs `fgets` 遇 EOF | 以為全部都回傳 `NULL` 或都回傳 `EOF` | `scanf`/`getchar` → **`EOF`（-1）**；`fgets` → **`NULL`**〔**台聯 113 Q3**〕 |
> | `char` 預設號誌 | 認定 `char` 永遠是 `signed`（`-128..127`） | 標準 C 規定為 **implementation-defined**〔**台聯 114 Q11**〕 |
> | `#define SQ(x) x*x` | `SQ(2+3)` 先算 `5*5 = 25` | 純文字展開 `2+3*2+3 = 11`〔**台聯 107 Q16**〕 |
> | `int` 轉 `float` | 認定同為 4 bytes 不會失真 | 嚴格來說 `int` 有 31 位數值精度，`float` 僅 24 位尾數，大於 $2^{24}$ 會掉精度（但一般計概選擇題比較容量截斷時常選 `int -> char`，見 `NB-CS-183`） |
> | `for(;;);` | 認為會立刻當機（crash） | 為合法的無限迴圈（Infinite Loop），單純占用 CPU 而非記憶體崩潰〔**台聯 113 Q3**〕 |
>
> - **原筆記勘誤警示**：
>   - **`NB-CS-ERR-029`**：原筆記稱 C 中 `0: False / 1: True`；正確為 **`0` 為 False，任何「非 0」值皆為 True**（且傳統 C89 無 `bool` 關鍵字）。
>   - **`NB-CS-ERR-033`**：`if (n = 0) ... else if (n = 4) n = 6; else if (n = 6) n = 8;` 中，第二條件成立並執行 `n = 6` 後會**直接離開整條 `if-else` 鏈**，不會再進第三個 `else if`；另 Dangling Else 內層未執行是因為外層 `else if (a == 0)` 為假，而非 `a = 1` 為假。
>   - **`NB-CS-ERR-034`**：`!`、`&&`、`||` 屬於**邏輯運算子（Logical Operators）**，並非「關係運算子（Relational Operators）」。
> - **考古題驗證連結**：**107 Q16**（`M1(a,b) a*b` 與 `M2(a,b) (a)+b` 在 `n1=2, n2=3` 展開為 `2 - 3*3 - 2*(2+3) + 2*3 = 2 - 9 - 10 + 6 = -11`）；**114 Q24**（兩層 `0..2` 迴圈跳過 `i == j`，剩 `(0,2)` 與 `(2,0)` 滿足 `(i+j)%2 == 0`，共 `2` 次）。
>
> 🔗 **關聯**：Chapter 1 — 二補數表示法與算術右移、IEEE 754 `float` 尾數精度；Chapter 2 — 記憶體對齊（Alignment）與定址寬度。

#### 📊 範例
> **題目**：追蹤下列 C 程式的輸出結果（已以 `gcc -std=c11` 驗證）：
> ```c
> #include <stdio.h>
> #define PROD(a, b) a * b
> int main(void) {
>     int x = 3, y = 4, sum = 0;
>     int m = PROD(x + 1, y - 1);
>     int n = 0;
>     if (n = 0) n = 10;
>     else if (n = 2) n = 20;
>     else n = 30;
>     for (int i = 1; i <= 5; i++) {
>         if (i == 3) continue;
>         sum += i;
>     }
>     int r = (10 / 4) + (x++) + (++y);
>     printf("m=%d n=%d sum=%d r=%d x=%d y=%d", m, n, sum, r, x, y);
>     return 0;
> }
> ```
> **逐步解題**：
> 1. `m = PROD(x + 1, y - 1)` → 純文字展開為 `x + 1 * y - 1` = `3 + (1 * 4) - 1` = **`6`**（而非 `(3+1)*(4-1) = 12`）。
> 2. `if (n = 0)` 將 `n` 設為 `0`（False），跳至 `else if (n = 2)` 將 `n` 設為 `2`（非 0 → True），執行 `n = 20` 並結束整條 `if-else` 鏈（跳過 `else`），故 `n = 20`。
> 3. `for` 迴圈：`i = 3` 執行 `continue` 跳過累加，仍執行 `i++`；故 `sum = 1 + 2 + 4 + 5 = 12`。
> 4. `r = (10 / 4) + (x++) + (++y)`：`10 / 4` 整數除法為 `2`；`x++` 先取原值 `3`（之後 `x` 變 `4`）；`++y` 先加 1 變 `5` 再取值 `5`。`x` 與 `y` 是不同變數，無序列點 UB；故 `r = 2 + 3 + 5 = 10`，`x = 4, y = 5`。
>
> **最終輸出**：`m=6 n=20 sum=12 r=10 x=4 y=5`

<a id="q-sec-1"></a>
#### ✏️ 練習題

**Q1.** 下列關於標準 C 語言基礎規格的敘述，何者**正確**？ `[Medium]`
(A) 在任何符合 ISO C 標準的編譯器上，未加修飾詞的 `char` 預設皆為 `signed char`（範圍 `-128` 至 `127`）
(B) 在 64-bit 系統上，`sizeof(int*)` 通常小於 `sizeof(double****)`
(C) 當輸入遇到檔案結尾（EOF）時，`scanf` 回傳 `EOF`，而 `fgets` 回傳 `NULL`
(D) 在 C 語言條件式 `if (x)` 中，只有 `x == 1` 會被判定為 True，其餘值（如 `x == -3`）皆為 False
(E) 撰寫 `for (;;);` 會因為耗盡 Call Stack 而在數分鐘內造成程式崩潰（Stack Overflow）

**Q2.** 執行下列 C 程式片段後，螢幕輸出為何？ `[Hard]`
```c
#include <stdio.h>
int main(void) {
    int sum = 0, k = 0;
    for (int i = 1; i <= 6; i++) {
        if (i == 2 || i == 5) continue;
        sum += i;
    }
    if (k = 0) sum += 100;
    else if (k = 3) sum += (7 / 2) + (1 << 3);
    else sum += 50;
    printf("%d %d", sum, k);
    return 0;
}
```
(A) `25 3`
(B) `25 0`
(C) `26 3`
(D) `75 3`
(E) `14 3`

**Q3.** 執行下列含前置處理器巨集與短路求值的 C 程式片段後，螢幕輸出為何？ `[Hard]`
```c
#include <stdio.h>
#define SQ(x) x * x
#define TWICE(a) (a) + (a)
int main(void) {
    int a = 2, b = 3;
    int r1 = SQ(a + b);
    int r2 = 3 * TWICE(a + 1);
    int c = 0;
    int cond = (a == 2) || (++c > 0);
    int cond2 = (a != 2) && (++c > 0);
    printf("r1=%d r2=%d c=%d cond=%d cond2=%d", r1, r2, c, cond, cond2);
    return 0;
}
```
(A) `r1=25 r2=18 c=2 cond=1 cond2=0`
(B) `r1=11 r2=18 c=1 cond=1 cond2=0`
(C) `r1=11 r2=12 c=0 cond=1 cond2=0`
(D) `r1=11 r2=12 c=1 cond=1 cond2=0`
(E) `r1=25 r2=12 c=0 cond=1 cond2=0`

👉 [查看本節練習題答案與詳細解析](#ans-sec-1)

---

<a id="sec-2"></a>
### 2. 指標、陣列常數性、雙重指標與函式指標 (Pointers, Arrays & Function Pointers)

#### 📌 核心概念
> - **指標（Pointer）與取址／解參考**：`&x` 取得變數 `x` 的記憶體位址（Address-of）；`*p` 讀取或寫入指標 `p` 所指向位址的內容（Dereference / Indirection）。若指標被設為 `NULL`/`nullptr` 代表不指向任何有效物件；**解參考空指標屬於未定義行為（UB）**。
> - **指標算術（Pointer Arithmetic）**：對 `T *p` 執行 `p + k`，位址實際前進 **$k \times \text{sizeof}(T)$** Bytes，而非前進 $k$ Bytes〔**台聯 109 Q12**〕；同陣列中兩指標相減 `q - p` 得到的是**相隔的元素個數**（型別 `ptrdiff_t`），而非 Byte 差〔**台聯 106 Q15**〕。
> - **陣列退化（Array Decay）與常數性**：陣列名稱 `A` 在多數運算式中退化為指向首元素 `&A[0]` 的指標值，但 `A` 本身**不是可修改的左值（non-modifiable lvalue）**。因此 `*(A + 1)` 合法（僅計算暫時位址），而 `*(A++)` 或 `A = p;` 皆為 **Compile Error**！注意二維陣列 `int ar2[2][3];` 退化後型別為 **`int (*)[3]`（指向「含 3 個 int 之陣列」的指標）**，而非 `int **`！〔**台聯 108 Q23**〕
> - **指標＋遞增／遞減優先權**：後置 `++`/`--` 的優先權**高於**單目 `*`；前置 `++`/`--` 與單目 `*` 同優先權且**由右至左結合（Right-to-left）**。
> - **結構指標與成員存取**：`p->x` 等價於 `(*p).x`；因此 `(&q)->x` 合法且等價於 `q.x`〔**台聯 109 Q11**〕。
> - **函式指標（Function Pointer）**：`void (*fp)(int *) = func;` 代表 `fp` 是一個「指向『接收 `int*`、回傳 `void` 之函式』的指標」，呼叫寫作 `fp(&x)` 或 `(*fp)(&x)`〔**台聯 111 Q25**〕。**注意括號**：`void *fp(int *)` 是回傳 `void*` 的函式宣告，與函式指標完全不同。
> - **`const` 指標三兄弟（從右往左讀）**：
>   - `const int *p`（等價 `int const *p`）：指向**常數整數**的指標 — **值不可改（`*p = 1` 錯），指標可改（`p = &y` 對）**。
>   - `int * const p`：指向整數的**常數指標** — **指標不可改（`p = &y` 錯），值可改（`*p = 1` 對）**。
>   - `const int * const p`：兩者皆不可改。
> - **三大動態記憶體錯誤**：
>   1. **懸掛指標（Dangling Pointer）**：指向已釋放（`delete`/`free` 後未設 `nullptr`）或已失效作用域的區域變數位址（如 `return &local;`）。
>   2. **記憶體洩漏（Memory Leak）**：`malloc`/`new` 配置於 Heap 後覆蓋指標或離開函式未釋放，導致可用記憶體持續流失。
>   3. **釋放不匹配（Freeing Mismatch）**：必須成對使用 `malloc/calloc/realloc ↔ free`、`new ↔ delete`、`new[] ↔ delete[]`。

#### 📐 語法規則 / 優先權對照表
> - **指標算術公式**：
>   $$\text{Addr}(p + k) = \text{Addr}(p) + k \cdot \text{sizeof}(T), \qquad q - p = \frac{\text{Addr}(q) - \text{Addr}(p)}{\text{sizeof}(T)}$$
> - **六大高頻運算式拆解（設 `p` 指向陣列元素）**：
>
>   | 運算式 | 等價解析 | 求值結果 | 副作用（哪個被改？） |
>   |:-------|:---------|:---------|:---------------------|
>   | `*p++` / `*(p++)` | 先讀 `*p`，再 `p = p + 1` | 舊位置的值 | **指標 `p` 移動** |
>   | `*++p` | 先 `p = p + 1`，再讀 `*p` | 新位置的值 | **指標 `p` 移動** |
>   | `*--p` | 先 `p = p - 1`，再讀 `*p` | 前一格的值 | **指標 `p` 左移** |
>   | `++*p` | 先對 `*p` 加 1，再回傳新值 | 舊位置值 `+ 1` | **所指變數值變大**（`p` 不動） |
>   | `--*p` | 先對 `*p` 減 1，再回傳新值 | 舊位置值 `- 1` | **所指變數值變小**（`p` 不動） |
>   | `(*p)++` | 先取 `*p` 原值，再對 `*p` 加 1 | 舊位置原值 | **所指變數值變大**（`p` 不動） |
>
> - **雙重指標解題法（Value / Address 對照表）**：遇到 `int a = 35; int *b = &a; int **c = &b;` 時畫出表格：
>
>   | 變數 | 自身位址 (`&`) | 儲存內容 (Value) | `*` 解一次 | `**` 解兩次 |
>   |:----:|:--------------:|:----------------:|:----------:|:-----------:|
>   | `a` | `5k` | `35` | —（非指標） | — |
>   | `b` | `6k` | `5k` | `35` | — |
>   | `c` | `7k` | `6k` | `5k` (`= b`) | `35` (`= a`) |
>
>   口訣：`*` 向右跳到目標格取內容；`&` 向下看自己位址；`&*c` 等價於 `c`（`6k`）。

#### 💡 重要觀念提醒
> - **台聯 111 Q25 的進階警示（`(*in--)++` 優先權與 UB）**：
>   ```c
>   void f(char *in) { (*in--)++; }
>   void (*p)(char *) = f;
>   char c = 48; p(&c); p(&c); printf("%d", c);
>   ```
>   1. 優先權：`*in--` 等價於 `*(in--)`（先取舊 `in` 解參考得 `c`，再把區域指標 `in` 往回減 1），接著外層 `++` 將 `c` 加 1。在平坦記憶體（x86 GCC）實測輸出 `50`。
>   2. **標準 C 的 UB 警告**：雖然 `in`（指標）與 `c`（被指物件）是不同純量，未違反 sequence-point，但對單一純量物件 `c` 計算 **`&c - 1`（指向物件開頭「之前」一格）**在 ISO C（C11 §6.5.6/8）屬於**未定義行為（Undefined Behavior）**！（標準僅允許 one-past-the-end `&c + 1`，不允許 one-before-the-start。）
> - **台聯 108 Q24 陷阱提醒**：`pr("Ho Ho Ho!")` 中 `while (*pc) putchar(*pc++);` 結束時，`pc` 停在 **`'\0'`**，因此緊接的 `do { putchar(*--pc); } while (pc - str);` 第一個印出的是 **`'!'`**（造成雙驚嘆號 `Ho Ho Ho!!oH oH oH`），而 `pc - str` 正是檢查 `pc != str`（是否退回字串開頭）。
> - **原筆記勘誤警示**：
>   - **`NB-CS-ERR-030`**：連續追蹤指標時，第 7 小題 `*(++ptr)` 已使 `ptr` 前進至 `s+3`，故第 8 小題 `*(ptr+1)` 應為 `*(s+4) = 5`（非 `4`）；且 C 標準函式庫輸出字串為 `puts(s)`（不是 `put(s)`）。
>   - **`NB-CS-ERR-031`**：`new`/`free` 或 `new[]`/`delete` 混用（Freeing Mismatch）**編譯器通常不會強制報錯阻擋**（最多發警告），而是在執行期引發 **Undefined Behavior / Heap 損毀**。
>   - **`NB-CS-ERR-032`**：原筆記誤寫 `int **c = &c;`（型別不合無法編譯），依表格與答案應為 **`int **c = &b;`**。
> - **其他考古題連結**：**106 Q13**（`10 * (*s / *t) + 7 = 10 * (10 / 6) + 7 = 17`）；**107 Q28**（`x = y; *x = 3; *y = 4;` 使 `x, y` 同指 `b`，`a=1, b=4, *x=4, *y=4`）；**105 Q28**（注意 `NULL` 是 0 而非 1、`&` 才是取址、`*` 才是解參考）；**115 Q13**（`update(a + 1)` 透過指標算術修改 `a[2]`，輸出 `2 3 12 5 12`）。

#### 📊 範例
> **題目**：追蹤下列 C 程式的輸出結果（已以 `gcc -std=c11` 驗證）：
> ```c
> #include <stdio.h>
> int main(void) {
>     int arr[5] = {10, 20, 30, 40, 50};
>     int *p = arr;
>     int v1 = *p++;
>     int v2 = (*p)++;
>     int v3 = ++*p;
>     int v4 = *++p;
>     int diff = (arr + 4) - p;
>     printf("%d %d %d %d %d | arr=%d,%d,%d,%d,%d",
>            v1, v2, v3, v4, diff, arr[0], arr[1], arr[2], arr[3], arr[4]);
>     int a = 7, *pa = &a, **ppa = &pa;
>     **ppa += 5;
>     printf(" | a=%d *pa=%d **ppa=%d", a, *pa, **ppa);
>     return 0;
> }
> ```
> **逐步解題**：
> 1. 初始 `p = &arr[0]`。
> 2. `v1 = *p++`：取 `arr[0] = 10`，再將 `p` 移至 `&arr[1]`。
> 3. `v2 = (*p)++`：取 `arr[1] = 20`，再將 `arr[1]` 加 1 為 `21`（`p` 仍在 `&arr[1]`）。
> 4. `v3 = ++*p`：先將 `arr[1]` 加 1 為 `22`，回傳 `22`（`p` 仍在 `&arr[1]`）。
> 5. `v4 = *++p`：先將 `p` 移至 `&arr[2]`，再取 `arr[2] = 30`。
> 6. `diff = (arr + 4) - p = &arr[4] - &arr[2] = 2`（相隔 2 個 `int` 元素）。
> 7. `**ppa += 5` 直接修改 `a` 為 `7 + 5 = 12`，故 `a`, `*pa`, `**ppa` 皆為 `12`。
>
> **最終輸出**：`10 20 22 30 2 | arr=10,22,30,40,50 | a=12 *pa=12 **ppa=12`

<a id="q-sec-2"></a>
#### ✏️ 練習題

**Q4.** 追蹤下列 C 程式片段，並判斷執行輸出為何？另外若在 `main` 中補寫 `*(a++) = 0;` 會發生什麼事？ `[Medium]`
```c
#include <stdio.h>
int tweak(int *p) {
    int t = *p;
    *p++ = t * 2;
    *p += *(p - 1);
    return *(p + 1);
}
int main(void) {
    int a[5] = {1, 3, 5, 7, 9};
    int r = tweak(a + 1);
    printf("%d %d %d %d %d | r=%d", a[0], a[1], a[2], a[3], a[4], r);
    return 0;
}
```
(A) `1 6 11 7 9 | r=7`；補寫 `*(a++) = 0;` 會編譯錯誤
(B) `1 6 8 7 9 | r=7`；補寫 `*(a++) = 0;` 會編譯錯誤
(C) `1 6 11 7 9 | r=9`；補寫 `*(a++) = 0;` 可合法編譯
(D) `2 3 5 7 9 | r=5`；補寫 `*(a++) = 0;` 會執行期當機
(E) `1 6 11 7 9 | r=7`；補寫 `*(a++) = 0;` 會改變 `a[0]` 為 `0`

**Q5.** 設有下列 C 語言宣告：
```c
int *pt;
int (*pa)[3];
int ar1[3] = {1, 2, 3};
int ar2[2][3] = {{1, 2, 3}, {4, 5, 6}};
int **p2;
```
下列哪一項賦值**型別不相容（在 `-Werror` 下編譯失敗）**？ `[Hard]`
(A) `pt = ar1;`
(B) `pa = ar2;`
(C) `p2 = &pt;`
(D) `p2 = ar2;`
(E) `*p2 = ar1;`（假設前一行已執行 `p2 = &pt;`）

**Q6.** 追蹤下列含函式指標與結構指標的 C 程式，輸出為何？ `[Hard]`
```c
#include <stdio.h>
struct Item { int val; };
void step(int *p) {
    (*p) += 2;
    *(p + 1) -= 1;
}
int main(void) {
    int arr[3] = {10, 20, 30};
    struct Item it = {5};
    struct Item *pit = &it;
    void (*fp)(int *) = step;
    fp(arr);
    fp(arr + 1);
    pit->val += (*(&arr[1]));
    printf("%d %d %d %d", arr[0], arr[1], arr[2], pit->val);
    return 0;
}
```
(A) `12 19 29 24`
(B) `12 21 29 26`
(C) `12 22 29 27`
(D) `10 21 29 26`
(E) `12 21 30 26`

👉 [查看本節練習題答案與詳細解析](#ans-sec-2)

---

<a id="sec-3"></a>
### 3. C 字串函式與緩衝區風險 (C Strings & Buffer Safety)

#### 📌 核心概念
> - **C 字串的本質**：C 語言沒有原生 `String` 型別，而是以**空字元 `'\0'`（ASCII 碼 `0`）結尾的字元陣列（Null-terminated Character Array）**表示。
> - **`<string.h>` 五大核心函式**：
>   1. `strlen(s)`：計算從 `s` 起至 `'\0'` **之前**的字元數（含空白與標點，**不含 `'\0'`**），回傳型別為 `size_t`（建議搭配 `%zu`）。若 `s` 為陣列 `char s[] = "abc";`，則 `strlen(s) == 3`，而 **`sizeof(s) == 4`**（含 `'\0'`）；若 `char *p = s;`，則 `sizeof(p)` 是**指標大小（4 或 8 Bytes）**而非字串長度！
>   2. `strcpy(dest, src)`：複製 `src` **連同 `'\0'`** 至 `dest`；**不檢查 `dest` 容量**，空間不足即發生緩衝區溢位（Buffer Overflow）。
>   3. `strncpy(dest, src, n)`：最多複製 `n` 個字元至 `dest`。**致命高頻陷阱**：若 `strlen(src) >= n`，**`strncpy` 不會自動在 `dest[n]` 補上 `'\0'`**！若 `dest` 未歸零或未手動補 `dest[n] = '\0'`，後續 `printf("%s", dest)` 會越界讀取垃圾值（UB）。（反之若 `strlen(src) < n`，會用 `'\0'` 補滿剩餘長度至 `n`。）
>   4. `strcat(dest, src)`：找到 `dest` 的 `'\0'` 後，將 `src` 覆寫接上並補新 `'\0'`。若 `dest` 宣告為 `char s[] = "abc";`（固定只有 4 Bytes），直接呼叫 `strcat(s, "def")` 必定造成 **Buffer Overflow / UB**！
>   5. `strcmp(s1, s2)`：依 `unsigned char` 值（一般 ASCII 碼）逐字元比較；相等回傳 `0`、`s1 > s2` 回傳**正整數（`> 0`）**、`s1 < s2` 回傳**負整數（`< 0`）**。**標準不保證一定回傳 `-1` 或 `+1`**，故不可寫 `strcmp(a, b) == -1`！

#### 📐 語法規則 / 安全檢核表
> | 函式 | 是否保證 `dest` 結尾有 `'\0'` | 是否檢查目標容量 | 常見正確寫法 |
> |:-----|:------------------------------:|:----------------:|:-------------|
> | `strlen(s)` | 要求 `s` 必有 `'\0'` | — | `printf("%zu", strlen(s));` |
> | `strcpy(d, s)` | 是 | **否** | 確保 `sizeof(d) >= strlen(s) + 1` |
> | `strncpy(d, s, n)` | **否！（若 `strlen(s) >= n`）** | 限複製 `n` 字元 | `strncpy(d, s, n); d[n] = '\0';` |
> | `strcat(d, s)` | 是 | **否** | 確保 `sizeof(d) >= strlen(d) + strlen(s) + 1` |
> | `strcmp(a, b)` | 要求兩者皆有 `'\0'` | — | 用 `< 0`、`== 0`、`> 0` 判斷 |
>
> - **字元陣列 vs 字串常值指標**：
>   - `char s[] = "Hello";`：字串複製在 Stack 陣列中，**可以修改**（如 `++*p;`、`s[1] = 'X';`）。
>   - `char *p = "Hello";`：指向唯讀區（`.rodata`）的字串常值，試圖修改 `*p = 'X'` 屬於 **Undefined Behavior（常見 Segfault）**！

#### 💡 重要觀念提醒
> - **原筆記勘誤警示**：
>   - **`NB-CS-ERR-035`**：(1) 換行跳脫字元必須寫反斜線 **`\n`**，原筆記寫成 `/n` 會印出字面上的斜線與 `n`；(2) `strncpy(t, s, 8);` 在 `s = "String copy"`（長度 11 ≥ 8）且 `t[20]` 未初始化時**不會補 `'\0'`**，直接 `printf("%s", t)` 屬 **UB**（並非保證印出 `String c`）。
>   - **`NB-CS-ERR-036`**：(1) `char s[] = "abc";` 僅 4 Bytes，直接 `strcat(s, "def")` 為 **Buffer Overflow / UB**（必須預留如 `char s[20] = "abc";`）；(2) C 語言沒有 `elseif` 關鍵字，必須中間加空格寫成 **`else if`**。
> - **考古題連結**：**台聯 107 Q17** — `fun1(char *a)` 從索引 **`i = 1`**（不是 `0`！）與 `j = strlen(a) - 1` 開始交換 `"ABCDE"`：首字元 `'A'` 不動，`i=1, j=4` 換 `B↔E` → `"AECDB"`，`i=2, j=3` 換 `C↔D` → **`"AEDCB"`**！讀題時務必緊盯起始索引。

#### 📊 範例
> **題目**：追蹤下列 C 程式的輸出結果（已以 `gcc -std=c11` 驗證）：
> ```c
> #include <stdio.h>
> #include <string.h>
> int main(void) {
>     char src[] = "Algorithm";
>     char dst[20];
>     strncpy(dst, src, 4);
>     dst[4] = '\0';
>     strcat(dst, "Lab");
>     printf("len=%zu sz_src=%zu dst=%s cmp=%d",
>            strlen(dst), sizeof(src), dst, strcmp("Lab", "Law") < 0 ? -1 : 1);
>     return 0;
> }
> ```
> **逐步解題**：
> 1. `src[] = "Algorithm"` 共 9 個字母加 1 個 `'\0'`，故 `sizeof(src) = 10`。
> 2. `strncpy(dst, src, 4)` 複製 `"Algo"`（因 `9 >= 4` 不自動補 `'\0'`），緊接著手動執行 `dst[4] = '\0'` 確保字串安全終止。
> 3. `strcat(dst, "Lab")` 將 `"Lab\0"` 接於 `dst[4]`，得到 `"AlgoLab"`（空間 20 足夠，無溢位），`strlen(dst) = 7`。
> 4. `strcmp("Lab", "Law")`：前 2 字元相同，`'b'` (98) `<` `'w'` (119)，回傳 `< 0`，三元運算式輸出 `-1`。
>
> **最終輸出**：`len=7 sz_src=10 dst=AlgoLab cmp=-1`

<a id="q-sec-3"></a>
#### ✏️ 練習題

**Q7.** 假設在 **32-bit 環境**（指標占 4 Bytes）執行下列 C 程式，輸出為何？若改在 64-bit 環境執行，哪一個數字會改變？ `[Medium]`
```c
#include <stdio.h>
#include <string.h>
int main(void) {
    char s[] = "NTHU CS";
    char *p = s;
    printf("strlen=%zu sz_s=%zu sz_p=%zu cmp=%d",
           strlen(s), sizeof(s), sizeof(p), strcmp("AB", "AC") < 0 ? -1 : 1);
    return 0;
}
```
(A) `strlen=7 sz_s=8 sz_p=4 cmp=-1`；64-bit 下 `sz_p` 變為 `8`
(B) `strlen=6 sz_s=7 sz_p=4 cmp=-1`；64-bit 下 `sz_s` 變為 `8`
(C) `strlen=7 sz_s=8 sz_p=8 cmp=1`；64-bit 下全部不變
(D) `strlen=7 sz_s=7 sz_p=4 cmp=-1`；64-bit 下 `sz_p` 變為 `8`
(E) `strlen=8 sz_s=8 sz_p=4 cmp=-1`；64-bit 下 `strlen` 變為 `8`

**Q8.** 考慮函式 `rev_mid` 與兩個安全性敘述： `[Hard]`
```c
void rev_mid(char *s) {
    int i = 1, j = (int)strlen(s) - 2;
    while (i < j) {
        char tmp = s[i]; s[i] = s[j]; s[j] = tmp;
        i++; j--;
    }
}
```
若對 `char buf[] = "SYSTEM";` 呼叫 `rev_mid(buf);`，則：(1) `buf` 內容變成什麼？(2) 下列關於 `strncpy` / `strcat` 的敘述何者**正確**？
(A) `METSYS`；`strncpy(d, "ABCDEF", 3)` 在 `d` 未初始化時必定安全補上 `'\0'`
(B) `SETSYM`；對 `char a[] = "hi";` 呼叫 `strcat(a, "!");` 會發生 Buffer Overflow / UB
(C) `SYTSEM`；對 `char a[] = "hi";` 呼叫 `strcat(a, "!");` 編譯器會自動擴容陣列為 4 Bytes
(D) `SETSYM`；`strcmp(a, b)` 在 C 標準規定回傳值只能是 `-1`、`0`、`1` 三種整數
(E) `SMETSY`；`char *buf = "SYSTEM";` 傳入 `rev_mid(buf)` 完全合法無風險

👉 [查看本節練習題答案與詳細解析](#ans-sec-3)

---

<a id="sec-4"></a>
### 4. 作用域、生命週期、`static`/`volatile`、參數傳遞與遞迴追蹤 (Storage Class, `volatile` & Call Stack)

#### 📌 核心概念
> - **程式記憶體配置五區段（Process Memory Layout，由高至低位址）**：
>   1. **Stack（堆疊，向下成長）**：存放函式呼叫的 Activation Record（區域變數、參數、返回位址）；具 LIFO 特性，離開作用域即回收。
>   2. **Heap（堆積，向上成長）**：存放 `malloc`/`new` 動態配置的資料，需手動釋放（Java 由 GC 回收）。
>   3. **BSS（Uninitialized Data）**：存放未初始化（預設清為 0）的全域變數與 `static` 變數。
>   4. **Data（Initialized Data）**：存放已初始化的全域變數與 `static` 變數。
>   5. **Text（Code）**：存放唯讀的機器碼指令（共享程式碼段）。
> - **`static` 區域變數的威力**：生命週期（Storage Duration）為**整個程式執行期間**，只會初始化**一次**，跨呼叫保留狀態；但作用域（Scope）仍局限於宣告它的區塊內〔**台聯 113 Q4**，連續三次呼叫印出 `1 2 3`〕。在遞迴函式中混用 `static` 變數與回傳值累加時，**必須特別小心底層 base case 讀到的 `static` 終值**，以及呼叫端是否有多個呼叫寫在同一運算式造成未指定求值順序！〔**台聯 114 Q25**〕
> - **`volatile` 關鍵字（台聯 113 Q2）**：告知編譯器該變數可能在程式控制之外被改變（例如硬體暫存器 Memory-Mapped I/O、中斷服務常式 ISR、訊號處理器），因此**禁止編譯器對其進行快取暫存器或移除冗餘讀寫等最佳化**。**三大否定陷阱**：`volatile` **不是** `const`（反而常同時出現 `const volatile` 表唯讀硬體暫存器）、**不保證原子性（Atomicity）**、**不保證執行緒安全（Thread-safety）**！
> - **五大參數傳遞機制（Parameter Passing Mechanisms）**：
>   - **Call-by-value（傳值）**：複製實參（Actual Parameter）值到形參（Formal Parameter），不影響原變數（C 預設機制）〔**台聯 111 Q22**〕。
>   - **Call-by-address（傳址）**：傳入位址（指標），透過解參考 `*p` 直接修改呼叫端變數（具 Side Effect）。
>   - **Call-by-reference（傳參考，C++ 專屬）**：形參成為實參的別名（Alias），無額外複製，修改立即反映在實參。
>   - **Call-by-value-result（Copy-in Copy-out）**：進入時複製實參值至形參，**離開時才把形參值寫回實參**（多數實作在進入點綁定寫回位址）。
>   - **Call-by-name（傳名，如 Algol 60）**：以文字替換／Thunk 延遲求值，**每次在函式內用到形參才重新計算實參運算式**。**與 Call-by-value-result 絕不等價！**（在有別名如 `swap(i, A[i])` 時結果完全不同！）
> - **遞迴（Recursion）與 Call Stack**：遞迴消耗大量記憶體的原因在於「**前一層尚未返回的函式呼叫仍佔據 Call Stack 上的 Activation Record（Stack Frame）**」〔**台聯 109 Q9**〕，而非複製多份程式碼！台聯高頻題型包含 Fibonacci〔**109 Q10**、`fib(5) = 5`；**113 Q18**〕、線性遞迴〔**107 Q18**、`Func(10) = 29`；**113 Q19**、`fun(2) = 16`〕、分支遞迴〔**113 Q20**、`fun(11) = 5`〕與 **Ackermann 函式**〔**111 Q23**、`A(2,2) = 7`〕。

#### 📐 關鍵公式 / 求值表
> - **Ackermann 函式定義與必背速查值（`NB-CS-CON-135` / 台聯 111 Q23）**：
>   $$A(m, n) = \begin{cases} n + 1 & m = 0 \\ A(m - 1, 1) & m > 0, n = 0 \\ A(m - 1, A(m, n - 1)) & m > 0, n > 0 \end{cases}$$
>   速查：`A(1, 2) = 4`、`A(2, 1) = 5`、`A(2, 2) = 7`、`A(2, 3) = 9`、`A(3, 2) = 29`（已以 Python 驗證）。
> - **參數傳遞對照表**：
>
>   | 機制 | 修改立即反映於呼叫端？ | 發生 aliasing（如 `swap(i, A[i])`）的行為 |
>   |:-----|:----------------------:|:-------------------------------------------|
>   | Call-by-value | 否 | 原變數皆不變 |
>   | Call-by-address / reference | 是 | 直接指向同位址，易有副作用 |
>   | Call-by-value-result | 離開時才寫回 | 進入時鎖定位址寫回（與 `by-name` 不同） |
>   | Call-by-name | 每次求值時重算實參 | 若實參含變數 `i` 且被改動，後續 `A[i]` 會改讀新索引！ |

#### 💡 重要觀念提醒
> - **台聯 114 Q25 深度剖析（`static` 遞迴＋求值順序）**：
>   ```cpp
>   int totalised(int n) {
>       static int accum = 0;
>       if (n == 0) return accum;
>       accum += n;
>       return n + totalised(n - 1);
>   }
>   ```
>   1. 若依原題分兩行獨立 `cout` 呼叫：
>      - 第一次 `totalised(3)`：`accum` 依序變為 `3 → 5 → 6`，`n=0` 回傳 `6`，總和 = `3 + 2 + 1 + 6 = 12`。
>      - 第二次 `totalised(2)`：`accum` 從 `6` 繼續累加 `8 → 9`，`n=0` 回傳 `9`，總和 = `2 + 1 + 9 = 12`！輸出 **`12`** 與 **`12`**。
>   2. **額外編譯器實測提醒**：若在 C++14 及以前將兩次呼叫鏈接寫成同一行 `cout << totalised(3) << " " << totalised(2);`，因求值順序未指定（Unspecified），在 MinGW GCC 6.3.0 上反而會先執行 `totalised(2)` 而印出 **`15 6`**！（C++17 標準 P0145R3 才保證 `<<` 由左至右求值；注意 GCC 6.3.0 早期 `-std=c++1z` 尚未實作此規則。）
> - **台聯 113 Q20 驗證（`fun(11)`）**：偶數回傳 `fun(n/2)`，奇數回傳 `fun(n/2) + fun(n/2 + 1)`，基底 `n<=1` 回傳 `1`。展開：`fun(11) = fun(5) + fun(6)` = `(fun(2)+fun(3)) + fun(3)` = `fun(1) + 2*(fun(1)+fun(2))` = `1 + 2*(1+1) = 5`（已以 `gcc` 與 Python 驗證）。
> - **原筆記勘誤警示**：
>   - **`NB-CS-ERR-027`**：`x = y; z = x;` 採 Call-by-address（原 `a=2, b=3, c=4`）時，`x = y` 先將 `a` 改為 `3`，再 `z = x` 讀取更新後的 `a`（`3`）寫入 `c`，最終為 **`3 3 3`**。
>   - **`NB-CS-ERR-028`**：原筆記紅筆誤註 `Call-by-value-result = Call-by-name`；**兩者不等價**（詳見下方 Q10）！
>   - **`NB-CS-ERR-071`**：函式體內對已宣告的參數重複加上 `int`（如 `int V2 = V1 - 3;`）會造成 redeclaration 編譯錯誤，應寫純指派 `V2 = V1 - 3;`。
>
> 🔗 **關聯**：Chapter 3 — Process 記憶體空間配置與 ISR；Chapter 6 — 遞迴時間複雜度與 Master Theorem。

#### 📊 範例
> **題目**：追蹤下列含 `static` 區域變數之遞迴 C 程式的輸出結果（已以 `gcc -std=c11` 驗證）：
> ```c
> #include <stdio.h>
> int acc(int n) {
>     static int s = 1;
>     if (n <= 0) return s;
>     s += n;
>     return n + acc(n - 1);
> }
> int main(void) {
>     int r1 = acc(3);
>     int r2 = acc(2);
>     printf("%d %d", r1, r2);
>     return 0;
> }
> ```
> **逐步解題**：
> 1. `int r1 = acc(3);`（獨立陳述句，保證先於 `acc(2)` 完成）：
>    - `acc(3)`：`s = 1 + 3 = 4`，等待 `3 + acc(2)`
>    - `acc(2)`：`s = 4 + 2 = 6`，等待 `2 + acc(1)`
>    - `acc(1)`：`s = 6 + 1 = 7`，等待 `1 + acc(0)`
>    - `acc(0)`：回傳 `s = 7`
>    - 展開回傳：`r1 = 3 + 2 + 1 + 7 = 13`（此時 `s` 停留於 `7`）。
> 2. `int r2 = acc(2);`（`s` 不會重新初始化為 `1`！）：
>    - `acc(2)`：`s = 7 + 2 = 9`，等待 `2 + acc(1)`
>    - `acc(1)`：`s = 9 + 1 = 10`，等待 `1 + acc(0)`
>    - `acc(0)`：回傳 `s = 10`
>    - 展開回傳：`r2 = 2 + 1 + 10 = 13`。
>
> **最終輸出**：`13 13`

<a id="q-sec-4"></a>
#### ✏️ 練習題

**Q9.** 下列關於程式記憶體區段與 `volatile` 關鍵字的敘述，何者**正確**？ `[Medium]`
(A) `volatile` 變數可保證多執行緒存取時的原子性（Atomicity）與執行緒安全（Thread-safety）
(B) `volatile` 的主要用途是要求編譯器將該變數常駐於 CPU 暫存器中以加速存取
(C) `volatile` 會防止編譯器對該變數進行最佳化，每次存取皆須實際讀寫記憶體
(D) 函式內的區域變數與 `static` 區域變數皆配置於 Stack，並於函式返回時同時釋放
(E) 遞迴之所以消耗大量記憶體，是因為每次遞迴都會在 Text 區段複製一份全新的函式機器碼

**Q10.** 考慮以下擬程式碼：`i = 1; A = [10, 2, 30];`（0-indexed），呼叫 `swap(i, A[i])`，其中 `void swap(x, y) { temp = x; x = y; y = temp; }`。若分別採 **(1) Call-by-value-result（進入時綁定寫回位址）** 與 **(2) Call-by-name（Thunk 每次重新求值）**，結束後 `(i, A)` 分別為何？ `[Hard]`
(A) `(1) (2, [10, 1, 30])`；`(2) (2, [10, 1, 30])`（兩者完全相同）
(B) `(1) (2, [10, 1, 30])`；`(2) (2, [10, 2, 1])`
(C) `(1) (1, [10, 2, 30])`；`(2) (2, [10, 2, 1])`
(D) `(1) (2, [10, 2, 1])`；`(2) (2, [10, 1, 30])`
(E) `(1) (2, [10, 1, 30])`；`(2) (1, [10, 2, 1])`

**Q11.** 追蹤下列 C 程式：請問 `v` 與 `count_rec` 總共被呼叫的次數 `calls` 分別為何？ `[Hard]`
```c
#include <stdio.h>
int count_rec(int n) {
    static int calls = 0;
    calls++;
    if (n <= 1) return n + 1;
    if (n % 2 == 0) return count_rec(n / 2) + 1;
    return count_rec(n - 1) + count_rec(n - 2);
}
int main(void) {
    int v = count_rec(5);
    printf("v=%d", v);
    return 0;
}
```
(A) `v = 8`, `calls = 7`
(B) `v = 9`, `calls = 7`
(C) `v = 9`, `calls = 8`
(D) `v = 7`, `calls = 8`
(E) `v = 10`, `calls = 9`

👉 [查看本節練習題答案與詳細解析](#ans-sec-4)

---

<a id="sec-5"></a>
### 5. C++ 建構子、解構子、拷貝、參考與 `std::move`/RVO (C++ Lifecycle, References & Move)

#### 📌 核心概念
> - **建構子（Constructor）與解構子（Destructor）規範**：
>   - **建構子**：與類別同名、**不可有回傳型態**（連 `void` 都不行）、可帶參數故可**重載（Overload）**。
>   - **解構子**：名稱為 `~ClassName()`、不可有回傳型態、**不可帶參數**，故每類別只能有**一個**解構子。
> - **拷貝初始化（Copy Initialization）陷阱（台聯 114 Q21）**：
>   - `Test t1;` → 呼叫 Default Constructor。
>   - **`Test t2 = t1;`** → 因為是在**建立新物件同時初始化**，呼叫的是 **Copy Constructor**，**不是** `operator=`（Copy Assignment Operator）！
>   - `Test t3(t1);` → 直接初始化，同樣呼叫 **Copy Constructor**。
>   - （唯有對「已存在」的物件寫 `t2 = t1;` 才會呼叫 `operator=`。）
> - **物件建構與解構順序法則**：
>   1. **全域物件（Global）**：在 `main()` 進入前依定義順序建構；程式結束時反向解構。
>   2. **區域物件（Stack）**：依宣告順序建構；離開 `{}` 時採 **LIFO（後進先出）** 反向解構。
>   3. **靜態區域物件（`static` local）**：**第一次執行到宣告處**才建構；函式返回時**不會**解構，而是留在程式結束時，與全域物件依「**建構完成的反順序**」統一解構（通常晚於 `main()` 的自動變數解構）。
>   4. **動態物件（Heap，`new`）**：建立時建構，唯有明確呼叫 **`delete`** 時才會觸發解構子（漏寫 `delete` 不僅洩漏記憶體，也不會執行 `~Class()`！）。
> - **C++ 參考（Reference）與 `new[]`/`delete[]`**：
>   - `int &ref = x;` 為已存在變數建立別名；**宣告時必須立即初始化、不可重新綁定其他變數、不可為 NULL**〔**台聯 105 Q25**〕（C++ 同時支援指標與參考，Java 僅支援參考語意且參考可為 `null`）。
>   - `new T[n]` 必須配對 `delete[] p;`；不可用 `delete p;` 或 `free(p);`。
> - **泛型（Template，台聯 106 Q26）**：C++ 提供 **Function Template**、**Class Template** 與 **Variable Template**（C++14 起），讓程式不需針對不同型別重複撰寫；STL 容器即大量以 Template 實作（註：Java 早期無泛型，Java 5 才導入 Generics 並採型別擦除）。
> - **`std::move(foo())` 與 RVO / Copy Elision（台聯 114 Q16）**：
>   - `std::move(x)` **不會搬移任何資料**，它本質上只是強制轉型為右值參考 **`static_cast<T&&>(x)`**！
>   - **初始化情境**（如 `Buf x = makeBuf();`）：編譯器直接啟用 **RVO / Copy Elision（複製省略）**（在 C++14 為合法最佳化；在 **C++17** 為**強制保證 Guaranteed Copy Elision**，直接於目標空間構造物件，0 次 Copy／Move）。若多此一舉寫成 `Buf y = std::move(makeBuf());`，`std::move` 會把 prvalue 轉成 **xvalue（`Buf&&`）**，進而**破壞 Copy Elision / RVO**，迫使編譯器多執行一次 Move Constructor 與暫時物件的 Destructor！同理，`return std::move(local);` 也會破壞 **NRVO（Named Return Value Optimization）**。
>   - **精確補充（對照台聯 114 Q16 原始寫法）**：原題寫 `std::vector<T> v; v = std::move(foo());`，官方預期選項指向 **`(A) Disables copy elision`**（與 `(B) Prevents RVO` 觀念高度重疊，提醒勿濫用 `std::move` 包裹回傳暫時值）。但嚴格依 C++ 標準區分：對**已存在的 `v`** 執行賦值（`operator=`）時，`foo()` 本來就是 prvalue 會自動選用 Move Assignment（賦值本身不會有 Copy Elision），`std::move(foo())` 屬多餘且在初始化/return 語境才會真正阻斷 Copy Elision / NRVO；考場作答仍應掌握 `std::move` 會阻止 RVO / Copy Elision 之核心觀念。

#### 📐 語法規則 / 生命週期對照
> | 物件種類 | 建構時機 | 解構時機 | 未 `delete` 是否呼叫解構子？ |
> |:---------|:---------|:---------|:----------------------------:|
> | Global `T g;` | `main()` 之前 | 程式結束（Static LIFO） | N/A（自動） |
> | Local `T a;` | 執行到宣告處 | 離開 `{}` 區塊（Stack LIFO） | N/A（自動） |
> | `static T s;`（函式內） | 第一次執行到宣告處 | 程式結束（與 Global 共用 LIFO 序列） | N/A（自動） |
> | Heap `T *p = new T();` | 執行 `new` 時 | 執行 `delete p;` 時 | **否（Memory Leak）** |
>
> - **C++14 vs C++17 `std::move` 實測對照（已以 `g++ -std=c++14` 驗證）**：
>   - `Buf x = makeBuf();` → 輸出 `C D`（Copy Elision 生效，零搬移）
>   - `Buf y = std::move(makeBuf());` → 輸出 **`C MV D D`**（多一次 Move 建構與一次暫時物件解構！）

#### 💡 重要觀念提醒
> - **原筆記勘誤警示**：
>   - **`NB-CS-ERR-067`**：C++ 類別成員宣告與 `class {...};` 結尾大括號後**皆須加分號 `;`**；解構子不可帶參數（應為 `~Person()`）。
>   - **`NB-CS-ERR-068`**：C++ 成員函式**必須明確寫回傳型態**（例如 `void print()`），不能省略。
>   - **`NB-CS-ERR-070`**：`Car camery = new Car(); camery.color = 100;` 為 **Java 語法誤植**！C++ 中 `new Car()` 回傳指標，必須寫 **`Car* camery = new Car(); camery->color = 100;`**。
> - **考古題連結**：**台聯 114 Q21**（`Test t1; Test t2 = t1; Test t3(t1);` → `Constructor Copy Copy Destructor Destructor Destructor`，選項 (D)）；**台聯 105 Q25**（C++ reference 不可為 null；C++ 支援多重繼承）；**台聯 106 Q26**（Template 涵蓋 Function / Class / Variable template，允許泛型而無須重寫）。

#### 📊 範例
> **題目**：追蹤下列 C++ 程式的輸出結果（已以 `g++ -std=c++14` 驗證）：
> ```cpp
> #include <iostream>
> using namespace std;
> class Widget {
>     int id;
> public:
>     Widget(int i) : id(i) { cout << "C" << id << " "; }
>     Widget(const Widget& o) : id(o.id + 10) { cout << "CP" << id << " "; }
>     ~Widget() { cout << "D" << id << " "; }
> };
> Widget g(0);
> void helper() {
>     Widget local(2);
>     static Widget stat(3);
> }
> int main() {
>     Widget a(1);
>     Widget b = a;
>     helper();
>     Widget* h = new Widget(4);
>     delete h;
>     return 0;
> }
> ```
> **逐步解題**：
> 1. `main()` 之前：全域 `g(0)` 建構 → **`C0`**。
> 2. `Widget a(1);` → **`C1`**；`Widget b = a;`（拷貝初始化，呼叫 Copy Ctor，`id = 1+10 = 11`）→ **`CP11`**。
> 3. 呼叫 `helper()`：`local(2)` → **`C2`**；`static stat(3)` 首次執行建構 → **`C3`**。離開 `helper()` 時只有 `local(2)` 解構 → **`D2`**（`stat(3)` 仍存活！）。
> 4. `h = new Widget(4);` → **`C4`**；`delete h;` → **`D4`**。
> 5. 離開 `main()`：Stack LIFO 解構 `b(11)` → **`D11`**，再解構 `a(1)` → **`D1`**。
> 6. 程式結束：靜態區依建構逆序解構，因 `stat(3)` 晚於 `g(0)` 建構，故先 **`D3`**，最後 **`D0`**！
>
> **最終輸出**：`C0 C1 CP11 C2 C3 D2 C4 D4 D11 D1 D3 D0 `

<a id="q-sec-5"></a>
#### ✏️ 練習題

**Q12.** 追蹤下列 C++ 程式的輸出結果（`C`=Default Ctor, `CP`=Copy Ctor, `D`=Destructor）： `[Medium]`
```cpp
#include <iostream>
using namespace std;
class Node {
public:
    Node() { cout << "C "; }
    Node(const Node&) { cout << "CP "; }
    ~Node() { cout << "D "; }
};
void f(Node x) {
    static Node s;
}
int main() {
    Node n1;
    Node n2 = n1;
    Node n3(n2);
    f(n1);
    return 0;
}
```
(A) `C C CP CP C D D D D D `
(B) `C CP CP CP C D D D D D `
(C) `C CP CP C D D D D `
(D) `C CP CP CP C D D D D `
(E) `C CP CP CP D D D D `

**Q13.** 下列關於 C++ 參考（Reference）、動態配置與 Template 的敘述，何者**正確**？ `[Hard]`
(A) 在 C++ 中，Reference 可以宣告為 `int &r = nullptr;` 表示空參考，且事後可重新綁定其他變數
(B) `int *arr = new int[10];` 配置的陣列可以用 `free(arr);` 或 `delete arr;` 安全釋放，編譯器會自動檢查並攔截錯誤
(C) C++ 的 Template 僅包含 Function Template 與 Class Template，不存在 Variable Template
(D) `Test t2 = t1;`（`t2` 尚未宣告）呼叫的是 Copy Constructor，而非 `operator=`
(E) Java 自誕生第一版起即完整內建與 C++ 完全相同的 Template 機制

**Q14.** 考慮下列 C++14 程式（未關閉最佳化，`makeBuf()` 回傳值型別為 `Buf`）： `[Hard]`
```cpp
#include <iostream>
#include <utility>
using namespace std;
struct Buf {
    Buf() { cout << "C "; }
    Buf(const Buf&) { cout << "CP "; }
    Buf(Buf&&) { cout << "MV "; }
    ~Buf() { cout << "D "; }
};
Buf makeBuf() { return Buf(); }
int main() {
    cout << "A: "; { Buf x = makeBuf(); }
    cout << "| B: "; { Buf y = std::move(makeBuf()); }
    return 0;
}
```
請問輸出為何？且在 C++17 標準中 `Buf x = makeBuf();` 有何保證？
(A) `A: C MV D D | B: C MV D D `；C++17 下兩者皆禁止複製省略
(B) `A: C D | B: C MV D D `；C++17 下 `Buf x = makeBuf();` 保證 Copy Elision，而 `std::move` 會破壞該省略
(C) `A: C D | B: C D `；`std::move` 永遠讓執行速度更快
(D) `A: C CP D D | B: C MV D D `；`std::move` 會將物件強制轉為 lvalue reference
(E) `A: C D | B: C CP D D `；`Buf&&` 無法觸發 Move Constructor

👉 [查看本節練習題答案與詳細解析](#ans-sec-5)

---

<a id="sec-6"></a>
### 6. C++ 函式重載、`const T&` 與預設參數歧義 (Overloading, `const` Refs & Default Args)

#### 📌 核心概念
> - **多載（Overloading）vs 覆寫（Overriding）**：
>   - **Overloading（多載，靜態／編譯時期繫結）**：在**同一作用域**定義相同函式名稱，但**參數列（參數個數或型別／`const` 修飾）不同**。**僅回傳型別不同無法構成重載！**
>   - **Overriding（覆寫，動態／執行時期繫結）**：在**繼承關係的子類別**中重新定義與父類別**相同簽章（名稱與參數列）**的方法（C++ 需搭配父類別 `virtual`）。
> - **預設參數（Default Arguments）引發的模糊呼叫（Ambiguous Call，台聯 114 Q22）**：
>   - 若同時定義 `void f(int x)` 與 `void f(int x, int y = 10)`，這兩個簽章**本身可以並存編譯通過**！
>   - 但一旦呼叫端寫 `f(5);`，兩個函式都成為**完全匹配（Exact Match）的候選者**，編譯器無法抉擇，必定發生 **Compile Error（Ambiguous overload）**！（註：若都不呼叫 `f(5)` 而只呼叫 `f(5, 15)`，則不會報錯！）
> - **非 `const` vs `const` 引用重載解析（台聯 114 Q23）**：
>   - 同時提供 `void f(int& x)` 與 `void f(const int& x)` 是合法的重載（`const` 屬於參考所指底層型別的資格，稱為 Low-level const）。
>   - **可修改的左值（non-const lvalue，如 `int a = 5;`）** → 優先綁定 **`int&`**（不需加上 `const` 轉換，更匹配！）。
>   - **`const` 左值（如 `const int b = 10;`）** → 只能綁定 **`const int&`**（`int&` 不可捨棄 `const`）。
>   - **右值／字面常數（rvalue / literal，如 `10`、`a + 1`）** → 無法綁定非 `const` 左值參考 `int&`，但**可以綁定 `const int&`**（C++ 規定 `const` 左值參考能延長暫時物件生命週期）！

#### 📐 語法規則 / 重載解析優先序
> | 呼叫實參 | `void f(int&)` | `void f(const int&)` | 最終選中 |
> |:---------|:--------------:|:--------------------:|:--------:|
> | `int a = 5; f(a);` | 可行（較佳匹配） | 可行（多一層 `const` 資格轉換） | **`f(int&)`** |
> | `const int b = 10; f(b);` | 不可行（丟棄 `const`） | 可行 | **`f(const int&)`** |
> | `f(10);`（rvalue 字面常數） | 不可行（不可綁定 rvalue） | 可行 | **`f(const int&)`** |
>
> - **判別口訣**：「**有 `const` 就避開 `int&`；字面值／暫時值也只能投靠 `const int&`；普通變數優先走 `int&`；預設參數若讓呼叫少一個參數時撞名 → 呼叫處炸編譯錯誤！**」

#### 💡 重要觀念提醒
> - **原筆記勘誤警示**：
>   - **`NB-CS-ERR-056`**：(1) 原筆記誤將 `Override` 中文寫成「多載」（正確：`Override` = **覆寫**，`Overload` = **多載**）；(2) C++ 區分大小寫（`shape` vs `Shape` 須一致）；(3) `void getarea(...)` 不可 `return x * y;`（須改為 `int` 或 `double`）。
>   - **`NB-CS-ERR-100`**：原筆記稱「只要有相同名稱方法，則視為 Override」——**嚴重錯誤**！名稱相同但參數列不同是 **Overload**，唯有簽章完全相同且發生在繼承體系才是 **Override**。
> - **考古題連結**：**台聯 114 Q22**（`function(5)` 同時匹配 `function(int)` 與 `function(int, int=10)` → `Compilation error due to ambiguous function call`，已以 `g++` 驗證）；**台聯 114 Q23**（`function(a); function(b); cout << a;` → `ref: 5 const ref: 10 100`，已以 `g++` 驗證）。

#### 📊 範例
> **題目**：追蹤下列 C++ 程式的輸出結果（已以 `g++ -std=c++14` 驗證）：
> ```cpp
> #include <iostream>
> using namespace std;
> void tag(int& x)       { cout << "Lref:" << x << " "; x += 10; }
> void tag(const int& x) { cout << "Cref:" << x << " "; }
> void tag(double x)     { cout << "Dbl:" << x << " "; }
> int main() {
>     int a = 5;
>     const int b = 8;
>     tag(a);
>     tag(b);
>     tag(3);
>     tag(2.5);
>     cout << "a=" << a;
>     return 0;
> }
> ```
> **逐步解題**：
> 1. `tag(a)`：`a` 為非 `const` 左值 `int`，優先選 `tag(int&)`，印 `Lref:5 `，並將 `a` 改為 `15`。
> 2. `tag(b)`：`b` 為 `const int`，選 `tag(const int&)`，印 `Cref:8 `。
> 3. `tag(3)`：`3` 為 `int` 右值，無法綁 `int&`，與 `const int&` 為精確匹配（優於轉 `double`），印 `Cref:3 `。
> 4. `tag(2.5)`：`2.5` 為 `double`，精確匹配 `tag(double)`，印 `Dbl:2.5 `。
> 5. 最後印 `a=15`。
>
> **最終輸出**：`Lref:5 Cref:8 Cref:3 Dbl:2.5 a=15`

<a id="q-sec-6"></a>
#### ✏️ 練習題

**Q15.** 考慮下列 C++ 程式，請問編譯／執行結果為何？ `[Hard]`
```cpp
#include <iostream>
using namespace std;
void calc(int x) { cout << "int:" << x << " "; }
void calc(double x) { cout << "dbl:" << x << " "; }
void calc(int x, int y = 5) { cout << "pair:" << x << "," << y << " "; }
int main() {
    calc(3);
    calc(3.0);
    calc(3, 7);
    return 0;
}
```
(A) `int:3 dbl:3 pair:3,7 `
(B) `pair:3,5 dbl:3 pair:3,7 `
(C) 函式定義處即編譯錯誤，因 `calc(int)` 與 `calc(int, int=5)` 不可同時宣告
(D) 編譯錯誤，於 `calc(3);` 發生模糊呼叫（ambiguous overload）
(E) 執行期錯誤（Runtime Exception）

**Q16.** 執行下列 C++ 程式，螢幕輸出為何？ `[Medium]`
```cpp
#include <iostream>
using namespace std;
void show(int& x) { cout << "R:" << x << " "; x *= 2; }
void show(const int& x) { cout << "CR:" << x << " "; }
int main() {
    int a = 4;
    const int b = 9;
    show(a);
    show(b);
    show(10);
    cout << "a=" << a;
    return 0;
}
```
(A) `R:4 CR:9 CR:10 a=8`
(B) `CR:4 CR:9 CR:10 a=4`
(C) `R:4 R:9 CR:10 a=8`
(D) 編譯錯誤，因為 `show(10)` 無法匹配任何版本
(E) 編譯錯誤，因為 `show(int&)` 與 `show(const int&)` 簽章衝突

👉 [查看本節練習題答案與詳細解析](#ans-sec-6)

---

<a id="sec-7"></a>
### 7. 物件導向核心：封裝、繼承、UML 與 `virtual` 多型 (OOP, UML & Virtual Binding)

#### 📌 核心概念
> - **類別、物件與軟體工程原則**：
>   - **Class（類別）**定義共通屬性（Attributes / Member Variables）與方法（Methods / Member Functions）；**Object（物件 / Instance / 主動變數 Active Variable）**為類別實體化產物。
>   - **記憶體配置原則（台聯 109 Q13）**：同一類別的每個物件**各自擁有一份非靜態成員變數（Member Variables）的複本**，但**共享同一份成員函式（Member Functions）的程式碼**（置於 Text 區段）！
>   - **低耦合力、高內聚力（Low Coupling & High Cohesion）**：模組間相依度越低越好（低耦合）；單一模組內部職責越集中越好（高內聚）。
> - **OOP 四大支柱**：資料抽象化（Data Abstraction）、封裝（Encapsulation）、繼承（Inheritance）、多型（Polymorphism）——其中後三者常稱三大特性，且**先有繼承才有多型**。
> - **存取權限與 UML 類別圖符號**：
>   - `public`（UML **`+`**）：類別內、子類別、外部皆可存取。
>   - `protected`（UML **`#`**）：類別內與子類別可存取，外部不可。
>   - `private`（UML **`-`**）：僅該類別自身與 `friend` 可存取（**繼承後子類別亦不可直接存取父類別的 `private` 成員！**〔**台聯 105 Q25**〕）。
>   - UML 類別圖分三格：`Name` / `Attribute` / `Method`；繼承以**空心三角形實線箭頭**由子類別指向父類別。
> - **多重繼承與菱形問題（Diamond Problem）**：C++ 允許類別多重繼承（`class D : public B, public C`）。若 `B`、`C` 皆繼承自 `A`，則 `D` 內會包含**兩份獨立的 `A` 子物件**，存取 `d.x` 會引發**歧義編譯錯誤（Ambiguous）**，建構子 `A()` 也會被呼叫兩次。**解法**：`B`、`C` 改採**虛擬繼承（`virtual public A`）**，則 `D` 只共享唯一一份 `A` 子物件（由最衍生類別 `D` 負責初始化 `A`），`A()` 只建構一次！命名衝突亦可透過範圍解析運算子（如 `B::k()`）消歧。
> - **靜態繫結 vs 動態繫結（台聯 113 Q25）**：
>   - **Static / Early Binding（靜態繫結）**：於**編譯時期**依指標／參考的「**宣告型態**」決定呼叫目標，速度快但無執行期多型。**C++ 成員函式預設為靜態繫結！**（若父類別函式**未加 `virtual`**，`base *a = new deri2(); a->print1();` 會印出 **`base1`**，而非 `deri2`！）
>   - **Dynamic / Late Binding（動態繫結）**：於**執行時期**透過 vtable/vptr 依「**實際物件型態**」決定呼叫版本。**C++ 必須同時滿足：① 父類別函式加 `virtual`、② 透過指標或參考呼叫**（值傳遞會發生 Object Slicing！）。
> - **虛擬解構子（Virtual Destructor）**：透過基底指標執行 `delete basePtr;` 刪除子類別物件時，**若 `~Base()` 未加 `virtual`，在 C++ 標準中屬未定義行為（UB）**（實務編譯器常只呼叫 `~Base()` 漏掉 `~Derived()` 造成資源洩漏）。加上 `virtual ~Base()` 後才能先呼叫 `~Derived()` 再呼叫 `~Base()`。
> - **純虛擬函式（Pure Virtual Function）與抽象類別**：宣告 `virtual double getArea() = 0;` 即為純虛擬函式；包含至少一個純虛擬函式的類別即為**抽象類別（Abstract Class）**，**不可直接實體化（`new`）**，必須由子類別實作所有純虛擬函式後才能建立物件。

#### 📐 比較表 / 繼承關係圖
> - **Static Binding vs Dynamic Binding**：
>
>   | 項目 | Static / Early Binding | Dynamic / Late Binding |
>   |:-----|:----------------------:|:----------------------:|
>   | 決定時機 | 編譯時期（Compile-time） | 執行時期（Runtime） |
>   | 決定依據 | 指標／參考的靜態宣告型態 | 實際建立物件的動態型態 |
>   | C++ 預設？ | **是**（無 `virtual` 時） | **否**（須加 `virtual` + 指標／參考） |
>   | Java 預設？ | `static`/`private`/`final`/重載 | **是**（一般實例覆寫方法） |
>   | 執行效率 | 較快（無 vtable 查表） | 略慢但彈性高 |
>
> - **C++ `public` / `protected` / `private` 繼承後成員存取上限**（父類 `private` 永遠不可在子類直接存取）：
>   - `public` 繼承：`public → public`, `protected → protected`
>   - `protected` 繼承：`public → protected`, `protected → protected`
>   - `private` 繼承：`public → private`, `protected → private`

#### 💡 重要觀念提醒
> - **原筆記勘誤警示**：
>   - **`NB-CS-ERR-054`**：C++ 權限關鍵字是 **`private:`**（非 `privated:`）；繼承英文是 **`Inheritance`**（非 `Inherence`）；執行敘述（如 `cout << ...;`）必須置於函式內，不可直接寫在 `class` 定義主體中。
>   - **`NB-CS-ERR-055`**：UML 的 `-` 代表 **`private`**（非 `provided`）；比較表應為 `Cons`（非 `Lons`）；`A a = new B()` 為 Java 語法，C++ 多型須寫 **`A* a = new B();`** 且方法須加 **`virtual`**。
>   - **`NB-CS-ERR-069`**：(1) 回傳面積的虛擬函式不可宣告 `void`（須為 `int`/`double`）；(2) 無 `virtual` 時子類別仍能定義同名函式（稱為**名稱隱藏 Name Hiding**，採靜態繫結），加上 `virtual` 才是啟用**動態繫結多型覆寫（Override）**。
> - **考古題連結**：**台聯 113 Q25**（`base::print1()` 沒加 `virtual`，故 `base *a = new deri2(); a->print1();` 輸出 **`base1`**！）；**台聯 109 Q13**（每物件各自複製成員變數，共享成員函式）；**台聯 105 Q25**（父類 `private` 成員在子類不可直接存取；C++ 支援多重繼承）。
>
> 🔗 **關聯**：Chapter 8 — 設計模式（Design Patterns，如 113 Q6 Factory Method，建立在多型與抽象介面上）。

#### 📊 範例
> **題目**：追蹤下列 C++ 程式的輸出結果（已以 `g++ -std=c++14` 驗證）：
> ```cpp
> #include <iostream>
> using namespace std;
> class Shape {
> public:
>     void info() { cout << "S-info "; }
>     virtual void draw() { cout << "S-draw "; }
>     virtual ~Shape() { cout << "~S "; }
> };
> class Circle : public Shape {
> public:
>     void info() { cout << "C-info "; }
>     void draw() override { cout << "C-draw "; }
>     ~Circle() override { cout << "~C "; }
> };
> class SolidCircle : public Circle {
> public:
>     void draw() override { cout << "SC-draw "; }
>     ~SolidCircle() override { cout << "~SC "; }
> };
> int main() {
>     Shape* p = new SolidCircle();
>     p->info();
>     p->draw();
>     delete p;
>     return 0;
> }
> ```
> **逐步解題**：
> 1. `p` 的靜態型態為 `Shape*`，實際指向的動態型態為 `SolidCircle`。
> 2. `p->info()`：`Shape::info()` **不是 `virtual`** → 靜態繫結 → 呼叫 **`Shape::info()`** → 印 **`S-info `**。
> 3. `p->draw()`：`Shape::draw()` 是 **`virtual`** → 動態繫結 → 呼叫 `SolidCircle::draw()` → 印 **`SC-draw `**。
> 4. `delete p;`：`Shape::~Shape()` 是 **`virtual`** → 動態繫結由最底層向上依序解構 → 印 **`~SC ~C ~S `**。
>
> **最終輸出**：`S-info SC-draw ~SC ~C ~S `

<a id="q-sec-7"></a>
#### ✏️ 練習題

**Q17.** 下列關於物件導向設計、UML 與記憶體配置的敘述，何者**正確**？ `[Medium]`
(A) 同一類別建立出的 10 個物件，每個物件在記憶體中皆會獨立複製一份所有成員函式與所有成員變數
(B) 在 UML 類別圖中，`+` 代表 `public`、`#` 代表 `protected`、`-` 代表 `provided`
(C) 良好的模組化設計應追求「高耦合力（High Coupling）」與「低內聚力（Low Cohesion）」
(D) 在 C++ 中，透過 `public` 繼承時，子類別成員函式仍無法直接存取父類別的 `private` 成員
(E) C++ 的 `virtual` 函式在傳值呼叫（Object passed by value）時仍能保留完整的多型行為

**Q18.** 追蹤下列 C++ 程式（多數主流編譯器下，`g++ -std=c++14` 會發出 `-Wdelete-non-virtual-dtor` 警告），其輸出結果為何？哪一行觸發了 C++ 標準下的未定義行為（UB）？ `[Hard]`
```cpp
#include <iostream>
using namespace std;
class Base {
public:
    void m1() { cout << "B1 "; }
    virtual void m2() { cout << "B2 "; }
    ~Base() { cout << "~B "; }
};
class Mid : public Base {
public:
    void m1() { cout << "M1 "; }
    void m2() { cout << "M2 "; }
    ~Mid() { cout << "~M "; }
};
class Leaf : public Mid {
public:
    void m1() { cout << "L1 "; }
    void m2() { cout << "L2 "; }
    ~Leaf() { cout << "~L "; }
};
int main() {
    Base* p = new Leaf();
    p->m1();
    p->m2();
    delete p;
    return 0;
}
```
(A) `L1 L2 ~L ~M ~B `；無 UB
(B) `B1 B2 ~B `；無 UB
(C) `B1 L2 ~B `；`delete p;` 因 `~Base()` 非 `virtual` 而屬 UB
(D) `B1 M2 ~M ~B `；`p->m2()` 屬 UB
(E) 編譯失敗，因為 `Mid` 未寫 `virtual` 關鍵字

**Q19.** 考慮菱形繼承結構：`A` 含 `int x = 1;`，`B` 與 `C` 皆繼承自 `A`，`D` 同時繼承 `B` 與 `C`。下列敘述何者**正確**？ `[Hard]`
(A) 若 `B`、`C` 使用一般 `public A` 繼承，建立 `D d;` 後執行 `cout << d.x;` 可合法印出 `1`
(B) 若 `B`、`C` 改用 `virtual public A` 繼承，建立 `D d;` 時 `A()` 建構子只執行**一次**，建構順序為 `A B C D`，且 `d.x` 無歧義
(C) C++ 中的純虛擬函式寫法為 `virtual void f() = 1;`，且含純虛擬函式的抽象類別仍可用 `new` 直接建立物件
(D) 若 `B`、`C` 改用 `virtual public A`，`A()` 建構子仍會分別透過 `B` 與 `C` 各執行一次（共兩次）
(E) Java 與 C++ 一樣，允許類別透過 `class D extends B, C` 進行多重類別繼承

👉 [查看本節練習題答案與詳細解析](#ans-sec-7)

---

<a id="sec-8"></a>
### 8. Java OOP、轉型規則、介面與例外處理 (Java vs C++ OOP Comparison)

#### 📌 核心概念
> - **Java vs C++ 核心差異總覽**：Java 移除了裸指標與類別多重繼承，改採 Bytecode + JVM（**編譯與直譯並存／JIT**）實現跨平台，並具備 **Garbage Collection（GC）** 自動回收記憶體（因此不需寫解構子）。物件配置上，Java 宣告 `A a;` **只是宣告參考（預設為 `null`），不會產生物件**；必須執行 **`A a = new A();`** 才會在 Heap 建立實體（與 C++ 的 `A a;` 直接在 Stack 建立物件完全不同！）。
> - **Java 物件建構順序（`NB-CS-177`）**：
>   1. 呼叫父類別建構子 `super(...)`（未顯式撰寫時編譯器自動插入無參數 `super()`）。
>   2. **父類別完成後、自身建構子本體執行前**，依宣告順序執行**實例成員初始化（Instance Field Initializers）**（僅宣告 `T t;` 不 `new` 不會觸發建構子！）。
>   3. 執行自身建構子本體。
> - **Java 方法多載解析（編譯期）vs 動態繫結（執行期，`NB-CS-178` / `NB-CS-179`）**：
>   - **第一階段（Compile-time）**：依「參考變數的**靜態型態**」決定可呼叫哪些方法，並依「實參變數的**靜態型態**」決定**方法簽章（Method Signature = 方法名稱 + 參數列，不含回傳型態）**。
>   - **第二階段（Runtime）**：依「實際 `new` 出來的物件型態」由下往上尋找最近一次**覆寫（Override）**該簽章的實作執行！
> - **Java Override 權限規則（`NB-CS-ERR-102`）**：子類別覆寫方法的存取權限必須 **大於等於（`>=`）** 父類別（即開放程度相同或更寬鬆：`public > protected > default (package-private) > private`），符合里氏替換原則（LSP）；若父類為 `public` 而子類縮成 `default`，**編譯錯誤！**
> - **Upcasting vs Downcasting**：
>   - **Upcasting（向上轉型）**：`Person p = new Superman();` — 永遠合法，但只能呼叫**宣告型態 `Person`** 擁有的成員（實際執行仍動態繫結至 `Superman`）。
>   - **Downcasting（向下轉型）**：`Superman s = new Person();` 編譯錯誤；強制轉型 `Superman s = (Superman) p;` 僅在 `p` 實際指向 `Superman` 時安全，否則執行期拋出 `ClassCastException`！兄弟類別間不可轉型。
> - **Abstract Class vs Interface**：
>   - **Abstract Class（抽象類別）**：可含狀態欄位、建構子、一般方法與 `abstract` 方法；單一繼承（`extends`）；子類若未實作所有抽象方法，自身亦須宣告為 `abstract`。
>   - **Interface（介面）**：彌補 Java 無類別多重繼承（`implements A, B`）；介面中的方法預設為 **`public abstract`**（Java 8+ 另支援 `default`/`static` 方法），因此**實作類別覆寫時必須明確加上 `public`**！
> - **例外處理 `try-catch-finally`**：只要程式進入 `try` 區塊，**不論是否發生例外、有沒有 `catch`、或 `try` 中是否有 `return`**，`finally` 區塊**必定執行**（除非 JVM 強制中止如 `System.exit`）。若無 `catch`，`try` 可單獨搭配 `finally`（先執行 `finally` 再向外拋出例外）。
> - **Java `PriorityQueue`（政大／`NB-CS-175`）**：`java.util.PriorityQueue` 預設是 **Min-Heap（最小堆積）**！對 `String` 依自然字典序排列（`"apple" < "mango" < "pear"`）；`poll()` 取出並移除最小元素，`peek()` 僅查看不移除。

#### 📐 Java vs C++ 核心對照表
> | 特性 | C++ | Java |
> |:-----|:----|:-----|
> | 指標 / 參考 | 支援指標 `*` 與參考 `&`（參考不可 NULL） | 無裸指標；只有參考（可為 `null`） |
> | 物件建立 `A a;` | 直接在 Stack 建立實體物件 | 僅建立空參考，須 `new A()` 才配置 Heap 物件 |
> | 多重繼承 | 支援類別多重繼承（有菱形問題，用 `virtual` 解） | 禁止類別多重繼承；透過 `interface` 多重實作 |
> | 記憶體回收 | 手動 `delete` / Smart Pointer | 自動 Garbage Collection（無解構子） |
> | 動態繫結 | 須明確加 **`virtual`** | 實例方法**預設即為動態繫結** |
> | 純虛擬 / 抽象 | `virtual void f() = 0;` | `abstract void f();` |
> | 副檔名 | `.cpp`, `.cxx`, `.cc`, `.C` | `.java`（編譯成 `.class` Bytecode） |

#### 💡 重要觀念提醒
> - **原筆記勘誤警示（本章最密集重災區！）**：
>   - **`NB-CS-ERR-099`**：原筆記把 Java `PriorityQueue` 誤當 Max-Heap 並寫 `pq.add()`（無參數無法編譯）；正確為 **`Min-Heap`** 且移除頂端是 **`pq.poll()`**（`"elephant" < "monkey" < "tiger"` → `"elephantmonkey"`）。
>   - **`NB-CS-ERR-101`**：循環繼承 `class B extends C` 與 `class C extends B` 無法編譯；應為 `B extends A`、`C extends B`。
>   - **`NB-CS-ERR-102`**：**極高危勘誤！** 原筆記把 Override 權限不等式寫反成 `<=`！正確為子類權限必須 **`>=`** 父類（開放程度相同或更寬鬆）。另 Method Signature **不含** return type。
>   - **`NB-CS-ERR-103`**：`A z = new C();` 下，`z.a2()`（若 `C` 未覆寫、`B` 有覆寫）執行 **`B.a2()`**；`z.a1()`（`C` 有覆寫）執行 **`C.a1()`**，絕不會回頭執行 `A`。
>   - **`NB-CS-ERR-104`**：實作介面 `Surfacing` 的方法 `double getarea();` 時，方法名不可錯寫為介面名 `surfacing()`，且**必須明確加上 `public`**；介面方法宣告須有 `()` 如 `void move();`。
> - **考古題連結**：**台聯 105 Q25–26**（Java 只有參考；Java 副檔名是 `.java` 而非 `.cpp/.cxx/.cc/.C`；C++ 由 Bjarne Stroustrup 於 1980 年代初在 Bell Labs 開發）。

#### 📊 範例
> **題目**：追蹤下列 Java 程式的輸出結果（已以 `javac`/`java` JDK 25 驗證）：
> ```java
> class Animal {}
> class Dog extends Animal {}
> class P {
>     String act(Animal a) { return "P.Animal"; }
> }
> class Q extends P {
>     String act(Animal a) { return "Q.Animal"; }
>     String act(Dog d)    { return "Q.Dog"; }
> }
> class R extends Q {
>     String act(Animal a) { return "R.Animal"; }
>     String act(Dog d)    { return "R.Dog"; }
> }
> public class Ex8 {
>     public static void main(String[] args) {
>         Animal a = new Dog();
>         P ref = new R();
>         System.out.println(ref.act(a));
>         Q qref = new R();
>         System.out.println(qref.act(a));
>         System.out.println(qref.act((Dog)a));
>     }
> }
> ```
> **逐步解題**：
> 1. `ref.act(a)`：編譯期 `ref` 型態 `P`、`a` 型態 `Animal` → 鎖定簽章 `act(Animal)`；執行期實際物件為 `R` → 動態繫結呼叫 `R.act(Animal)` → **`R.Animal`**。
> 2. `qref.act(a)`：編譯期 `qref` 型態 `Q`（雖同時有 `act(Animal)` 與 `act(Dog)`），但實參 `a` 的**靜態型態仍為 `Animal`**！故仍鎖定簽章 **`act(Animal)`** → 執行期呼叫 **`R.act(Animal)`** → **`R.Animal`**。
> 3. `qref.act((Dog)a)`：強制向下轉型成功（`a` 實為 `Dog`），編譯期實參靜態型態為 `Dog` → 鎖定簽章 `act(Dog)` → 執行期呼叫 **`R.act(Dog)`** → **`R.Dog`**。
>
> **最終輸出**：
> ```text
> R.Animal
> R.Animal
> R.Dog
> ```

<a id="q-sec-8"></a>
#### ✏️ 練習題

**Q20.** 下列關於 Java OOP、介面與覆寫規則的敘述，何者**正確**？ `[Medium]`
(A) 若介面 `Drawable` 宣告 `void draw();`，實作類別 `Box` 可撰寫 `void draw() {}`（不加 `public`）通過編譯
(B) 在 Java 中，子類別覆寫（Override）父類別 `protected` 方法時，允許將權限縮小為 `private`
(C) 在 Java 中宣告 `A a;` 會自動在 Stack 建立一個 `A` 實體物件，與 C++ 相同
(D) 在 Java 中，Upcasting（如 `Person p = new Student();`）永遠合法，但只能透過 `p` 呼叫 `Person` 所宣告的方法
(E) Java 的 `interface` 與 `abstract class` 兩者皆可使用 `new` 直接實體化

**Q21.** 追蹤下列 Java 程式的輸出結果： `[Hard]`
```java
class X {}
class Y extends X {}
class Z extends Y {}
class Alpha { int f(X x) { return 1; } }
class Beta extends Alpha { int f(Y y) { return 2; } }
class Gamma extends Beta {
    int f(Y y) { return 3; }
    int f(Z z) { return 4; }
}
public class Q21 {
    public static void main(String[] args) {
        Y y = new Z();
        Beta b = new Gamma();
        Alpha a = new Gamma();
        System.out.println(b.f(y) + " " + a.f(y));
    }
}
```
(A) `4 4`
(B) `3 3`
(C) `3 1`
(D) `2 1`
(E) 編譯錯誤，因 `Alpha` 沒有 `f(Y)`

**Q22.** 追蹤下列 Java 程式（含 `try-catch-finally` 回傳順序與 `PriorityQueue`）的輸出結果： `[Hard]`
```java
import java.util.PriorityQueue;
public class Q22 {
    static int test() {
        int x = 0;
        try {
            int q = 12 - 24 / 2;
            x = q + 1;
            return x;
        } catch (ArithmeticException e) {
            x += 10;
            return x;
        } finally {
            x += 100;
            System.out.print("F" + x + " ");
        }
    }
    public static void main(String[] args) {
        int ret = test();
        PriorityQueue<String> pq = new PriorityQueue<>();
        pq.add("pear");
        pq.add("apple");
        pq.add("mango");
        System.out.println("R" + ret + " " + pq.poll() + pq.peek());
    }
}
```
(A) `F101 R1 applemango`
(B) `F101 R101 applemango`
(C) `F110 R10 pearmango`
(D) `F101 R1 pearmango`
(E) `R1 F101 applemango`

👉 [查看本節練習題答案與詳細解析](#ans-sec-8)

---

<a id="sec-9"></a>
### 9. 程式語言演進、四大典範與 Scheme 追蹤 (PL Generations, Paradigms & Scheme)

#### 📌 核心概念
> - **程式語言世代演進（1GL–4GL，`NB-CS-CON-136` / `275`）**：
>   - **1GL（Machine Language，機器語言）**：由 `0`/`1` 組成，CPU 直接執行，不具跨平台性。
>   - **2GL（Assembly Language，組合語言）**：使用助記符（如 `ADD, SUB, MOV`），與 1GL 合稱**低階語言**；經 Assembler 組譯為 Object Code（含 Symbol Table / Text / Data Section），執行快、省空間、可直接操作硬體。
>   - **3GL（High-level Language，高階語言）**：程序式（C, FORTRAN, COBOL, BASIC, Pascal）、AI／函式與邏輯式（LISP, Prolog）、物件導向（C++, Java, Python, Smalltalk）。
>   - **4GL（Query / Non-procedural Language）**：宣告「要什麼」而非「怎麼算」，如 SQL（MySQL, Oracle）。
> - **結構化程式語言三大控制結構（`NB-CS-CON-276`）**：① **循序（Sequential）**、② **選擇（Selective / Conditional：`if-else`, `switch`）**、③ **重複（Iterative：`for`, `while`, `do-while`）**（進階延伸：Recursion、Composition）。
> - **四大程式語言典範（Programming Paradigms，台聯 106 Q20 / 108 Q22）**：
>   1. **Imperative / Procedural（指令式／程序式）**：以狀態改變與步驟指令為核心（FORTRAN, COBOL, BASIC, C, Pascal, Ada；多數**機器語言**亦屬 Imperative 典範〔**台聯 108 Q22**〕）。
>   2. **Object-Oriented（物件導向，OOP）**：以物件、封裝、繼承、多型組織程式（**Smalltalk 最早**，C++, Java, C#, Python）。
>   3. **Functional（函數式）**：將運算視為純函式組合與遞迴，避免可變狀態與副作用（**LISP, Scheme, Haskell, ML, F#**）。
>   4. **Declarative / Logic（宣告／邏輯式）**：以事實（Facts）與規則（Rules）推論解答（**Prolog, Datalog**；註：台聯 106 Q20 陷阱常誤把 Prolog 歸入 Functional！）。
> - **執行模型：編譯 vs 直譯 vs 混合（Hybrid）**：編譯（C, C++, FORTRAN, Pascal）；直譯（Python, JavaScript）；**Hybrid（Java, C#）**：先編譯成 Bytecode（`.class`），再由 JVM 直譯或 JIT 編譯執行。
> - **Scheme（LISP 方言）核心操作（台聯 112 Q4）**：採**前序括號表示法（Prefix Notation）** `(+ 1 2)` → `3`：
>   - **`(car lst)`**：回傳串列的**第一個元素（Head）**。
>   - **`(cdr lst)`**：回傳去掉第一個元素後的**其餘子串列（Tail）**。
>   - **`(cons elem lst)`**：將元素 `elem` 接到串列 `lst` 前端，組成新串列。
>   - **`(null? lst)`**：判斷是否為空串列 `'()`（回傳 `#t` / `#f`）。
>   - **`(cond (test1 expr1) ... (else exprN))`**：多分支條件求值（依序找第一個成立的條件）。

#### 📐 語法規則 / 求值對照
> | Scheme 表達式 | 求值結果 | 說明 |
> |:--------------|:---------|:-----|
> | `(list 4 5 6)` | `(4 5 6)` | 建立串列 |
> | `(car '(4 5 6))` | `4` | 取頭部元素 |
> | `(cdr '(4 5 6))` | `(5 6)` | 取尾部子串列（單元素 `(cdr '(6))` → `'()`） |
> | `(cons 1 '(2 3))` | `(1 2 3)` | 前插建構新串列 |
> | `(null? '())` | `#t` | 空串列判斷 |
> | `(even? 4)` / `(odd? 4)` | `#t` / `#f` | 偶奇判斷 |
>
> - **台聯 112 Q4 回顧**：
>   ```scheme
>   (define (mystery input-list)
>     (cond ((null? input-list) 0)
>           (else (+ 1 (mystery (cdr input-list))))))
>   (mystery (list 4 5 6))
>   ```
>   每次剝掉一個元素加 `1`，共 3 次 → **`3`**（即計算串列長度！）。

#### 💡 重要觀念提醒
> - **原筆記勘誤警示**：
>   - **`NB-CS-ERR-026`**：原筆記將 **Java** 單純歸類在「直譯語言（Interpret Language）」；正確應為 **編譯與直譯並存（Hybrid）語言**（先編譯為 Bytecode，再由 JVM 直譯／JIT 編譯執行）。
> - **考古題連結**：
>   - **台聯 106 Q20**：(A) C++/Java/C#/Python 為 OOP（對）；(B) 說 Functional 又稱 Procedural 且舉 FORTRAN/BASIC/COBOL（錯，兩者完全不同）；(C) 說 OOP 物件不能重用（錯）；(D) LISP 屬 Functional（對）；(E) 說 Prolog 屬 Functional（錯，Prolog 屬 **Logic Paradigm**！）。
>   - **台聯 108 Q22**：(A) 多數機器語言基於 Imperative 典範（對）；(B) 翻譯程式包含「執行程式」（錯，執行不是翻譯步驟）；(C) 多型是為不同型別提供單一介面（對）；(D) Scope 是變數有效存取的程式區域（對）；(E) 典型編譯器不建 Parse Tree（錯，語法分析會建 Parse Tree／AST）。

#### 📊 範例
> **題目**：追蹤下列 Scheme 函式呼叫 `(sum-pos (list 4 -2 7 0 3))` 的結果（已以 Python 驗證）：
> ```scheme
> (define (sum-pos lst)
>   (cond ((null? lst) 0)
>         ((> (car lst) 0) (+ (car lst) (sum-pos (cdr lst))))
>         (else (sum-pos (cdr lst)))))
> ```
> **逐步展開**：
> - `lst = (4 -2 7 0 3)`：`4 > 0` → `4 + (sum-pos '(-2 7 0 3))`
> - `lst = (-2 7 0 3)`：`-2 <= 0` → 跳過 → `(sum-pos '(7 0 3))`
> - `lst = (7 0 3)`：`7 > 0` → `7 + (sum-pos '(0 3))`
> - `lst = (0 3)`：`0 <= 0` → 跳過 → `(sum-pos '(3))`
> - `lst = (3)`：`3 > 0` → `3 + (sum-pos '())`
> - `lst = ()`：`null?` 成立 → `0`
> - 合計：`4 + 7 + 3 + 0 = 14`。
>
> **最終結果**：**`14`**

<a id="q-sec-9"></a>
#### ✏️ 練習題

**Q23.** 下列關於程式語言演進、典範與執行模型的敘述，何者**正確**？ `[Medium]`
(A) Prolog 與 LISP 皆屬於 Functional Paradigm，而 FORTRAN 與 COBOL 屬於 Declarative Paradigm
(B) Java 屬於純直譯語言（Purely Interpreted Language），執行前不需經過任何編譯階段
(C) SQL 屬於 4GL 查詢語言，具宣告式（Non-procedural）特性；多數機器語言基於 Imperative 典範
(D) 結構化程式設計的三大控制結構為：繼承（Inheritance）、封裝（Encapsulation）、多型（Polymorphism）
(E) 在編譯器進行程式翻譯的階段中，「執行該程式」屬於必要步驟之一

**Q24.** 考慮下列 Scheme 函式定義： `[Hard]`
```scheme
(define (transform lst)
  (cond ((null? lst) '())
        ((even? (car lst)) (cons (+ (car lst) 1) (transform (cdr lst))))
        (else (transform (cdr lst)))))
```
請問呼叫 `(transform (list 1 2 3 4 6))` 的回傳結果為何？
(A) `(2 4 6)`
(B) `(3 5 7)`
(C) `(1 3 5 7)`
(D) `(7 5 3)`
(E) `15`

👉 [查看本節練習題答案與詳細解析](#ans-sec-9)

---

## 📋 本章重點速記表

| # | 觀念 | 一句話定義 | 核心規則／公式 |
|:--|:-----|:----------|:--------------|
| 1 | `char` 號誌與指標大小 | 標準 C 中 `char` 有無號依編譯器而定；同平台所有指標等大 | `sizeof(int*) == sizeof(float****)`；`char` = implementation-defined |
| 2 | 巨集展開陷阱 | `#define` 只做純文字代換，無優先權保護 | `#define SQ(x) ((x) * (x))` |
| 3 | `scanf` vs `fgets` EOF | 讀取達 EOF 的回傳值不同 | `scanf`/`getchar` → `EOF` (`-1`)；`fgets` → `NULL` |
| 4 | 指標算術與陣列常數性 | 指標加減依型態大小跳步；陣列名稱不可被賦值 | `Addr(p+k) = Addr(p) + k·sizeof(T)`；`*(A++)` 錯 |
| 5 | `*p++` / `*++p` / `++*p` | 後置 `++` 優先權高於 `*`；前置 `++` 與 `*` 右結合 | `*p++` 移指標取舊值；`++*p` 改值不動指標 |
| 6 | `strncpy` / `strcat` 風險 | 長度 ≥ `n` 時 `strncpy` 不補 `'\0'`；`strcat` 不驗容量 | `strncpy(d, s, n); d[n] = '\0';` |
| 7 | `static` 區域變數 | 僅初始化一次，生命週期跨整個程式，作用域限區塊 | 遞迴＋`static` 須逐層追蹤終值與求值順序 |
| 8 | `volatile` | 阻止編譯器最佳化讀寫 | 非 `const`、非 atomic、非 thread-safe |
| 9 | 參數傳遞 `value-result` vs `name` | 離開時寫回 vs 每次重算 thunk | 別名 `swap(i, A[i])` 結果不同 |
| 10 | C++ 拷貝初始化與解構 | `T b = a;` 呼叫 Copy Ctor；Stack LIFO、Static 逆建構序 | 動態配置有 `new` 必有 `delete`（陣列用 `delete[]`） |
| 11 | `std::move(foo())` | 轉為 xvalue (`T&&`)，無益甚至破壞 Copy Elision / RVO | `T x = make();`（勿套 `std::move`） |
| 12 | 預設參數歧義 & `const T&` | `f(int)` 與 `f(int, int=10)` 撞在 `f(5)`；右值只綁 `const T&` | 非 const lvalue → `T&`；const/rvalue → `const T&` |
| 13 | C++ `virtual` 與虛擬解構子 | 無 `virtual` 採靜態繫結；多型刪除基類必加 `virtual ~B()` | `virtual void f() = 0;` = Abstract Class |
| 14 | 菱形繼承 | `D` 含兩份 `A` 會歧義，改 `virtual public A` | 只建構一次 `A`（順序 `A B C D`） |
| 15 | Java 多型與 Override | 參數選簽章看編譯期型態，執行版本看實際物件 | 子類權限 **`>=`** 父類；介面方法必 `public` |
| 16 | Java `PriorityQueue` & `finally` | `PriorityQueue` 預設 **Min-Heap**；`finally` 必執行 | `poll()` 移最小；`try` 有 `return` 仍先跑 `finally` |
| 17 | 四大典範與 Scheme | Imperative / OOP / Functional / Logic；Scheme 前序串列 | `car`=頭、`cdr`=尾、`cons`=前插、`null?`=空 |

---

## 🃏 考前速查卡片

| 正面 (問題) | 背面 (答案) |
|:-----------|:-----------|
| C 語言中 `if (n = 4)` 之後若還有 `else if (n = 6)`，會執行嗎？ | 不會。`n = 4` 為非 0（True），執行該分支後立刻離開整條 `if-else` 鏈。 |
| `int ar2[2][3]; int **p2 = ar2;` 可以編譯嗎？ | 不行。`ar2` 退化型別為 `int (*)[3]`（陣列指標），與 `int **` 不相容。 |
| 為什麼 `const int *p` 與 `int * const p` 不同？ | 前者指向內容不可改（`p` 可換目標）；後者指標本身不可改（`*p` 可改值）。 |
| `strlen("I am fine.")` 與 `sizeof("I am fine.")` 各是多少？ | `strlen` = `10`（不含 `'\0'`）；`sizeof` = `11`（含 `'\0'`）。 |
| 遞迴為何特別耗記憶體？ | 前一層未返回呼叫的 Activation Record 仍留在 Call Stack 上（並非複製多份程式碼）。 |
| `A(2,2)`（Ackermann 函式）等於多少？ | `7`。（連同背：`A(1,2)=4, A(2,1)=5, A(2,3)=9, A(3,2)=29`。） |
| C++ `Test t2 = t1;` 呼叫 Copy Constructor 還是 `operator=`？ | Copy Constructor（因正在建立新物件 `t2`）。 |
| 為什麼不應對回傳暫時值寫 `std::move(foo())`？ | 會將 prvalue 轉成 xvalue (`T&&`)，可能阻斷 Copy Elision / RVO（以及 `return std::move(local);` 阻斷 NRVO）。 |
| 同一類別 100 個物件，記憶體中共有幾份成員函式？ | 1 份（共享程式碼段），但有 100 份非靜態成員變數。 |
| C++ `base *a = new deri2(); a->print1();` 在 `print1` 未加 `virtual` 時印什麼？ | `base1`（C++ 預設靜態繫結，依指標宣告型態決定）。 |
| Java `PriorityQueue` 預設是 Min-Heap 還是 Max-Heap？ | Min-Heap（字典序最小者先 `poll()` 出來）。 |
| Java `class B extends A` 覆寫 `protected` 方法時，權限能改為 `private` 嗎？ | 不能！Java Override 權限必須 **`>=`** 父類別（只能放寬或相同）。 |
| Prolog 屬於哪種程式語言典範？ | Logic / Declarative Paradigm（非 Functional）。 |
| Scheme `(cdr '(4))` 回傳什麼？ | 空串列 `'()`（非 `4`，`car` 才是 `4`）。 |

---

## ⚠️ 本章常見考試陷阱（含原筆記勘誤）

1. **`NB-CS-ERR-026`（Java 執行模型）**：將 Java 誤歸純直譯語言 → Java 是編譯（Bytecode）＋直譯／JIT 並存的 **Hybrid** 語言。
2. **`NB-CS-ERR-027`（Call-by-address 漏最終值）**：`x=y; z=x;` 中 `z` 讀取的是更新後的 `a=3` → 最終輸出 `3 3 3`。
3. **`NB-CS-ERR-028`（高危：value-result ≠ name）**：原筆記紅筆誤寫 `= name` → 遇 aliasing（`swap(i, A[i])`）結果截然不同！
4. **`NB-CS-ERR-029`（C 布林值）**：原筆記寫 `1 : True` → C 中**任何非 `0` 值**皆為 True。
5. **`NB-CS-ERR-030`（指標連續追蹤與 `puts`）**：第 7 題 `*(++ptr)` 已移到 `s+3`，第 8 題 `*(ptr+1)` 應為 `5`（非 `4`）；輸出函式為 `puts(s)`。
6. **`NB-CS-ERR-031`（Freeing Mismatch）**：誤寫「由 Compiler 檢查」→ 編譯器不會強制阻擋 `new[]`/`delete` 混用，實為執行期 **UB**。
7. **`NB-CS-ERR-032`（雙重指標筆誤）**：原筆記寫 `int **c = &c;`（無法編譯）→ 應為 `int **c = &b;`。
8. **`NB-CS-ERR-033`（if-else 鏈與 Dangling Else）**：條件成立後會跳出整條 `if-else` 鏈；內層 `if (a)` 沒跑是因為外層 `else if (a==0)` 為假。
9. **`NB-CS-ERR-034`（運算子分類錯誤）**：`!`, `&&`, `||` 是**邏輯運算子**，不是關係運算子。
10. **`NB-CS-ERR-035`（高危：`strncpy` 與 `\n`）**：跳脫字元應為反斜線 `\n`（非 `/n`）；`strncpy` 在 `strlen(src) >= n` 時**不補 `'\0'`**，直接印出未初始化陣列為 UB。
11. **`NB-CS-ERR-036`（高危：`strcat` 溢出與 `else if`）**：對 `char s[] = "abc";` 呼叫 `strcat` 必發生 **Buffer Overflow / UB**；C 無 `elseif`。
12. **`NB-CS-ERR-054`（C++ 拼字與語法位置）**：`private:`（非 `privated:`）、`Inheritance`（非 `Inherence`），敘述須在函式內而非 `class` 定義主體。
13. **`NB-CS-ERR-055`（UML `-` 與 C++ 多型指標）**：UML `-` 為 **`private`**（非 `provided`）；`Cons` 非 `Lons`；C++ 須寫 `A* a = new B()` + `virtual`。
14. **`NB-CS-ERR-056`（高危：Override vs Overload）**：`Override` 是**覆寫**（非「多載」）；`Shape` 大小寫一致；`void` 函式不可 `return` 數值。
15. **`NB-CS-ERR-067`（Class 分號與解構子）**：成員與 `class {};` 結尾皆須 `;`；解構子 `~Person()` 不可帶參數。
16. **`NB-CS-ERR-068`（回傳型態省略）**：C++ 成員函式不可省略回傳型態（須寫 `void print()`）。
17. **`NB-CS-ERR-069`（高危：非虛擬名稱隱藏 vs Override）**：回傳面積不可寫 `void`；無 `virtual` 仍可定義同名函式（名稱隱藏／靜態繫結），加 `virtual` 才啟用動態繫結 Override。
18. **`NB-CS-ERR-070`（高危：Java 語法誤植 C++）**：C++ `new Car()` 回傳指標，須寫 `Car* c = new Car(); c->color = 100;`。
19. **`NB-CS-ERR-071`（高危：函式內重複宣告參數）**：不可寫 `int V2 = ...;` 重複宣告形參，應改為 `V2 = ...;`。
20. **`NB-CS-ERR-099`（高危：`PriorityQueue`）**：預設為 **Min-Heap**（非 Max-Heap），且移除頂端方法為 **`poll()`**（非無參數 `add()`）。
21. **`NB-CS-ERR-100`（高危：同名 ≠ Override）**：須名稱＋參數列完全相同且位於繼承體系才為 Override，參數不同是 Overload。
22. **`NB-CS-ERR-101`（循環繼承）**：`B extends C` 與 `C extends B` 無法編譯，應為 `B extends A`、`C extends B`。
23. **`NB-CS-ERR-102`（高危：Java Override 權限寫反）**：子類權限必須 **`>=`** 父類（非 `<=`）；Method Signature 不含 return type。
24. **`NB-CS-ERR-103`（高危：Java 動態繫結方向）**：`A z = new C();` 由實際型態 `C` 往上找（`z.a2()` → `B.a2()`；`z.a1()` → `C.a1()`）。
25. **`NB-CS-ERR-104`（Interface 實作細節）**：實作名稱須對應方法名 `getarea()`（非介面名）並加 **`public`**；介面方法需括號 `void move();`。
26. **其他台聯 A4 高頻實戰陷阱**：`(*in--)++` 中 `&c - 1` 觸發 ISO C UB（111 Q25）；`static` 遞迴＋未指定 `<<` 求值順序（114 Q25）；`function(5)` 預設參數歧義（114 Q22）；`std::move(foo())` 破壞 RVO（114 Q16）；`volatile` 非 thread-safe（113 Q2）。

---

## 🔑 本章練習題答案與詳細解析 (Answer Key)

<a id="ans-sec-1"></a>
### Section 1 詳解（[↩ 返回 Section 1 題目](#q-sec-1)｜[🗺️ 返回知識樹](#tree-diagram)）

- **Q1. 答案：(C)** `[Medium]`
  - **解析**：`scanf`、`getchar`、`fgetc` 遇 EOF 回傳 `EOF`（通常 `-1`），而 `fgets` 遇 EOF 或錯誤回傳 `NULL`（台聯 113 Q3）。
  - **誘答選項分析**：(A) 錯，`char` 預設號誌在標準 C 為 **implementation-defined**（114 Q11）；(B) 錯，同平台所有指標大小皆相等；(D) 錯，C 中「任何非 `0` 值」皆為 True（`NB-CS-ERR-029`）；(E) 錯，`for (;;);` 為無窮迴圈，不會佔用 Stack 空間而崩潰。
- **Q2. 答案：(A)** `[Hard]`
  - **解析**：（已以 `gcc -std=c11` 驗證輸出 `25 3`）`for` 迴圈跳過 `i=2, 5`，`sum = 1 + 3 + 4 + 6 = 14`。接著 `if (k = 0)` 將 `k` 設為 `0`（False）；`else if (k = 3)` 將 `k` 設為 `3`（True），計算 `(7 / 2) + (1 << 3) = 3 + 8 = 11`（整數除法截斷為 `3`，`1 << 3 = 8`），故 `sum = 14 + 11 = 25`，並跳過 `else`。最終印出 `25 3`。
  - **誘答選項分析**：(B) 忘記 `k = 3` 賦值會改變 `k`；(C) 誤將 `7 / 2` 當四捨五入 `4`；(D) 誤以為 `else if` 成立後還會繼續執行 `else`（`NB-CS-ERR-033`）；(E) 漏算 `else if (k = 3)` 內的累加。
- **Q3. 答案：(C)** `[Hard]`
  - **解析**：（已以 `gcc -std=c11` 驗證輸出 `r1=11 r2=12 c=0 cond=1 cond2=0`）
    - `r1 = SQ(a + b)` 展開為 `a + b * a + b = 2 + 3 * 2 + 3 = 11`。
    - `r2 = 3 * TWICE(a + 1)` 展開為 `3 * (a + 1) + (a + 1) = 3 * 3 + 3 = 12`（外層未加總括號！）。
    - `cond = (a == 2) || (++c > 0)`：左運算元為 True，觸發短路求值，`++c` **不執行**，`cond = 1, c = 0`。
    - `cond2 = (a != 2) && (++c > 0)`：左運算元為 False，再次短路，`++c` **不執行**，`cond2 = 0, c = 0`。
  - **誘答選項分析**：(A)(E) 忽略巨集無括號展開；(B)(D) 忽略 `||`/`&&` 的短路求值會跳過 `++c` 副作用。

<a id="ans-sec-2"></a>
### Section 2 詳解（[↩ 返回 Section 2 題目](#q-sec-2)｜[🗺️ 返回知識樹](#tree-diagram)）

- **Q4. 答案：(A)** `[Medium]`
  - **解析**：（已以 `gcc -std=c11` 驗證輸出 `1 6 11 7 9 | r=7`）呼叫 `tweak(a + 1)` 時，`p` 指向 `&a[1]`（值 `3`）。`t = 3`；`*p++ = 6` 將 `a[1]` 改為 `6` 並使 `p` 前進至 `&a[2]`（值 `5`）；`*p += *(p - 1)` 使 `a[2] = 5 + 6 = 11`；`return *(p + 1)` 回傳 `a[3] = 7`。陣列名稱 `a` 為不可修改左值，故 `*(a++) = 0;` 必定 **Compile Error**。
  - **誘答選項分析**：(B) 誤用更新前的 `a[1] = 3` 算 `5 + 3 = 8`；(C) 誤以為 `p` 在 `a[3]`；(D)(E) 誤把陣列名稱當一般指標變數。
- **Q5. 答案：(D)** `[Hard]`
  - **解析**：（已以 `gcc -std=c11 -Werror` 驗證：`(A)(B)(C)(E)` 皆通過，`(D)` 報 `initialization/assignment from incompatible pointer type`）`ar2` 退化後型別為 `int (*)[3]`（指向含 3 個 `int` 的陣列），與 `int **`（指向 `int*` 的指標）**完全不相容**（台聯 108 Q23 核心考點）。
  - **誘答選項分析**：考生常誤把二維陣列當成「指標的指標」而以為 `p2 = ar2;` 合法；實際上二維陣列是一塊連續的 `2×3` `int` 區塊，列與列之間並沒有指標陣列。
- **Q6. 答案：(B)** `[Hard]`
  - **解析**：（已以 `gcc -std=c11` 驗證輸出 `12 21 29 26`）
    - 初始 `arr = {10, 20, 30}`, `it.val = 5`。
    - `fp(arr)` 呼叫 `step(arr)`：`arr[0] += 2 → 12`，`arr[1] -= 1 → 19`，得 `{12, 19, 30}`。
    - `fp(arr + 1)` 呼叫 `step(&arr[1])`：`arr[1] += 2 → 21`，`arr[2] -= 1 → 29`，得 `{12, 21, 29}`。
    - `pit->val += (*(&arr[1]))` 即 `it.val = 5 + 21 = 26`。
  - **誘答選項分析**：(A) 漏做第二次 `fp(arr + 1)` 對 `arr[1]` 的 `+2`；(C) 誤算 `arr[1]` 為 `22`；(D) 以為函式指標不能修改原陣列。

<a id="ans-sec-3"></a>
### Section 3 詳解（[↩ 返回 Section 3 題目](#q-sec-3)｜[🗺️ 返回知識樹](#tree-diagram)）

- **Q7. 答案：(A)** `[Medium]`
  - **解析**：（已以 MinGW 32-bit `gcc -std=c11` 驗證輸出 `strlen=7 sz_s=8 sz_p=4 cmp=-1`）`"NTHU CS"` 含中間 1 個空白共 7 個字元，故 `strlen(s) = 7`；`sizeof(s)` 含結尾 `'\0'` 故為 `8`；`p` 為 `char*` 指標，32-bit 下占 `4` Bytes（64-bit 下為 `8` Bytes）；`'B' < 'C'` 故 `strcmp("AB", "AC") < 0` → `-1`。
  - **誘答選項分析**：(B) 漏算空白字元；(D) 混淆 `sizeof(s)` 與 `strlen(s)`；(E) 把 `'\0'` 計入 `strlen`。
- **Q8. 答案：(B)** `[Hard]`
  - **解析**：（已以 `gcc -std=c11` 驗證輸出 `SETSYM`）`strlen("SYSTEM") = 6`，故初始 `i = 1, j = 4`。第 1 輪交換 `s[1]='Y'` 與 `s[4]='E'` → `"SESTYM"`；第 2 輪 `i=2, j=3` 交換 `s[2]='S'` 與 `s[3]='T'` → `"SETSYM"`；接著 `i=3, j=2` 結束。`char a[] = "hi";` 只有 3 Bytes，呼叫 `strcat(a, "!");` 需要 4 Bytes，必引發 **Buffer Overflow / UB**（`NB-CS-ERR-036`）。
  - **誘答選項分析**：(A) 忘記 `strncpy` 在長度 ≥ `n` 時不自動補 `'\0'`（`NB-CS-ERR-035`）；(C) C 靜態陣列不會自動擴容；(D) 標準僅保證正／負／零，不限定 `-1/0/1`；(E) 字串常值置於唯讀區，修改屬 UB。

<a id="ans-sec-4"></a>
### Section 4 詳解（[↩ 返回 Section 4 題目](#q-sec-4)｜[🗺️ 返回知識樹](#tree-diagram)）

- **Q9. 答案：(C)** `[Medium]`
  - **解析**：`volatile` 告知編譯器不可最佳化該變數（每次存取必實際讀寫記憶體），例如硬體暫存器或 ISR 共享旗標（台聯 113 Q2）。
  - **誘答選項分析**：(A) `volatile` **不保證** atomicity 與 thread-safety（多執行緒需 mutex/atomic）；(B) 恰好相反，它防止變數被快取於暫存器；(D) `static` 區域變數配置在 Data/BSS 區，不會隨函式返回釋放；(E) 遞迴佔記憶體的是 Call Stack 上的 Activation Records，程式碼在 Text 區只存一份（台聯 109 Q9）。
- **Q10. 答案：(B)** `[Hard]`
  - **解析**：（已以 Python 驗證）
    - **Call-by-value-result（進入點綁定寫回位址 `i` 與 `A[1]`）**：複製 `x=1, y=2` → 內部交換得 `x=2, y=1` → 離開時寫回 `i = 2` 與 `A[1] = 1` → **`(2, [10, 1, 30])`**。
    - **Call-by-name（每次重算實參）**：`temp = i` (= `1`) → `i = A[i]` (= `A[1] = 2`) → `A[i] = temp` (**此時 `i` 已是 `2`，寫入的是 `A[2]`！**) → **`(2, [10, 2, 1])`**！
  - **誘答選項分析**：(A) 即原筆記 `NB-CS-ERR-028` 的錯誤理解（誤以為兩者完全相同），此題正是用來徹底破除該迷思！
- **Q11. 答案：(C)** `[Hard]`
  - **解析**：（已以 `gcc -std=c11` 驗證 `v=9 calls=8`）
    - `count_rec(5)` → `count_rec(4) + count_rec(3)`（call #1）
    - `count_rec(4)` → `count_rec(2) + 1` → `(count_rec(1) + 1) + 1` = `2 + 1 + 1 = 4`（共 3 次：`4, 2, 1`）
    - `count_rec(3)` → `count_rec(2) + count_rec(1)` → `(count_rec(1) + 1) + 2` = `3 + 2 = 5`（共 4 次：`3, 2, 1, 1`）
    - 合計：`v = 4 + 5 = 9`，`calls = 1 + 3 + 4 = 8`。
  - **誘答選項分析**：(B) 漏算 `count_rec(3)` 與 `count_rec(4)` 各會呼叫一次 `count_rec(2)`（無記憶化 Memoization）。

<a id="ans-sec-5"></a>
### Section 5 詳解（[↩ 返回 Section 5 題目](#q-sec-5)｜[🗺️ 返回知識樹](#tree-diagram)）

- **Q12. 答案：(B)** `[Medium]`
  - **解析**：（已以 `g++ -std=c++14` 驗證輸出 `C CP CP CP C D D D D D `）
    1. `Node n1;` → Default (`C`)
    2. `Node n2 = n1;` → Copy Init (`CP`)
    3. `Node n3(n2);` → Direct Copy (`CP`)
    4. `f(n1);` → **傳值參數 `Node x` 觸發 Copy Ctor (`CP`)**；函式內 `static Node s;` 首次建構 (`C`)；離開 `f` 銷毀 `x` (`D`)。
    5. 離開 `main` 依 LIFO 銷毀 `n3, n2, n1` (`D D D`)；程式結束銷毀 `s` (`D`)。
    共 5 次建構（2 Default + 3 Copy）、5 次解構。
  - **誘答選項分析**：(A) 把 `Node n2 = n1;` 誤當成預設建構＋賦值；(C)(D) 忘記 `f(Node x)` 傳值呼叫會產生一次拷貝建構與一次解構！
- **Q13. 答案：(D)** `[Hard]`
  - **解析**：`Test t2 = t1;` 在宣告新物件時進行拷貝初始化，故呼叫 Copy Constructor（台聯 114 Q21）。
  - **誘答選項分析**：(A) C++ Reference 不可為 `nullptr` 且不可重新綁定（105 Q25）；(B) `new[]` 必須配 `delete[]`，編譯器不會保證攔截錯配（`NB-CS-ERR-031`）；(C) C++14 起有 Variable Template（106 Q26）；(E) Java 初期無泛型（106 Q26）。
- **Q14. 答案：(B)** `[Hard]`
  - **解析**：（已以 `g++ -std=c++14` 驗證輸出 `A: C D | B: C MV D D `）`Buf x = makeBuf();` 直接觸發 Copy Elision，零 Move/Copy（C++17 更列為強制保證 Guaranteed Copy Elision）；而 `std::move(makeBuf())` 將 prvalue 轉為 xvalue（`Buf&&`），破壞 Copy Elision，多呼叫一次 `Buf(Buf&&)`（`MV`）並多一次暫時物件解構（`D`）（對照台聯 114 Q16）。
  - **誘答選項分析**：(A) 忘記 C++14/17 的 Copy Elision；(C) 盲信「加 `std::move` 總會更快」；(D) `std::move` 轉為 **rvalue reference**（xvalue），不是 lvalue reference；(E) `Buf&&` 正是會觸發 Move Constructor。

<a id="ans-sec-6"></a>
### Section 6 詳解（[↩ 返回 Section 6 題目](#q-sec-6)｜[🗺️ 返回知識樹](#tree-diagram)）

- **Q15. 答案：(D)** `[Hard]`
  - **解析**：（已以 `g++ -std=c++14` 驗證，於 `calc(3);` 報 `error: call of overloaded 'calc(int)' is ambiguous`）三個重載宣告本身可並存，但在呼叫 `calc(3);` 時，`calc(int)` 與 `calc(int, int=5)` 皆為精確匹配，編譯器無法選擇（台聯 114 Q22）。
  - **誘答選項分析**：(A)(B) 誤以為編譯器會偏好參數較少或預設參數版本；(C) 錯，若沒有寫 `calc(3);` 只寫 `calc(3, 7);`，三函式定義本身可通過編譯！
- **Q16. 答案：(A)** `[Medium]`
  - **解析**：（已以 `g++ -std=c++14` 驗證輸出 `R:4 CR:9 CR:10 a=8`）`a` 為非 `const` 左值 → 選 `show(int&)` 並把 `a` 乘 2 成 `8`；`b` 為 `const int` → 選 `show(const int&)`；字面常數 `10` 為右值，只能綁 `const int&` → 選 `show(const int&)`（台聯 114 Q23 延伸）。
  - **誘答選項分析**：(B) 忽略 `a` 優先綁定非 `const` `int&`；(C) `const int b` 不能丟棄 `const` 綁定 `int&`；(D) `const int&` 可合法綁定右值 `10`；(E) Low-level const 構成合法重載。

<a id="ans-sec-7"></a>
### Section 7 詳解（[↩ 返回 Section 7 題目](#q-sec-7)｜[🗺️ 返回知識樹](#tree-diagram)）

- **Q17. 答案：(D)** `[Medium]`
  - **解析**：不論採 `public`、`protected` 或 `private` 繼承，父類別的 `private` 成員在子類別中皆不可直接存取（台聯 105 Q25）。
  - **誘答選項分析**：(A) 成員函式只存一份（共享），只有非靜態成員變數每物件各一份（109 Q13）；(B) UML `-` 為 **`private`**，非 `provided`（`NB-CS-ERR-055`）；(C) 應為**低耦合、高內聚**；(E) 傳值會發生 Object Slicing 而喪失多型。
- **Q18. 答案：(C)** `[Hard]`
  - **解析**：（已以 `g++ -std=c++14` 驗證輸出 `B1 L2 ~B `，並出現 `-Wdelete-non-virtual-dtor` 警告）`m1()` 未加 `virtual` → 靜態繫結呼叫 `Base::m1()`（`B1`）；`m2()` 在 `Base` 有加 `virtual` → 即使 `Mid`/`Leaf` 未重複寫 `virtual`，該函式在整條繼承鏈中**仍為虛擬函式**，動態繫結呼叫 `Leaf::m2()`（`L2`）；`~Base()` 非 `virtual`，透過 `Base*` 執行 `delete p;` 屬 C++ 標準未定義行為（實務輸出 `~B`，漏掉 `~L` 與 `~M`）。
  - **誘答選項分析**：(A) 忽略 `m1` 與 `~Base` 無 `virtual`；(E) C++ 中子類覆寫虛擬函式時可不重複寫 `virtual`（實務建議寫 `override` 防拼錯）。
- **Q19. 答案：(B)** `[Hard]`
  - **解析**：（已以 `g++ -std=c++14` 驗證：無 `virtual` 繼承報 `request for member 'x' is ambiguous`；加上 `virtual public A` 輸出 `A B C D x=1`）虛擬繼承讓 `B`、`C` 共享唯一一份 `A` 子物件，由 `D` 初始化，故 `A()` 僅呼叫一次。
  - **誘答選項分析**：(A) 會有兩份 `A` 導致歧義編譯錯誤；(C) 純虛擬函式語法為 `= 0;` 且抽象類別不可直接 `new`；(D) 虛擬繼承只建構一次 `A`；(E) Java 不允許類別多重繼承。

<a id="ans-sec-8"></a>
### Section 8 詳解（[↩ 返回 Section 8 題目](#q-sec-8)｜[🗺️ 返回知識樹](#tree-diagram)）

- **Q20. 答案：(D)** `[Medium]`
  - **解析**：Upcasting 永遠合法，編譯期檢查透過宣告型態 `Person` 進行，執行期依實際物件動態繫結（`NB-CS-CON-131` / `NB-CS-180`）。
  - **誘答選項分析**：(A) 已以 `javac` 驗證失敗（介面方法預設 `public`，實作時不可降級為 package-private，`NB-CS-ERR-104`）；(B) Java Override 權限必須 **`>=`** 父類（`NB-CS-ERR-102`）；(C) Java `A a;` 只是參考變數（`null`），不會產生物件；(E) 介面與抽象類別皆不可直接 `new`。
- **Q21. 答案：(C)** `[Hard]`
  - **解析**：（已以 `javac`/`java` JDK 25 驗證輸出 `3 1`）
    - `b.f(y)`：`b` 靜態型態 `Beta`（有 `f(X)` 與 `f(Y)`），`y` 靜態型態 `Y` → 編譯期選定簽章 `f(Y)`；執行期實際物件為 `Gamma` → 呼叫 `Gamma.f(Y)` 回傳 **`3`**。
    - `a.f(y)`：`a` 靜態型態 `Alpha`（只有 `f(X)`！）→ `Y` 可向上轉型為 `X`，編譯期選定簽章 `f(X)`；`Gamma` 並未覆寫 `f(X)` → 呼叫 `Alpha.f(X)` 回傳 **`1`**！
  - **誘答選項分析**：(A) 誤用 `y` 執行期型態 `Z` 選 `f(Z)`；(B) 誤以為 `a` 是 `Gamma` 就會無視 `Alpha` 的介面範圍呼叫 `f(Y)`；(D) 忘記 `Gamma` 有動態覆寫 `f(Y)`。
- **Q22. 答案：(A)** `[Hard]`
  - **解析**：（已以 `javac`/`java` JDK 25 驗證輸出 `F101 R1 applemango`）
    - `12 - 24 / 2 = 12 - 12 = 0`（**不會**除以零！），`x = 1`，`return x;` 先暫存回傳值 `1`，**再執行 `finally`**：`x` 變為 `101` 印出 `F101 `（但因 `return` 的純量值已先快照，函式仍回傳 **`1`**！）。
    - `PriorityQueue` 預設 **Min-Heap**：`"apple" < "mango" < "pear"`，故 `poll()` 印並移 `"apple"`，`peek()` 印 `"mango"`。
  - **誘答選項分析**：(B) 誤以為 `finally` 改動區域變數 `x` 會覆蓋已準備回傳的 `1`（除非 `finally` 內另寫 `return`！）；(C) 錯算 `12 - 24 / 2` 為除以零觸發 catch；(D) 把 Java `PriorityQueue` 誤當 Max-Heap（`NB-CS-ERR-099`）；(E) 忽略 `finally` 必定在方法真正返回前執行。

<a id="ans-sec-9"></a>
### Section 9 詳解（[↩ 返回 Section 9 題目](#q-sec-9)｜[🗺️ 返回知識樹](#tree-diagram)）

- **Q23. 答案：(C)** `[Medium]`
  - **解析**：SQL 為 4GL 非程序式查詢語言（`NB-CS-CON-136`）；多數機器語言基於 Imperative 指令式典範（台聯 108 Q22）。
  - **誘答選項分析**：(A) Prolog 屬 **Logic**，FORTRAN/COBOL 屬 **Imperative/Procedural**（106 Q20）；(B) Java 為 **Hybrid**（Bytecode + JVM 直譯／JIT，`NB-CS-ERR-026`）；(D) 三大控制結構為循序、選擇、重複（`NB-CS-CON-276`），封裝繼承多型是 OOP 三大特性；(E) 執行程式並非翻譯步驟（108 Q22）。
- **Q24. 答案：(B)** `[Hard]`
  - **解析**：（已以 Python 驗證輸出 `[3, 5, 7]` → Scheme `(3 5 7)`）
    - `lst = (1 2 3 4 6)`：`1` 為奇 → 略過
    - `lst = (2 3 4 6)`：`2` 為偶 → `(cons 3 ...)`
    - `lst = (3 4 6)`：`3` 為奇 → 略過
    - `lst = (4 6)`：`4` 為偶 → `(cons 5 ...)`
    - `lst = (6)`：`6` 為偶 → `(cons 7 ...)`
    - `lst = ()`：`null?` → `'()`
    - 由內往外組合：`(cons 3 (cons 5 (cons 7 '())))` = **`(3 5 7)`**。
  - **誘答選項分析**：(A) 漏了 `(+ (car lst) 1)`；(C) 反把奇數留下；(D) 誤以為 `cons` 會反轉串列順序；(E) 把 `cons` 當成數值加法。

---

## 📊 本章練習題統計

| 難度 | 題數 | 題號分布 |
|:-----|:----:|:---------|
| Easy | 0 | —（本章依台聯大 A4 頂標規格聚焦 Medium–Hard） |
| Medium | 9 | Q1, Q4, Q7, Q9, Q12, Q16, Q17, Q20, Q23 |
| Hard | 15 | Q2, Q3, Q5, Q6, Q8, Q10, Q11, Q13, Q14, Q15, Q18, Q19, Q21, Q22, Q24 |
| **合計** | **24** | Section 1–9 每節 2–3 題 |

> 🔗 **下一步建議**：完成本章閱讀與自我檢核後，建議使用 **Mock Exam Generator**（針對 Chapter 4 出一份含互動 `.exam.json` 的限時測驗）或 **Question Sweeper**（針對 115 以外的脆弱考點：`virtual`、建構順序、`const T&`、`volatile`、Java 動態派發進行專題掃題）以強化長期記憶。
