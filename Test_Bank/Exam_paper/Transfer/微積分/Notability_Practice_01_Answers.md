# 116 台聯大 A4 微積分 Notability 題庫實戰卷 #01 — 詳解與考點分析

> **來源對應**：`./Reference/Transfer/Notability_PDF_微積分/Notability_Calculus_Question_Bank.md`
> **驗算狀態**：全卷 12 題答案與關鍵步驟均已通過 SymPy 獨立驗算。

---

## 一、考點分佈與間隔複習總表

| 題號 | 題型 | 題庫編號與來源 | 對應 `Learning_Status.md` 章節 | 回馬槍 | 難度標籤 |
| :---: | :---: | :--- | :--- | :---: | :--- |
| 1 | 填充 | `NB-CALC-004`（定積分技巧 p.1） | 3. 積分與微積分基本定理 (Integrals & FTC) | 🔁 | `[Medium]` |
| 2 | 填充 | `NB-CALC-007`（定積分技巧 p.3） | 3. 積分與微積分基本定理 (Integrals & FTC) | — | `[Medium]` |
| 3 | 填充 | `NB-CALC-010`（定積分技巧 p.4） | 5. 積分技巧與瑕積分 (Techniques & Improper Integrals) | — | `[Hard]` |
| 4 | 填充 | `NB-CALC-021`（定積分技巧 p.9） | 5. 積分技巧與瑕積分 (Techniques & Improper Integrals) | 🔁 | `[Medium]` |
| 5 | 填充 | `NB-CALC-025`（暇積分 p.5） | 5. 積分技巧與瑕積分 (Techniques & Improper Integrals) | — | `[Hard]` |
| 6 | 填充 | `NB-CALC-028`（暇積分 p.7） | 5. 積分技巧與瑕積分 (Techniques & Improper Integrals) | — | `[Hard]` |
| 7 | 填充 | `NB-CALC-034`（暇積分 p.10） | 5. 積分技巧與瑕積分 (Techniques & Improper Integrals) | 🔁 | `[NTHU-CS Trap]` |
| 8 | 填充 | `NB-CALC-035`（三重積分 p.1） | 10. 多重積分與變數代換 (Multiple Integrals & Jacobian) | — | `[Hard]` |
| 9 | 填充 | `NB-CALC-038`（三重積分 p.3） | 10. 多重積分與變數代換 (Multiple Integrals & Jacobian) | — | `[NTHU-CS Trap]` |
| 10 | 填充 | `NB-CALC-046`（3D 線積分 p.7） | 11. 向量微積分 (Line/Surface Integrals, Green/Stokes/Div) | — | `[Medium]` |
| 11 | 計算/證明 | `NB-CALC-001`（微分重要定理 p.1） | 2. 導數與切線應用 (Derivatives & Tangent Lines) | — | `[Medium]` |
| 12 | 計算/證明 | `NB-CALC-044`（3D 線積分 p.4–5） | 11. 向量微積分 (Line/Surface Integrals, Green/Stokes/Div) | — | `[NTHU-CS Trap]` |

---

## 二、逐題標準解析

### 第 1 題（8 分）`[Medium]` `[🔁 間隔複習]`
- **標準答案**：$\displaystyle \frac{\pi}{2}$
- **逐步推導**：
  1. 設 $I = \int_{-\pi}^{\pi} \frac{\cos^2 x}{1 + e^x}\,dx$。
  2. 利用對稱區間變數代換 $u = -x$（$du = -dx$）：
     $$I = \int_{-\pi}^{\pi} \frac{\cos^2(-u)}{1 + e^{-u}}\,du = \int_{-\pi}^{\pi} \frac{e^u \cos^2 u}{1 + e^u}\,du.$$
  3. 兩式相加：
     $$2I = \int_{-\pi}^{\pi} \frac{1 + e^x}{1 + e^x} \cos^2 x \, dx = \int_{-\pi}^{\pi} \cos^2 x \, dx = 2\int_0^{\pi} \frac{1 + \cos(2x)}{2}\,dx = \left[x + \frac{\sin(2x)}{2}\right]_0^{\pi} = \pi.$$
  4. 故 $I = \frac{\pi}{2}$。
- **零容錯檢查點**：寫出 $2I = \pi$ 後**一定要記得除以 2**（原筆記曾在此誤將 $\pi$ 當最終答案）。

