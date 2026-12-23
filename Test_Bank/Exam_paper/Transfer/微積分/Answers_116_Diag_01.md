# 116 台聯大 A4 微積分喚醒診斷卷 #01 (清大資工 90+ Tier) — 詳解與考點分析

## 考點分佈與間隔複習總表

| 題號 | 章節 | 核心考點 | 難度 | 回馬槍 | 配分 | 標準答案 |
| :-: | :--- | :--- | :-: | :-: | :-: | :--- |
| Q1 | 2. 導數與切線應用 (Derivatives & Tangent Lines) | 雙拋物線公切線聯立求解（115 甲1 回馬槍） | [Hard] | 🔁 是 | 8 | $y = 4x - 4$ and $y = -2x - 1$ |
| Q2 | 3. 積分與微積分基本定理 (Integrals & FTC) | 變上限 FTC 連鎖律與定義域限制（115 甲5 回馬槍） | [Medium] | 🔁 是 | 8 | $\frac{27}{20}$ |
| Q3 | 1. 極限與連續 (Limits & Continuity) | 高次根號極限與二項式近似 | [Medium] | 🔁 是 | 8 | $2$ |
| Q4 | 4. 積分的應用 (弧長/旋轉體/曲面/質心) | 旋轉曲面面積公式喚醒（116 高機率反彈） | [Medium] | — | 8 | $8\pi$ |
| Q5 | 5. 積分技巧與瑕積分 (Techniques & Improper Integrals) | 無窮區間瑕積分與部分分式（114 乙2 變形） | [Hard] | — | 8 | $\frac{1}{2}\ln 2$ |
| Q6 | 6. 數列與無窮級數 (Sequences & Series) | 冪級數收斂區間與端點檢驗 | [Hard] | 🔁 是 | 8 | $[e^{-3}, e^3)$ |
| Q7 | 7. 參數方程式與極座標 (Parametric & Polar) | 極座標玫瑰線單瓣面積與上下限對稱性 | [Medium] | — | 8 | $\frac{\pi}{3}$ |
| Q8 | 8. 偏導數與方向導數 (Partial & Directional Derivatives) | 方向導數與單位向量標準化 | [Medium] | — | 8 | $-8$ |
| Q9 | 10. 多重積分與變數代換 (Multiple Integrals & Jacobian) | 交換二重積分次序 | [Medium] | — | 8 | $\frac{e - 1}{3}$ |
| Q10 | 11. 向量微積分 (Line/Surface Integrals, Green/Stokes/Div) | Green's Theorem 平面封閉三角形線積分（114 甲10 變形） | [Hard] | — | 8 | $\frac{16}{3}$ |
| Q11 | 10. 多重積分與變數代換 (Multiple Integrals & Jacobian) | 線性變數代換 Jacobian 與邊界抄寫檢核（115 乙I 回馬槍） | [Hard] | 🔁 是 | 10 | $\frac{e^4 - e^2 - 2}{4}$ |
| Q12 | 9. 多變數極值與 Lagrange (Multivariable Extrema) | 有界閉半圓盤絕對極值（115 乙II 同型壓測） | [Hard] | — | 10 | Absolute maximum $= 1$, Absolute minimum $= -\frac{1}{2}$ |

---

## 逐題詳解與防呆口訣

### Q1. 雙拋物線公切線聯立求解（115 甲1 回馬槍） `[Hard]`（8 分）
- **標準答案**：$y = 4x - 4$ and $y = -2x - 1$
- **所屬章節**：2. 導數與切線應用 (Derivatives & Tangent Lines)

**解題步驟與剖析：**

1. 設切於 $f(x)$ 的切點為 $(a, a^2)$，切線斜率 $m = 2a$，切線方程式為 $y = 2ax - a^2$。
2. 設切於 $g(x)$ 的切點為 $(b, -b^2+2b-5)$，切線斜率 $m = -2b + 2$，切線方程式為 $y = (-2b+2)x + b^2 - 5$。
3. 比較兩切線之斜率與截距：
   - 斜率相等：$2a = -2b + 2 \implies b = 1 - a$
   - 截距相等：$-a^2 = b^2 - 5 = (1-a)^2 - 5 \implies 2a^2 - 2a - 4 = 0 \implies (a-2)(a+1) = 0$
4. 得兩解 $a = 2$（$y = 4x - 4$）與 $a = -1$（$y = -2x - 1$）。

