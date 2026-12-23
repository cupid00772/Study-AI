# 國立中央大學 115-1 統計學期末全真擴充模擬考卷 #01 — 完整詳解與評分標準

> 📚 **關聯課程**：國立中央大學 (NCU) 統計學（`MT2041E`，黃子菱 教授）  
> 📝 **對應試卷**：[Mock_Exam_Final_01.md](./Mock_Exam_Final_01.md)  
> 📄 **對標來源**：[期末作業詳解](./Final_Assignment_Solution.md) ＋ 期末範圍講義 PPT（`Chapter 5.pdf`、`Chapter 6.pdf`、`Chapter 7.pdf`）  
> 🧮 **驗算認證**：全卷 20 題（含 Part I 單選 5 題、Part II 綜合大題 15 題共 40 小題）均經 Python 獨立雙重驗算（同時列出標準 Z 表 4 位小數答案與精確解析值）。

---

## 🗺️ 考點分佈、期末作業對照與 PPT 擴充總表 (Blueprint & Spaced-Recall Matrix)

本卷嚴格保留期末作業 16 大題的所有核心題型，並針對講義 PPT 中**「作業未涵蓋、但期末考極高機率加考」**的 12 項延伸考點進行實戰擴充，同時混編 **25%（5/20 題）間隔複習回馬槍（`🔄 Spaced Recall`）**：

| 題號 | 配分 | 難度 | 回馬槍 | 對應章節 (`Learning_Status.md`) | PPT 頁碼 | 對標期末作業 & **🔥 本卷比作業多出的 PPT 擴充考點** |
| :---: | :---: | :---: | :---: | :--- | :---: | :--- |
| **Q1** | 3 | `[Medium]` | 🔄 | Ch6.1–6.2 連續機率密度與均勻分配 (Uniform) | Ch5 P.7, 20; Ch6 P.4, 14 | **🔥 PPT 觀念擴充**：無窮可數離散變數、PDF $f(x)>1$ 合法性、單點零機率 $P(x=c)=0$ |
| **Q2** | 3 | `[Medium]` | — | Ch6.5–6.6 指數分配與卜瓦松對偶關係 (Exponential & Duality) | Ch5 P.62, 68; Ch6 P.36 | **🔥 PPT 觀念擴充**：卜瓦松 $\mu=\sigma^2$ vs. 指數 $\mu=\sigma$ 且**偏度恆為 2**、超幾何非獨立性 |
| **Q3** | 3 | `[Medium]` | 🔄 | Ch6.3–6.4 常態分配、經驗法則與逆向臨界值 (Normal) | Ch6 P.19, 21–22 | **🔥 PPT P.21–22 專題**：不查表用**經驗法則 (Empirical Rule)** 算非對稱區間＋$\sigma$ 縮小使曲線變窄高 |
| **Q4** | 3 | `[Medium]` | — | Ch7.1–7.2 抽樣方法、點估計與母體一致性 (Sampling & Point Estimation) | Ch7 P.8–20 | **🔥 PPT P.12–20 觀念**：無限母體隨機抽樣兩條件、Estimator vs. Estimate、Target vs. Sampled 母體一致性 |
| **Q5** | 3 | `[Hard]` | — | Ch7.3–7.5 樣本平均數 x̄ 抽樣分配、FPC 與 CLT | Ch7 P.28–30, 39–47 | **🔥 PPT P.28–43 觀念**：三種標準差（$\sigma, s, \sigma_{\bar{x}}$）、極偏母體 CLT $n\ge 50$、樣本放大 4 倍標準誤減半 |
| **Q6** | 6 | `[Medium]` | 🔄 | Ch5.1–5.3 隨機變數、離散機率分配與期望變異 | Ch5 P.11–24 | 對標作業 Q1+Q2（公理驗證、經驗期望變異、條件期望 $E(y)$）＋**🔥 線性轉換 $\text{Var}(12x+5)=12^2\text{Var}(x)$** |
| **Q7** | 6 | `[Hard]` | 🔄 | Ch5.4 二元機率分配、共變異數與投資組合 | Ch5 P.29–36 | 對標作業 Q3（風險比較與 $\rho_{xy}$）＋**🔥 投資組合期望報酬 $E(R_p)$、變異數 $\sigma_p^2$ 與風險分散量化驗證** |
| **Q8** | 6 | `[Medium]` | — | Ch5.5 二項機率分配 (Binomial) | Ch5 P.38–53 | 對標作業 Q4（僅考 $np, np(1-p)$）＋**🔥 二項實驗 4 大性質默寫、PMF 精確機率 $f(2)$ 與餘事件 $P(x\ge 2)$** |
| **Q9** | 5 | `[Medium]` | — | Ch5.6 卜瓦松機率分配 (Poisson) | Ch5 P.56–62 | 對標作業 Q5＋**🔥 Mercy Hospital 跨時間區間尺度縮放（每小時 16 輛 $\to$ 15 分鐘與 45 分鐘）及 $\text{Var}(x)=\mu$** |
| **Q10** | 6 | `[Hard]` | — | Ch5.7 超幾何機率分配與二項逼近 (Hypergeometric) | Ch5 P.63–70 | 對標作業 Q6（僅考組合機率）＋**🔥 超幾何期望值、含 FPC 變異數公式與二項逼近 $n/N\le 0.05$ 檢驗** |
| **Q11** | 5 | `[Medium]` | — | Ch6.1–6.2 連續機率密度與均勻分配 (Uniform) | Ch6 P.6–14 | 對標作業 Q7（表定時間延誤陷阱）＋**🔥 單點機率 $P(x=100)=0$ 與均勻變異數 $\text{Var}(x)=(b-a)^2/12$** |
| **Q12** | 6 | `[Hard]` | — | Ch6.3–6.4 常態分配、經驗法則與逆向臨界值 (Normal) | Ch6 P.25–34 | 對標作業 Q8（中位數＝平均數、雙負 $z$ 區間）＋**🔥 Pep Zone 缺貨率與再訂購點無條件進位（Round Up）** |
| **Q13** | 5 | `[Medium]` | — | Ch6.3–6.4 常態分配、經驗法則與逆向臨界值 (Normal) | Ch6 P.23–34 | 對標作業 Q9（雙群體成績百分比與極端 $z \approx 0$）＋**🔥 Top 10% 獎學金最低錄取分數線逆向反求** |
| **Q14** | 6 | `[Hard]` | 🔄 | Ch6.5–6.6 指數分配與卜瓦松對偶關係 (Exponential & Duality) | Ch6 P.35–42 | 對標作業 Q10（PDF、區間機率、分轉秒）＋**🔥 $\sigma=\mu$、偏度 $=2$ 與無記憶性條件機率 $P(x>70\mid x>30)$** |
| **Q15** | 6 | `[Hard]` | — | Ch6.5–6.6 指數分配與卜瓦松對偶關係 (Exponential & Duality) | Ch6 P.43–45 | **🔥 PPT P.43–45 壓軸專題（作業完全未考）**：**卜瓦松與指數分配對偶關係**（單位換算、參數倒數與零事件等價） |
| **Q16** | 5 | `[Medium]` | — | Ch7.1–7.2 抽樣方法、點估計與母體一致性 (Sampling & Point Estimation) | Ch7 P.14–19 | 對標作業 Q11（原始資料算 $\bar{x}, s$）＋**🔥 同組樣本同步計算母體比例點估計值 $\bar{p}$（達標批次比例）** |
| **Q17** | 6 | `[Hard]` | — | Ch7.3–7.5 樣本平均數 x̄ 抽樣分配、FPC 與 CLT | Ch7 P.26–43 | 對標作業 Q12（僅考免 FPC）＋**🔥 St. Andrew's College $N=900$ 從 $n=36$（免 FPC）擴增至 $n=100$（必乘 FPC）對比** |
| **Q18** | 6 | `[Hard]` | — | Ch7.3–7.5 樣本平均數 x̄ 抽樣分配、FPC 與 CLT | Ch7 P.28–30, 39–43 | **🔥 期末經典鑑別大題**：**單一個體 $X$ vs. 樣本平均 $\bar{x}$ 機率對決**、極偏母體 $n=64\ge 50$ CLT、**反求最低樣本數 $n$** |
| **Q19** | 6 | `[Medium]` | — | Ch7.6 樣本比例 p̄ 抽樣分配與常態逼近 | Ch7 P.44–53 | 對標作業 Q13+Q14+Q15（雙門檻驗證、$\pm 0.048$ 雙尾機率、將「至少 72 家」轉為 $\bar{p}\ge 0.32$ 單尾機率） |
| **Q20** | 5 | `[Hard]` | — | Ch7.6 樣本比例 p̄ 抽樣分配與常態逼近 | Ch7 P.47–53 | 對標作業 Q16（完整 Rationale、`.18%` $=0.0018$ 陷阱）＋**🔥 小樣本先導測試 $np < 5$ 常態逼近失效判別** |

