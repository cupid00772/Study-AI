# 116 台聯大 A4 微積分 Notability 題庫實戰卷 #01 (🔴 六大高危章節)

## 測驗說明區
- **科目**：微積分（清大資工 A4 加權 $\times 2$）
- **測驗時間**：80 分鐘
- **總分**：100 分｜**116 目標分數**：92+ 分
- **出題模式**：`targeted`（全題源精選自 Google Drive Notability 題庫 Batch 1，聚焦 `Learning_Status.md` 標記 🔴 之高危章節，含 3 題間隔複習回馬槍）
- **雙階段無提示作答規範**：
  1. 作答期間**嚴禁查閱公式表、筆記或詳解**；所有題幹均已移除提示。
  2. 交卷前請於每題旁標註信心狀態（`會寫` / `靠猜` / `忘記公式`），建議直接於 **Task Commander「刷題戰情室」** 計時開寫！
- **115 實考零容錯檢核清單**：
  - 填充題零部分給分：檢查 $2I$ 是否忘記除以 $2$、法向量長度是否開根號、$\tan$／瑕積分奇點是否在區間內。
  - 看到證明與設式題：先確認 MVT 連續/可微前提、Stokes 定理右手定則與方向（從何處看過去）。

---

## 甲、填充題（共 10 題，每題 8 分，共 80 分）
> 零容錯計分：請填寫最終精簡答案，務必二次檢查係數、正負號、開根號與收斂端點。

### 第 1 題（8 分） `[🔁 間隔複習回馬槍]`

Evaluate the definite integral:
$$\int_{-\pi}^{\pi} \frac{\cos^2 x}{1 + e^x} \, dx.$$

> **信心標記**：`[ ] 會寫`　`[ ] 靠猜`　`[ ] 忘記公式/定義`

---

### 第 2 題（8 分）

Evaluate the definite integral:
$$\int_0^{\pi} \frac{x \sin x}{1 + \cos^2 x} \, dx.$$

> **信心標記**：`[ ] 會寫`　`[ ] 靠猜`　`[ ] 忘記公式/定義`

---

### 第 3 題（8 分）

Evaluate the definite integral:
$$\int_0^1 \frac{x^3 - 1}{\ln x} \, dx.$$

> **信心標記**：`[ ] 會寫`　`[ ] 靠猜`　`[ ] 忘記公式/定義`

---

### 第 4 題（8 分） `[🔁 間隔複習回馬槍]`

Let
$$f(x) = \begin{cases} 0, & -\pi < x < 0, \\ \pi - x, & 0 \le x < \pi. \end{cases}$$
Find the exact value of $\displaystyle \int_{-\pi}^{\pi} f(x)\cos(3x)\,dx$.

> **信心標記**：`[ ] 會寫`　`[ ] 靠猜`　`[ ] 忘記公式/定義`

---

### 第 5 題（8 分）

Suppose the improper integral
$$\int_{\sqrt{2}}^{\infty} \left(\frac{a}{\sqrt{x^2 - 1}} - \frac{x}{x^2 + 1}\right) dx$$
converges. Find the exact value of the constant $a$ and the value of this integral. (Write your answer as `a = ..., integral = ...`.)

> **信心標記**：`[ ] 會寫`　`[ ] 靠猜`　`[ ] 忘記公式/定義`

---

### 第 6 題（8 分）

Find all real values of $a$ for which the improper integral
$$\int_0^{\infty} \frac{(\tan^{-1} x)^4}{x^a} \, dx$$
converges.

> **信心標記**：`[ ] 會寫`　`[ ] 靠猜`　`[ ] 忘記公式/定義`

---

### 第 7 題（8 分） `[🔁 間隔複習回馬槍]`

Evaluate the improper integral:
$$\int_1^{\infty} \left(\frac{1}{x} + \tan^{-1} x - \frac{\pi}{2}\right) dx.$$

> **信心標記**：`[ ] 會寫`　`[ ] 靠猜`　`[ ] 忘記公式/定義`

---

### 第 8 題（8 分）

Evaluate the iterated triple integral:
$$\int_0^2 \int_0^{\sqrt{4-x^2}} \int_{2-\sqrt{4-x^2-y^2}}^{2+\sqrt{4-x^2-y^2}} \sqrt{x^2+y^2+z^2} \, dz\,dy\,dx.$$

> **信心標記**：`[ ] 會寫`　`[ ] 靠猜`　`[ ] 忘記公式/定義`

---

### 第 9 題（8 分）

Let $B = \{(x, y, z) \in \mathbb{R}^3 \mid x^2 + y^2 + z^2 \le 1\}$. Evaluate the triple integral:
$$\iiint_B \frac{x^4 + 2y^4}{x^4 + 4y^4 + z^4} \, dV.$$

> **信心標記**：`[ ] 會寫`　`[ ] 靠猜`　`[ ] 忘記公式/定義`

---

### 第 10 題（8 分）

Evaluate the line integral $\displaystyle \oint_C \mathbf{F} \cdot d\mathbf{r}$, where
$$\mathbf{F}(x, y, z) = y\hat{\mathbf{i}} + xz^3\hat{\mathbf{j}} - zy\hat{\mathbf{k}},$$
and $C = \{(x, y, z) \in \mathbb{R}^3 \mid x^2 + y^2 = 4,\; z = -3\}$ is oriented **counterclockwise when viewed from the origin $(0,0,0)$**.

> **信心標記**：`[ ] 會寫`　`[ ] 靠猜`　`[ ] 忘記公式/定義`

---

## 乙、計算／證明題（共 2 題，每題 10 分，共 20 分）
> 請寫出完整前提檢驗、定理套用與推導步驟，交卷後對照標準詳解進行步驟自評。

### 第 11 題（10 分）

Let $f$ be a differentiable function on $\mathbb{R}$ such that $f'(x) = e^{x^2}$ and $f(0) = 2$. Use the **Mean Value Theorem** to show that
$$3 < f(1) < 2 + e.$$

> **信心標記**：`[ ] 會寫`　`[ ] 靠猜`　`[ ] 忘記公式/定義`

---

### 第 12 題（10 分）

Let $C$ be a simple closed smooth curve lying in the plane $x + y + 2z = 2$, oriented **counterclockwise when viewed from above**. Use **Stokes' Theorem** to show that
$$\oint_C 3y\,dx - 2z\,dy + x\,dz$$
depends only on the area $A$ of the planar region enclosed by $C$, and find its exact value in terms of $A$.

> **信心標記**：`[ ] 會寫`　`[ ] 靠猜`　`[ ] 忘記公式/定義`

