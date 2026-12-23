# 116 台聯大 A4 微積分 Notability 題庫實戰卷 #02 — 詳解與考點分析

> **來源對應**：`./Reference/Transfer/Notability_PDF_微積分/Notability_Calculus_Question_Bank.md`
> **驗算狀態**：全卷 12 題答案與關鍵推導均已通過 SymPy 獨立驗算（`verify_calc_practice_02.py`）。

---

## 一、考點分佈與間隔複習總表

| 題號 | 題型 | 題庫編號與來源 | 對應 `Learning_Status.md` 章節 | 回馬槍 | 難度標籤 |
| :---: | :---: | :--- | :--- | :---: | :--- |
| 1 | 填充 | `NB-CALC-009`（題型ㄧ：直接帶入型與羅必達法則 p.1） | 1. 極限與連續 (Limits & Continuity) | — | `[Hard]` |
| 2 | 填充 | `NB-CALC-025`（題型ㄧ：直接帶入型與羅必達法則 p.6） | 1. 極限與連續 (Limits & Continuity) | 🔁 | `[Hard]` |
| 3 | 填充 | `NB-CALC-102`（題型一 定義求導函數 p.8） | 2. 導數與切線應用 (Derivatives & Tangent Lines) | — | `[NTHU-CS Trap]` |
| 4 | 填充 | `NB-CALC-223`（題型二 平面面積 p.21） | 4. 積分的應用 (弧長/旋轉體/曲面/質心) | 🔁 | `[NTHU-CS Trap]` |
| 5 | 填充 | `NB-CALC-281`（題型六 暇積分 p.15） | 5. 積分技巧與瑕積分 (Techniques & Improper Integrals) | 🔁 | `[Hard]` |
| 6 | 填充 | `NB-CALC-303`（題型二 常數級數斂散性 p.4） | 6. 數列與無窮級數 (Sequences & Series) | — | `[NTHU-CS Trap]` |
| 7 | 填充 | `NB-CALC-406`（題型一 多變數函數極值 p.6，105 台大 B） | 9. 多變數極值與 Lagrange (Multivariable Extrema) | — | `[Hard]` |
| 8 | 填充 | `NB-CALC-433`（題型五 雙重積分 p.3） | 10. 多重積分與變數代換 (Multiple Integrals & Jacobian) | — | `[Hard]` |
| 9 | 填充 | `NB-CALC-466`（題型一 純量線積分 & 面積分 p.4） | 11. 向量微積分 (Line/Surface Integrals, Green/Stokes/Div) | 🔁 | `[Hard]` |
| 10 | 填充 | `NB-CALC-536`（題型四 開放曲線向量線積分 p.8） | 11. 向量微積分 (Line/Surface Integrals, Green/Stokes/Div) | — | `[Hard]` |
| 11 | 計算/證明 | `NB-CALC-358`（題型二 梯度場 & 方向導數 p.3） | 8. 偏導數與方向導數 (Partial & Directional Derivatives) | — | `[NTHU-CS Trap]` |
| 12 | 計算/證明 | `NB-CALC-531`（題型四 開放曲線向量線積分 p.4） | 11. 向量微積分 (Line/Surface Integrals, Green/Stokes/Div) | — | `[Medium]` |

---

## 二、逐題標準解析

### 第 1 題（8 分）`[Hard]`
- **標準答案**：$\displaystyle -\frac{8}{41}$
- **逐步推導**：
  1. 利用 $x \to 0$ 之 Maclaurin 展開式至 $x^5$ 項：
     - $\tan x = x + \frac{1}{3}x^3 + \frac{2}{15}x^5 + O(x^7)$
     - $\tan^{-1} x = x - \frac{1}{3}x^3 + \frac{1}{5}x^5 + O(x^7)$
     - 分子：
       $$\left(x + \frac{1}{3}x^3 + \frac{2}{15}x^5\right) - \left(x - \frac{1}{3}x^3 + \frac{1}{5}x^5\right) - \frac{2}{3}x^3 + O(x^7) = \left(\frac{2}{15} - \frac{1}{5}\right)x^5 + O(x^7) = -\frac{1}{15}x^5 + O(x^7).$$
  2. 展開分母：
     - $e^{x^2} = 1 + x^2 + \frac{1}{2}x^4 + O(x^6)$
     - $\sin x = x - \frac{1}{6}x^3 + \frac{1}{120}x^5 + O(x^7)$
     - 相乘得 $e^{x^2}\sin x = x + \left(1 - \frac{1}{6}\right)x^3 + \left(\frac{1}{120} - \frac{1}{6} + \frac{1}{2}\right)x^5 + O(x^7) = x + \frac{5}{6}x^3 + \frac{41}{120}x^5 + O(x^7)$。
     - 減去 $x + \frac{5}{6}x^3$ 後，分母 $= \frac{41}{120}x^5 + O(x^7)$。
  3. 故極限為 $\dfrac{-1/15}{41/120} = -\dfrac{120}{15 \times 41} = -\dfrac{8}{41}$。