---

## ⚡ 全 20 題快速對答案總表 (Quick Answer Key)

| 題號 | 標準答案（Z 表 4 位小數為主 / 括號內為精確值） |
| :---: | :--- |
| **Q1** | **(B)** |
| **Q2** | **(C)** |
| **Q3** | **(A)**（$34.13\% + 47.72\% = 81.85\%$；$\sigma$ 減半使曲線變窄變高，總面積恆為 $1$） |
| **Q4** | **(B)** |
| **Q5** | **(C)** |
| **Q6** | **1)** $f(x)=\{0.250, 0.325, 0.225, 0.125, 0.075\}\ge 0, \sum f(x)=1$；**2)** $E(x)=1.45$, $\text{Var}(x)=1.4475$, $\sigma\approx 1.2031$；**3)** $E(y)=\frac{29}{15}\approx 1.9333$, $E(C)=\$22.40$, $\text{Var}(C)=208.44$ |
| **Q7** | **1)** $\sigma_x=6\% > \sigma_y=3\%$（**ETF A** 風險較高），$\rho_{xy}=-0.50$（中度負相關）；**2)** $E(R_p)=7.0\%$, $\text{Var}(R_p)=6.75$, $\sigma_p\approx 2.5981\%$（遠低於加權平均 $4.5\%$） |
| **Q8** | **1)** 四大性質＋$f(2)\approx 0.2936$；**2)** $P(x\ge 2)\approx 0.4967$；**3)** $E(x)=9.0$, $\text{Var}(x)=7.20$, $\sigma\approx 2.6833$ |
| **Q9** | **1)** $\mu_{15}=4 \implies f(4)\approx 0.1954$；**2)** $P(x\ge 3)\approx 0.7619$；**3)** $\mu_{45}=12 \implies E(x)=12,\; \text{Var}(x)=12$ |
| **Q10** | **1)** $f(2)=\frac{450}{1365}=\frac{30}{91}\approx 0.3297$；**2)** $P(x\ge 1)=1-\frac{210}{1365}=\frac{11}{13}\approx 0.8462$；**3)** $E(x)=\frac{4}{3}\approx 1.3333$, $\text{Var}(x)=\frac{44}{63}\approx 0.6984$；**No**（$n/N \approx 0.2667 > 0.05$） |
| **Q11** | **1)** $f(x)=\frac{1}{25}=0.04\;(90\le x\le 115)$, $P(x\le 100)=0.4000$, $P(x=100)=0$；**2)** $P(x>107)=0.3200$；**3)** $E(x)=102.5\text{ min}$, $\text{Var}(x)\approx 52.0833$, $\sigma\approx 7.2169\text{ min}$ |
| **Q12** | **1)** $z=1.25 \implies 0.1056$；**2)** $z\in[-1.25, -0.25] \implies 0.2957$（精確 `0.2956`）；**3)** $x=180+1.645(24)=219.48 \implies$ **無條件進位至 `220 liters`** |
| **Q13** | **1)** Distinction ($x\ge 84$): `5.48%`；Standard Pass ($69\le x\le 80$): `70.73%`；**2)** Unprepared ($y\ge 70, z=5.20$): `≈ 0`（$9.96\times 10^{-8}$）；Top $10\%$ cutoff: `82.40`（精確 `82.41`） |
| **Q14** | **1)** $f(x)=\frac{1}{40}e^{-x/40}\;(x\ge 0)$, $\sigma=40\text{ sec}$, $\text{Skewness}=2$；**2)** $0.3200$；**3)** $P(x>120)=e^{-3}\approx 0.0498$，$P(x>70\mid x>30)=e^{-1}\approx 0.3679$ |
| **Q15** | **1)** $\mu_{12}=3 \implies P(x=0)=e^{-3}\approx 0.0498$；**2)** Exponential, $\mu_t=4\text{ min}$, $f(t)=\frac{1}{4}e^{-t/4}\;(t\ge 0)$；**3)** $P(t\le 12)=1-e^{-3}\approx 0.9502$（且 $P(t>12)=P(x=0)=e^{-3}$） |
| **Q16** | **1)** $\bar{x}=85.0$；**2)** $s^2=\frac{214}{9}\approx 23.7778 \implies s\approx 4.8762$（`4.88`）；**3)** $\bar{p}=\frac{6}{10}=0.60$ |
| **Q17** | **1)** $n=36$: **No FPC** ($36/900=0.04\le 0.05$), $\sigma_{\bar{x}}=7.5$, $z=\pm 1.60 \implies 0.8904$；**2)** $n=100$: **Use FPC** ($100/900\approx 0.1111>0.05$), $\sigma_{\bar{x}}\approx 4.2450$, $z=\pm 2.83 \implies 0.9954$（精確 `0.9953`） |
| **Q18** | **1)** $z=0.25 \implies 0.4013$；**2)** $n=64\ge 50$ 滿足極偏母體 CLT，$\sigma_{\bar{x}}=5.0, z=2.00 \implies 0.0228$；**3)** $n\ge (1.96\times 40/8)^2=96.04 \implies \mathbf{97}$ |
| **Q19** | **1)** $np=81\ge 5, n(1-p)=144\ge 5$（近似常態），$E(\bar{p})=0.36, \sigma_{\bar{p}}=0.0320$；**2)** $z=\pm 1.50 \implies 0.8664$；**3)** $\bar{p}\ge 0.32, z=-1.25 \implies 0.8944$ |
| **Q20** | **1)** $np=609.375\ge 5, n(1-p)=23765.625\ge 5$, $n/N\approx 0.0003\le 0.05$（近似常態免 FPC），$E(\bar{p})=0.025, \sigma_{\bar{p}}=0.0010$；**2)** $z=\pm 1.80 \implies 0.9282$；**3)** **No**（$np=120(0.025)=3.0 < 5$） |

---

## 📖 Part I: 觀念單選題逐題詳解 (Conceptual MCQs)

### Q1. 隨機變數分類與 PMF vs. PDF 本質 `[Medium]` `🔄 Spaced Recall`
- **正確答案**：**(B)**
- **逐步解析**：
  - **(A) 錯誤**：離散隨機變數可取**無窮可數序列**（如每日進店顧客數 $0, 1, 2, \dots$，見 `Chapter 5.pdf` P.7）；且含小數點的數值（如鞋碼或固定 $n=10$ 下的良品比例）只要是孤立可數點仍屬離散型。
  - **(B) 正確**：連續隨機變數單點寬度為 $0$，故 $P(x=c)=0$，區間端點是否包含完全不影響機率（$P(a < x < b) = P(a \le x \le b)$）；且 PDF $f(x)$ 代表**機率密度（曲線高度）**而非機率值本身，只要 $f(x) \ge 0$ 且曲線下總面積 $\int_{-\infty}^{\infty} f(x)\,dx = 1$，在寬度小於 $1$ 的區間上 $f(x)$ 完全可以大於 $1$（如 $U(0, 0.5)$ 之 $f(x)=2$，見 `Chapter 6.pdf` P.4, P.14）。
  - **(C) 錯誤**：`Chapter 5.pdf` P.20 明確強調：「*The expected value does not have to be one of the possible values of the random variable.*」
  - **(D) 錯誤**：$f(x_0)$ 是密度高度，累積機率 $P(x \le x_0)$ 必須使用 CDF $F(x_0)$（曲線下面積）。
