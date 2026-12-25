# Chapter 9: 系統軟體、軟體工程、電腦圖學與 AI 專題 (Systems, SE, Graphics & AI)

> 📅 生成日期：2026-12-24
> 🎯 目標考試：116 台聯大 A4 清大資工（90–95+ 頂標）
> 📄 來源檔案：
> - [Notability_CS_Question_Bank.md](./../../Reference/Transfer/Notability_PDF_計概/Notability_CS_Question_Bank.md)（`NB-CS-CON-006, 051–056, 101–102, 116–119`；勘誤 `NB-CS-ERR-017, 018, 026, 055`；原筆記 `CH1 系統程式.pdf`、`SP1.1 Background.pdf`、`CH3 物件導向 Object Oriented.pdf`）
> - [歷屆計算機概論_OCR_cache.md](./../../Reference/Transfer/台聯大考古題/計算機概論/歷屆計算機概論_OCR_cache.md)（台聯大 A4 `106 Q5–8`、`107 Q4, Q14`、`108 Q5, 6, 16, 19, 20, 22, 29, 30`、`109 Q6, Q23`、`111 Q5, Q13, Q17`、`113 Q1, Q6, Q10, Q12`）
> - [Learning_Status.md](./../../Test_Bank/Exam_paper/Transfer/計算機概論/Learning_Status.md)

---

> [!IMPORTANT]
> 本章收錄**跨章節高報酬選題專區**：單題難度普遍低於 C++/DS/OS 深水題，但在台聯大 A4 幾乎年年出現 2–4 題（約 8–16 分）。要穩拿 90–95+ 頂標，此區屬於「**零失誤必拿分**」——核心策略是精準辨識**定義字眼、階段歸屬與專有名詞對照**，避免因印象模糊失分。

---

## 🗺️ 知識架構總覽 (Tree Diagram)

```mermaid
flowchart LR
    Root(["Chapter 9: 系統軟體、軟工、圖學與 AI"])

    Root --> Sec1["1. 系統軟體與組譯連結載入"]
    Sec1 --> S1A["System vs Application Software"]
    Sec1 --> S1B["Machine Dependency (SP1.1)"]
    Sec1 --> S1C["Source vs Object Program"]
    Sec1 --> S1D["Assembler / Linker / Loader / Relocation"]
    Sec1 --> S1E["Macro Preprocessor"]

    Root --> Sec2["2. 編譯器與直譯器階段"]
    Sec2 --> S2A["Lexical → Parsing → Semantic → Opt → CodeGen"]
    Sec2 --> S2B["Machine-independent Optimization 4 技巧"]
    Sec2 --> S2C["Interpreter 不含 Preprocessing (113 Q1)"]
    Sec2 --> S2D["Compiler vs Interpreter vs Hybrid JVM"]
    Sec2 --> S2E["HTML / CSS / JS 語言界線"]

    Root --> Sec3["3. 軟體工程模型、UML 與測試維護"]
    Sec3 --> S3A["SDLC 嚴謹度: Waterfall vs Agile/XP"]
    Sec3 --> S3B["Low Coupling & High Cohesion"]
    Sec3 --> S3C["UML vs DFD / Structure Chart"]
    Sec3 --> S3D["White-box vs Black-box Testing"]
    Sec3 --> S3E["Program Maintenance & Benchmarks"]

    Root --> Sec4["4. GoF 設計模式 (Design Patterns)"]
    Sec4 --> S4A["Factory Method (113 Q6)"]
    Sec4 --> S4B["Abstract Factory / Builder / Prototype"]
    Sec4 --> S4C["Adapter (結構型)"]
    Sec4 --> S4D["Singleton / Observer / Strategy"]

    Root --> Sec5["5. 電腦圖學與著色渲染管線"]
    Sec5 --> S5A["Rendering Pipeline vs Triangulation"]
    Sec5 --> S5B["Flat vs Gouraud vs Phong Shading"]
    Sec5 --> S5C["Local vs Global: Ray Tracing & Radiosity"]
    Sec5 --> S5D["Bitmap vs Vector (交叉 Ch1)"]

    Root --> Sec6["6. AI 基礎、電商模式與邏輯推理"]
    Sec6 --> S6A["Deep Learning ∈ ANN"]
    Sec6 --> S6B["Production System 三大元件"]
    Sec6 --> S6C["Meta-reasoning 核心挑戰 (113 Q10)"]
    Sec6 --> S6D["Distributed / P2P 與 B2B/B2C/C2C/O2O"]
    Sec6 --> S6E["邏輯推演題 (窮舉與矛盾法)"]

    %% 節點點擊跳轉事件
    click Sec1 href "#sec-1" "👉 點擊前往 1. 系統軟體、組譯、連結與載入"
    click Sec2 href "#sec-2" "👉 點擊前往 2. 編譯器與直譯器階段"
    click Sec3 href "#sec-3" "👉 點擊前往 3. 軟體工程模型、UML 與測試維護"
    click Sec4 href "#sec-4" "👉 點擊前往 4. GoF 設計模式"
    click Sec5 href "#sec-5" "👉 點擊前往 5. 電腦圖學與著色渲染管線"
    click Sec6 href "#sec-6" "👉 點擊前往 6. 人工智慧基礎、電商模式與邏輯推理"
```

<a id="tree-diagram"></a>

### 🎯 本章學習進度檢核 (完成後打勾，建立成就反饋)