### 第 2 題（8 分）`[Medium]`
- **標準答案**：$\displaystyle \frac{\pi^2}{4}$
- **逐步推導**：
  1. 設 $I = \int_0^{\pi} \frac{x\sin x}{1 + \cos^2 x}\,dx$。
  2. 套用 King's Property（令 $x \mapsto \pi - x$）：
     $$I = \int_0^{\pi} \frac{(\pi - x)\sin(\pi - x)}{1 + \cos^2(\pi - x)}\,dx = \int_0^{\pi} \frac{(\pi - x)\sin x}{1 + \cos^2 x}\,dx = \pi\int_0^{\pi} \frac{\sin x}{1 + \cos^2 x}\,dx - I.$$
  3. 故 $2I = \pi \int_0^{\pi} \frac{\sin x}{1 + \cos^2 x}\,dx$，令 $u = \cos x$（$du = -\sin x\,dx$）：
     $$2I = \pi \int_{-1}^{1} \frac{du}{1 + u^2} = \pi \left[\tan^{-1}(1) - \tan^{-1}(-1)\right] = \pi\left(\frac{\pi}{4} - \left(-\frac{\pi}{4}\right)\right) = \frac{\pi^2}{2}.$$
  4. 因此 $I = \frac{\pi^2}{4}$。
- **常見陷阱**：代換 $u = \cos x$ 後上下限應為 $x=0 \implies u=1$、$x=\pi \implies u=-1$，切勿漏掉負號翻轉上下限。

### 第 3 題（8 分）`[Hard]`
- **標準答案**：$\ln 4$
- **逐步推導**：
  1. 觀察 $\int_0^3 x^y \, dy = \left.\frac{x^y}{\ln x}\right|_{y=0}^{y=3} = \frac{x^3 - 1}{\ln x}$（$x \in (0, 1)$）。
  2. 將原積分轉為雙重積分並交換積分次序（被積函數在 $(0,1)\times(0,3)$ 非負，滿足 Tonelli 定理）：
     $$\int_0^1 \frac{x^3 - 1}{\ln x}\,dx = \int_0^1 \int_0^3 x^y \, dy\,dx = \int_0^3 \int_0^1 x^y \, dx\,dy.$$
  3. 先對 $x$ 積分：$\int_0^1 x^y\,dx = \left.\frac{x^{y+1}}{y+1}\right|_0^1 = \frac{1}{y+1}$。
  4. 再對 $y$ 積分：$\int_0^3 \frac{1}{y+1}\,dy = \ln|y+1|\Big|_0^3 = \ln 4$。
- **零容錯檢查點**：不可對 $\frac{x^3-1}{\ln x}$ 強行分部積分；遇到 $\frac{x^a - x^b}{\ln x}$ 立即聯想轉化為 $\int_b^a x^y\,dy$ 或 Feynman 參數微分法。

### 第 4 題（8 分）`[Medium]` `[🔁 間隔複習]`
- **標準答案**：$\displaystyle \frac{2}{9}$
- **逐步推導**：
  1. 因 $x \in (-\pi, 0)$ 時 $f(x) = 0$，原積分縮減為 $\int_0^{\pi} (\pi - x)\cos(3x)\,dx$。
  2. 分部積分（設 $u = \pi - x$, $dv = \cos(3x)\,dx$）：
     $$\int_0^{\pi} (\pi - x)\cos(3x)\,dx = \left[(\pi - x)\frac{\sin(3x)}{3} - \frac{\cos(3x)}{9}\right]_0^{\pi} = \left(0 - \frac{\cos(3\pi)}{9}\right) - \left(0 - \frac{\cos 0}{9}\right) = \frac{1 - (-1)}{9} = \frac{2}{9}.$$
- **零容錯檢查點**：二次分部積分時分母為 $n^2 = 9$，不可漏寫平方（原筆記曾在此誤寫為分母 $n$）。