- **零容錯檢查點**：區分離散 **PMF**（$0 \le f(x) \le 1$）與連續 **PDF**（$f(x) \ge 0$，無上限 $1$ 的限制）。

---

### Q2. 四大常用分配核心參數特徵辨析 `[Medium]`
- **正確答案**：**(C)**
- **逐步解析**：
  - **(A) 錯誤（張冠李戴陷阱）**：**卜瓦松分配**是「平均數等於**變異數**」（$E(x)=\text{Var}(x)=\mu$，`Chapter 5.pdf` P.62）；**指數分配**才是「平均數等於**標準差**」（$E(x)=\sigma=\mu$，`Chapter 6.pdf` P.36）。
  - **(B) 錯誤**：超幾何分配為有限母體**不放回抽樣**，各次試驗**不獨立**且成功機率逐次改變；當 $n > 1$ 時，$\text{FPC} = \frac{N-n}{N-1} < 1$，故變異數**嚴格小於**二項變異數 $np(1-p)$。
  - **(C) 正確**：完全對應 `Chapter 6.pdf` Slide 36 原文三大性質——指數分配平均數等於標準差、永遠右偏、且**偏度（Skewness）恆等於 $2$**。
  - **(D) 錯誤**：二項變異數 $np(1-p)$ 在 **$p = 0.50$** 時達到最大值 $0.25n$；當 $p \to 1.0$ 時變異數趨近於 $0$。
- **一句話口訣**：「卜瓦松均值等於變異數；指數均值等於標準差、右偏偏度永遠是 2。」

---

### Q3. 常態曲線幾何意義與經驗法則 (Empirical Rule) `[Medium]` `🔄 Spaced Recall`
- **正確答案**：**(A)**
- **逐步解析**：
  1. **不查表拆解非對稱區間**（對應 `Chapter 6.pdf` P.21–22）：
     - 下界 $67 = 75 - 1(8) = \mu - 1\sigma$：由 $\mu \pm 1\sigma$ 涵蓋 $68.26\%$ 與左右對稱性，左半段面積 $P(67 \le x \le 75) = \frac{68.26\%}{2} = 34.13\%$。
     - 上界 $91 = 75 + 2(8) = \mu + 2\sigma$：由 $\mu \pm 2\sigma$ 涵蓋 $95.44\%$ 與對稱性，右半段面積 $P(75 \le x \le 91) = \frac{95.44\%}{2} = 47.72\%$。
     - 合計百分比 $= 34.13\% + 47.72\% = \mathbf{81.85\%}$。
  2. **$\sigma$ 縮小的幾何變化**（對應 `Chapter 6.pdf` P.19）：$\mu = 75$ 不變代表中心位置不平移；$\sigma$ 從 $8$ 降為 $4$ 代表離散度減半，曲線變得**更窄且峰值更高（Narrower and Taller）**，而任何 PDF 曲線下總面積恆維持為 **$1$**。
- **常見陷阱**：誤把 $95.44\% - 68.26\%$ 直接相減，或誤以為曲線變窄會讓總面積變小。

---

### Q4. 有限／無限母體抽樣與點估計核心觀念 `[Medium]`
- **正確答案**：**(B)**
- **逐步解析**：
  - **(A) 錯誤**：持續運作的生產流程屬於**無限母體**，沒有數量上限，**不可能**建立完整抽樣清冊（Frame）（`Chapter 7.pdf` P.10–11）。
  - **(B) 正確**：完整結合 `Chapter 7.pdf` Slide 12–13（無限母體隨機樣本兩大充要條件：① 來自同一母體；② 獨立選取）與 Slide 20（目標母體 Target Population 與抽樣母體 Sampled Population 必須高度一致）。
  - **(C) 錯誤**：公式 $\bar{x}$ 是**點估計量（Point Estimator）**，算出的具體數值 $85.0$ 是**點估計值（Point Estimate）**，未知的 $\mu$ 才是**母體參數（Population Parameter）**（`Chapter 7.pdf` P.17–19）。
  - **(D) 錯誤**：擴大樣本數 $n$ 只能縮小隨機抽樣誤差（標準誤），**無法消除**抽樣清冊偏離目標母體所造成的系統性偏誤（Coverage Bias）。

---

### Q5. 三種標準差、中央極限定理門檻與 $\sqrt{n}$ 精確度法則 `[Hard]`
- **正確答案**：**(C)**
- **逐步解析**：
  - **(A) 錯誤**：母體標準差 $\sigma$ 是母體固有常數，不隨 $n$ 改變！減半的是**平均數標準誤 $\sigma_{\bar{x}} = \frac{\sigma}{\sqrt{n}}$**（`Chapter 7.pdf` P.28）。
  - **(B) 錯誤**：樣本比例 $\bar{p}$ 的常態逼近條件是 **$np \ge 5$ 且 $n(1-p) \ge 5$**，並非 $n \ge 30$（例如 $p = 0.01, n = 30$ 時 $np = 0.3 < 5$，嚴重右偏不可用常態逼近，`Chapter 7.pdf` P.47）。
  - **(C) 正確**：直接對應 `Chapter 7.pdf` Slide 29（非常態母體一般 $n \ge 30$，高度偏態或有極端值時需 $n \ge 50$）與 Slides 39–41（$n$ 放大 $4$ 倍時，$E(\bar{x})=\mu$ 不變，$\sigma_{\bar{x}}$ 縮小為 $\frac{1}{\sqrt{4}} = \frac{1}{2}$）。
  - **(D) 錯誤**：當 $n > 1$ 時，$\text{FPC} = \sqrt{\frac{N-n}{N-1}} < 1$，乘上 FPC 會使標準誤**變小**而非變大。

---

## 📝 Part II: 綜合計算與實務應用大題逐題詳解 (Problems & Applications)

---

### Q6. Household Streaming Subscriptions (6 points) `[Medium]` `🔄 Spaced Recall`

#### ✍️ Submission-Ready English Solution

Total sample size: $N = 200 + 260 + 180 + 100 + 60 = 800$.

| $x$ | Households | $f(x) = \text{Freq}/800$ | $x f(x)$ | $x^2 f(x)$ |
| :---: | :---: | :---: | :---: | :---: |
| $0$ | $200$ | $0.250$ | $0.000$ | $0.000$ |
| $1$ | $260$ | $0.325$ | $0.325$ | $0.325$ |
| $2$ | $180$ | $0.225$ | $0.450$ | $0.900$ |
| $3$ | $100$ | $0.125$ | $0.375$ | $1.125$ |
| $4$ | $60$ | $0.075$ | $0.300$ | $1.200$ |
| **Total** | **$800$** | **$1.000$** | **$1.450$** | **$3.550$** |

1. **Empirical probability distribution and required conditions**:
   - **Condition 1 (Non-negativity)**: $f(x) \ge 0$ for every $x \in \{0, 1, 2, 3, 4\}$ (specifically $0.250, 0.325, 0.225, 0.125, 0.075 \ge 0$).
   - **Condition 2 (Sum to 1)**: $\sum_{x=0}^{4} f(x) = 0.250 + 0.325 + 0.225 + 0.125 + 0.075 = \mathbf{1.000}$.  
   Both required conditions for a discrete probability function are satisfied.

2. **Expected value, variance, and standard deviation of $x$**:
   $$E(x) = \mu = \sum_{x=0}^{4} x f(x) = \frac{1160}{800} = \mathbf{1.45}\text{ subscriptions}$$
   $$\text{Var}(x) = \sigma^2 = E(x^2) - [E(x)]^2 = 3.55 - (1.45)^2 = 3.55 - 2.1025 = \mathbf{1.4475}$$
   $$\sigma = \sqrt{1.4475} \approx \mathbf{1.2031}\text{ subscriptions}$$