- 📌 **核心公式／定義**：拋物線切線：$y - f(a) = f'(a)(x-a)$；公切線需「斜率相等且 $y$ 截距相等」。
- ⚠️ **易錯陷阱**：115 甲1 同型失分！切點 $a, b$ 必為不同變數（不可誤設同一 $x$），且看到 **all lines** 務必檢查二次方程式的兩個根。
- ⚡ **一句話速記口訣**：公切線設雙切點 a 與 b，斜率截距列聯立，二次方程式兩解缺一不可。

---

### Q2. 變上限 FTC 連鎖律與定義域限制（115 甲5 回馬槍） `[Medium]`（8 分）
- **標準答案**：$\frac{27}{20}$
- **所屬章節**：3. 積分與微積分基本定理 (Integrals & FTC)

**解題步驟與剖析：**

1. 等式兩邊對 $x$ 微分（使用微積分基本定理與連鎖律）：
   $$\frac{1}{1+x^2} = \frac{f(x^2)}{(x^2)^2} \cdot 2x = \frac{2 f(x^2)}{x^3}$$
2. 整理得 $f(x^2) = \frac{x^3}{2(1+x^2)}$。
3. 欲求 $f(9)$，因題幹明確限定 $x > 0$，取 $x^2 = 9 \implies x = 3$（不可取 $-3$）。
4. 代入得 $f(9) = \frac{3^3}{2(1+3^2)} = \frac{27}{20}$。

- 📌 **核心公式／定義**：$\frac{d}{dx} \int_a^{g(x)} h(t)\,dt = h(g(x)) \cdot g'(x)$。
- ⚠️ **易錯陷阱**：115 甲5 曾因忽略 $x>0$ 而多寫 $\pm$ 號！看到定義域條件時，開根號只能取正值。
- ⚡ **一句話速記口訣**：FTC 微分莫忘乘上界導數；看到 x>0 絕對不寫正負號。

---

### Q3. 高次根號極限與二項式近似 `[Medium]`（8 分）
- **標準答案**：$2$
- **所屬章節**：1. 極限與連續 (Limits & Continuity)

**解題步驟與剖析：**

1. 提出最高次項 $x$：
   $$(x^4 + 8x^3 - 3x + 1)^{1/4} = x \left(1 + \frac{8}{x} - \frac{3}{x^3} + \frac{1}{x^4}\right)^{1/4}$$
2. 利用二項式展開 $(1 + u)^\alpha = 1 + \alpha u + O(u^2)$（或令 $t = 1/x$ 用 L'Hôpital）：
   $$x \left(1 + \frac{1}{4} \cdot \frac{8}{x} + O\left(\frac{1}{x^2}\right)\right) - x = 2 + O\left(\frac{1}{x}\right) \to 2.$$

- 📌 **核心公式／定義**：$\lim_{x \to \infty} \left((x^n + a x^{n-1} + \dots)^{1/n} - x\right) = \frac{a}{n}$。
- ⚠️ **易錯陷阱**：直接套公式很快，但若遇到 $x \to -\infty$ 且 $n$ 為偶數時需注意 $|x| = -x$ 的符號陷阱。
- ⚡ **一句話速記口訣**：無窮大高次根號相減：次高項係數除以次方數 (a/n)。

---

### Q4. 旋轉曲面面積公式喚醒（116 高機率反彈） `[Medium]`（8 分）
- **標準答案**：$8\pi$
- **所屬章節**：4. 積分的應用 (弧長/旋轉體/曲面/質心)

**解題步驟與剖析：**