### 第 5 題（8 分）`[Hard]`
- **標準答案**：$a = 1,\; \text{integral} = \ln\left(\frac{2\sqrt{3}}{1+\sqrt{2}}\right)$
- **逐步推導**：
  1. 計算上界 $b > \sqrt{2}$ 之定積分：
     $$\int_{\sqrt{2}}^b \left(\frac{a}{\sqrt{x^2-1}} - \frac{x}{x^2+1}\right) dx = \left[a\ln(x + \sqrt{x^2-1}) - \frac{1}{2}\ln(x^2+1)\right]_{\sqrt{2}}^b$$
     $$= \ln\left(\frac{(b + \sqrt{b^2-1})^a}{\sqrt{b^2+1}}\right) - \ln\left(\frac{(1+\sqrt{2})^a}{\sqrt{3}}\right).$$
  2. 當 $b \to \infty$ 時，$\frac{(b+\sqrt{b^2-1})^a}{\sqrt{b^2+1}} \sim \frac{(2b)^a}{b} = 2^a b^{a-1}$。欲使極限存在且有限，必須 $a - 1 = 0 \implies a = 1$。
  3. 代入 $a = 1$ 得極限：
     $$\lim_{b\to\infty} \ln\left(\frac{b + \sqrt{b^2-1}}{\sqrt{b^2+1}}\right) + \ln\left(\frac{\sqrt{3}}{1+\sqrt{2}}\right) = \ln 2 + \ln\left(\frac{\sqrt{3}}{1+\sqrt{2}}\right) = \ln\left(\frac{2\sqrt{3}}{1+\sqrt{2}}\right).$$
- **常見陷阱**：若只看出 $a=1$ 就忽略有限端點 $\sqrt{2}$ 代入值，或把 $\lim_{b\to\infty} \frac{b+\sqrt{b^2-1}}{\sqrt{b^2+1}}$ 誤算為 $1$（正確應為 $2$），皆會失分。

### 第 6 題（8 分）`[Hard]`
- **標準答案**：$1 < a < 5$（即 $(1, 5)$）
- **逐步推導**：
  1. 本題為第三類瑕積分（同時含 $x=0^+$ 與 $x\to\infty$），拆成 $\int_0^1 + \int_1^{\infty}$：
     - **區間 $(0, 1]$**：當 $x \to 0^+$，$\tan^{-1} x \sim x$，故 $\frac{(\tan^{-1} x)^4}{x^a} \sim x^{4-a} = \frac{1}{x^{a-4}}$。由極限比較法，與 $\int_0^1 \frac{1}{x^{a-4}}\,dx$ 同斂散，故需 $a - 4 < 1 \implies a < 5$。
     - **區間 $[1, \infty)$**：於 $[1, \infty)$ 上 $\frac{\pi}{4} \le \tan^{-1} x < \frac{\pi}{2}$，故 $\frac{(\pi/4)^4}{x^a} \le \frac{(\tan^{-1}x)^4}{x^a} \le \frac{(\pi/2)^4}{x^a}$。由比較測試法，與 $\int_1^\infty \frac{1}{x^a}\,dx$ 同斂散，故需 $a > 1$。
  2. 取兩條件交集得 $1 < a < 5$。
- **常見陷阱**：不可忽略 $x=0$ 處的潛在奇點而誤答 $a > 1$；端點 $a=1$ 與 $a=5$ 皆為發散（開區間）。