3. **Restricted group $E(y)$ ($x \ge 1$) and linear cost transformation $C = 12x + 5$**:
   - For households with at least one subscription, the restricted group size is $800 - 200 = 600$:
     $$f_Y(1) = \frac{260}{600},\quad f_Y(2) = \frac{180}{600},\quad f_Y(3) = \frac{100}{600},\quad f_Y(4) = \frac{60}{600}$$
     $$E(y) = \sum_{y=1}^{4} y f_Y(y) = \frac{1(260) + 2(180) + 3(100) + 4(60)}{600} = \frac{1160}{600} = \frac{29}{15} \approx \mathbf{1.9333}\text{ subscriptions}$$
   - For monthly cost $C = 12x + 5$ across all $800$ households:
     $$E(C) = 12 E(x) + 5 = 12(1.45) + 5 = 17.40 + 5 = \mathbf{\$22.40}$$
     $$\text{Var}(C) = 12^2 \text{Var}(x) = 144 \times 1.4475 = \mathbf{208.44}\text{ (dollars}^2\text{)}$$

#### 🔍 零容錯檢查點與易錯陷阱
- **核心公式**：$\text{Var}(x) = \sum x^2 f(x) - \mu^2$；條件期望值 $E(X \mid X \ge 1) = \frac{E(X)}{P(X \ge 1)}$；線性轉換 $\text{Var}(aX + b) = a^2 \text{Var}(X)$。
- **雙重陷阱警報**：
  1. 求 $E(y)$ 時分母必須重正規化為 **$600$**（剔除 $x=0$ 的 $200$ 戶），不可沿用 $800$。
  2. 求 $\text{Var}(12x + 5)$ 時，固定月費 $+5$ 不影響離散程度（變異為 $0$），而乘數 $12$ 必須**平方**變成 $144$ 倍（誤寫成 $12 \times 1.4475 + 5$ 是歷屆最高頻失分點）！

---

### Q7. ETF Portfolio Construction and Diversification (6 points) `[Hard]` `🔄 Spaced Recall`

#### ✍️ Submission-Ready English Solution

1. **Standalone risk comparison and correlation coefficient**:
   $$\sigma_x = \sqrt{\text{Var}(x)} = \sqrt{36} = \mathbf{6.0\%}, \qquad \sigma_y = \sqrt{\text{Var}(y)} = \sqrt{9} = \mathbf{3.0\%}$$
   Since $\sigma_x = 6.0\% > \sigma_y = 3.0\%$, **Equity ETF A ($x$) is the riskier standalone investment**.
   $$\rho_{xy} = \frac{\sigma_{xy}}{\sigma_x \sigma_y} = \frac{-9}{6.0 \times 3.0} = \frac{-9}{18} = \mathbf{-0.50}$$
   **Interpretation**: $\rho_{xy} = -0.50$ indicates a **moderate negative linear relationship** between the annual returns of Equity ETF A and Treasury Bond ETF B.

2. **50%–50% Portfolio expected return, variance, standard deviation, and diversification**:
   - **Expected return**:
     $$E(R_p) = 0.5 E(x) + 0.5 E(y) = 0.5(10.0\%) + 0.5(4.0\%) = 5.0\% + 2.0\% = \mathbf{7.0\%}$$
   - **Portfolio variance and standard deviation**:
     $$\begin{aligned}
     \text{Var}(R_p) &= (0.5)^2 \text{Var}(x) + (0.5)^2 \text{Var}(y) + 2(0.5)(0.5)\sigma_{xy} \\
     &= 0.25(36) + 0.25(9) + 0.50(-9) \\
     &= 9.00 + 2.25 - 4.50 = \mathbf{6.75}
     \end{aligned}$$
     $$\sigma_p = \sqrt{6.75} \approx \mathbf{2.5981\%}\quad (\text{or } 2.60\%)$$
   - **Comparison & Diversification Comment**:  
     The weighted average of the individual standard deviations is $0.5(6.0\%) + 0.5(3.0\%) = 4.50\%$. Because the two ETFs are negatively correlated ($\sigma_{xy} = -9 < 0$), their fluctuations partially offset each other, reducing portfolio risk from $4.50\%$ down to **$2.5981\%$** (even lower than the safer Bond ETF B alone at $3.0\%$!).

#### 🔍 零容錯檢查點與易錯陷阱
- **核心公式**：$\rho_{xy} = \frac{\sigma_{xy}}{\sigma_x\sigma_y}$；$\text{Var}(w_1 x + w_2 y) = w_1^2 \sigma_x^2 + w_2^2 \sigma_y^2 + 2 w_1 w_2 \sigma_{xy}$。
- **易錯陷阱**：
  1. 期末作業 Q3 只考到第 (1) 小題的 $\rho_{xy}$，期末考極易順勢追問第 (2) 小題的組合風險！
  2. 公式最後一項是 **$2 w_1 w_2 \sigma_{xy}$**（不要漏乘 $2$，也不要在已經代入 $\sigma_{xy} = -9$ 時又重複乘一次 $\sigma_x \sigma_y$！）。

---

### Q8. E-Commerce Warranty Replacements (6 points) `[Medium]`

#### ✍️ Submission-Ready English Solution

1. **Four properties of a binomial experiment & $P(x = 2)$**:
   - **Four properties**: (i) The experiment consists of a fixed sequence of $n = 8$ identical trials; (ii) two mutually exclusive outcomes are possible on each trial (*replacement* vs. *no replacement*); (iii) the probability of success $p = 0.20$ remains constant from trial to trial; and (iv) the trials are statistically independent.
   - With $x \sim \text{Binomial}(n = 8,\; p = 0.20)$:
     $$f(2) = \binom{8}{2}(0.20)^2(0.80)^{6} = 28 \times 0.04 \times 0.262144 = \mathbf{0.2936}\quad (\text{exact: } 0.293601)$$

2. **Probability of at least 2 replacements ($x \ge 2$)**:
   Using the complement rule, $P(x \ge 2) = 1 - [f(0) + f(1)]$:
   - $f(0) = \binom{8}{0}(0.20)^0(0.80)^8 = 1 \times 1 \times 0.167772 = 0.1678$
   - $f(1) = \binom{8}{1}(0.20)^1(0.80)^7 = 8 \times 0.20 \times 0.2097152 = 0.335544 \approx 0.3355$
   $$P(x \ge 2) = 1 - (0.167772 + 0.335544) = 1 - 0.503316 \approx \mathbf{0.4967}$$

3. **Expected value, variance, and standard deviation for $n = 45$**:
   $$E(x) = np = 45 \times 0.20 = \mathbf{9.0}\text{ claims}$$
   $$\text{Var}(x) = np(1 - p) = 45 \times 0.20 \times 0.80 = \mathbf{7.20}$$
   $$\sigma = \sqrt{7.20} \approx \mathbf{2.6833}\text{ claims (or } 2.68\text{)}$$

#### 🔍 零容錯檢查點與易錯陷阱
- **核心公式**：$f(x) = \binom{n}{x}p^x(1-p)^{n-x}$，$E(x)=np$，$\text{Var}(x)=np(1-p)$。
- **易錯陷阱**：講義 `Chapter 5.pdf` P.38–39 用了兩整頁列舉二項實驗 4 大性質，簡答務必寫齊「固定 $n$、二元結果、固定 $p$、獨立性」四點；算 $P(x \ge 2)$ 時千萬別漏扣 $f(0)$！

---

### Q9. Automated Highway Toll Plaza Arrivals (5 points) `[Medium]`

#### ✍️ Submission-Ready English Solution

1. **Probability of exactly 4 arrivals in a 15-minute period**:  
   Rescale the mean arrival rate from $1$ hour ($60$ minutes) to $15$ minutes:
   $$\mu_{15} = 16 \times \frac{15}{60} = 4.0\text{ trucks per 15 minutes}$$
   Using the Poisson PMF $f(x) = \dfrac{\mu^x e^{-\mu}}{x!}$ with $\mu = 4$:
   $$P(x = 4) = f(4) = \frac{4^4 e^{-4}}{4!} = \frac{256 e^{-4}}{24} = \frac{32}{3} e^{-4} \approx 10.6667 \times 0.0183156 \approx \mathbf{0.1954}$$