- **零容錯檢查點**：不可硬用 L'Hôpital 法則微分 5 次，極易漏項；Maclaurin 展開後務必先檢查 $x$ 與 $x^3$ 項是否完全消去。

---

### 第 2 題（8 分）`[Hard]` `[🔁 間隔複習]`
- **標準答案**：$\displaystyle \frac{4}{e}$
- **逐步推導**：
  1. 先直接對 $x$ 積分：
     $$g(t) := \int_0^1 (1 + x)^t \, dx = \left.\frac{(1+x)^{t+1}}{t+1}\right|_0^1 = \frac{2^{t+1} - 1}{t + 1}.$$
  2. 當 $t \to 0$ 時，$g(t) \to 1$，故原式為 $1^\infty$ 型不定型，取自然對數：
     $$\ln L = \lim_{t \to 0} \frac{\ln(2^{t+1} - 1) - \ln(t + 1)}{t}.$$
  3. 套用 L'Hôpital 法則對 $t$ 微分：
     $$\lim_{t \to 0} \left(\frac{2^{t+1}\ln 2}{2^{t+1} - 1} - \frac{1}{t + 1}\right) = \frac{2\ln 2}{2 - 1} - 1 = 2\ln 2 - 1 = \ln\!\left(\frac{4}{e}\right).$$
  4. 故 $L = e^{\ln(4/e)} = \frac{4}{e}$。
- **Notability 易錯警報**：不可誤將 $\frac{d}{dt}\int_0^1 (1+x)^t\,dx$ 寫成對底數微分的 $\int_0^1 t(1+x)^{t-1}\,dx$（對參數 $t$ 偏微應為 $(1+x)^t\ln(1+x)$）。直接先對 $x$ 積出來最穩妥。

---