- [ ] [1. 系統軟體、組譯、連結與載入 (System Software, Assembler, Linker & Loader)](#sec-1)
- [ ] [2. 編譯器與直譯器階段 (Compiler vs Interpreter Phases)](#sec-2)
- [ ] [3. 軟體工程模型、UML 與測試維護 (SDLC, UML, Testing & Maintenance)](#sec-3)
- [ ] [4. 設計模式：GoF 建立型與結構型高頻考點 (Design Patterns)](#sec-4)
- [ ] [5. 電腦圖學與著色渲染管線 (Computer Graphics, Shading & Global Illumination)](#sec-5)
- [ ] [6. 人工智慧基礎、電商模式與邏輯推理 (AI Fundamentals, E-Commerce & Deduction)](#sec-6)

---

## 📖 知識點教材

<a id="sec-1"></a>
### 1. 系統軟體、組譯、連結與載入 (System Software, Assembler, Linker & Loader)

#### 📌 核心概念
> - **應用軟體（Application Software） vs 系統軟體（System Software）**（`NB-CS-CON-051, 101`）：
>   - **應用軟體**直接解決終端使用者問題（如 Word、Excel、Photoshop），開發者通常不必了解底層硬體架構。
>   - **系統軟體**支援電腦硬體運作與其他軟體開發，最大特徵是**機器相依性（Machine Dependency）**，開發者必須掌握目標機器架構。常見代表：**作業系統（Operating System, OS）**、**公用程式（Utility Program）**、**常式（Routine）**、**組譯器（Assembler）**、**連結器（Linker）**、**載入器（Loader）**、**巨集前置處理器（Macro Processor）**、**編譯器（Compiler）**、**直譯器（Interpreter）**、除錯系統（Debugging System）、版本控制系統（Source Code Control System）與 DBMS（`NB-CS-CON-102`）。
> - **原始程式（Source Program） vs 目的程式（Object Program）**（**111 Q5**）：
>   - **原始程式（Source Program）**：以高階語言（如 C/C++）或**組合語言（Assembly Language）**撰寫、給人閱讀的輸入程式。組譯器的輸入是組合語言原始程式，不可誤認為目的程式。
>   - **目的程式（Object Program / Object Code）**：經 Assembler 或 Compiler 翻譯後產生的機器碼（或可重定址目的模組，如 `.o` / `.obj`），尚可能含有未解析的外部符號參考。
> - **巨集前置處理器（Macro Preprocessor）**（`NB-CS-CON-056`）：
>   - 在正式組譯或編譯前執行**純文字替換（Textual Substitution）**與**巨集展開（Macro Expansion）**，例如 C 語言的 `#define` 巨集與 `#include` 標頭檔引入；前置處理器不做型別檢查，也不懂運算子優先權。
> - **組譯、連結、載入與重定址（Relocation）**（`NB-CS-CON-052`）：
>   - **組譯器（Assembler）**：將組合語言（Source Program）翻譯為目的碼（Object Code）。
>   - **連結器（Linker）**：合併多個 Object Files 並連結外部**函式庫（Function Library）**（如 `printf`、`math`），解析跨模組符號（External Symbol Resolution），產生可執行檔（Executable）。
>   - **載入器（Loader）**：將可執行檔（或已連結之目的碼）載入主記憶體（Memory）；因載入的實體/虛擬起始位址未必固定，必須調整程式中與位址相關的欄位，此即**重定址（Relocation）**。

#### 📐 階段流程與分類準則
> ```text
> Source Program (.c / .asm)
>    │  [Preprocessor]  巨集展開 (#define, #include, macro)
>    ▼
> Expanded Source
>    │  [Compiler / Assembler]  轉成目的碼 (尚未解析外部庫)
>    ▼
> Object Program (.o / .obj)  +  External Libraries (.a / .lib)
>    │  [Linker]  符號解析 (Symbol Resolution) + 合併區段
>    ▼
> Executable File (a.out / .exe)
>    │  [Loader]  配置記憶體 + 重定址 (Relocation) + 交出控制權執行
>    ▼
> Running Process in Main Memory
> ```
>
> **機器相依性（Machine Dependency）判斷準則（`SP1.1 Background.pdf`）**：
> - **機器相依（Machine-Dependent）**：機器碼（Machine Code）、指令格式（Instruction Formats）、定址模式（Addressing Modes）、暫存器配置（Registers）。
> - **機器獨立（Machine-Independent）**：一般性程式碼最佳化邏輯（General Code Optimization）、組譯器兩階段（Pass 1 / Pass 2）的抽象設計架構。

#### 💡 重要觀念提醒
> | 比較維度 | Assembler | Linker | Loader | Macro Preprocessor |
> | :--- | :--- | :--- | :--- | :--- |
> | **輸入** | Assembly Source | 多個 Object Code + Library | Executable / Object Code | 含巨集指令之 Source |
> | **輸出** | Object Code（含重定址資訊） | Executable（或合併後模組） | 記憶體中可執行映像 | 展開後 Source（純文字） |
> | **核心職責** | 助記碼轉機器碼 | 外部符號解析與函式庫連結 | 載入 MEM 與**重定址（Relocation）** | 巨集展開與檔案引入 |
> | **是否做型別檢查** | 視組譯器指令語法檢查 | 不做語言層級型別檢查 | 否 | **否（純文字代換）** |
>
> - **常見誤解**：看到「組合語言（Assembly Language）」就以為是 Object Program。**正確觀念**：組合語言仍是 **Source Program**（111 Q5 正解 `(E)`），經 Assembler 翻譯後的機器碼才是 Object Program。
> - **記憶體口訣**：**A** 轉碼、**L** 連庫（Linker）、**L** 載入重定位（Loader + Relocation）；**Pre** 只做字串展開。
> - 🔗 **關聯**：Chapter 2 — 指令格式與定址模式（ISA & Addressing Modes）；Chapter 3 — 記憶體管理與 Dynamic/Load-time Binding；Chapter 4 — C 語言 `#define` 巨集陷阱（對照 107 Q16）。

#### 📊 範例
> **題目**：某嵌入式專案將原本在 x86-64 上執行的 C 專案移植到 RISC-V 開發板，建置腳本依序執行 `cpp`、`gcc -c`、`ld` 與開機載入器。請問：
> (1) `main.c` 中呼叫了 `sqrt()`，但編譯單一檔案時只看到 `<math.h>` 的函式宣告。哪個工具負責把 `sqrt` 的實際機器碼納入？
> (2) 開發板沒有固定作業系統位址，每次把程式載入不同 RAM 位址時，負責修正內部絕對跳躍位址的機制稱為什麼？由哪個元件負責？
> (3) 若 `gcc` 改用 RISC-V 後端，哪些設計必須重寫（機器相依）？哪些概念可沿用（機器獨立）？
>
> **逐步解析**：
> 1. `<math.h>` 僅由 **Preprocessor** 展開函式原型宣告（Declaration）；`gcc -c` 產出的 `main.o` 仍保留對 `sqrt` 的未解析外部符號。實際從 `libm` 函式庫抓出 `sqrt` 目的碼並合併進執行檔的元件是 **Linker（連結器）**。
> 2. 調整位址偏移的動作稱為**重定址（Relocation）**，在載入記憶體時執行者為 **Loader（載入器）**（注意：靜態重定址亦可能在 Link time 先做部分區段合併，但題意「每次載入不同 RAM 位址」指 Load-time Relocation）。
> 3. **機器相依（需重寫）**：RISC-V 指令格式（Instruction Formats）、暫存器集合（x0–x31）、定址模式（Addressing Modes）、目的機器碼編碼（Machine Code）。**機器獨立（可沿用）**：一般程式碼最佳化演算法（如 Constant Folding、Loop-Invariant Code Motion）、組譯器符號表掃描邏輯。

<a id="q-sec-1"></a>
#### ✏️ 練習題

**Q1.** 某公司要將一套原本針對 x86-64 架構開發的系統軟體工具鏈移植至 ARM64 處理器架構。依據 `SP1.1 Background` 的分類，下列哪一項元件或設計屬於「**機器獨立（Machine-Independent）**」而最不需要針對 ARM64 指令集重寫？ `[Medium]`
(A) 指令格式解碼模組（Instruction Formats）
(B) 暫存器分配與使用規範（Registers Allocation）
(C) 目標機器碼產生規格（Machine Code Encoding）
(D) 共通運算式消除與常數摺疊最佳化演算法（General Code Optimization）
(E) 運算元定址模式處理（Addressing Modes）

**Q2.** 下列關於組合語言、目的程式與系統程式執行流程的敘述，哪一項**正確**？ `[Medium]`
(A) 以組合語言（Assembly Language）撰寫的 `.asm` 檔案通常稱為 Object Program
(B) Assembler 的主要任務是將多個目的檔與外部函式庫連結成單一可執行檔
(C) 因為程式每次載入主記憶體的起始位址可能不同，Loader 必須執行重定址（Relocation）以修正位址參考
(D) Linker 會在程式執行期間（Runtime）逐行直譯高階語言敘述而不產生目的碼
(E) Compiler 屬於應用軟體（Application Software），OS 才屬於系統軟體（System Software）

**Q3.** 已知 C 程式中有以下巨集定義與程式碼片段：
```c
#define MUL(a, b) a * b
#define INC(x) x + 1
int u = 3, v = 2;
int r = MUL(u + 1, v + 2) * INC(u);
```
假設沒有任何編譯最佳化改寫語意，前置處理器（Preprocessor）完成巨集展開後，`r` 的執行期計算結果為何？ `[Hard]`
(A) `64`
(B) `48`
(C) `28`
(D) `12`
(E) `15`

👉 [查看本節練習題答案與詳細解析](#ans-sec-1)

---

<a id="sec-2"></a>
### 2. 編譯器與直譯器階段 (Compiler vs Interpreter Phases)

#### 📌 核心概念
> - **編譯器（Compiler）的翻譯階段**（`NB-CS-CON-053`、`108 Q22`、`109 Q6`）：
>   1. **前置處理（Preprocessing，編譯前獨立步驟）**：處理巨集展開（`#define`）與檔案引入（`#include`）。
>   2. **語彙分析（Lexical Analysis / Scanner）**：將字元流切分為有意義的最小單位——**詞彙單元（Token）**（關鍵字、識別字、常數、運算子、分隔符號），並濾除空白與註解。
>   3. **語法分析（Syntax Analysis / Parsing）**：依文法（Grammar，通常是 CFG）檢查 Token 序列是否合法，並建立**語法樹（Parse Tree）**（⚠️ `108 Q22 (E)`：典型編譯器**會**建立 Parse Tree！）。
>   4. **語意分析（Semantic Analysis）**：檢查型別相容性、變數宣告、作用域（Scope）等語意規則，產生**抽象語法樹（AST）**或帶型別註記之中間表示式。
>   5. **中間碼產生與最佳化（Intermediate Code Generation & Optimization）**：產生平台無關之中間碼（IR），進行機器獨立最佳化。
>   6. **目的碼產生（Code Generation）**：翻譯成目標機器的組合語言或 Object Code（含暫存器配置等機器相依最佳化）。
>   - **⚠️ 重要界線（`108 Q22 (B)`）**：**執行程式（Execution）不屬於翻譯（Translation）的步驟**！
> - **機器獨立中間碼最佳化（Machine-Independent Code Optimization）四大技巧**（`NB-CS-CON-054`）：
>   1. **刪除共通運算式（Common Subexpression Elimination, CSE）**：如重複計算 `A * B + C` 時先存入暫存變數 `t = A * B + C`。
>   2. **常數摺疊（Constant Folding）**：在編譯期先將純常數運算式算出（如 `2 * 3` 直接化為 `6`）。
>   3. **布林短路最佳化（Short-Circuit Evaluation）**：`A && B` 遇 `A = False` 時不評估 `B`；`A || B` 遇 `A = True` 時不評估 `B`。
>   4. **迴圈不變量外移（Loop-Invariant Code Motion, LICM）**：將與迴圈索引無關、每回合結果皆相同的計算移到迴圈外面。
> - **直譯器（Interpreter）不含 Preprocessing（113 Q1 與批判性分析）**：
>   - 台聯大 **113 Q1** 問：*「Which phase is not involved in the functioning of an interpreter?」* 選項為 `(A) Parsing (B) Lexical analysis (C) Syntax analysis (D) Preprocessing (E) Execution`。
>   - **標準題庫答案為 `(D) Preprocessing`**。理由：古典純直譯器（如早期的 BASIC、標準解說中的 Python/Ruby 直譯模型）直接讀取原始文字，經過語彙分析（Lexical analysis）→ 語法分析（Parsing / Syntax analysis）→ 執行（Execution），並不像 C/C++ 那樣內建 `#define` / `#include` 巨集前置處理階段。
>   - **審慎批判與選項爭議解析**：
>     1. **同義詞瑕疵**：選項 `(A) Parsing` 與 `(C) Syntax analysis` 在編譯理論中幾乎是同義詞（在單選題裡同時出現，反而旁證出題者要考的排除項是 `(D)`）。
>     2. **實務例外**：現代部分直譯或腳本生態系其實**會**使用前置處理／轉譯器，例如 PHP 模板混合、GLSL/HLSL Shader 前置處理、TypeScript/Babel 轉譯至 JavaScript，但在計概教科書（Forouzan / Brookshear）分類下仍預設「直譯器不含 Preprocessing」。
>     3. **順帶檢視 109 Q6 爭議**：109 Q6 問 *「To convert a 'Source Program' into an 'Object Program', which step is NOT included?」* 選項為 `(A) Preprocessor (B) Lexical analyzer (C) Syntax analyzer (D) Semantic analyzer (E) all of the above`。由於 (B)(C)(D) 必然屬於編譯器核心前端階段，**(A) Preprocessor** 嚴格來說是在進入「編譯器本體」之前處理原始檔的獨立工具，因此選 `(A)` 最合理；作答時須看清題意是否把 Preprocessor 視為編譯器外部。
> - **Compiler vs Interpreter vs Hybrid（JVM）與網頁前端語言界線**（`NB-CS-CON-055`）：
>   - **Compiler（如 C, C++）**：事先整份翻譯成 Object Code / Executable；翻譯慢、**執行快**；執行期編譯器**不需**常駐記憶體。
>   - **Interpreter（如早期 BASIC, Python CPython 概念對比, JS）**：逐行/即時翻譯並執行，通常不產生原生獨立 Object Code；翻譯快（啟動快）、**執行較慢**；執行期直譯器（Runtime）**必須**常駐記憶體。
>   - **Hybrid 混合型（如 Java, C#）**：先由編譯器（如 `javac`）編譯為平台無關的**位元組碼（Bytecode, `.class`）**，再交由**虛擬機（JVM）**直譯或透過 **JIT（Just-In-Time）** 編譯為機器碼執行，兼顧跨平台與效能。
>   - **前端三技術界線**：**HTML** 是標記語言（Markup Language，負責結構如 `<h1>`, `<h2>`, `<p>`）、**CSS** 是樣式表語言（Style Sheet Language，負責排版與外觀），**兩者皆非圖靈完備的一般程式語言**；**JavaScript** 才是直譯/JIT 程式語言（可透過 Node.js 用於後端與資料庫操作）。

#### 📐 階段對照表（Compiler vs Interpreter Pipeline）
> ```text
> [Compiler 經典流程]
>   (Preprocessor) ──► Lexical ──► Syntax/Parsing (Parse Tree) ──► Semantic (AST) ──► IR & Opt ──► Code Gen ──► Object Code ──► [之後才 Execution]
>
> [Interpreter 經典流程 (113 Q1 考點)]
>   Lexical ──► Syntax/Parsing ──► Execution (逐段評估；無 C-style Preprocessing，且通常不產出獨立機器碼 Object File)
>
> [Java Hybrid 流程]
>   .java ──(javac 編譯)──► .class (Bytecode) ──(JVM 直譯 / JIT)──► 執行
> ```

#### 💡 重要觀念提醒
> | 語言 / 技術 | 翻譯模式 | 產出中間/目的檔 | 執行期需常駐執行環境？ | 常見考試誤區 |
> | :--- | :--- | :--- | :--- | :--- |
> | **C / C++** | Compiler | 原生 Object Code / Executable | 否（不需編譯器在 MEM） | 區域變數預設**垃圾值**，非 0！ |
> | **Python (概念) / JS** | Interpreter（實務含 Bytecode/JIT） | 無獨立原生機器碼 | 是 | 啟動快但迴圈計算通常慢於 C |
> | **Java** | **Hybrid（編譯 + 直譯/JIT）** | Bytecode（`.class`） | 是（需 JVM） | **勿**歸類為純直譯語言！ |
> | **HTML / CSS** | 標記 / 樣式表語言 | 無（瀏覽器解析成 DOM/CSSOM） | 由瀏覽器渲染 | **非**一般直譯式程式語言 |
>
> > [!WARNING]
> > **原筆記勘誤提醒（必看）**：
> > - **`NB-CS-ERR-017`**（`CH1 系統程式.pdf` p.2–3）：原筆記將「語法樹」誤寫成「語法植入」，且混用 **Parse Tree** 與 **Semantic Tree**；此外第 3 頁 `"aaa"` 的 Parse Tree 葉節點停在 `a, a, a, A`，漏掉了最後一步 `A -> a`。**正確觀念**：語法分析建立的是 **Parse Tree**（完整展開後所有葉節點皆須為**終端符號（Terminal）**），語意分析才處理型別檢查與語意／抽象語法樹（**AST**）。
> > - **`NB-CS-ERR-018`**（`CH1 系統程式.pdf` p.5）：(1) 紅筆註記「Default Value = 0, Boolean: False」不可套用到 C/C++ 區域變數！C/C++ 區域變數預設為**未定義垃圾值（Garbage Value）**（僅 C/C++ 全域/靜態變數，或 Java/C# 類別成員欄位才預設 `0` / `false`）；(2) 將 **Java、HTML、CSS** 誤列為純直譯器語言（實際上 Java 為 Hybrid，HTML/CSS 為標記/樣式語言）。
> > - **`NB-CS-ERR-026`**（`CH1. 基本概論.pdf` p.2）：同樣將 Java 單純歸類為 Interpret Language。再次強調：**Java = 編譯成 Bytecode + JVM 直譯/JIT（Hybrid）**。
>
> - 🔗 **關聯**：Chapter 4 — C/C++ Scope 與未初始化變數（對照 `NB-CS-ERR-018`）、靜態與動態型別；Chapter 6 — CFG 文法與遞迴。

#### 📊 範例
> **題目**：觀察以下兩段任務：
> (1) 對敘述 `int total = (x + 12) * 3;` 進行**語彙分析（Lexical Analysis）**，列出產生的 Token 序列與總數。
> (2) 對下列 C 迴圈套用**機器獨立最佳化（Machine-Independent Optimization）**，說明使用了哪兩種技巧並驗證當 `a=3, b=4, arr={1,2,3,4}` 時結果相同：
> ```c
> int sum = 0;
> for (int i = 0; i < 4; i++) {
>     sum += arr[i] + (a * b + 2 * 3);
> }
> ```
>
> **逐步解析**：
> 1. **語彙分析（Lexical Analysis）**忽略空白後切出 **11 個 Tokens**：
>    - `KEYWORD(int)`, `ID(total)`, `OP(=)`, `DELIM(()`, `ID(x)`, `OP(+)`, `NUM(12)`, `DELIM())`, `OP(*)`, `NUM(3)`, `DELIM(;)`。
>    - （驗證：共 $1+1+1+1+1+1+1+1+1+1+1 = 11$ 個詞彙單元。）
> 2. **最佳化技巧**：
>    - **常數摺疊（Constant Folding）**：先在編譯期將 `2 * 3` 算成 `6`。
>    - **迴圈不變量外移（Loop-Invariant Code Motion, LICM）**：因 `a`、`b` 與 `i` 無關，將 `int t = a * b + 6;` 移至迴圈外，避免重複執行 4 次乘法與加法。
>    - 最佳化後：
>      ```c
>      int sum = 0, t = a * b + 6;
>      for (int i = 0; i < 4; i++) { sum += arr[i] + t; }
>      ```
>    - **數值驗證**：`a=3, b=4` ⇒ `t = 12 + 6 = 18`；迴圈累計 `(1+18)+(2+18)+(3+18)+(4+18) = (1+2+3+4) + 4×18 = 10 + 72 = 82`，與原程式一致。

<a id="q-sec-2"></a>
#### ✏️ 練習題

**Q4.** 下列關於編譯器各階段產物與勘誤的敘述，哪一項**正確**？ `[Medium]`
(A) 語彙分析（Lexical Analysis）負責檢查型別相容性並產出抽象語法樹（AST）
(B) 語法分析（Parsing）會建立 Parse Tree，若文法展開完整，所有葉節點皆應為終端符號（Terminal）
(C) 執行程式（Execution）是將原始碼翻譯成目的碼的必要核心階段
(D) 編譯器的語意分析（Semantic Analysis）只在執行期（Runtime）由 Loader 執行
(E) 典型的 C 語言編譯器不會建立任何 Parse Tree 或語法樹

**Q5.** 考慮下列 C 程式片段（假設 `x` 不在迴圈內修改，`n > 0`）：
```c
int acc = 0;
for (int i = 0; i < n; i++) {
    acc += a[i] * (x * x + 3 * 4);
}
```
若編譯器進行最佳化，下列敘述哪些屬於**機器獨立最佳化（Machine-Independent Optimization）**且能保留原語意？
(1) 將 `3 * 4` 預先計算為 `12`（Constant Folding）
(2) 將 `t = x * x + 12` 移至迴圈外部（Loop-Invariant Code Motion）
(3) 決定將 `t` 分配至 `R3` 還是 `R7` 硬體暫存器（Register Allocation）
(4) 若有條件 `(x != 0) && (10 / x > 2)`，在 `x == 0` 時跳過右側運算（Short-Circuit Evaluation） `[Hard]`
(A) 僅 (1)(2)
(B) 僅 (1)(2)(3)
(C) 僅 (1)(2)(4)
(D) 僅 (2)(3)(4)
(E) (1)(2)(3)(4) 皆是

**Q6.** 關於編譯器、直譯器、混合式執行環境與變數預設值，下列敘述哪一項**最正確**？（注意審慎檢視常見筆記錯誤！） `[Hard]`
(A) Java、HTML 與 CSS 都屬於純直譯式（Pure Interpreted）程式語言，完全不產生任何中間碼
(B) 在 C/C++ 與 Java 中，函式內宣告的區域變數（Local Variable）未初始化時，預設值都會自動設為 `0` 或 `false`
(C) 依照傳統台聯大計概（如 113 Q1）對直譯器流程的分類，通常認為直譯器不含 Preprocessing（前置處理），但實務上仍可能透過轉譯器或模板引擎在執行前做前置處理
(D) 編譯型語言（如 C++）產生的原生執行檔在執行時，仍必須把整個編譯器常駐於主記憶體中
(E) 傳統直譯器（Interpreter）會先把整個程式編譯為機器碼（Object Code），再由 Loader 載入執行

👉 [查看本節練習題答案與詳細解析](#ans-sec-2)

---

<a id="sec-3"></a>
### 3. 軟體工程模型、UML 與測試維護 (SDLC, UML, Testing & Maintenance)

#### 📌 核心概念
> - **軟體開發生命週期模型（SDLC Methodologies）的嚴謹度比較**（**108 Q5**）：
>   - **瀑布模型（Waterfall Model）**：最嚴謹／僵化（**Most Rigid**）。階段嚴格循序（需求 → 設計 → 實作 → 測試 → 部署 → 維護），上一階段凍結並文件化後才往下走，不易回頭變更需求。
>   - **增量模型（Incremental Model）**：將系統切為多個增量（Increments），分批設計、開發、交付可用核心功能，彈性高於瀑布。
>   - **演化式雛型法（Evolutionary Prototyping）**：快速做出可執行雛型收集使用者回饋，反覆演化修正需求，適合需求不明確專案。
>   - **極限編程（Extreme Programming, XP）**：敏捷開發（Agile）代表，強調短迭代（Short Iterations）、測試驅動（TDD）、結對編程（Pair Programming）、擁抱需求變更，彈性最高、最不僵化。
> - **模組化設計核心準則**（`NB-CS-CON-116`）：
>   - **低耦合力（Low Coupling）**：降低模組與模組之間的相依性，減少「改 A 壞 B」的連鎖效應與共用資料不一致問題。
>   - **高內聚力（High Cohesion）**：單一模組內部功能緊密相關、專注**單一職責（Single Responsibility）**。
>   - 黃金口訣：**「低耦合、高內聚（Low Coupling, High Cohesion）」**。
> - **UML 物件導向圖表 vs 結構化設計工具**（**108 Q6**、`NB-CS-CON-119`）：
>   - **UML（Unified Modeling Language）**：專為**物件導向設計（Object-Oriented Design）**打造的標準化圖示系統（如 Class Diagram、Use Case Diagram、Sequence Diagram）。
>     - **Class Diagram 三格**：`Name`（類別名稱）/ `Attribute`（屬性）/ `Method`（方法）。
>     - **可見度符號**：`+` = `public`、`#` = `protected`、`-` = `private`（⚠️ `NB-CS-ERR-055`：原筆記誤將 `-` 寫成 `provided`！）。
>     - **繼承箭頭**：**子類別以空心三角形箭頭指向父類別**（`Sub ──▷ Base`）。
>   - **非物件導向（傳統結構化）工具**：**資料流程圖（Dataflow Diagram, DFD）**（描述資料流向與處理程序）、**結構圖（Structure Chart）**（描述程序階層呼叫關係）、Modular Designs（模組設計概念）。
> - **白箱（玻璃箱）測試 vs 黑箱測試**（**107 Q14**、**109 Q23**）：
>   - **白箱測試（White-box / Glass-box Testing）**：可透視程式**內部結構與邏輯**，依控制流程設計測資。高頻代表：**基本路徑測試（Basis Path Testing）**（搭配圈複雜度 Cyclomatic Complexity $V(G)$）、**控制結構測試（Control Structure Testing）**（分支/迴圈/條件覆蓋）。
>   - **黑箱測試（Black-box Testing）**：**只看外部規格與介面（External System Interface）**，不看內部原始碼。高頻代表：**邊界值測試（Boundary-value Testing）**、**等價類分割（Equivalence Partitioning）**。
> - **程式維護（Program Maintenance）**（**111 Q13**）與**效能基準測試（Benchmarks）**（**111 Q17**）：
>   - **Program Maintenance**：系統上線後，在**反覆使用與各種不同輸入值**下，找出並修正隱藏錯誤（Corrective）、適應環境變更（Adaptive）或擴充功能（Perfective）的過程。
>   - **Benchmarks（基準測試）**：用來**比較不同機器效能**，或評估同一機器上某演算法對**輸入變化的敏感度**的標準測試程式集（如 SPEC CPU）。

#### 📐 分類準則與關鍵公式
> - **圈複雜度（Cyclomatic Complexity, McCabe's Formula）**（白箱 Basis Path 測試用，116 進階防守）：
>   $$V(G) = E - N + 2 = P + 1$$
>   其中 $E$ 為控制流程圖（CFG）邊數、$N$ 為節點數、$P$ 為判定節點（Predicate Node，如 `if`、`while`）數。$V(G)$ 代表線性獨立路徑（Basis Paths）的數量上限，即達到分支覆蓋的基本測試路徑數。
> - **軟體開發嚴謹度光譜（108 Q5）**：
>   ```text
>   [最嚴謹 / 最僵化] ────────────────────────────────────────────► [最彈性 / 最敏捷]
>     Waterfall Model  >  Incremental Model  >  Evolutionary Prototyping  >  Extreme Programming (XP)
>   ```

#### 💡 重要觀念提醒
> | 測試分類 | 觀察視角 | 常見代表方法 | 必背考題對照 |
> | :--- | :--- | :--- | :--- |
> | **白箱 / 玻璃箱（White-box / Glass-box）** | 看**內部原始碼 / CFG** | **Basis Path Testing**、**Control Structure Testing**、Statement/Branch Coverage | 109 Q23 正解 `(C)`；107 Q14 `(B)(C)` 正確 |
> | **黑箱（Black-box）** | 只看**外部介面 / 規格** | **Boundary-value Testing**、Equivalence Partitioning、Random Testing（偏黑箱） | 107 Q14 `(D)` 說邊界值屬玻璃箱 → **錯！** |
> | **窮舉測試（Exhaustive Testing）** | 測試所有可能輸入組合 | —（實務上因輸入空間過大幾乎不可行） | 非白箱代表答案 |
>
> > [!WARNING]
> > **原筆記勘誤提醒**：**`NB-CS-ERR-055`**（`CH3 物件導向 Object Oriented.pdf` p.3）將 UML 類別圖的 `-` 符號誤寫為 `provided`。正確定義為：**`+` = `public`、`#` = `protected`、`-` = `private`**。另注意該筆記將 `A a = new B()` 誤用於 C++ 多型，C++ 必須使用指標/參考（如 `A* a = new B();`）且父類別方法須加上 `virtual`。
>
> - **易混淆名詞**：**DFD（Dataflow Diagram）** 與 **Structure Chart** 屬於**結構化分析與設計（Structured Analysis & Design）**，**不是** UML／物件導向表示法（108 Q6）。
> - **易混淆名詞**：**Benchmarks** 測的是「硬體效能比較與演算法輸入敏感度」（111 Q17），不是**圖靈測試（Turing Test）**（測 AI 是否展現類人智慧）也不是 **Time Trials**。
> - 🔗 **關聯**：Chapter 4 — C++ 繼承、封裝與 `virtual` 動態綁定；Chapter 6 — 演算法實證效能與理論複雜度。

#### 📊 範例
> **題目**：某銀行系統函式 `withdraw(int amount)` 規定提款金額必須滿足 `100 <= amount <= 50000`，內部實作含一個 `if (amount < 100 || amount > 50000)` 與一個 `if (amount > balance)`（無巢狀迴圈，為單純兩段 `if/else` 判斷）。
> (1) 測試工程師甲只看規格書，設計測資 `amount = 99, 100, 50000, 50001`。這屬於哪種測試技術？屬白箱或黑箱？
> (2) 測試工程師乙依據內部控制流程圖（CFG）設計獨立路徑測資，使每條條件判斷結果皆走過。這屬於哪種測試？若將複合條件拆成「2 個獨立判定節點（`P = 2`）」，圈複雜度 $V(G)$ 為何？
>
> **逐步解析**：
> 1. 甲依規格書的合法區間邊界（`100`、`50000`）及其外側（`99`、`50001`）選取輸入，未依賴原始碼內部實作，屬於**邊界值測試（Boundary-value Testing）**，為**黑箱測試（Black-box Testing）**。
> 2. 乙依據內部 CFG 設計涵蓋獨立路徑的測資，屬於**基本路徑測試（Basis Path Testing）**（亦屬控制結構測試範疇），為**白箱／玻璃箱測試（White-box / Glass-box Testing）**。
> 3. 以單純判定節點計 $P = 2$，則圈複雜度 $V(G) = P + 1 = 2 + 1 = \mathbf{3}$ 條基本獨立路徑（驗證：路徑 1 = 金額越界直接拒絕、路徑 2 = 金額合法但餘額不足拒絕、路徑 3 = 金額合法且餘額足夠成功扣款）。（註：若把 `||` 短路運算拆為兩個原子判定節點，則 $P = 3$、$V(G) = 4$，考試時須看題目定義之判定節點數。）

<a id="q-sec-3"></a>
#### ✏️ 練習題

**Q7.** 某航太系統的需求規格已通過嚴格審查並完全凍結，任何變更都需經多重簽核；相較之下，另一家新創公司的 App 需求每週都在依據市場回饋大幅修改。若依軟體工程方法論的嚴謹度（Rigidity）選擇模型，下列配對與模組設計原則何者最合理？ `[Medium]`
(A) 航太採用 Extreme Programming；新創採用 Waterfall Model；模組追求高耦合與低內聚
(B) 航太採用 Waterfall Model；新創採用 Extreme Programming 或 Evolutionary Prototyping；模組追求低耦合與高內聚
(C) 航太採用 Evolutionary Prototyping；新創採用 Waterfall Model；模組追求高耦合與高內聚
(D) 兩者皆最適合 Waterfall Model，因低耦合代表把所有功能寫進同一個大類別中
(E) 航太採用 Incremental Model 且刻意不寫文件；新創採用 Structure Chart 取代物件導向設計

**Q8.** 下列關於物件導向設計與 UML 類別圖（Class Diagram）的敘述，哪一項**正確**？ `[Medium]`
(A) 資料流程圖（DFD）與結構圖（Structure Chart）屬於 UML 專為物件導向設計建立的標準圖表
(B) 在 UML 類別圖中，權限符號 `-` 代表 `provided`、`#` 代表 `private`、`+` 代表 `public`
(C) 在 UML 類別圖中，一個類別方框通常分為 Name / Attribute / Method 三格，且子類別會以空心三角形箭頭指向父類別
(D) 在 C++ 類別定義中，為了達成物件導向封裝，應將所有屬性設為 `public` 並將方法設為 `private`
(E) 高耦合力（High Coupling）能避免模組共用資料不一致，因此優於低耦合力（Low Coupling）

**Q9.** 下列關於軟體測試、程式維護與基準測試的敘述，哪一項**錯誤**？ `[Hard]`
(A) 依據外部系統規格將輸入設為合法範圍的最小值、最大值及加減 1 的邊界值測試（Boundary-value Testing），屬於**黑箱測試（Black-box Testing）**
(B) 基本路徑測試（Basis Path Testing）與控制結構測試（Control Structure Testing）皆依賴程式內部流程，屬於**白箱／玻璃箱測試（White-box / Glass-box Testing）**
(C) 系統部署後，透過不同輸入值長期反覆使用而發現並修正隱藏錯誤的過程，稱為程式維護（Program Maintenance）
(D) 基準測試（Benchmarks）可用來比較不同機器的效能，以及評估演算法在特定機器上對輸入變化的敏感度
(E) 邊界值測試（Boundary-value Testing）與基本路徑測試（Basis Path Testing）同樣都必須檢視函式的原始碼控制流程圖，因此皆屬於白箱測試

👉 [查看本節練習題答案與詳細解析](#ans-sec-3)

---

<a id="sec-4"></a>
### 4. 設計模式：GoF 建立型與結構型高頻考點 (Design Patterns)

#### 📌 核心概念
> **設計模式（Design Patterns）**是由四人幫（Gang of Four, GoF）整理之物件導向可重用設計經驗，分為三大類：**建立型（Creational）**、**結構型（Structural）**、**行為型（Behavioral）**。台聯大 **113 Q6** 直接考查 GoF 英文原始定義（Intent）！
> - **核心必背定義（113 Q6）——工廠方法（Factory Method，建立型）**：
>   - *"Defines an interface for creating an object, but lets subclasses alter the type of objects that will be created."*（定義建立物件的介面，但讓**子類別**決定實際要實例化哪一種類別。）
>   - 核心特徵：**單一產品階層**，靠**繼承覆寫（Subclassing / Override）**決定實例型別。
> - **抽象工廠（Abstract Factory，建立型）**：
>   - *"Provide an interface for creating **families of related or dependent objects** without specifying their concrete classes."*（提供建立**一整組相關物件家族**的介面，如跨平台 UI 工廠同時建立 `WinButton + WinCheckbox` 或 `MacButton + MacCheckbox`。）
> - **建造者（Builder，建立型）**：
>   - 將**複雜物件的建構過程與最終表示分離**，透過逐步設定（step-by-step）讓相同建構流程可產出不同表示（如 `Director` 依序組裝引擎、輪胎、內裝以建造跑車或卡車）。
> - **原型（Prototype，建立型）**：
>   - 以既有物件實例作為原型，透過**複製／克隆（`clone()`）**來建立新物件，而非從頭 `new`。
> - **轉接器（Adapter，結構型）**：
>   - 將一個類別既有的**不相容介面（Incompatible Interface）**轉換成客戶端期望的另一個介面，使原本無法協作的類別能合作（如同電源轉接頭）。
> - **116 防守補充（高頻三大模式精簡對照）**：
>   - **單例模式（Singleton，建立型）**：保證一個類別**只有一個實例（Single Instance）**，並提供全域存取點（如 Logger、Config Manager）。
>   - **觀察者模式（Observer，行為型）**：定義**一對多相依關係**，當 Subject 狀態改變時，所有註冊的 Observers 會自動收到通知更新（Publish-Subscribe 精神）。
>   - **策略模式（Strategy，行為型）**：將一組可互換的**演算法封裝成獨立類別**，使演算法能在執行期（Runtime）動態替換而不修改呼叫端（如切換排序或折扣計算策略）。

#### 📐 模式結構對照表（GoF 核心 8 模式速查）
> | 模式名稱 | 分類 | 一句話識別關鍵字（考場抓詞） | 典型使用情境 |
> | :--- | :--- | :--- | :--- |
> | **Factory Method** | 建立型 | `interface for creating an object` + **`subclasses alter the type`** | 報表框架讓子類決定回傳 PDF 或 CSV Exporter（**113 Q6**） |
> | **Abstract Factory** | 建立型 | **`families of related objects`**（一整組配套物件） | UI 主題工廠同時產出同風格的 Button + Menu + ScrollBar |
> | **Builder** | 建立型 | **`step-by-step`** 分離複雜物件建構與表示 | 組合含多項選配欄位的 SQL Query / House / Report |
> | **Prototype** | 建立型 | **`clone`** 既有實例建立新物件 | 遊戲複製已有屬性設定的怪物物件 |
> | **Singleton** | 建立型 | 確保**唯一實例（Only one instance）** + 全域存取點 | 系統設定檔管理器、日誌記錄器 |
> | **Adapter** | 結構型 | **`convert incompatible interface`**（不相容介面轉接） | 包裝舊版第三方 API 符合新版系統介面 |
> | **Observer** | 行為型 | **`one-to-many`**, 狀態改變**自動通知訂閱者** | GUI 按鈕事件監聽、股價更新通知 |
> | **Strategy** | 行為型 | 封裝**可互換演算法（interchangeable algorithms）** | 執行期切換付款方式、路徑規劃演算法 |

#### 💡 重要觀念提醒
> - **Factory Method vs Abstract Factory 最易混淆**：
>   - 關鍵差別在「**子類決定單一物件**（Factory Method）」vs「**一個工廠物件建立多個互相搭配的產品家族**（Abstract Factory）」。
> - **Adapter vs Strategy**：兩者都常包一層介面，但 **Adapter** 解決的是「介面不相容，事後轉接舊元件」，**Strategy** 則是「預先設計同一介面，方便執行期替換不同演算法」。
> - **考試抓字技巧**：113 Q6 這類 GoF 英文題往往**直接照貼原始 Intent 定義**！記熟英文關鍵片語（`subclasses` → Factory Method、`families` → Abstract Factory、`step-by-step / separate construction` → Builder、`copying / cloning` → Prototype、`incompatible interface` → Adapter）即可秒殺。
> - 🔗 **關聯**：Chapter 4 — 多型、純虛擬函式（Pure Virtual Function）與抽象類別（Abstract Class）；Chapter 9 Section 3 — 低耦合與 UML 類別圖。

#### 📊 範例
> **題目**：某跨平台繪圖系統有兩個設計需求：
> (1) 系統須一次切換整套視覺元件主題：選「Dark Theme」時，建立出來的 `Button`、`Checkbox` 與 `TextBox` 必須全部屬於深色風格；選「Light Theme」時則全部屬於淺色風格，避免誤把深色按鈕配淺色核取方塊。
> (2) 系統中某個核心 `Renderer` 類別在整個行程生命週期內只允許存在唯一一個實例，並須提供全域取得方法 `getInstance()`。
>
> 請分別指出需求 (1) 與 (2) 最適合的 GoF 設計模式，並說明為何需求 (1) 不選 **Factory Method** 或 **Adapter**。
>
> **逐步解析**：
> 1. 需求 (1) 要求確保產生「**一整組相關且需互相配套的物件家族**（Button + Checkbox + TextBox）」，最符合 **Abstract Factory（抽象工廠模式）**。
>    - 為何不選 **Factory Method**？Factory Method 專注透過子類別決定**單一產品**的建立型別，並未強調同時約束多個相關產品的風格一致性（若強行用 Factory Method，通常需多個工廠方法組合升級為 Abstract Factory）。
>    - 為何不選 **Adapter**？Adapter 用於轉換不相容介面，與「成套建立物件」無關。
> 2. 需求 (2) 強調「唯一實例＋全域存取點」，最適合 **Singleton（單例模式）**（需將建構子設為 `private`）。

<a id="q-sec-4"></a>
#### ✏️ 練習題

**Q10.** 某文件匯出框架定義了抽象父類別 `DocumentExporter`，內含具象流程方法 `export()` 呼叫抽象方法 `createWriter()`；各子類別 `PDFExporter` 與 `CSVExporter` 各自覆寫 `createWriter()`，分別回傳 `PDFWriter` 與 `CSVWriter` 物件。這種「定義建立物件的介面，讓子類別決定實際建立哪一類物件」的設計，屬於哪種 GoF 模式？ `[Medium]`
(A) Factory Method
(B) Abstract Factory
(C) Builder
(D) Prototype
(E) Adapter

**Q11.** 團隊需要把既有的舊版金流函式庫 `LegacyBankAPI::chargeCents(int cents)`（不可修改其原始碼）整合進新系統，而新系統所有模組只認得介面 `PaymentService::payDollars(double amount)`。請問應優先採用哪種設計模式？ `[Medium]`
(A) Singleton
(B) Prototype
(C) Adapter
(D) Observer
(E) Factory Method

**Q12.** 下列關於 GoF 設計模式配對與分類的敘述，哪一項**完全正確**？ `[Hard]`
(A) Builder 屬於結構型模式，用來將不相容的介面轉接為目標介面
(B) Prototype 屬於建立型模式，透過複製（clone）既有物件實例來建立新物件，特別適合建立成本高昂的物件
(C) Observer 屬於建立型模式，用來確保整個應用程式只有一個資料庫連線池實例
(D) Strategy 屬於結構型模式，定義建立一整組相關物件家族的介面
(E) Factory Method 與 Abstract Factory 的差異在於前者只能用在 C++，後者只能用在 Java

👉 [查看本節練習題答案與詳細解析](#ans-sec-4)

---

<a id="sec-5"></a>
### 5. 電腦圖學與著色渲染管線 (Computer Graphics, Shading & Global Illumination)

#### 📌 核心概念
> - **渲染管線（Rendering Pipeline） vs 三角化（Triangulation）**（**108 Q19**）：
>   - 3D 圖學大致分為兩大階段：**建模（Modeling）** 與 **渲染（Rendering）**。
>   - 依 Brookshear 與計概常考定義，**渲染（Rendering）**包含：
>     1. **裁剪（Clipping）**：裁除視錐（View Frustum）或視窗範圍外的幾何圖元。
>     2. **隱藏面消除（Hidden-Surface Removal, HSR）**：判斷前後遮蔽關係（如 Z-buffer / Depth-buffer），僅繪製可見表面。
>     3. **著色（Shading）**：依據光源、材質與法向量計算表面顏色與亮度。
>     4. **掃描轉換／光柵化（Scan Conversion / Rasterization）**：將向量多邊形轉換成螢幕上離散的像素（Pixels）。
>   - **⚠️ 易混淆陷阱（108 Q19）**：**三角化（Triangulation）**是將複雜曲面或任意多邊形切分為三角形網格（Mesh）的前處理／建模步驟，在台聯大 **108 Q19** 中被判定為 **NOT part of the rendering process**（正解 `(E)`）。
> - **三大經典著色技術（Shading Techniques）比較**（**113 Q12**）：
>   1. **平面著色（Flat Shading）**：整個多邊形（Polygon）只算**一次**光照顏色並填滿整個面；速度快，但呈現明顯的稜角／馬賽克感（Faceting）。
>   2. **高洛德著色（Gouraud Shading）**：在多邊形的**每個頂點（Vertex）計算顏色（光照）**，再將**顏色（Color / Intensity）線性內插（Interpolate）**到多邊形內部像素。平滑度優於 Flat，但容易**漏掉落在多邊形內部的鏡面高光（Specular Highlight）**（**113 Q12 正解 `(C)`**！）。
>   3. **馮氏著色（Phong Shading）**：將**頂點法向量（Vertex Normals）線性內插**至多邊形內部每個像素（並重新正規化 Normalize），再於**逐像素（Per-pixel）**階段計算光照模型。運算量最大，但能精準呈現曲面內部的鏡面高光。
> - **局部照明（Local Illumination） vs 全域照明（Global Illumination）**（**108 Q29**）：
>   - **局部照明（Local Lighting）**：僅考慮**光源直接照射**到物體表面的反射（如環境光 Ambient、漫反射 Diffuse、鏡面反射 Specular），忽略其他物體造成的陰影、二次反彈光與折射。**Phong / Gouraud / Specular Reflection** 皆屬局部著色／反射模型。
>   - **全域照明（Global Lighting / Global Illumination）**：考慮場景中**物體間的光線交互作用**（陰影、反射、折射、色溢 Color Bleeding）。**108 Q29** 必背兩大代表：
>     - **光線追蹤（Ray Tracing）**：從攝影機（或光源）發射光線追蹤反射、折射與陰影射線，擅長呈現**鏡面反射與透明折射**。
>     - **輻射度法（Radiosity）**：基於熱輻射能量守恆計算漫反射表面間的多次光線反彈，擅長呈現**柔和陰影與間接漫反射（Color Bleeding）**，常用於靜態室內場景。
> - **點陣圖（Bitmap / Raster） vs 向量圖（Vector）**（交叉連結 Chapter 1，`NB-CS-CON-006`、`107 Q4`）：
>   - **Bitmap**：由像素矩陣組成（如 PNG、JPEG、BMP），擅長呈現**照片細節**，但放大會產生鋸齒（Pixelation）。
>   - **Vector**：由幾何圖形與數學曲線（如貝茲曲線 Bézier Curves、SVG）描述，放大縮小皆**不失真／無鋸齒**，但**不適合**呈現寫實照片細節（**107 Q4** 選項 `(C)` 錯誤敘述）。

#### 📐 關鍵對照與內插公式
> 假設一條 1D 多邊形邊的兩端點 $V_1, V_2$ 具有法向量 $N_1, N_2$，中點參數 $t = 0.5$，漫反射（Lambertian）強度 $I_d(N) = \max(0, N \cdot L)$，鏡面反射項（Blinn-Phong 簡化）$I_s(N) = \max(0, N \cdot H)^k$：
>
> - **Gouraud Shading（內插顏色／強度）**：
>   $$I_{\text{Gouraud}}(0.5) = \frac{1}{2}\big(I(N_1) + I(N_2)\big)$$
> - **Phong Shading（內插法向量 → 正規化 → 再算光照）**：
>   $$N_{\text{raw}}(0.5) = \frac{1}{2}(N_1 + N_2), \quad \hat{N}(0.5) = \frac{N_{\text{raw}}}{\|N_{\text{raw}}\|}, \quad I_{\text{Phong}}(0.5) = I\big(\hat{N}(0.5)\big)$$
>
> | 著色法 | 計算光照的頻率 | 被內插的量 | 能否精準捕捉面內鏡面高光？ | 運算成本 |
> | :--- | :--- | :--- | :--- | :--- |
> | **Flat Shading** | 每多邊形 1 次 | 無（整面單色） | 否 | 低 |
> | **Gouraud Shading** | **每頂點 1 次** | **顏色 / 亮度（Color）** | **否**（易漏掉中央高光） | 中 |
> | **Phong Shading** | **每像素 1 次** | **法向量（Normal）** | **可以**（平滑真實） | 高 |

#### 💡 重要觀念提醒
> - **極高頻陷阱**：看到題目含 *「interpolates the **color** across the surface」* → **Gouraud Shading**（**113 Q12**）；看到 *「interpolates the **normal** vector across the surface」* → **Phong Shading**！千萬不要與「Phong reflection model（局部照明公式）」搞混。
> - **108 Q29 必記多選組合**：問 **Global lighting** 時，**只有 Ray tracing + Radiosity**；Specular light reflection、Phong shading、Gouraud shading 全部都是 **Local**！
> - **圖檔壓縮勘誤補充**（`NB-CS-CON-006`）：原筆記曾誤將 PNG/GIF 列於 Lossy；正確分類為 **Lossless（無失真）**：PNG、BMP、RAW、TIFF、ZIP；**Lossy（失真）**：JPEG/JPG、MP3、MPEG。
> - 🔗 **關聯**：Chapter 1 — 資料表示、Bitmap vs Vector、無失真/失真壓縮（`NB-CS-CON-006`、`107 Q4`）。

#### 📊 範例
> **題目**：某光滑曲面被近似為一條邊 $V_1 V_2$，兩端點單位法向量分別為 $N_1 = (-\frac{\sqrt{3}}{2}, \frac{1}{2})$ 與 $N_2 = (\frac{\sqrt{3}}{2}, \frac{1}{2})$。假設平行光方向 $L = (0, 1)$、半角向量 $H = (0, 1)$，鏡面高光指數 $k = 20$。分別計算 **Gouraud Shading** 與 **Phong Shading** 在邊中點（$t = 0.5$）的漫反射強度 $I_d$ 與鏡面反射強度 $I_s$，並解釋差異。
>
> **逐步解析**：
> 1. **端點內積**：$N_1 \cdot L = \frac{1}{2} = 0.5$，$N_2 \cdot L = \frac{1}{2} = 0.5$；同理 $N_1 \cdot H = N_2 \cdot H = 0.5$。
> 2. **Gouraud Shading（先算端點顏色，再線性內插）**：
>    - 漫反射：$I_{d,\text{Gouraud}} = 0.5 \times (0.5 + 0.5) = \mathbf{0.50}$
>    - 鏡面反射：$I_{s,\text{Gouraud}} = 0.5 \times (0.5^{20} + 0.5^{20}) = 0.5^{20} \approx \mathbf{9.54 \times 10^{-7}}$（幾乎等於 0！）
> 3. **Phong Shading（先內插法向量並正規化，再逐像素算光照）**：
>    - 未正規化中點法向量：$N_{\text{raw}} = \frac{1}{2}(N_1 + N_2) = (0, 0.5)$
>    - 正規化：$\hat{N} = \frac{(0, 0.5)}{0.5} = (0, 1)$
>    - 漫反射：$I_{d,\text{Phong}} = \hat{N} \cdot L = \mathbf{1.00}$
>    - 鏡面反射：$I_{s,\text{Phong}} = (\hat{N} \cdot H)^{20} = 1.0^{20} = \mathbf{1.00}$
> 4. **物理意義**：中點實際正對光源應出現強烈高光（$1.0$），但因兩端點皆偏離光源，**Gouraud 內插顏色時完全漏掉了中央高光**；**Phong 透過內插法向量並正規化後，完整還原了高亮區**。

<a id="q-sec-5"></a>
#### ✏️ 練習題

**Q13.** 依據電腦圖學（如台聯大 108 Q19 所採用之 Brookshear 分類）對渲染管線（Rendering Process）的界定，下列哪一項工作通常**不屬於**渲染過程本身？ `[Medium]`
(A) Clipping（裁剪）
(B) Scan Conversion（掃描轉換／光柵化）
(C) Hidden-Surface Removal（隱藏面消除）
(D) Shading（著色）
(E) Triangulation（三角化）

**Q14.** 某多邊形邊兩端點單位法向量為 $N_1 = (-0.8, 0.6)$、$N_2 = (0.8, 0.6)$，光源方向 $L = (0, 1)$、半角向量 $H = (0, 1)$、高光指數 $k = 16$。關於中點（$t = 0.5$）的著色計算，下列敘述哪一項**正確**？ `[Hard]`
(A) Gouraud Shading 在中點會先正規化法向量得到 $(0, 1)$，因此漫反射強度為 `1.0`
(B) Phong Shading 直接平均兩端點亮度，因此中點漫反射強度為 `0.6`
(C) Gouraud Shading 的中點漫反射強度為 `0.6`，且鏡面反射強度約為 `0.00028`（嚴重低估中央高光）
(D) Phong Shading 未正規化法向量 $(0, 0.6)$ 即可直接得到鏡面反射強度 `1.0`
(E) Flat Shading 與 Phong Shading 在本例中點計算結果完全相同

**Q15.** 下列關於全域照明（Global Illumination）與圖形表示法的敘述，哪一項**完全正確**？ `[Hard]`
(A) Gouraud Shading 與 Phong Shading 皆能自然模擬物體間多次光線反彈與透明折射，因此屬於全域照明演算法
(B) Ray Tracing（光線追蹤）與 Radiosity（輻射度法）屬於全域照明技術；其中輻射度法擅長處理表面間柔和的間接漫反射，光線追蹤擅長處理鏡面反射與折射
(C) 向量圖（Vector Graphics）由數學幾何圖形組成，雖然放大不會失真，但比點陣圖（Bitmap）更適合忠實儲存高細節攝影照片
(D) Specular light reflection（鏡面反射公式）本身已包含陰影射線與二次反射追蹤，屬於全域照明
(E) PNG 與 GIF 屬於失真壓縮（Lossy Compression）格式，JPEG 屬於無失真壓縮（Lossless Compression）格式

👉 [查看本節練習題答案與詳細解析](#ans-sec-5)

---

<a id="sec-6"></a>
### 6. 人工智慧基礎、電商模式與邏輯推理 (AI Fundamentals, E-Commerce & Deduction)

#### 📌 核心概念
> - **深度學習（Deep Learning）所屬類別**（**108 Q20**）：
>   - 深度學習屬於**類神經網路（Artificial Neural Network, ANN）**的子領域，透過多層隱藏層（Deep Architectures）自動抽取階層式特徵。切勿誤選遺傳演算法（Genetic Algorithms）、邏輯推理（Logic Reasoning）或貝氏網路（Bayesian Network）。
> - **產生式系統（Production System）三大核心元件**（**108 Q30**）：
>   - 依據 Brookshear 定義，AI 推理中的產生式系統由三大元件組成：
>     1. **控制系統／規則直譯器（Control System / Rule Interpreter）**：負責比對規則條件、解決衝突（Conflict Resolution）並驅動規則執行迴圈。
>     2. **狀態集合／工作記憶體（A Collection of States / Working Memory）**：紀錄系統當下已知的事實與問題狀態（包含初始狀態與目標狀態）。
>     3. **產生規則集合（A Collection of Productions / Rule Base）**：一組「`IF condition THEN action`」條件—動作規則。
>   - **審慎批判註記（108 Q30 選項爭議）**：108 Q30 多選題選項為 `(A) A control system (B) A collection of states (C) An inference engine (D) A collection of productions (E) A search tree`。嚴格對照 Brookshear 原文，標準三要素是 **`(A)(B)(D)`**；不過在規則式專家系統（Rule-Based Expert System）文獻中，`Inference Engine`（推理引擎）的功能與 `Control System` 高度重疊（常被視為同義或上位詞），因此若遇單複選爭議，應優先辨識教科書原文三件套。`Search tree`（搜尋樹）則屬執行過程產生的探索結構，**非**系統定義之靜態元件。
> - **後設推理系統（Meta-reasoning Systems）的核心挑戰**（**113 Q10**）：
>   - **Meta-reasoning** 指「**對推理過程本身的推理（Reasoning about reasoning）**」，例如 AI 在有限時間/算力下決定「該不該繼續搜尋、切換策略或直接輸出答案」。
>   - **113 Q10** 必背答案：**`(A) Difficulty in defining accurate meta-level objectives`（難以精確定義後設層級的目標）**。原因在於要衡量「再多思考一毫秒的期望效益 vs 算力延遲成本」，往往很難用單一精準的數學目標函數完整刻畫。
> - **分散式系統動機與電子商務模式（E-Commerce Models）**（**106 Q5, Q6, Q7, Q8**）：
>   - **分散式系統三大建置動機（106 Q5）**：**資源共享（Resource Sharing）**、**加速（Speed up）**、**通訊（Communication）**。
>   - **P2P（Peer-to-Peer）**（**106 Q8**）：對等節點可直接互傳資料，**不是**主從式架構（Client/Server Network）。
>   - **四大電商模式（106 Q6, Q7）**：
>     - **B2B（Business-to-Business）**：企業對企業（如供應商批發採購平台、Alibaba 批發端）。
>     - **B2C（Business-to-Consumer）**：企業直接賣給消費者（如 `store.asus.com` 官方商城買手機、**106 Q7**）。
>     - **C2C（Consumer-to-Consumer）**：消費者對消費者（如 `ebay.com` 拍賣網站、蝦皮個人賣場、**106 Q6**）。
>     - **O2O（Online-to-Offline）**：線上引流、線下消費或履約（如線上預約訂餐/買券、實體門市核銷取餐）。
> - **邏輯推演題（Logic Deduction Puzzle）**（**108 Q16** 示範）：
>   - 面對「誰說了真話、哪個排名合法」之邏輯題（如 108 Q16 四人賽跑預測題，已用 Python 窮舉驗證唯一解為 **`CDAB`**），最可靠的考場雙步解法：
>     1. **先抓互逆／等價敘述**（例如「D 說 A 的預測是對的」代表 $A \equiv D$；若「恰有 1 人為真」，則 $A$ 和 $D$ **必同為假**！又若某兩人敘述互為否定 $X \equiv \neg Y$，則 $\{X, Y\}$ **必恰一真一假**，其餘人**全部為假**！）。
>     2. **鎖定唯一候選人再逐一驗證（排除矛盾）**，即可在 30 秒內得出唯一解，避免盲目代入 24 種排列。

#### 📐 邏輯推演解題模板與 AI 速查表
> **108 Q16 真值結構剖析（已由 Python 驗證 $4! = 24$ 排列）**：
> - `A` 預測 `B = 1`；`B` 預測 `D = 4`；`C` 預測 `A = 3`；`D` 預測 `A 的預測為真`（即 $D \equiv A$）。
> - 限制：「恰有 1 人為真，且此人是冠軍」。
> - 推理：$D \equiv A$，故若 $A$ 為真則 $D$ 也為真（至少 2 真，矛盾）⇒ **$A, D$ 必假**，且 `B ≠ 1`。因此只有 `B` 或 `C` 可能當冠軍並說真話：
>   - 若 `B = 1` 且 `B` 真（`D = 4`）：剩 `A, C` 排 2、3 名；但 `C` 必須為假（`A ≠ 3`），所以 `A = 2, C = 3` → 順序 `BACD`？等一下！檢查 `A` 的預測：`B = 1` ⇒ **`A` 竟然變真了！矛盾！**
>   - 若 `C = 1` 且 `C` 真（`A = 3`）：剩 `B, D` 排 2、4 名；`B` 必假（`D ≠ 4`），故 **`D = 2, B = 4`** → 順序 **`CDAB`**（驗證：A 假、B 假、C 真且為冠軍、D 假，唯一解 ✓）。

#### 💡 重要觀念提醒
> | 項目 | 常見錯誤選項 / 陷阱 | 正確概念 |
> | :--- | :--- | :--- |
> | **Deep Learning** | 誤選 Statistical learning / Logic reasoning / Genetic algorithm | **Artificial Neural Network (ANN)**（108 Q20） |
> | **Production System** | 誤選 `Search tree` | **Control system** + **Collection of states** + **Collection of productions**（108 Q30） |
> | **Meta-reasoning 挑戰** | 誤選缺少訓練資料或無法處理非結構化資料 | **難以定義精確的後設層級目標（meta-level objectives）**（113 Q10） |
> | **P2P 網路** | 誤認為 Client/Server 架構 | 節點兼具 Client 與 Server 角色，可直接互傳資料（106 Q8） |
> | **eBay vs ASUS Store** | 混淆 B2C 與 C2C | eBay 拍賣 = **C2C**；ASUS 官網買手機 = **B2C**（106 Q6, Q7） |
>
> - 🔗 **關聯**：Chapter 6 — 狀態空間搜尋（DFS/BFS）與回溯剪枝（Backtracking）；Chapter 7 — 分散式網路與應用層架構。

#### 📊 範例
> **題目（全新原創，已由 Python 窮舉全部 24 種排列驗證唯一解）**：四位工程師 `P, Q, R, S` 參加除錯競速比賽，賽前各自做了一項預測：
> - `P` 預測：`Q` 不會拿到第 1 名。
> - `Q` 預測：`R` 會拿到第 4 名。
> - `R` 預測：`P` 會拿到第 2 名。
> - `S` 預測：`Q` 的預測是錯的。
>
> 已知賽後**恰有 1 人的預測為真，且此人正是冠軍（第 1 名）**。請問四人的名次順序（第 1 到第 4 名）為何？
>
> **逐步解析**：
> 1. **找邏輯互逆組**：`S` 的陳述恰好是 `Q` 的否定（$S \equiv \neg Q$）。因此無論比賽結果如何，`{Q, S}` 中**必定恰有 1 人為真、1 人為假**。
> 2. **鎖定冠軍候選人**：由於總共只有 1 人為真，這唯一的真話必落在 `{Q, S}` 之中，故 **`P` 與 `R` 的預測必為假**，且冠軍必是 `Q` 或 `S`。
> 3. **反證排除 `S` 當冠軍**：假設 `S = 1`（`S` 說真話），則因為 `Q` 沒拿到第 1 名，`P` 的預測「`Q` 不會拿到第 1 名」**也會變成真**！此時至少有 `S` 與 `P` 兩人說真話，矛盾。
> 4. **推導 `Q` 當冠軍的結果**：因此必有 **`Q = 1`**（`Q` 說真話，`S` 假）：
>    - 由 `Q` 為真 ⇒ **`R = 4`**。
>    - 由 `P` 為假 ⇒ `Q = 1`（已符合，無矛盾）。
>    - 剩餘 `{P, S}` 只能佔第 2、第 3 名。由 `R` 為假 ⇒ `P ≠ 2`，故 **`P = 3`、`S = 2`**。
> 5. **全體回代驗證**：順序為 **`QSPR`**（Q=1, S=2, P=3, R=4）：`P`（Q≠1）假、`Q`（R=4）真且為冠軍、`R`（P=2）假、`S`（R≠4）假。符合所有條件且唯一！

<a id="q-sec-6"></a>
#### ✏️ 練習題

**Q16.** 下列關於人工智慧基礎概念的敘述，哪一項**正確**？ `[Medium]`
(A) 深度學習（Deep Learning）本質上是遺傳演算法（Genetic Algorithms）的分支，與類神經網路（ANN）無關
(B) 在 Brookshear 的產生式系統（Production System）定義中，搜尋樹（Search Tree）是三大靜態核心元件之一，取代了產生規則集合（Collection of Productions）
(C) 實作後設推理系統（Meta-reasoning Systems）常見的核心挑戰，是難以精確定義後設層級的目標（meta-level objectives）
(D) 產生式系統中的控制系統（Control System）負責儲存問題的所有已知狀態，而不負責選擇套用哪條規則
(E) 缺少足夠訓練資料是目前定義後設推理（Meta-reasoning）與所有專家規則系統的唯一共同難題

**Q17.** 關於分散式應用與電子商務模式，下列配對或敘述哪一項**錯誤**？ `[Medium]`
(A) 消費者在品牌官方網站（例如向原廠線上商城直接購買筆電）屬於 **B2C** 模式
(B) 兩位個人使用者在二手拍賣平台進行交易，屬於 **C2C** 模式
(C) 消費者在手機 App 上預約餐廳座位與購買餐券，再到實體門市用餐核銷，屬於 **O2O** 模式
(D) 製造商透過供應鏈採購平台向零件供應商大量下單，屬於 **B2B** 模式
(E) P2P（Peer-to-Peer）技術本質上與傳統集中式主從（Client/Server）架構相同，所有資料交換都必須經由單一中央伺服器轉送

**Q18.** 四支隊伍 `A, B, C, D` 參加黑客松競賽，賽前預測如下：
- `A` 預測：`C` 會拿到第 2 名。
- `B` 預測：`D` 會拿到第 1 名。
- `C` 預測：`B` 會拿到第 4 名。
- `D` 預測：`A` 的預測是錯的。

若賽後**恰有 1 支隊伍的預測為真，且此隊伍正是冠軍（第 1 名）**，請問最終第 1 名到第 4 名的順序為何？ `[Hard]`
(A) `ABCD`
(B) `ACBD`
(C) `DACB`
(D) `DCAB`
(E) `CABD`

👉 [查看本節練習題答案與詳細解析](#ans-sec-6)

---

## 📋 本章重點速記表

| # | 觀念 | 一句話定義 | 核心關鍵字 / 公式 |
|:--|:-----|:----------|:------------------|
| 1 | 系統軟體特徵 | 最大特性為機器相依性，須了解目標硬體 | Machine Dependency（`SP1.1`） |
| 2 | Source vs Object Program | 組合語言仍屬原始程式，翻譯後才是目的碼 | Assembly = Source Program（111 Q5） |
| 3 | Assembler / Linker / Loader | 轉碼 / 連外部庫 / 載入 MEM 並重定址 | Relocation occurs in Loader |
| 4 | Compiler 階段 | 語彙 → 語法(Parse Tree) → 語意(AST) → 最佳化 → 目的碼 | 不含 Execution（108 Q22） |
| 5 | 機器獨立最佳化 4 技巧 | CSE、常數摺疊、布林短路、迴圈不變量外移 | 不含暫存器配置（機器相依） |
| 6 | Interpreter 不含階段 | 傳統直譯器無 C-style 巨集前置處理 | 無 Preprocessing（113 Q1） |
| 7 | Java / HTML / CSS | Java = Hybrid (Bytecode+JVM)；HTML/CSS = 標記/樣式 | 非純直譯程式語言（`ERR-018, 026`） |
| 8 | SDLC 嚴謹度 | 瀑布最僵化，XP 最敏捷彈性 | Waterfall > Incremental > Proto > XP（108 Q5） |
| 9 | UML vs DFD | UML 為 OO 設計表示法；DFD/Structure Chart 屬結構化 | `+` public / `#` protected / `-` private（108 Q6） |
| 10 | 白箱 vs 黑箱測試 | 白箱看內部（Basis Path/Control）；黑箱看介面（Boundary） | $V(G) = E - N + 2 = P + 1$（107 Q14, 109 Q23） |
| 11 | 維護與基準測試 | 反覆用不同輸入抓錯 = Maintenance；比機器效能 = Benchmarks | 111 Q13 / 111 Q17 |
| 12 | GoF 工廠方法 | 定義建立物件介面，讓子類別決定實例型別 | `subclasses alter the type` = Factory Method（113 Q6） |
| 13 | 渲染管線 vs 三角化 | Clipping / Scan Conv / HSR / Shading 屬渲染 | Triangulation 不屬渲染（108 Q19） |
| 14 | Gouraud vs Phong | Gouraud 內插顏色；Phong 內插法向量逐像素算光照 | 顏色 = Gouraud（113 Q12）；法向量 = Phong |
| 15 | 全域照明代表 | 模擬反射、折射與間接光反彈 | Ray Tracing + Radiosity（108 Q29） |
| 16 | AI 三考點 | DL ∈ ANN；Production 三要素；Meta-reasoning 難定目標 | Control + States + Productions（108 Q20, 30; 113 Q10） |
| 17 | 電商與 P2P | eBay=C2C、ASUS=B2C、線上預約線下吃=O2O | P2P 非集中式 Client/Server（106 Q6–8） |
| 18 | 邏輯推演題 | 先抓互逆 ($X \equiv \neg Y$) 與等價 ($X \equiv Y$) 鎖定真假 | 108 Q16 = `CDAB` |

---

## 🃏 考前速查卡片

| 正面 (問題) | 背面 (答案) |
|:-----------|:-----------|
| 組合語言寫出來的程式是 Source Program 還是 Object Program？ | **Source Program**（經 Assembler 翻譯後才是 Object Program）。 |
| Linker 與 Loader 最大的功能分工是什麼？ | **Linker** 解析外部符號並連結函式庫；**Loader** 載入記憶體並做**重定址（Relocation）**。 |
| 依 113 Q1，直譯器（Interpreter）不包含哪一個階段？有何實務例外？ | **Preprocessing**（不含巨集前置處理；實務上部分腳本工具如 Babel/PHP 會另行轉譯或預處理）。 |
| C/C++ 區域變數預設值為何？Java 呢？ | C/C++ 區域變數為**未定義垃圾值**（僅全域/靜態變數預設 0）；Java 類別欄位預設 `0/false`，區域變數則**須先初始化**才可使用。 |
| Waterfall、Incremental、Evolutionary Prototyping、XP 誰最僵化？ | **Waterfall Model** 最僵化（Most Rigid）；**XP** 最具彈性。 |
| Boundary-value Testing（邊界值測試）是白箱還是黑箱？ | **黑箱測試（Black-box）**！Basis Path 與 Control Structure 才是白箱（Glass-box）。 |
| 區分 Factory Method 與 Abstract Factory 的關鍵字？ | Factory Method：**subclasses** 決定單一物件型別；Abstract Factory：建立**families of related objects**。 |
| Gouraud Shading 與 Phong Shading 各內插什麼？誰會漏掉中央高光？ | Gouraud 內插**顏色**（易漏掉中央高光）；Phong 內插**法向量**並正規化後逐像素算光照。 |
| 哪兩種技術屬於 Global Lighting（全域照明）？ | **Ray Tracing（光線追蹤）**與 **Radiosity（輻射度法）**。 |
| 實作 Meta-reasoning 系統的常見挑戰為何（113 Q10）？ | **Difficulty in defining accurate meta-level objectives**（難以精確定義後設層級目標）。 |
| 產生式系統（Production System）的三大元件是什麼（108 Q30）？ | **Control system**（控制系統）、**Collection of states**（狀態集合）、**Collection of productions**（產生規則集合）。 |
| eBay 拍賣與 ASUS 官網直銷分屬哪種電商模式？ | eBay = **C2C**；ASUS 官網 = **B2C**。 |

---

## ⚠️ 本章常見考試陷阱（含原筆記勘誤）

1. **陷阱 1：誤把組合語言當成 Object Program（111 Q5）** → 組合語言仍是給人類看的 **Source Program**，Assembler 輸出才是 Object Program。
2. **陷阱 2：巨集展開當成函式呼叫（107 Q16 / Q3）** → Preprocessor 是**純文字代換**，沒有括號會被運算子優先權切碎，務必**先展開再算優先權**。
3. **陷阱 3：Parse Tree 與 Semantic Tree 混用（`NB-CS-ERR-017`）** → 原筆記 `CH1 系統程式.pdf` p.2–3 將「語法樹」誤寫成「語法植入」，且 `"aaa"` 的 Parse Tree 漏了最後一步 `A -> a`；正確觀念：**語法分析建 Parse Tree（葉節點須全為終端符號），語意分析才處理型別與 AST**。
4. **陷阱 4：把 Java / HTML / CSS 都寫成純直譯語言（`NB-CS-ERR-018, 026`）** → **Java 為 Hybrid**（`javac` 編譯成 `.class` Bytecode 再由 JVM 直譯/JIT）；**HTML/CSS 為標記/樣式語言**，非一般程式語言。
5. **陷阱 5：誤記 C/C++ 區域變數預設 0 / false（`NB-CS-ERR-018`）** → C/C++ 區域變數預設為**未定義垃圾值**，只有全域/靜態變數（及 Java/C# 成員欄位）才會預設 `0` / `false`。
6. **陷阱 6：UML 可見度 `-` 誤記為 `provided`（`NB-CS-ERR-055`）** → 原筆記誤植，正確為 **`-` = `private`、`#` = `protected`、`+` = `public`**。
7. **陷阱 7：把 Boundary-value Testing 誤當白箱測試（107 Q14）** → 邊界值只看規格介面，屬**黑箱測試**；**Basis Path** 與 **Control Structure** 才屬**白箱（玻璃箱）測試**。
8. **陷阱 8：把 Triangulation 放進 Rendering Pipeline（108 Q19）** → **Clipping、Scan Conversion、Hidden-Surface Removal、Shading** 屬渲染；**Triangulation** 屬前處理/建模。
9. **陷阱 9：把 Phong Shading 選進全域照明（108 Q29）** → **Phong / Gouraud / Specular Reflection** 皆屬局部模型；只有 **Ray Tracing** 與 **Radiosity** 屬全域照明。
10. **陷阱 10：把 Search Tree 當成 Production System 核心元件（108 Q30）** → 搜尋樹是搜尋過程衍生的結構，不是系統三大靜態元件（Control / States / Productions）。

---

## 🔑 本章練習題答案與詳細解析 (Answer Key)

<a id="ans-sec-1"></a>
### Section 1 解答：[↩ 返回本節題目](#q-sec-1) ｜ [🗺️ 返回知識架構圖](#tree-diagram)

- **Q1. 正解：(D)** `[Medium]`
  - **解析**：依據 `SP1.1 Background.pdf`（`NB-CS-CON-102`），**機器相依（Machine-Dependent）**部分包含機器碼（Machine Code）、指令格式（Instruction Formats）、定址模式（Addressing Modes）、暫存器（Registers），移植至 ARM64 時必須重寫；而一般性的**程式碼最佳化（General Code Optimization）**屬於**機器獨立（Machine-Independent）**演算法，可跨平台沿用。
  - **誘答分析**：`(A)(B)(C)(E)` 看似抽象，但其實全部直接綁定目標 CPU 的 ISA 規格，換架構必重寫。

- **Q2. 正解：(C)** `[Medium]`
  - **解析**：因載入位址不固定，**Loader** 將程式載入主記憶體時須進行**重定址（Relocation）**。
  - **誘答分析**：`(A)` 錯，組合語言是 **Source Program**（111 Q5）；`(B)` 錯，連結外部函式庫是 **Linker** 的工作而非 Assembler；`(D)` 錯，Linker 不做逐行直譯；`(E)` 錯，Compiler 也是**系統軟體**。

- **Q3. 正解：(D) `12`** `[Hard]`
  - **解析**：Preprocessor 執行**純文字展開（不做運算子優先權保護）**：
    - `MUL(u + 1, v + 2)` 展開為 `u + 1 * v + 2`
    - `INC(u)` 展開為 `u + 1`
    - 整體：`u + 1 * v + 2 * u + 1`
    - 代入 `u = 3, v = 2`：`3 + (1 * 2) + (2 * 3) + 1 = 3 + 2 + 6 + 1 = 12`。
  - **誘答分析**：`(A) 64` 是誤把巨集當成函式呼叫（計算 `(3+1)*(2+2)*(3+1) = 4*4*4 = 64`）的經典錯誤；`(B) 48`、` (C) 28` 則是只加了部分括號才會得到。正確撰寫巨集應寫為 `#define MUL(a, b) ((a) * (b))` 與 `#define INC(x) ((x) + 1)`。

---

<a id="ans-sec-2"></a>
### Section 2 解答：[↩ 返回本節題目](#q-sec-2) ｜ [🗺️ 返回知識架構圖](#tree-diagram)

- **Q4. 正解：(B)** `[Medium]`
  - **解析**：語法分析（Parsing）依據文法建立 **Parse Tree**，完整展開時最底層所有葉節點必為**終端符號（Terminal）**（對照 `NB-CS-ERR-017`）。
  - **誘答分析**：`(A)` 把 Lexical 與 Semantic 的職責混淆；`(C)` 錯，Execution 不屬於翻譯階段（108 Q22）；`(D)` 錯，語意分析發生在編譯期，非 Loader 執行期；`(E)` 錯，典型編譯器會建立 Parse Tree（108 Q22）。

- **Q5. 正解：(C) 僅 (1)(2)(4)** `[Hard]`
  - **解析**：
    - (1) **Constant Folding**（`3 * 4 → 12`）：機器獨立且保留語意 ✓
    - (2) **Loop-Invariant Code Motion**（`t = x * x + 12` 外移至迴圈外）：機器獨立且保留語意 ✓（例如 `x=2, a={1,3,5}` 時，原式與改寫後皆為 `1*16 + 3*16 + 5*16 = 144`）。
    - (3) **Register Allocation**（決定分配 `R3` 或 `R7`）：依賴目標 CPU 暫存器數量與架構，屬**機器相依（Machine-Dependent）最佳化** ✗！
    - (4) **Short-Circuit Evaluation**：`x == 0` 時跳過 `10 / x` 避免除以零並減少求值成本，屬機器獨立最佳化 ✓。
  - **誘答分析**：`(E)` 看起來很合理，因為暫存器配置確實也是編譯最佳化的一環，但題目限定**機器獨立（Machine-Independent）**，因此必須排除 `(3)`。

- **Q6. 正解：(C)** `[Hard]`
  - **解析**：傳統台聯大計概（如 **113 Q1**）預設直譯器流程為 Lexical → Syntax/Parsing → Execution，不含 C 風格的 Preprocessing；但現代實務上仍存在轉譯/預處理步驟（審慎區分考題模型與實務）。
  - **誘答分析**：`(A)` 錯（`NB-CS-ERR-018, 026`）：Java 是 Hybrid（編譯成 Bytecode 再由 JVM 執行），HTML/CSS 是標記/樣式表語言；`(B)` 錯（`NB-CS-ERR-018`）：C/C++ 區域變數預設是垃圾值，Java 區域變數未初始化甚至會編譯錯誤；`(D)` 錯，編譯完成的原生執行檔不需編譯器常駐 MEM；`(E)` 錯，產生機器碼 Object Code 再交給 Loader 是 **Compiler** 的特徵。

---

<a id="ans-sec-3"></a>
### Section 3 解答：[↩ 返回本節題目](#q-sec-3) ｜ [🗺️ 返回知識架構圖](#tree-diagram)

- **Q7. 正解：(B)** `[Medium]`
  - **解析**：需求高度凍結、講求階段嚴謹簽核者適合最僵化的 **Waterfall Model**（108 Q5）；需求頻繁變動者適合 **Extreme Programming（XP）** 或 **Evolutionary Prototyping**；模組化設計原則永遠是**低耦合（Low Coupling）＋高內聚（High Cohesion）**（`NB-CS-CON-116`）。
  - **誘答分析**：`(A)` 兩模型剛好顛倒且耦合/內聚寫反；`(D)` 把低耦合誤解為「單一大類別（這反而是低內聚的 God Class）」。

- **Q8. 正解：(C)** `[Medium]`
  - **解析**：UML Class Diagram 分為 Name / Attribute / Method 三格，繼承關係由子類別以空心三角形箭頭指向父類別（`NB-CS-CON-119`）。
  - **誘答分析**：`(A)` 錯，DFD 與 Structure Chart 是**結構化**工具，非 UML 物件導向表示法（108 Q6）；`(B)` 錯（`NB-CS-ERR-055`），`-` 是 `private`（不是 `provided`），`#` 是 `protected`；`(D)` 錯，封裝通常將資料屬性設 `private`/`protected`、對外介面方法設 `public`；`(E)` 錯，低耦合才容易維護與避免連鎖錯誤。

- **Q9. 正解：(E)** `[Hard]`
  - **解析**：本題選**錯誤**項。**Boundary-value Testing（邊界值測試）**只依賴外部規格書的輸入範圍邊界，**不看原始碼 CFG**，屬於**黑箱測試（Black-box Testing）**（107 Q14）。
  - **誘答分析**：為何容易錯？因為邊界值常會搭配條件式 `if (x <= 100)` 聯想，使考生誤以為它需要看程式碼；但只要定義「邊界」來源是**規格書介面**，就是黑箱。`(A)(B)(C)(D)` 皆為 107 Q14、109 Q23、111 Q13、111 Q17 的正確定義。

---

<a id="ans-sec-4"></a>
### Section 4 解答：[↩ 返回本節題目](#q-sec-4) ｜ [🗺️ 返回知識架構圖](#tree-diagram)

- **Q10. 正解：(A) Factory Method** `[Medium]`
  - **解析**：符合 GoF **Factory Method** 標準定義：父類定義建立物件的介面方法（`createWriter()`），由子類別（`PDFExporter`、`CSVExporter`）決定實際實例化何種物件（**113 Q6**）。
  - **誘答分析**：`(B) Abstract Factory` 很容易混淆，但它強調的是**建立一整組互相配套的物件家族**（多個 `createX()`），而非透過單一抽象建立方法由子類替換單一產品；`(C) Builder` 側重逐步組裝複雜物件。

- **Q11. 正解：(C) Adapter** `[Medium]`
  - **解析**：**Adapter（結構型模式）**的用途就是在**不修改既有程式碼**的前提下，包裝不相容的舊介面（`chargeCents`）以符合客戶端期待的新介面（`payDollars`），同時完成單位轉換。
  - **誘答分析**：`(E) Factory Method` 用於物件建立，無法把既有舊 API 的呼叫簽名與參數單位轉換為新介面。

- **Q12. 正解：(B)** `[Hard]`
  - **解析**：**Prototype（原型模式）**屬建立型，藉由 `clone()` 複製既有實例來產生新物件，避免昂貴初始化。
  - **誘答分析**：`(A)` Builder 屬**建立型**，轉接不相容介面的是結構型 **Adapter**；`(C)` Observer 屬**行為型**（一對多通知），確保唯一實例的是建立型 **Singleton**；`(D)` Strategy 屬**行為型**（替換演算法），建立物件家族的是建立型 **Abstract Factory**；`(E)` 設計模式與程式語言無關。

---

<a id="ans-sec-5"></a>
### Section 5 解答：[↩ 返回本節題目](#q-sec-5) ｜ [🗺️ 返回知識架構圖](#tree-diagram)

- **Q13. 正解：(E) Triangulation（三角化）** `[Medium]`
  - **解析**：台聯大 **108 Q19** 原題考點。Clipping、Scan Conversion、Hidden-Surface Removal、Shading 皆屬於 Rendering Process；**Triangulation（三角化）**屬於將幾何曲面轉換為三角形網格的建模／前處理工作。
  - **誘答分析**：`(B) Scan Conversion` 容易被誤以為是掃描機或前處理，但實際上它是「光柵化（Rasterization）」的另一種說法，是渲染必經步驟。

- **Q14. 正解：(C)** `[Hard]`
  - **解析**：先驗證兩端法向量長度：$\sqrt{(\pm 0.8)^2 + 0.6^2} = \sqrt{1.0} = 1.0$。
    - 端點內積：$N_1 \cdot L = N_2 \cdot L = 0.6$；$N_1 \cdot H = N_2 \cdot H = 0.6$。
    - **Gouraud Shading（內插顏色/強度）**：中點漫反射 $= 0.5(0.6 + 0.6) = \mathbf{0.6}$；中點鏡面反射 $= 0.5(0.6^{16} + 0.6^{16}) = 0.6^{16} \approx \mathbf{0.000282}$。
    - **Phong Shading（內插法向量並正規化）**：未正規化 $N_{\text{raw}} = (0, 0.6) \xrightarrow{\text{normalize}} \hat{N} = (0, 1.0)$ → 中點漫反射 $= 1.0$、鏡面反射 $= 1.0^{16} = 1.0$。
  - **誘答分析**：`(A)(B)` 把 Gouraud 與 Phong 的做法寫反；`(D)` 忘記 Phong **必須正規化**法向量，否則 $(0, 0.6)\cdot(0, 1) = 0.6$ 且 $0.6^{16}$ 同樣會失去高光；`(E)` Flat 整面單色，與 Phong 完全不同。

- **Q15. 正解：(B)** `[Hard]`
  - **解析**：**Ray Tracing** 與 **Radiosity** 都是全域照明（Global Lighting）技術（**108 Q29**）：前者擅長反射/折射/銳利陰影，後者擅長能量傳遞的間接漫反射與柔和陰影。
  - **誘答分析**：`(A)` Gouraud 與 Phong 都是局部著色模型，無法自然計算多次反彈與折射；`(C)` 錯（**107 Q4**），向量圖放大不失真但**不適合**呈現寫實照片細節；`(D)` Specular reflection 只是局部鏡面公式，不含射線追蹤；`(E)` 錯（`NB-CS-CON-006` 勘誤），PNG/GIF 為**無失真**、JPEG 為**失真**。

---

<a id="ans-sec-6"></a>
### Section 6 解答：[↩ 返回本節題目](#q-sec-6) ｜ [🗺️ 返回知識架構圖](#tree-diagram)

- **Q16. 正解：(C)** `[Medium]`
  - **解析**：對照 **113 Q10**，後設推理系統（Meta-reasoning Systems）常見的核心挑戰為**難以精確定義後設層級目標（meta-level objectives）**。
  - **誘答分析**：`(A)` 錯（108 Q20），Deep Learning 屬 **ANN**；`(B)` 錯（108 Q30），`Search Tree` 非產生式系統靜態元件；`(D)` 錯，儲存狀態的是 Collection of States（Working Memory），Control System 負責規則挑選與執行控制；`(E)` 錯，過度簡化。

- **Q17. 正解：(E)** `[Medium]`
  - **解析**：本題選**錯誤**項。**P2P（Peer-to-Peer）**網路中節點可直接彼此交換資料，**並非**所有流量都須經過單一中央伺服器，與集中式 Client/Server 不同（**106 Q8**）。
  - **誘答分析**：`(A)` B2C（106 Q7）、`(B)` C2C（106 Q6）、`(C)` O2O、`(D)` B2B 皆定義正確。

- **Q18. 正解：(B) `ACBD`** `[Hard]`
  - **解析（已由 Python 窮舉 $4! = 24$ 排列驗證唯一解）**：
    1. `A`（`C = 2`）與 `D`（`A` 預測錯，即 `C ≠ 2`）互為**否定**（$D \equiv \neg A$）。故 `{A, D}` 必**恰 1 真 1 假**。
    2. 因全體只有 1 人說真話，**`B` 與 `C` 必為假**，且冠軍只可能是 `A` 或 `D`。
    3. 假設 `D = 1`（`D` 說真話），則 `B` 的預測「`D` 會拿到第 1 名」**變成真**，與「只有 1 人為真」矛盾！
    4. 故必有 **`A = 1`**（`A` 為真且為冠軍）：
       - 由 `A` 為真 ⇒ **`C = 2`**。
       - 由 `C` 為假 ⇒ `B ≠ 4`，故剩餘 `{B, D}` 在第 3、4 名只能排 **`B = 3, D = 4`**。
    5. 順序為 **`ACBD`**。回代檢核：`A`（C=2）真且為冠軍、`B`（D=1）假、`C`（B=4）假、`D`（C≠2）假。完全唯一且無矛盾！
  - **誘答分析**：`(C) DACB` 與 `(D) DCAB` 是忘記檢查 `B` 會因 `D = 1` 而成真的常見粗心解；`(A)` 與 `(E)` 則未同時滿足「真話者即為第 1 名」。

---

## 📊 本章練習題統計

| 難度 | 題數 | 題號分布 |
|:-----|:-----|:---------|
| Easy | 0 | — |
| Medium | 10 | Q1, Q2, Q4, Q7, Q8, Q10, Q11, Q13, Q16, Q17 |
| Hard | 8 | Q3, Q5, Q6, Q9, Q12, Q14, Q15, Q18 |
| **合計** | **18** | 涵蓋 Section 1–6，每節 3 題 |

> [!TIP]
> **下一步建議**：
> 1. 搭配 `Mock Exam Generator` 針對本章 6 節出一份混合歷屆變形題的微模擬卷。
> 2. 針對本章 `[Hard]` 題型（Q3 巨集展開、Q5 最佳化分類、Q6 混合執行與勘誤、Q9 黑白箱辨識、Q14 Gouraud/Phong 計算、Q18 邏輯推演）於考前 7 天再二刷一次。