1. 先求導數：$y' = \frac{-x}{\sqrt{4 - x^2}}$。
2. 弧長微元素：$ds = \sqrt{1 + (y')^2}\,dx = \sqrt{1 + \frac{x^2}{4 - x^2}}\,dx = \frac{2}{\sqrt{4 - x^2}}\,dx$。
3. 代入繞 $x$ 軸旋轉曲面面積公式：
   $$S = \int_{-1}^{1} 2\pi y \, ds = \int_{-1}^{1} 2\pi \sqrt{4 - x^2} \cdot \frac{2}{\sqrt{4 - x^2}} \, dx = \int_{-1}^{1} 4\pi \, dx = 8\pi.$$

- 📌 **核心公式／定義**：繞 $x$ 軸旋轉曲面面積：$S = \int_a^b 2\pi y \sqrt{1 + (y')^2}\,dx$。
- ⚠️ **易錯陷阱**：切勿與旋轉體積 $\int \pi y^2 dx$ 搞混，也不可漏掉根號內的 $1 + (y')^2$。
- ⚡ **一句話速記口訣**：旋轉曲面是 2πy 乘上弧長 ds，不是 πy²！

---

### Q5. 無窮區間瑕積分與部分分式（114 乙2 變形） `[Hard]`（8 分）
- **標準答案**：$\frac{1}{2}\ln 2$
- **所屬章節**：5. 積分技巧與瑕積分 (Techniques & Improper Integrals)

**解題步驟與剖析：**

1. 部分分式分解：$\frac{1}{x(1+x^2)} = \frac{1}{x} - \frac{x}{1+x^2}$。
2. 取極限改寫為定積分：
   $$\lim_{R \to \infty} \left[ \ln x - \frac{1}{2}\ln(1+x^2) \right]_1^R = \lim_{R \to \infty} \left[ \frac{1}{2}\ln\left(\frac{x^2}{1+x^2}\right) \right]_1^R$$
3. 上限 $R \to \infty$ 時 $\frac{R^2}{1+R^2} \to 1 \implies \ln 1 = 0$；下限 $x = 1$ 得 $\frac{1}{2}\ln\left(\frac{1}{2}\right) = -\frac{1}{2}\ln 2$。
4. 相減得 $0 - \left(-\frac{1}{2}\ln 2\right) = \frac{1}{2}\ln 2$。

- 📌 **核心公式／定義**：瑕積分 $\int_1^\infty f(x)\,dx = \lim_{R\to\infty}\int_1^R f(x)\,dx$；對數極限須先合併成單一 $\ln$ 再取 $R\to\infty$。
- ⚠️ **易錯陷阱**：若未合併對數直接代入 $R\to\infty$，會出現 $\infty - \infty$ 誤判發散！
- ⚡ **一句話速記口訣**：瑕積分遇到 ln 相減先合併成商，再送 R 到無窮大。

---

### Q6. 冪級數收斂區間與端點檢驗 `[Hard]`（8 分）
- **標準答案**：$[e^{-3}, e^3)$
- **所屬章節**：6. 數列與無窮級數 (Sequences & Series)

**解題步驟與剖析：**

1. 使用比值審斂法 (Ratio Test)：
   $$L = \lim_{n\to\infty} \left|\frac{a_{n+1}}{a_n}\right| = \left|\frac{\ln x}{3}\right| < 1 \implies -3 < \ln x < 3 \implies e^{-3} < x < e^3.$$
2. 端點檢驗（必做！）：
   - $x = e^3$ 時 $\ln x = 3$，原級數化為調和級數 $\sum_{n=1}^\infty \frac{1}{n}$，**發散**。
   - $x = e^{-3}$ 時 $\ln x = -3$，原級數化為交錯調和級數 $\sum_{n=1}^\infty \frac{(-1)^n}{n}$，由 AST **條件收斂**。
3. 綜合得收斂區間為 $[e^{-3}, e^3)$。

- 📌 **核心公式／定義**：Ratio Test：$L < 1$ 絕對收斂，$L = 1$ 必須逐一代入端點檢驗。
- ⚠️ **易錯陷阱**：忘記檢查兩個端點或將開閉括號寫反；注意 $x > 0$ 為 $\ln x$ 隱含定義域。
- ⚡ **一句話速記口訣**：求收斂區間必測兩端點：正調發散開括號、交錯調和收斂閉括號。

---

### Q7. 極座標玫瑰線單瓣面積與上下限對稱性 `[Medium]`（8 分）
- **標準答案**：$\frac{\pi}{3}$
- **所屬章節**：7. 參數方程式與極座標 (Parametric & Polar)

**解題步驟與剖析：**

1. 找單一花瓣之切線角度（令 $r = 0$）：$\cos(3\theta) = 0 \implies 3\theta = \pm \frac{\pi}{2} \implies \theta = \pm \frac{\pi}{6}$。
2. 套用極座標面積公式 $A = \frac{1}{2}\int_{\alpha}^{\beta} r^2\,d\theta$：
   $$A = \frac{1}{2}\int_{-\pi/6}^{\pi/6} 4\cos^2(3\theta)\,d\theta = 2\int_{-\pi/6}^{\pi/6} \frac{1 + \cos(6\theta)}{2}\,d\theta = \left[\theta + \frac{\sin 6\theta}{6}\right]_{-\pi/6}^{\pi/6} = \frac{\pi}{3}.$$

- 📌 **核心公式／定義**：極座標面積 $A = \frac{1}{2}\int_\alpha^\beta r^2\,d\theta$；$r = a\cos(n\theta)$ 奇數 $n$ 有 $n$ 瓣、偶數 $n$ 有 $2n$ 瓣。
- ⚠️ **易錯陷阱**：舊盲點重測！不可將單瓣上下限誤寫為 $[-\pi/2, \pi/2]$，必須解 $r=0$ 精準定位角度。
- ⚡ **一句話速記口訣**：極座標求面積先解 r=0 找邊界角，偶次 cos² 用降次公式。

---

### Q8. 方向導數與單位向量標準化 `[Medium]`（8 分）
- **標準答案**：$-8$
- **所屬章節**：8. 偏導數與方向導數 (Partial & Directional Derivatives)

**解題步驟與剖析：**

1. 求梯度向量：$\nabla f(x, y) = \langle 2xy, x^2 + 3y^2 \rangle$。
2. 代入點 $P(1, 2)$：$\nabla f(1, 2) = \langle 4, 13 \rangle$。
3. **關鍵步驟**：將方向向量標準化為單位向量：$\hat{\mathbf{u}} = \frac{\mathbf{v}}{\|\mathbf{v}\|} = \left\langle \frac{3}{5}, -\frac{4}{5} \right\rangle$。
4. 內積得 $D_{\hat{\mathbf{u}}} f(1,2) = 4\left(\frac{3}{5}\right) + 13\left(-\frac{4}{5}\right) = \frac{12 - 52}{5} = -8$。

- 📌 **核心公式／定義**：$D_{\hat{\mathbf{u}}} f(P) = \nabla f(P) \cdot \frac{\mathbf{v}}{\|\mathbf{v}\|}$。
- ⚠️ **易錯陷阱**：最常見失誤為直接將 $\nabla f$ 與 $\mathbf{v}$ 內積得到 $-40$ 而忘記除以長度 $5$。
- ⚡ **一句話速記口訣**：方向導數梯度點乘單位向量，永遠先除以向量長度！

---

### Q9. 交換二重積分次序 `[Medium]`（8 分）
- **標準答案**：$\frac{e - 1}{3}$
- **所屬章節**：10. 多重積分與變數代換 (Multiple Integrals & Jacobian)

**解題步驟與剖析：**

1. 原區域為 $0 \le x \le 1$ 且 $\sqrt{x} \le y \le 1$。
2. 畫圖改寫為 $y$-simple 區域：$0 \le y \le 1$ 且 $0 \le x \le y^2$。
3. 交換次序積分：
   $$\int_0^1 \int_0^{y^2} e^{y^3} \, dx \, dy = \int_0^1 y^2 e^{y^3} \, dy = \left[\frac{1}{3} e^{y^3}\right]_0^1 = \frac{e - 1}{3}.$$

- 📌 **核心公式／定義**：遇到 $e^{y^3}$、$\sin(y^2)$ 等無初等反導函數之積分，必畫圖交換積分次序。
- ⚠️ **易錯陷阱**：換序時將 $x \le y^2$ 誤寫為 $y^2 \le x \le 1$（畫圖描出拋物線 $x = y^2$ 即可避開）。
- ⚡ **一句話速記口訣**：被積函數積不出來就換序，先畫區域圖確認左右上下邊界。

---

### Q10. Green's Theorem 平面封閉三角形線積分（114 甲10 變形） `[Hard]`（8 分）
- **標準答案**：$\frac{16}{3}$
- **所屬章節**：11. 向量微積分 (Line/Surface Integrals, Green/Stokes/Div)

**解題步驟與剖析：**

1. 令 $P = e^{x^2} - y^2$，$Q = x^2 + \cos(y^3)$，因 $C$ 為逆時針封閉曲線，套用 Green's Theorem：
   $$\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} = 2x - (-2y) = 2(x + y)$$
2. 三角形區域 $D$ 為 $0 \le x \le 2, \; 0 \le y \le 2 - x$：
   $$\iint_D 2(x+y)\,dA = \int_0^2 \int_0^{2-x} 2(x+y)\,dy\,dx = \int_0^2 \left[2xy + y^2\right]_0^{2-x} dx$$
   $$= \int_0^2 \left(2x(2-x) + (2-x)^2\right) dx = \int_0^2 (4 - x^2)\,dx = \left[4x - \frac{x^3}{3}\right]_0^2 = \frac{16}{3}.$$

- 📌 **核心公式／定義**：Green's Theorem：$\oint_C (P\,dx + Q\,dy) = \iint_D \left(\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y}\right) dA$（逆時針為正）。
- ⚠️ **易錯陷阱**：若題目給「順時針」方向，結果必加負號；另小心 $-\frac{\partial P}{\partial y} = -(-2y) = +2y$ 的雙重負號。
- ⚡ **一句話速記口訣**：Green 定理：Q 對 x 偏微減 P 對 y 偏微，逆時針正、順時針負。

---

### Q11. 線性變數代換 Jacobian 與邊界抄寫檢核（115 乙I 回馬槍） `[Hard]`（10 分）
- **標準答案**：$\frac{e^4 - e^2 - 2}{4}$
- **所屬章節**：10. 多重積分與變數代換 (Multiple Integrals & Jacobian)

**解題步驟與剖析：**

1. 變數代換：令 $u = x + y$，$v = x - y$，則 $x^2 - y^2 = uv$。
2. 核對四條邊界常數：$1 \le u \le 2$，$0 \le v \le 2$。
3. 計算 Jacobian：
   $$\left|\frac{\partial(u,v)}{\partial(x,y)}\right| = \left|\det\begin{pmatrix}1 & 1 \\ 1 & -1\end{pmatrix}\right| = |-2| = 2 \implies dA = \frac{1}{2}\,dv\,du.$$
4. 代入積分：
   $$I = \frac{1}{2}\int_1^2 \int_0^2 u e^{uv}\,dv\,du = \frac{1}{2}\int_1^2 \left[e^{uv}\right]_0^2 du = \frac{1}{2}\int_1^2 (e^{2u} - 1)\,du$$
   $$= \frac{1}{2}\left[\frac{1}{2}e^{2u} - u\right]_1^2 = \frac{1}{2}\left(\frac{1}{2}e^4 - 2 - \frac{1}{2}e^2 + 1\right) = \frac{e^4 - e^2 - 2}{4}.$$

- 📌 **核心公式／定義**：$\iint_R f(x,y)\,dA = \iint_S f(x(u,v), y(u,v)) \left|\frac{\partial(x,y)}{\partial(u,v)}\right| du\,dv$。
- ⚠️ **易錯陷阱**：115 乙I 曾將 $v \in [0,1]$ 誤抄為 $[-1,0]$！列出 $u, v$ 上下限後務必回頭核對題目四條方程式兩次。
- ⚡ **一句話速記口訣**：線性代換 Jacobian 取倒數，動筆積分前先核對四條邊界上下限兩次！

---

### Q12. 有界閉半圓盤絕對極值（115 乙II 同型壓測） `[Hard]`（10 分）
- **標準答案**：Absolute maximum $= 1$, Absolute minimum $= -\frac{1}{2}$
- **所屬章節**：9. 多變數極值與 Lagrange (Multivariable Extrema)

**解題步驟與剖析：**

1. **內部臨界點**：令 $f_x = 2x = 0$，$f_y = 4y - 2 = 0 \implies (0, \frac{1}{2})$，確認 $0^2 + (\frac{1}{2})^2 < 1$ 且 $y > 0$ 在 $D$ 內部。代入得 $f(0, \frac{1}{2}) = 0 + \frac{1}{2} - 1 = -\frac{1}{2}$。
2. **邊界一（底部線段 $y = 0, \; -1 \le x \le 1$）**：
   $f(x, 0) = x^2$，最大值為 $1$（於 $(\pm 1, 0)$），最小值為 $0$（於 $(0, 0)$）。
3. **邊界二（上半圓弧 $x^2 = 1 - y^2, \; 0 \le y \le 1$）**：
   $g(y) = (1 - y^2) + 2y^2 - 2y = y^2 - 2y + 1 = (y - 1)^2$。於 $0 \le y \le 1$ 上，最大值為 $1$（於 $y=0$ 即 $(\pm 1, 0)$），最小值為 $0$（於 $y=1$ 即 $(0, 1)$）。
4. **綜合所有候選點比較**：絕對最大值為 $1$，絕對最小值為 $-\frac{1}{2}$。

- 📌 **核心公式／定義**：有界閉區域極值三步法：內部臨界點 $\to$ 各段邊界單變數極值 $\to$ 邊界交點全數比大小。
- ⚠️ **易錯陷阱**：切勿忘記先找內部臨界點，且代入圓弧邊界時必須確認 $y \in [0, 1]$ 範圍。
- ⚡ **一句話速記口訣**：閉區域極值三部曲：內點、邊界、角點全列出再比大小。

---

## 配分與清大資工實力落點建議
- **滿分**：100 分｜**清大資工正取目標線**：$\ge 92$ 分
- **檢討規則**：凡屬「答錯」、「靠猜答對」或「忘記公式」，一律在 Task Commander「刷題戰情室」點擊同步寫回 `Learning_Status.md` 與 `Active_Recall_Flashcards.md`。