2. **Probability of at least 3 arrivals in a 15-minute period ($x \ge 3$)**:
   $$P(x \ge 3) = 1 - [f(0) + f(1) + f(2)]$$
   - $f(0) = \dfrac{4^0 e^{-4}}{0!} = e^{-4} \approx 0.018316$
   - $f(1) = \dfrac{4^1 e^{-4}}{1!} = 4e^{-4} \approx 0.073263$
   - $f(2) = \dfrac{4^2 e^{-4}}{2!} = 8e^{-4} \approx 0.146525$
   $$P(x \ge 3) = 1 - 13e^{-4} \approx 1 - 0.238103 = \mathbf{0.7619}$$

3. **Expected value and variance during a 45-minute period**:  
   Rescale $\mu$ to $45$ minutes:
   $$\mu_{45} = 16 \times \frac{45}{60} = 12.0\text{ trucks}$$
   For a Poisson distribution, the mean and variance are equal:
   $$E(x) = \mathbf{12.0}\text{ trucks}, \qquad \text{Var}(x) = \mu_{45} = \mathbf{12.0}$$

#### 🔍 零容錯檢查點與易錯陷阱
- **核心公式**：區間等比例縮放 $\mu_t = \lambda \cdot t$；卜瓦松恆等式 $E(x) = \text{Var}(x) = \mu$。
- **易錯陷阱**：期末作業 Q5 給每分鐘 3 人並直接問 1 分鐘（免換算），而講義 `Chapter 5.pdf` P.59–62 Mercy Hospital 則是給每小時 6 人問 30 分鐘！看到時間單位不同，第一步永遠先換算 $\mu$。

---

### Q10. Industrial Lithium Module Inspection (6 points) `[Hard]`

#### ✍️ Submission-Ready English Solution

Since $n = 4$ modules are selected **without replacement** from a finite crate of $N = 15$ modules containing $r = 5$ defective modules (and $N - r = 10$ non-defective modules), $x$ follows a hypergeometric distribution:
$$f(x) = \frac{\binom{5}{x}\binom{10}{4 - x}}{\binom{15}{4}}, \qquad \text{where } \binom{15}{4} = \frac{15 \times 14 \times 13 \times 12}{4 \times 3 \times 2 \times 1} = 1{,}365$$

1. **Probability of exactly 2 defective modules ($x = 2$)**:
   $$f(2) = \frac{\binom{5}{2}\binom{10}{2}}{\binom{15}{4}} = \frac{10 \times 45}{1{,}365} = \frac{450}{1{,}365} = \frac{30}{91} \approx \mathbf{0.3297}$$

2. **Probability of at least 1 defective module ($x \ge 1$)**:
   $$f(0) = \frac{\binom{5}{0}\binom{10}{4}}{\binom{15}{4}} = \frac{1 \times 210}{1{,}365} = \frac{2}{13} \approx 0.153846$$
   $$P(x \ge 1) = 1 - f(0) = 1 - \frac{2}{13} = \frac{11}{13} \approx \mathbf{0.8462}$$

3. **Expected value, variance, and binomial approximation check**:
   Let $p = \dfrac{r}{N} = \dfrac{5}{15} = \dfrac{1}{3}$:
   $$E(x) = n\left(\frac{r}{N}\right) = 4 \times \frac{1}{3} = \frac{4}{3} \approx \mathbf{1.3333}\text{ modules}$$
   $$\text{Var}(x) = n\left(\frac{r}{N}\right)\left(1 - \frac{r}{N}\right)\left(\frac{N - n}{N - 1}\right) = 4\left(\frac{1}{3}\right)\left(\frac{2}{3}\right)\left(\frac{15 - 4}{15 - 1}\right) = \frac{8}{9} \times \frac{11}{14} = \frac{44}{63} \approx \mathbf{0.6984}$$
   **Binomial approximation check**: **No.** Because the sampling fraction is $\dfrac{n}{N} = \dfrac{4}{15} \approx 0.2667 = 26.67\% > 0.05$ (far exceeding the $5\%$ threshold), the finite population correction factor $\frac{11}{14} \approx 0.7857$ is not close to $1$, so the binomial approximation is inappropriate.

#### 🔍 零容錯檢查點與易錯陷阱
- **核心公式**：超幾何變異數 $\text{Var}(x) = np(1-p)\left(\frac{N-n}{N-1}\right)$（**注意：變異數的 FPC 沒有根號！** 第 7 章標準誤 $\sigma_{\bar{x}}$ 的 FPC 才有根號）。

---

### Q11. High-Speed Rail Express Travel Time (5 points) `[Medium]`

#### ✍️ Submission-Ready English Solution

Convert all times to minutes: scheduled (quoted) time $= 95$ minutes; actual travel time $x \sim \text{Uniform}(a = 90,\; b = 115)$.

1. **PDF, probability of arriving no more than 5 minutes late, and $P(x = 100)$**:
   $$f(x) = \begin{cases} \dfrac{1}{115 - 90} = \dfrac{1}{25} = 0.04, & 90 \le x \le 115 \\ 0, & \text{elsewhere} \end{cases}$$
   Arriving no more than $5$ minutes late relative to the $95$-minute quoted schedule means $x \le 95 + 5 = 100$ minutes:
   $$P(90 \le x \le 100) = \frac{100 - 90}{115 - 90} = \frac{10}{25} = \mathbf{0.4000}$$
   Because $x$ is a continuous random variable, the probability of any single exact value is zero:
   $$P(x = 100) = \mathbf{0}$$

2. **Probability of arriving more than 12 minutes late**:  
   More than $12$ minutes late relative to $95$ minutes means $x > 95 + 12 = 107$ minutes:
   $$P(107 < x \le 115) = \frac{115 - 107}{115 - 90} = \frac{8}{25} = \mathbf{0.3200}$$

3. **Expected value, variance, and standard deviation**:
   $$E(x) = \frac{a + b}{2} = \frac{90 + 115}{2} = \mathbf{102.5\text{ minutes}}\text{ (1 hour, 42.5 minutes)}$$
   $$\text{Var}(x) = \frac{(b - a)^2}{12} = \frac{(115 - 90)^2}{12} = \frac{625}{12} \approx \mathbf{52.0833}\text{ minutes}^2$$
   $$\sigma = \sqrt{\frac{625}{12}} = \frac{25}{\sqrt{12}} \approx \mathbf{7.2169\text{ minutes}}$$

#### 🔍 零容錯檢查點與易錯陷阱
- **雙重陷阱**：① 遲到基準是**表定時間 95 分鐘**而非下界 90 分鐘；② 單點機率 $P(x=100) = 0$（不可誤填密度高度 $f(100) = 0.04$！）；③ 均勻分配變異數分母是 **$12$**（`Chapter 6.pdf` P.13）。

---

### Q12. Automotive Coolant Lead-Time Demand & Reorder Point (6 points) `[Hard]`

#### ✍️ Submission-Ready English Solution

Since the normal distribution is symmetric, mean $=$ median: $\mu = 180$ liters and $\sigma = 24$ liters, so $x \sim N(180,\; 24^2)$.

1. **Stockout probability when reorder point is $210$ liters ($x > 210$)**:
   $$z = \frac{210 - 180}{24} = \frac{30}{24} = +1.25$$
   From the Standard Normal Table, $\Phi(1.25) = 0.8944$:
   $$P(x > 210) = 1 - \Phi(1.25) = 1 - 0.8944 = \mathbf{0.1056}$$

2. **Probability that lead-time demand is between $150$ and $174$ liters**:
   $$z_1 = \frac{150 - 180}{24} = -1.25, \qquad z_2 = \frac{174 - 180}{24} = -0.25$$
   Using symmetry on Appendix A: $\Phi(-0.25) = 1 - \Phi(0.25) = 1 - 0.5987 = 0.4013$, and $\Phi(-1.25) = 1 - 0.8944 = 0.1056$:
   $$P(150 \le x \le 174) = \Phi(-0.25) - \Phi(-1.25) = 0.4013 - 0.1056 = \mathbf{0.2957}\quad (\text{exact: } 0.2956)$$