### 第 7 題（8 分）`[NTHU-CS Trap]` `[🔁 間隔複習]`
- **標準答案**：$\displaystyle \frac{\pi}{4} + \frac{1}{2}\ln 2 - 1$
- **逐步推導**：
  1. 先求反導函數（對 $\tan^{-1} x$ 用分部積分）：
     $$\int \tan^{-1} x \, dx = x\tan^{-1} x - \frac{1}{2}\ln(x^2+1),$$
     故整體反導函數為 $\ln x + x\tan^{-1} x - \frac{1}{2}\ln(x^2+1) - \frac{\pi}{2}x = \frac{1}{2}\ln\left(\frac{x^2}{x^2+1}\right) + x\left(\tan^{-1} x - \frac{\pi}{2}\right)$。
  2. 取上界 $b \to \infty$：
     - $\lim_{b\to\infty} \frac{1}{2}\ln\left(\frac{b^2}{b^2+1}\right) = \frac{1}{2}\ln 1 = 0$。
     - $\lim_{b\to\infty} b\left(\tan^{-1} b - \frac{\pi}{2}\right) = \lim_{b\to\infty} \frac{\tan^{-1} b - \pi/2}{1/b} \stackrel{\text{L'H}}{=} \lim_{b\to\infty} \frac{1/(1+b^2)}{-1/b^2} = -1$。
  3. 減去 $x = 1$ 處的值：
     $$0 + (-1) - \left[\frac{1}{2}\ln\left(\frac{1}{2}\right) + 1\cdot\left(\frac{\pi}{4} - \frac{\pi}{2}\right)\right] = -1 + \frac{1}{2}\ln 2 + \frac{\pi}{4}.$$
- **常見陷阱**：若將 $\frac{1}{x}$ 與 $\tan^{-1}x - \frac{\pi}{2}$ 拆開各自積分，兩者皆發散！必須先合併成單一反導函數後再取極限。

### 第 8 題（8 分）`[Hard]`
- **標準答案**：$\displaystyle \frac{32\pi}{5}$
- **逐步推導**：
  1. 還原積分區域：$0 \le x \le 2$、$0 \le y \le \sqrt{4-x^2}$（$xy$ 平面第一象限四分之一圓盤），且 $(z-2)^2 \le 4 - x^2 - y^2 \iff x^2 + y^2 + (z-2)^2 \le 4$。
  2. 改採**以原點為球心**之標準球座標：$x = r\sin\phi\cos\theta$、$y = r\sin\phi\sin\theta$、$z = r\cos\phi$（注意此處不可寫 $z-2 = r\cos\phi$，因被積函數為 $\sqrt{x^2+y^2+z^2} = r$）。
  3. 球面 $x^2+y^2+z^2 = 4z$ 化為 $r = 4\cos\phi$；區域位於第一卦限故 $\theta \in [0, \frac{\pi}{2}]$、$\phi \in [0, \frac{\pi}{2}]$、$r \in [0, 4\cos\phi]$。
  4. 積分（$dV = r^2\sin\phi\,dr\,d\phi\,d\theta$，被積函數乘上 $dV$ 為 $r^3\sin\phi$）：
     $$\int_0^{\pi/2} \int_0^{\pi/2} \int_0^{4\cos\phi} r^3 \sin\phi \, dr\,d\phi\,d\theta = \frac{\pi}{2} \int_0^{\pi/2} \frac{(4\cos\phi)^4}{4} \sin\phi \, d\phi = 32\pi \int_0^{\pi/2} \cos^4\phi \sin\phi\,d\phi = 32\pi \left[-\frac{\cos^5\phi}{5}\right]_0^{\pi/2} = \frac{32\pi}{5}.$$
- **零容錯檢查點**：別把球座標 Jacobian $r^2\sin\phi$ 漏寫成 $r\sin\phi$。

### 第 9 題（8 分）`[NTHU-CS Trap]`
- **標準答案**：$\displaystyle \frac{2\pi}{3}$
- **逐步推導**：
  1. 單位球 $B: x^2+y^2+z^2 \le 1$ 對變數 $x$ 與 $z$ 完全對稱，設原積分為 $I = \iiint_B \frac{x^4 + 2y^4}{x^4 + 4y^4 + z^4}\,dV$。
  2. 互換 $x \leftrightarrow z$ 得：
     $$I = \iiint_B \frac{z^4 + 2y^4}{z^4 + 4y^4 + x^4}\,dV.$$
  3. 兩式相加：
     $$2I = \iiint_B \frac{x^4 + 4y^4 + z^4}{x^4 + 4y^4 + z^4}\,dV = \iiint_B 1\,dV = \text{Vol}(B) = \frac{4}{3}\pi \implies I = \frac{2\pi}{3}.$$
- **常見陷阱**：切忌硬代球座標！看到 $x^4, y^4, z^4$ 在球或立方體對稱區域上，優先檢查變數互換對稱性。

### 第 10 題（8 分）`[Medium]`
- **標準答案**：$-112\pi$
- **逐步推導**：
  1. 曲線 $C$ 為平面 $z = -3$ 上半徑為 $2$ 的圓盤邊界。從原點 $(0,0,0)$ 往下看 $z = -3$ 平面之**逆時針**方向，依右手定則，單位法向量朝向觀察者即 $\hat{\mathbf{n}} = +\hat{\mathbf{k}}$。
  2. 計算旋度 $\nabla\times\mathbf{F}$：
     $$\nabla\times\mathbf{F} = \begin{vmatrix} \hat{\mathbf{i}} & \hat{\mathbf{j}} & \hat{\mathbf{k}} \\ \partial_x & \partial_y & \partial_z \\ y & xz^3 & -zy \end{vmatrix} = (-z - 3xz^2)\hat{\mathbf{i}} - 0\hat{\mathbf{j}} + (z^3 - 1)\hat{\mathbf{k}}.$$
  3. 由 Stokes' Theorem，取水平圓盤 $D = \{(x,y,-3) \mid x^2+y^2 \le 4\}$：
     $$\oint_C \mathbf{F}\cdot d\mathbf{r} = \iint_D (\nabla\times\mathbf{F})\cdot \hat{\mathbf{k}}\,dA = \iint_D (z^3 - 1)\Big|_{z=-3}\,dA = (-27 - 1)\cdot \text{Area}(D) = -28 \cdot (4\pi) = -112\pi.$$
- **零容錯檢查點**：仔細判斷觀察者位置（原點 $(0,0,0)$ 在 $z=-3$ 上方，故看下去逆時針對應 $+\hat{\mathbf{k}}$），以及 $(-3)^3 - 1 = -28$。

### 第 11 題（10 分）`[Medium]`
- **逐步推導與給分標準**：
  1. **前題檢驗（2 分）**：因 $f$ 在 $\mathbb{R}$ 上可微，故 $f$ 在閉區間 $[0, 1]$ 連續且在開區間 $(0, 1)$ 可微，滿足 Mean Value Theorem 條件。
  2. **套用 MVT（3 分）**：存在 $c \in (0, 1)$ 使得
     $$f'(c) = \frac{f(1) - f(0)}{1 - 0} = f(1) - 2.$$
  3. **單調性估計上下界（5 分）**：因 $c \in (0, 1)$，有 $0 < c^2 < 1$；又指數函數 $e^u$ 嚴格遞增，故
     $$1 = e^0 < e^{c^2} = f'(c) < e^1 = e.$$
     代入 $f'(c) = f(1) - 2$ 得 $1 < f(1) - 2 < e$，兩側同加 $2$ 即得證 $3 < f(1) < 2 + e$。

### 第 12 題（10 分）`[NTHU-CS Trap]`
- **標準答案**：$\displaystyle -\frac{5}{\sqrt{6}} A$
- **逐步推導與給分標準**：
  1. **向量場與旋度（3 分）**：寫為 $\oint_C \mathbf{F}\cdot d\mathbf{r}$，其中 $\mathbf{F} = \langle 3y, -2z, x \rangle$，計算得
     $$\nabla\times\mathbf{F} = \begin{vmatrix} \hat{\mathbf{i}} & \hat{\mathbf{j}} & \hat{\mathbf{k}} \\ \partial_x & \partial_y & \partial_z \\ 3y & -2z & x \end{vmatrix} = (0 - (-2))\hat{\mathbf{i}} - (1 - 0)\hat{\mathbf{j}} + (0 - 3)\hat{\mathbf{k}} = \langle 2, -1, -3 \rangle.$$
  2. **平面單位法向量（3 分）**：令 $\phi(x,y,z) = x + y + 2z = 2$，因從上方看為逆時針，$z$ 分量須為正：
     $$\hat{\mathbf{n}} = \frac{\nabla\phi}{\|\nabla\phi\|} = \frac{\langle 1, 1, 2 \rangle}{\sqrt{1^2 + 1^2 + 2^2}} = \frac{1}{\sqrt{6}}\langle 1, 1, 2 \rangle.$$
  3. **套用 Stokes' Theorem（4 分）**：設 $S$ 為平面上由 $C$ 所圍區域（面積為 $A$）：
     $$\oint_C \mathbf{F}\cdot d\mathbf{r} = \iint_S (\nabla\times\mathbf{F})\cdot \hat{\mathbf{n}}\,dS = \iint_S \frac{2(1) + (-1)(1) + (-3)(2)}{\sqrt{6}}\,dS = -\frac{5}{\sqrt{6}} \iint_S dS = -\frac{5}{\sqrt{6}} A.$$
     因結果僅含 $A$ 與常數 $-\frac{5}{\sqrt{6}}$，故積分值僅取決於面積 $A$，與 $C$ 的形狀與位置無關。
- **零容錯檢查點**：$\|(1,1,2)\| = \sqrt{6}$，切勿心算筆誤為 $\sqrt{1+4+4}=3$（原筆記曾因此錯寫為 $-2A$）。

---

## 三、配分與自我診斷標準
- **92–100 分（且標記「靠猜／忘記公式」$\le 1$ 題）**：可將相關 🔴 章節半衰期延至 `10–14` 天。
- **80–91 分**：檢查失分是「計算粗心（$2I$ 漏除 2、$\sqrt{6}$ 寫成 3）」還是「技巧遺忘（Tonelli 反序、L'Hôpital 合併極限）」，並於 `Learning_Status.md` 紀錄。
- **$< 80$ 分**：維持 🔴 高危狀態，建議立即針對失分章節啟動 `/question-sweeper`。