### 第 3 題（8 分）`[NTHU-CS Trap]`
- **標準答案**：$\displaystyle \frac{39}{70}$
- **逐步推導**：
  1. 因為 $f(1) = 0$ 且 $f(2) = 0$，**禁止使用對數微分法 $\frac{f'}{f}$**（否則分母為 $0$ 且 $\ln 0$ 無意義），應直接回歸導數定義 $f'(a) = \lim_{x \to a} \frac{f(x) - f(a)}{x - a}$：
  2. 求 $f'(1)$：
     $$f'(1) = \lim_{x \to 1} \frac{(x-1)(x+1)(x^2-4)(x^2-3)}{(x-1)(x^2+1)(x^2+2)(x^2+3)} = \frac{(2)(1-4)(1-3)}{(2)(3)(4)} = \frac{2 \cdot (-3) \cdot (-2)}{24} = \frac{12}{24} = \frac{1}{2}.$$
  3. 求 $f'(2)$：
     $$f'(2) = \lim_{x \to 2} \frac{(x^2-1)(x-2)(x+2)(x^2-3)}{(x-2)(x^2+1)(x^2+2)(x^2+3)} = \frac{(3)(4)(1)}{(5)(6)(7)} = \frac{12}{210} = \frac{2}{35}.$$
  4. 所求 $f'(1) + f'(2) = \frac{1}{2} + \frac{2}{35} = \frac{35 + 4}{70} = \frac{39}{70}$。
- **Notability 易錯警報**：除禁忌在零點套用對數微分法外，代入 $x = 1$ 時須留意 $1^2 - 4 = -3$（非 $-1$），與 $(1^2 - 3) = -2$ 相乘得正。

---

### 第 4 題（8 分）`[NTHU-CS Trap]` `[🔁 間隔複習]`
- **標準答案**：$16$
- **逐步推導**：
  1. 令兩函數相減求交點：$(x^3 + 3x^2 + x) - x = x^3 + 3x^2 = x^2(x + 3) = 0 \implies x = 0, -3$。
  2. 檢查區間 $[-2, 2]$ 上之正負號：對所有 $x \in [-2, 2]$，$x + 3 \ge 1 > 0$ 且 $x^2 \ge 0$，故被積函數 $x^3 + 3x^2 \ge 0$ 恆成立（$x = 0$ 為偶次重根，不變號）。
  3. 直接積分（無須分段取負號）：
     $$A = \int_{-2}^{2} (x^3 + 3x^2)\,dx = \left[\frac{x^4}{4} + x^3\right]_{-2}^{2} = (4 + 8) - (4 - 8) = 12 - (-4) = 16.$$
- **Notability 易錯警報**：原手寫筆記誤以為過根 $x = 0$ 就會正負變號，拆成 $\int_0^2 - \int_{-2}^0$ 而錯算為 $8$！偶次重根不變號是填充題高頻殺手。

---

### 第 5 題（8 分）`[Hard]` `[🔁 間隔複習]`
- **標準答案**：$\displaystyle \frac{\pi}{8}$
- **逐步推導**：
  1. 令 $u = \tan^{-1} x$（即 $x = \tan u$，$dx = \sec^2 u\,du$，$1 + x^2 = \sec^2 u$）。
  2. 當 $x = 0 \implies u = 0$；當 $x \to \infty \implies u \to \frac{\pi}{2}^-$：
     $$I = \int_0^{\pi/2} \frac{(\tan u) \cdot u}{\sec^4 u} \cdot \sec^2 u \, du = \int_0^{\pi/2} u \frac{\sin u}{\cos u} \cos^2 u \, du = \int_0^{\pi/2} u \sin u \cos u \, du = \frac{1}{2} \int_0^{\pi/2} u \sin(2u) \, du.$$
  3. 以分部積分求解（$U = u, dV = \sin(2u)\,du$）：
     $$I = \frac{1}{2}\left[ -u\frac{\cos(2u)}{2} + \frac{\sin(2u)}{4} \right]_0^{\pi/2} = \frac{1}{2}\left( -\frac{\pi}{2} \cdot \frac{\cos\pi}{2} + 0 - 0 \right) = \frac{1}{2} \cdot \frac{\pi}{4} = \frac{\pi}{8}.$$
- **零容錯檢查點**：分母為 $(1+x^2)^2 = \sec^4 u$，乘上 $dx = \sec^2 u\,du$ 後分母剩 $\sec^2 u$；二倍角代換 $\sin u \cos u = \frac{1}{2}\sin(2u)$ 與 $u = \frac{\pi}{2}$ 時 $\cos\pi = -1$ 勿漏負號。

---

### 第 6 題（8 分）`[NTHU-CS Trap]`
- **標準答案**：$\displaystyle \frac{2}{5}$
- **逐步推導**：
  1. 令 $a_n = \tan\!\left(\frac{1}{\sqrt{n^p}}\right)\ln\!\left(1 + \frac{1}{n^{2p}}\right)$。
  2. 因 $p > 0$，當 $n \to \infty$ 時，利用極限等價無窮小：
     $$\tan(n^{-p/2}) \sim n^{-p/2}, \qquad \ln(1 + n^{-2p}) \sim n^{-2p}, \qquad \implies a_n \sim n^{-\frac{5p}{2}}.$$
  3. 檢查絕對收斂性：由 $p$-級數審斂法，$\sum_{n=1}^{\infty} a_n$ 收斂 $\iff \frac{5p}{2} > 1 \iff p > \frac{2}{5}$。
  4. 檢查 $0 < p \le \frac{2}{5}$ 時的交錯級數收斂性：因 $\tan u$ 與 $\ln(1 + u^4)$ 在 $u \in (0, 1]$ 皆正且嚴格遞增，當 $n \ge 1$ 遞增時 $n^{-p/2}$ 嚴格遞減趨近 $0$，故 $a_n > 0$ 單調遞減且 $\lim_{n\to\infty} a_n = 0$。由交錯級數審斂法（AST），對所有 $0 < p \le \frac{2}{5}$ 原級數皆**條件收斂**。
  5. 故條件收斂之最大上界為 $p_{\max} = \frac{2}{5}$。
- **Notability 易錯警報**：原手寫筆記只簡寫「converges, $p_{\max} = ?$」便寫 $\frac{2}{5}$；必須明確區分 $p > \frac{2}{5}$ 為**絕對收斂**、$0 < p \le \frac{2}{5}$ 為**條件收斂**，只有問條件收斂上界時才是 $\frac{2}{5}$。

---

### 第 7 題（8 分）`[Hard]`
- **標準答案**：$\displaystyle \frac{5}{9}$
- **逐步推導**：
  1. **方法一（直接消元法，最穩健）**：由 $y = 1 - 2z$ 代入第二式 $3x^2 + y^2 - z^2 = 1$：
     $$3x^2 + (1 - 2z)^2 - z^2 = 1 \implies 3x^2 = 4z - 3z^2 \ge 0 \implies z \in \left[0, \frac{4}{3}\right].$$
     目標函數改寫為單變數 $z$ 的二次式：
     $$f(z) = x^2 + y^2 + z^2 = \frac{4z - 3z^2}{3} + (1 - 2z)^2 + z^2 = 4z^2 - \frac{8}{3}z + 1, \quad z \in \left[0, \frac{4}{3}\right].$$
  2. 配方或微分得頂點 $z = \frac{8/3}{8} = \frac{1}{3} \in (0, \frac{4}{3})$，此時 $f\!\left(\frac{1}{3}\right) = 4\left(\frac{1}{9}\right) - \frac{8}{9} + 1 = \frac{5}{9}$。
  3. 檢查端點（對應 $x = 0$）：$z = 0$ 得 $f(0) = 1$；$z = \frac{4}{3}$ 得 $f(\frac{4}{3}) = \frac{41}{9}$。比較全部候選值知最小值為 $\frac{5}{9}$（發生於 $x = \pm \frac{1}{\sqrt{3}}, y = \frac{1}{3}, z = \frac{1}{3}$）。
  4. **方法二（雙限制 Lagrange 乘數法）**：$\nabla F = \lambda \nabla g_1 + \mu \nabla g_2$ 得 $(2x, 2y, 2z) = \lambda(0, 1, 2) + \mu(6x, 2y, -2z)$，分類討論 $x \neq 0$（得 $\mu = \frac{1}{3}$、$y = z = \frac{1}{3}$）與 $x = 0$，結論一致。
- **零容錯檢查點**：雙限制條件必須將 $x = 0$ 分支（端點候選值 $1$ 與 $\frac{41}{9}$）與內部解 $\frac{5}{9}$ 一併比較，不可遺漏退化點。

---

### 第 8 題（8 分）`[Hard]`
- **標準答案**：$\displaystyle \frac{3}{14}(1 - \cos 1)$
- **逐步推導**：
  1. 令線性變數代換 $u = 3x + y$，$v = x - 2y$。關鍵觀察：邊界直線 $2x + 3y = 0$ 恰可寫為
     $$(3x + y) - (x - 2y) = 2x + 3y = 0 \implies u = v.$$
  2. 故區域 $R$ 轉換為 $uv$ 平面上之簡單區域：$1 \le v \le 2$，$0 \le u \le v$。
  3. 計算 Jacobian：
     $$\frac{\partial(u, v)}{\partial(x, y)} = \det \begin{pmatrix} 3 & 1 \\ 1 & -2 \end{pmatrix} = -7 \implies \left|\frac{\partial(x, y)}{\partial(u, v)}\right| = \frac{1}{7}.$$
  4. 代入積分並對 $u$ 先積分：
     $$\iint_R \sin\!\left(\frac{3x+y}{x-2y}\right)dx\,dy = \int_1^2 \int_0^v \sin\!\left(\frac{u}{v}\right) \cdot \frac{1}{7} \, du \, dv = \frac{1}{7} \int_1^2 \left[-v\cos\!\left(\frac{u}{v}\right)\right]_{u=0}^{u=v} dv.$$
  5. 代入上下限：$-\cos(1) - (-\cos 0) = 1 - \cos 1$，故
     $$\frac{1}{7} \int_1^2 v(1 - \cos 1)\,dv = \frac{1 - \cos 1}{7} \cdot \left[\frac{v^2}{2}\right]_1^2 = \frac{1 - \cos 1}{7} \cdot \frac{3}{2} = \frac{3}{14}(1 - \cos 1).$$
- **零容錯檢查點**：Jacobian 必須取絕對值 $|J| = \frac{1}{7}$；內層對 $u$ 積分代回 $u = 0$ 時 $\cos 0 = 1$ 切勿誤當 $0$ 略去。

---

### 第 9 題（8 分）`[Hard]` `[🔁 間隔複習]`
- **標準答案**：$\displaystyle -\sqrt{6}\pi$
- **逐步推導**：
  1. 聯立圓錐 $z = \sqrt{2x^2 + 2y^2}$ 與平面 $x + z = 1$（要求 $z \le 1 - x$）求 $xy$-平面投影區域 $D$：
     $$2x^2 + 2y^2 \le (1 - x)^2 \;\; (1 - x \ge 0) \iff x^2 + 2x + 2y^2 \le 1 \iff (x + 1)^2 + 2y^2 \le 2 \iff \frac{(x+1)^2}{2} + y^2 \le 1.$$
     （且投影橢圓內 $x \in [-1 - \sqrt{2}, -1 + \sqrt{2}]$ 恆滿足 $1 - x \ge 2 - \sqrt{2} > 0$。）
  2. 計算曲面面積元素 $dS$：由 $z_x = \frac{2x}{\sqrt{2(x^2+y^2)}}$、$z_y = \frac{2y}{\sqrt{2(x^2+y^2)}}$，得
     $$dS = \sqrt{1 + z_x^2 + z_y^2}\,dx\,dy = \sqrt{1 + \frac{4(x^2+y^2)}{2(x^2+y^2)}}\,dx\,dy = \sqrt{3}\,dx\,dy.$$
  3. 對橢圓區域 $D$ 使用平移橢圓極座標：$x = -1 + \sqrt{2}r\cos\theta$、$y = r\sin\theta$（$0 \le r \le 1$，$0 \le \theta \le 2\pi$），Jacobian 為 $J = \sqrt{2}r$：
     $$\iint_S x\,dS = \sqrt{3}\int_0^{2\pi}\int_0^1 (-1 + \sqrt{2}r\cos\theta)\sqrt{2}r\,dr\,d\theta = \sqrt{6} \cdot 2\pi \int_0^1 (-r)\,dr = 2\sqrt{6}\pi\left(-\frac{1}{2}\right) = -\sqrt{6}\pi.$$
- **Notability 易錯警報**：(1) $dS = \sqrt{3}\,dx\,dy$ 並非 $\sqrt{5}\,dx\,dy$；(2) 橢圓極座標 Jacobian 須含半長軸因子 $\sqrt{2}$。

---

### 第 10 題（8 分）`[Hard]`
- **標準答案**：$\displaystyle \ln\sqrt{2} + \frac{\pi}{4}$（等價寫法：$\frac{1}{2}\ln 2 + \frac{\pi}{4}$）
- **逐步推導**：
  1. 觀察曲線 $C$：當 $t \in [0, 1]$ 時，$x(t) = 2 - t \in [1, 2]$ 恆嚴格大於 $0$，起點 $\mathbf{r}(0) = (2, 1)$，終點 $\mathbf{r}(1) = (1, 3)$。
  2. 因為整個曲線 $C$ 皆位於右半平面 $D = \{(x, y) \mid x > 0\}$（此為單連通開集，不包含奇異點 $(0, 0)$），將微元拆寫為全微分：
     $$\frac{x - y}{x^2 + y^2}\,dx + \frac{x + y}{x^2 + y^2}\,dy = \frac{x\,dx + y\,dy}{x^2 + y^2} + \frac{-y\,dx + x\,dy}{x^2 + y^2} = d\!\left(\frac{1}{2}\ln(x^2 + y^2) + \tan^{-1}\frac{y}{x}\right).$$
  3. 檢查：在 $x > 0$ 上 $\nabla\left(\frac{1}{2}\ln(x^2+y^2) + \tan^{-1}\frac{y}{x}\right) = \left(\frac{x-y}{x^2+y^2}, \frac{x+y}{x^2+y^2}\right)$ 成立，故由線積分基本定理（FTLI）：
     $$\int_C \mathbf{F}\cdot d\mathbf{r} = \left[\frac{1}{2}\ln(x^2 + y^2) + \tan^{-1}\frac{y}{x}\right]_{(2,1)}^{(1,3)} = \frac{1}{2}\ln\!\left(\frac{10}{5}\right) + \left(\tan^{-1} 3 - \tan^{-1}\frac{1}{2}\right).$$
  4. 利用差角正切恆等式：$\tan(\tan^{-1} 3 - \tan^{-1}\frac{1}{2}) = \frac{3 - \frac{1}{2}}{1 + \frac{3}{2}} = 1$，且 $\tan^{-1} 3 - \tan^{-1}\frac{1}{2} \in (0, \frac{\pi}{2})$，故差角精確等於 $\frac{\pi}{4}$。最終結果為 $\frac{1}{2}\ln 2 + \frac{\pi}{4} = \ln\sqrt{2} + \frac{\pi}{4}$。
- **Notability 易錯警報**：$\frac{-y\,dx + x\,dy}{x^2+y^2} = d\theta$ 僅在「未繞原點且不跨過分支切割線」的單連通域才保守；考試時務必先檢查 $x(t) > 0$（或區域不包含原點）並寫出理由。

---

### 第 11 題（10 分）`[NTHU-CS Trap]`
- **標準答案**：
  - (a) 是，$f$ 在 $(0, 0)$ 處**連續**。
  - (b) $\displaystyle D_{\mathbf{u}} f(0, 0) = ab^2$。
  - (c) 最快上升單位方向為 $\displaystyle \mathbf{u} = \left(\frac{1}{\sqrt{3}}, \pm\frac{\sqrt{2}}{\sqrt{3}}\right)$，最大上升方向導數（最大變化率）為 $\displaystyle \frac{2}{3\sqrt{3}} = \frac{2\sqrt{3}}{9}$。
- **逐步推導**：
  - **(a) 連續性證明（必須用夾擠定理，不可只測直線 $y = mx$）**：
    對所有 $(x, y) \neq (0, 0)$，利用不等式 $|\sin t| \le |t|$ 與 $y^2 \le x^2 + y^2$：
    $$0 \le |f(x, y) - f(0, 0)| = \frac{|x| \cdot |\sin(y^2)|}{x^2 + y^2} \le \frac{|x| \cdot y^2}{x^2 + y^2} \le |x|.$$
    當 $(x, y) \to (0, 0)$ 時，$|x| \to 0$，由夾擠定理得 $\lim_{(x,y)\to(0,0)} f(x, y) = 0 = f(0, 0)$，故 $f$ 在 $(0, 0)$ 連續。
  - **(b) 方向導數計算（回歸極限定義，不可套用梯度）**：
    $$D_{\mathbf{u}} f(0, 0) = \lim_{h \to 0} \frac{f(ha, hb) - f(0, 0)}{h} = \lim_{h \to 0} \frac{ha \sin(h^2 b^2)}{h \cdot h^2(a^2 + b^2)} = \lim_{h \to 0} a b^2 \cdot \frac{\sin(h^2 b^2)}{h^2 b^2} = a b^2.$$
    （當 $b = 0$ 時，$f(ha, 0) = 0$，極限顯然亦為 $0 = a \cdot 0^2$，公式對所有單位向量一致成立。）
  - **(c) 最大方向導數**：
    因 $f_x(0,0) = D_{(1,0)}f(0,0) = 0$、$f_y(0,0) = D_{(0,1)}f(0,0) = 0$，故 $\nabla f(0,0) = (0, 0)$，但 $D_{\mathbf{u}}f(0,0) = ab^2$ 不恆為 $0$，**這證明了 $f$ 在 $(0,0)$ 不可微**，絕不可用 $\nabla f(0,0)$ 求最快上升方向！
    直接利用 $a^2 + b^2 = 1$ 化為單變數極值：$g(a) = a(1 - a^2) = a - a^3$，其中 $a \in [-1, 1]$。
    令 $g'(a) = 1 - 3a^2 = 0 \implies a = \pm\frac{1}{\sqrt{3}}$：
    - 當 $a = \frac{1}{\sqrt{3}}$ 時，$b = \pm\sqrt{1 - \frac{1}{3}} = \pm\frac{\sqrt{2}}{\sqrt{3}}$，$g\!\left(\frac{1}{\sqrt{3}}\right) = \frac{1}{\sqrt{3}}\cdot\frac{2}{3} = \frac{2}{3\sqrt{3}} > 0$（最大上升率）。
    - 當 $a = -\frac{1}{\sqrt{3}}$ 時，$g$ 為 $-\frac{2}{3\sqrt{3}}$（最快下降率）；端點 $a = \pm 1$ 得 $g = 0$。
    故最快上升方向為 $\left(\frac{1}{\sqrt{3}}, \pm\frac{\sqrt{2}}{\sqrt{3}}\right)$，最大變化率為 $\frac{2}{3\sqrt{3}}$。
- **Notability 易錯警報**：(1) 僅驗證沿直線 $y=mx$ 極限為 $0$ 無法證明多變數連續性；(2) $f$ 在 $(0,0)$ 不可微，$D_{\mathbf{u}}f \neq \nabla f \cdot \mathbf{u}$；(3) $g''(a) = -6a$，小心別把最大值與最小值方向正負號寫反。

---

### 第 12 題（10 分）`[Medium]`
- **標準答案**：
  - (a) $(A, B) = (2, 3)$，位能函數 $\phi(x, y, z) = x^2 \ln z + y^3 z + C$（$C \in \mathbb{R}$）。
  - (b) $\displaystyle \frac{14}{3}$。
- **逐步推導**：
  - **(a) 保守場條件與位能函數**：
    定義域 $U = \{(x, y, z) \mid z > 0\}$ 為單連通開集且 $\mathbf{F} \in C^1(U)$，故 $\mathbf{F}$ 保守 $\iff \nabla \times \mathbf{F} = \mathbf{0}$：
    $$\nabla \times \mathbf{F} = \left(3y^2 - By^2,\; \frac{Ax}{z} - \frac{2x}{z},\; 0 - 0\right) = (0, 0, 0) \implies A = 2, \; B = 3.$$
    對 $(A, B) = (2, 3)$ 求位能函數 $\phi$：
    - $\phi_x = 2x \ln z \implies \phi = x^2 \ln z + g(y, z)$；
    - $\phi_y = g_y = 3y^2 z \implies g(y, z) = y^3 z + h(z)$；
    - $\phi_z = \frac{x^2}{z} + y^3 + h'(z) = \frac{x^2}{z} + y^3 \implies h'(z) = 0$。
    故 $\phi(x, y, z) = x^2 \ln z + y^3 z + C$。
  - **(b) 致命係數陷阱檢查**：
    仔細核對題目 (b) 之 $dy$ 係數為 **$2y^2 z$**（而非 (a) 小題保守場的 $3y^2 z$）！因 $\frac{\partial Q}{\partial z} = 2y^2 \neq 3y^2 = \frac{\partial R}{\partial y}$，**(b) 之向量場並非保守場，絕不可直接代 $\phi(2,2,1) - \phi(1,1,1)$！**
    參數化線段 $C$：$\mathbf{r}(t) = (1 + t, \, 1 + t, \, 1)$，$t \in [0, 1]$，故 $dx = dt, \, dy = dt, \, dz = 0$，且在 $z = 1$ 上 $\ln z = \ln 1 = 0$：
    $$\int_C \mathbf{G} \cdot d\mathbf{r} = \int_0^1 \left[ 2(1+t)\ln(1) \cdot 1 + 2(1+t)^2(1) \cdot 1 + 0 \right] dt = 2\int_0^1 (1 + t)^2\,dt = \left.\frac{2(1+t)^3}{3}\right|_0^1 = \frac{16 - 2}{3} = \frac{14}{3}.$$
- **Notability 易錯警報**：若沒看清 (b) 小題把係數 $B=3$ 偷改成 $2$ 而直接套 (a) 小題的 $\phi$，會算出 $\phi(2,2,1) - \phi(1,1,1) = 8 - 1 = 7$，整題 5 分全失！