3. **Integer reorder point $R$ for stockout probability at most $5\%$**:  
   We require $P(x > R) \le 0.05 \iff P(x \le R) \ge 0.9500$.  
   From the Z-table, $\Phi(1.64) = 0.9495$ and $\Phi(1.65) = 0.9505$, so interpolating gives $z_{0.05} = 1.645$ (or using conservative table entry $z = 1.65$):
   $$R = \mu + z_{0.05}\sigma = 180 + 1.645(24) = 180 + 39.48 = 219.48\text{ liters}$$
   *(Using $z = 1.65$ gives $180 + 1.65(24) = 219.60$ liters.)*  
   **Rounding decision**: We **round UP to $\mathbf{220\text{ liters}}$**. Rounding down to $219$ liters would yield $z = 39/24 = 1.625$ and a stockout probability of $5.21\% > 5\%$, violating management's maximum $5\%$ risk requirement.

#### 🔍 零容錯檢查點與易錯陷阱
- **講義核心對應**：本題第 (3) 小題完全還原 `Chapter 6.pdf` Slides 30–34 **Pep Zone 經典範例**（Slide 32 原文：*We round up to ensure the stockout probability does not exceed 5%*）。無論取 $z = 1.64, 1.645$ 或 $1.65$，無條件進位後皆唯一收斂至 **`220` 公升**！

---

### Q13. Professional Certification Examination Scores (5 points) `[Medium]`

#### ✍️ Submission-Ready English Solution

Given prepared candidates' scores $x \sim N(\mu = 76.0,\; \sigma^2 = 5.0^2)$:

1. **Percentages earning Distinction ($x \ge 84$) and Standard Pass ($69 \le x \le 80$)**:
   - **Distinction ($x \ge 84$)**:
     $$z = \frac{84 - 76}{5.0} = +1.60 \implies P(x \ge 84) = 1 - \Phi(1.60) = 1 - 0.9452 = 0.0548 = \mathbf{5.48\%}$$
   - **Standard Pass ($69 \le x \le 80$)**:
     $$z_1 = \frac{69 - 76}{5.0} = -1.40, \qquad z_2 = \frac{80 - 76}{5.0} = +0.80$$
     From the Z-table, $\Phi(0.80) = 0.7881$ and $\Phi(-1.40) = 1 - 0.9192 = 0.0808$:
     $$P(69 \le x \le 80) = 0.7881 - 0.0808 = 0.7073 = \mathbf{70.73\%}$$

2. **Unprepared passing probability ($y \ge 70$) and prepared top-$10\%$ scholarship cutoff**:
   - For unprepared candidates, $y \sim N(44.0,\; 5.0^2)$:
     $$z = \frac{70 - 44}{5.0} = +5.20$$
     Since $z = 5.20$ lies far beyond $z = 3.09$ ($\Phi(3.09) = 0.9990$), $P(y \ge 70) = P(Z \ge 5.20) \approx \mathbf{0}$ (virtually zero; exact: $9.96 \times 10^{-8}$).
   - For the top $10\%$ ($90$th percentile) of prepared candidates, we find $z$ with $\Phi(z) = 0.9000 \implies z \approx 1.28$ (since $\Phi(1.28) = 0.8997$; exact $1.2816$):
     $$x_{0.90} = \mu + z\sigma = 76.0 + 1.28(5.0) = 76.0 + 6.4 = \mathbf{82.40}\quad (\text{exact: } 82.41)$$

#### 🔍 零容錯檢查點與易錯陷阱
- **單位格式檢查**：第 (1) 小題題幹明確要求 **What percentage**，務必寫成百分比 **`5.48%`** 與 **`70.73%`**！

---

### Q14. Airport Automated e-Gate Clearance Time (6 points) `[Hard]` `🔄 Spaced Recall`

#### ✍️ Submission-Ready English Solution

Let $x$ be clearance time in **seconds**, with mean $\mu = 40$ seconds.

1. **PDF, standard deviation, and skewness**:
   $$f(x) = \begin{cases} \dfrac{1}{40} e^{-x/40}, & x \ge 0 \\ 0, & x < 0 \end{cases}$$
   For any exponential distribution, the standard deviation equals the mean ($\sigma = \mu = \mathbf{40\text{ seconds}}$) and the skewness measure is always **$\mathbf{2}$** (skewed to the right).

2. **Probability of clearance time between $20$ and $50$ seconds**:  
   Using the exponential CDF $F(x) = 1 - e^{-x/40}$:
   $$P(20 \le x \le 50) = F(50) - F(20) = e^{-20/40} - e^{-50/40} = e^{-0.5} - e^{-1.25} \approx 0.606531 - 0.286505 = \mathbf{0.3200}$$

3. **More than $2$ minutes & conditional probability given $30$ seconds elapsed**:
   - Convert $2$ minutes to seconds: $2\text{ minutes} = 120\text{ seconds}$:
     $$P(x > 120) = 1 - F(120) = e^{-120/40} = e^{-3} \approx \mathbf{0.0498}\quad (\text{exact: } 0.049787)$$
   - By the **memoryless property** of the exponential distribution (or direct conditional probability):
     $$P(x > 70 \mid x > 30) = \frac{P(x > 70)}{P(x > 30)} = \frac{e^{-70/40}}{e^{-30/40}} = e^{-(70 - 30)/40} = e^{-40/40} = e^{-1} \approx \mathbf{0.3679}$$

#### 🔍 零容錯檢查點與易錯陷阱
- **雙重陷阱**：① `2 minutes` 必先換算為 `120 seconds` 以對齊 $\mu = 40$ 秒；② 條件機率 $P(x > 70 \mid x > 30) = P(x > 40) = e^{-1}$，代表「已經等了 30 秒後，還需**再多等超過 40 秒**」的機率！

---

### Q15. EV Fast-Charging Station: Poisson–Exponential Duality (6 points) `[Hard]`

#### ✍️ Submission-Ready English Solution

1. **Poisson probability of no arrivals during a $12$-minute interval**:  
   Rescale the hourly Poisson arrival rate ($15\text{ cars/hour}$) to a $12$-minute interval:
   $$\mu_{12} = 15 \times \frac{12}{60} = 3.0\text{ cars per 12 minutes}$$
   $$P(x = 0) = f(0) = \frac{3^0 e^{-3}}{0!} = e^{-3} \approx \mathbf{0.0498}\quad (\text{exact: } 0.049787)$$

2. **Distribution, mean, and PDF of interarrival time $t$ (in minutes)**:  
   Since arrivals follow a Poisson process at $\lambda = 15\text{ cars/hour} = \dfrac{15}{60} = 0.25\text{ cars/minute}$, the continuous time $t$ between two consecutive arrivals follows an **exponential probability distribution** with expected value:
   $$\mu_t = \frac{1}{\lambda} = \frac{1}{0.25} = \mathbf{4.0\text{ minutes per car}}$$
   Its probability density function is:
   $$f(t) = \frac{1}{4} e^{-t/4} = 0.25 e^{-0.25t}, \qquad t \ge 0$$

3. **Probability that interarrival time is $12$ minutes or less & duality connection**:
   $$P(t \le 12) = F(12) = 1 - e^{-12/4} = 1 - e^{-3} \approx 1 - 0.049787 = \mathbf{0.9502}$$
   **Duality Relationship**: The event $\{t > 12\}$ ("waiting **more than $12$ minutes** until the next car arrives") is logically identical to the Poisson event $\{x = 0\text{ in } 12\text{ minutes}\}$ ("**zero cars** arriving during the next $12$-minute interval"). Thus, $P(t > 12) = e^{-3} \approx 0.0498 = P(x = 0)$, and $P(t \le 12) = 1 - P(x = 0) = 0.9502$.

#### 🔍 零容錯檢查點與易錯陷阱
- **講義核心對應**：完整覆蓋 `Chapter 6.pdf` P.43–45 **Cars at a Gas Station** 壓軸對偶主題！切記口訣：**「先統一時間單位（小時換分鐘：$60 \div 15 = 4$ 分鐘），再寫指數 PDF！」** 絕對不可直接把 $15$ 代成指數平均數 $\mu_t$！

---

### Q16. Specialty Coffee Cupping Ratings (5 points) `[Medium]`

#### ✍️ Submission-Ready English Solution

Sample size $n = 10$ batches: `88, 84, 91, 79, 86, 82, 90, 76, 85, 89`.

1. **Point estimate of the population mean ($\bar{x}$)**:
   $$\sum_{i=1}^{10} x_i = 88 + 84 + 91 + 79 + 86 + 82 + 90 + 76 + 85 + 89 = 850$$
   $$\bar{x} = \frac{\sum_{i=1}^{10} x_i}{10} = \frac{850}{10} = \mathbf{85.0}$$

2. **Point estimate of the population standard deviation ($s$)**:
   $$\begin{aligned}
   \sum_{i=1}^{10} (x_i - 85)^2 &= (3)^2 + (-1)^2 + (6)^2 + (-6)^2 + (1)^2 + (-3)^2 + (5)^2 + (-9)^2 + (0)^2 + (4)^2 \\
   &= 9 + 1 + 36 + 36 + 1 + 9 + 25 + 81 + 0 + 16 = 214
   \end{aligned}$$
   $$s^2 = \frac{\sum_{i=1}^{10} (x_i - \bar{x})^2}{n - 1} = \frac{214}{10 - 1} = \frac{214}{9} \approx 23.7778$$
   $$s = \sqrt{\frac{214}{9}} \approx \mathbf{4.8762}\quad (\text{or } 4.88)$$

3. **Point estimate of the population proportion ($\bar{p}$) of Specialty Premier Grade batches ($\ge 85$)**:  
   Counting batches with score $\ge 85$: `{88, 91, 86, 90, 85, 89}` $\implies 6$ batches out of $10$:
   $$\bar{p} = \frac{6}{10} = \mathbf{0.60}\quad (60\%)$$

#### 🔍 零容錯檢查點與易錯陷阱
- **雙重檢查**：① 樣本變異數分母必為 **$n - 1 = 9$**（若誤除以 $10$ 得 $\sqrt{21.4} \approx 4.626$ 必扣分）；② 數分數 $\ge 85$ 時，**恰好 $85$ 分**那批包含在內（共 6 批，不是 5 批）。

---

### Q17. Corporate Accounts Receivable Audit & Sample Size Effect (6 points) `[Hard]`

#### ✍️ Submission-Ready English Solution

Given finite population $N = 900$ and $\sigma = \$45$.

1. **Case 1: Simple random sample of $n = 36$ accounts**:
   - **FPC Check**:
     $$\frac{n}{N} = \frac{36}{900} = 0.04 = 4\% \le 0.05$$
     Because the sample is at most $5\%$ of the population, **the FPC is NOT needed**.
   - **Standard error of the mean**:
     $$\sigma_{\bar{x}} = \frac{\sigma}{\sqrt{n}} = \frac{45}{\sqrt{36}} = \frac{45}{6} = \mathbf{\$7.50}$$
   - **Probability that $\bar{x}$ is within $\pm \$12$ of $\mu$**:  
     Since $n = 36 \ge 30$, by the Central Limit Theorem $\bar{x}$ is approximately normal:
     $$z = \frac{\pm 12}{7.50} = \pm 1.60$$
     From Appendix A, $\Phi(1.60) = 0.9452$ and $\Phi(-1.60) = 1 - 0.9452 = 0.0548$:
     $$P(\mu - 12 \le \bar{x} \le \mu + 12) = 0.9452 - 0.0548 = \mathbf{0.8904}$$

2. **Case 2: Expanded simple random sample of $n = 100$ accounts**:
   - **FPC Re-evaluation**:
     $$\frac{n}{N} = \frac{100}{900} \approx 0.1111 = 11.11\% > 0.05$$
     Because the sample now exceeds $5\%$ of the population, **the FPC MUST be used**!
   - **New standard error of the mean**:
     $$\sigma_{\bar{x}} = \sqrt{\frac{N - n}{N - 1}}\left(\frac{\sigma}{\sqrt{n}}\right) = \sqrt{\frac{900 - 100}{900 - 1}}\left(\frac{45}{\sqrt{100}}\right) = \sqrt{\frac{800}{899}} \times 4.50 \approx 0.943333 \times 4.50 \approx \mathbf{\$4.2450}$$
   - **New probability within $\pm \$12$ of $\mu$**:
     $$z = \frac{\pm 12}{4.2450} \approx \pm 2.8269 \approx \pm 2.83$$
     From Appendix A, $\Phi(2.83) = 0.9977$ and $\Phi(-2.83) = 1 - 0.9977 = 0.0023$:
     $$P(\mu - 12 \le \bar{x} \le \mu + 12) = 0.9977 - 0.0023 = \mathbf{0.9954}\quad (\text{exact: } 0.9953)$$
   - **Explanation**: Increasing $n$ from $36$ to $100$ reduces the standard error $\sigma_{\bar{x}}$ from $\$7.50$ to $\$4.245$ while keeping $E(\bar{x}) = \mu$ unchanged, making the sampling distribution of $\bar{x}$ much narrower and more concentrated around $\mu$, thereby raising the probability of landing within $\pm \$12$ from $89.04\%$ to $99.54\%$.

#### 🔍 零容錯檢查點與易錯陷阱
- **講義核心對應**：完全重現 `Chapter 7.pdf` Slides 31–43 **St. Andrew's College ($N=900$)** 從小樣本切換至 $n=100$ 時**觸發 FPC 開關**的魔王細節！若第 (2) 小題忘記乘 FPC，會誤得 $\sigma_{\bar{x}} = 4.50, z = \pm 2.67 \implies 0.9924$ 而失分。

---

### Q18. Smart-Home Electricity Usage: Individual vs. Sample Mean (6 points) `[Hard]`

#### ✍️ Submission-Ready English Solution

Given $\mu = 320\text{ kWh}$ and $\sigma = 40\text{ kWh}$.

1. **Single randomly selected household ($x > 330\text{ kWh}$)**:  
   For an individual observation from $x \sim N(320,\; 40^2)$, standardize using the **population standard deviation $\sigma = 40$**:
   $$z = \frac{330 - 320}{40} = \frac{10}{40} = +0.25$$
   From Appendix A, $\Phi(0.25) = 0.5987$:
   $$P(x > 330) = 1 - 0.5987 = \mathbf{0.4013}$$

2. **Sample mean of $n = 64$ households from a highly skewed district ($\bar{x} > 330\text{ kWh}$)**:
   - **Rationale**: Even though the population distribution is **highly skewed**, the sample size $n = 64 \ge 50$ satisfies the Central Limit Theorem guideline for highly skewed populations (`Chapter 7.pdf` P.29), so $\bar{x}$ is approximately normal with $E(\bar{x}) = 320$ and standard error:
     $$\sigma_{\bar{x}} = \frac{\sigma}{\sqrt{n}} = \frac{40}{\sqrt{64}} = \frac{40}{8} = 5.0\text{ kWh}$$
   - **Probability**:
     $$z = \frac{330 - 320}{5.0} = +2.00 \implies P(\bar{x} > 330) = 1 - \Phi(2.00) = 1 - 0.9772 = \mathbf{0.0228}$$
   - **Why it differs**: Individual households vary widely ($\sigma = 40$), so one household exceeding $330\text{ kWh}$ is common ($40.13\%$). In a sample of $64$ households, high and low values average out, compressing variability to $\sigma_{\bar{x}} = 5.0\text{ kWh}$ ($2$ standard errors above $\mu$), making a sample average above $330\text{ kWh}$ rare ($2.28\%$).

3. **Minimum sample size $n$ for $P(|\bar{x} - \mu| \le 8) \ge 0.95$**:  
   For a two-tailed central probability of $0.95$, each tail has area $0.025$, so $\Phi(z) = 0.9750 \implies z_{0.025} = 1.96$:
   $$z \cdot \frac{\sigma}{\sqrt{n}} \le 8 \implies \frac{1.96 \times 40}{\sqrt{n}} \le 8 \implies \sqrt{n} \ge \frac{78.4}{8} = 9.8 \implies n \ge (9.8)^2 = 96.04$$
   Rounding **up** to guarantee at least $0.95$ probability yields **$n = \mathbf{97}$ households**.

#### 🔍 零容錯檢查點與易錯陷阱
- **核心辨析**：看清題目問的是 **a single household**（除以 $\sigma$）還是 **sample mean of $n$ households**（除以 $\sigma/\sqrt{n}$）；反求樣本數 $96.04$ 即使小數只有 `.04`，也**必須無條件進位為 `97`**！

---

### Q19. Small-Business Supply-Chain Delay Survey (6 points) `[Medium]`

#### ✍️ Submission-Ready English Solution

Given $p = 0.36$ and $n = 225$ (nationwide firms $\implies$ treated as infinite population, $n/N \le 0.05$).

1. **Sampling distribution of $\bar{p}$**:
   - **Normal approximation check**:
     $$np = 225(0.36) = 81 \ge 5, \qquad n(1 - p) = 225(0.64) = 144 \ge 5$$
     Both conditions hold, so $\bar{p}$ is **approximately normally distributed**.
   - **Expected value and standard error**:
     $$E(\bar{p}) = p = \mathbf{0.36}$$
     $$\sigma_{\bar{p}} = \sqrt{\frac{p(1 - p)}{n}} = \sqrt{\frac{0.36 \times 0.64}{225}} = \frac{0.6 \times 0.8}{15} = \frac{0.48}{15} = \mathbf{0.0320}$$
   Thus, $\bar{p} \;\dot{\sim}\; N(0.36,\; 0.0320^2)$.

2. **Probability that $\bar{p}$ is within $\pm 0.048$ of $p$**:
   $$z = \frac{\pm 0.048}{0.0320} = \pm 1.50$$
   From Appendix A, $\Phi(1.50) = 0.9332$ and $\Phi(-1.50) = 1 - 0.9332 = 0.0668$:
   $$P(0.312 \le \bar{p} \le 0.408) = 0.9332 - 0.0668 = \mathbf{0.8664}$$

3. **Probability that at least $72$ firms report delays**:  
   Convert the count of $72$ firms out of $225$ into a sample proportion: $\bar{p} = \dfrac{72}{225} = 0.32$:
   $$z = \frac{0.32 - 0.36}{0.0320} = \frac{-0.04}{0.0320} = -1.25$$
   From Appendix A, $\Phi(-1.25) = 1 - \Phi(1.25) = 1 - 0.8944 = 0.1056$:
   $$P(\bar{p} \ge 0.32) = 1 - P(Z \le -1.25) = 1 - 0.1056 = \mathbf{0.8944}$$

#### 🔍 零容錯檢查點與易錯陷阱
- **關鍵轉換**：期末作業 Q14 貼心幫你算好了 $150/400 = .375$，但實戰期末考通常像本題第 (3) 小題只寫「at least 72 firms」，你必須自己除以 $n = 225$ 轉成 $\bar{p} \ge 0.32$！

---

### Q20. Contactless Payment Fraud-Alert Monitoring (5 points) `[Hard]`

#### ✍️ Submission-Ready English Solution

Given $N = 80{,}000{,}000$, $p = 0.025$, and $n = 24{,}375$.

1. **Sampling distribution of $\bar{p}$ and complete rationale**:
   - **Normality check**:
     $$np = 24{,}375 \times 0.025 = 609.375 \ge 5, \qquad n(1 - p) = 24{,}375 \times 0.975 = 23{,}765.625 \ge 5$$
     Since both $np \ge 5$ and $n(1 - p) \ge 5$, $\bar{p}$ is **approximately normally distributed**.
   - **FPC check**:
     $$\frac{n}{N} = \frac{24{,}375}{80{,}000{,}000} \approx 0.000305 \le 0.05$$
     Since the sampling fraction is well below $5\%$, the finite population correction factor is omitted.
   - **Parameters**:
     $$E(\bar{p}) = p = \mathbf{0.025}$$
     $$\sigma_{\bar{p}} = \sqrt{\frac{0.025(0.975)}{24{,}375}} = \sqrt{\frac{0.024375}{24{,}375}} = \sqrt{0.000001} = \mathbf{0.0010}$$
   Hence, $\bar{p} \;\dot{\sim}\; N(0.025,\; 0.0010^2)$.

2. **Probability that $\bar{p}$ is within $.18\%$ ($\pm 0.0018$) of $p$**:  
   Convert $.18\%$ to decimal form: $0.18\% = 0.0018$:
   $$z = \frac{\pm 0.0018}{0.0010} = \pm 1.80$$
   From Appendix A, $\Phi(1.80) = 0.9641$ and $\Phi(-1.80) = 1 - 0.9641 = 0.0359$:
   $$P(0.0232 \le \bar{p} \le 0.0268) = 0.9641 - 0.0359 = \mathbf{0.9282}$$

3. **Validity of normal approximation for pilot sample $n = 120$**:  
   **No, it is NOT valid.** Checking the required condition:
   $$np = 120 \times 0.025 = \mathbf{3.0 < 5}$$
   Because $np < 5$, the sampling distribution of $\bar{p}$ remains noticeably right-skewed rather than approximately normal (a minimum sample size of $n \ge 5 / 0.025 = 200$ would be required).

#### 🔍 零容錯檢查點與易錯陷阱
- **雙重陷阱**：① `.18%` $= 0.18\% = \mathbf{0.0018}$（千萬別看漏 `%` 寫成 `0.18` 或 `0.018`！）；② 即使 $n = 120 > 30$，只要 $p$ 很小導致 $np < 5$，**樣本比例 $\bar{p}$ 就不能用常態逼近**！

---

## 🏆 配分標準與自評等級指南 (Scoring Rubric & Grade Tiers)

- **Part I（單選題 Q1–Q5，每題 3 分，共 15 分）**：零容錯計分，答對得 3 分，答錯或未答 0 分。
- **Part II（綜合計算與應用大題 Q6–Q20，共 85 分）**：
  - **全對（100% 題分）**：完整列出機率分配/前提條件檢驗（如 PMF 兩公理、FPC $n/N$ 判斷、$np \ge 5$ 雙門檻）、正確標準化公式與 $z$ 值，且最終數值精確無誤（查 Z 表值或計算機精確值皆可得分）。
  - **部分對（50% 題分）**：公式列式與標準化邏輯正確，但發生單一算術粗心（如漏將分鐘換秒、未做無條件進位、或漏寫百分比符號）。
  - **錯誤（0 分）**：核心公式套錯（如把變異數除以 $n$、忘記除以 $\sqrt{n}$、漏乘必要的 FPC、或將 PDF 當作 CDF 代入）。

| 總分區間 | 實力評級 | 考前最後衝刺行動建議 |
| :---: | :---: | :--- |
| **90 – 100 分** | 🌟 **A+ 頂標穩拿** | 已完全掌握作業與講義 PPT 所有隱藏延伸題！考前只需複習無條件進位與單位換算清單。 |
| **80 – 89 分** | 🟢 **A 穩定通過** | 核心計算沒問題，通常扣分在 FPC 切換（$n/N > 0.05$）、卜瓦松–指數對偶或條件重正規化，針對錯題重算一遍即可破 90。 |
| **70 – 79 分** | 🟡 **B 邊緣警戒** | 容易混淆 $\sigma$ vs. $\sigma_{\bar{x}}$、或忘記二項/卜瓦松餘事件含 $f(0)$；請立即對照本詳解表重讀對應教材小節。 |
| **< 70 分** | 🔴 **高危急救區** | 請優先熟背 Ch5–Ch7 公式速記表與期末作業 16 題標準流程，切勿跳步心算。 |

