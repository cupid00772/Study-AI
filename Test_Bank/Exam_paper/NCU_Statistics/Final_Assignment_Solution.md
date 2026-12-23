# 統計學期末作業完整詳解 (2026 Statistics — Final Assignment)

> 📚 **關聯課程**：國立中央大學 (NCU) 統計學（MT2041E，黃子菱 教授）  
> 📄 **原始題本**：[2026 Statistics—Final Assignment.pdf](../../../Reference/NCU_Classes/統計學/上學期/2026%20Statistics%E2%80%94Final%20Assignment.pdf)  
> 📑 **關聯教材**：[Chapter 5 (離散機率分配)](../../../Study_Materials/統計學/Chapter_5_教材.md) ｜ [Chapter 6 (連續機率分配)](../../../Study_Materials/統計學/Chapter_6_教材.md) ｜ [Chapter 7 (抽樣與抽樣分配)](../../../Study_Materials/統計學/Chapter_7_教材.md)  
> 🏷️ **涵蓋範圍**：Ch5（Q1–Q6）、Ch6（Q7–Q10）、Ch7（Q11–Q16），共 16 大題  
> 🧮 **驗算標準**：全題經 Python 精確驗算；常態查表題以標準常態表（$z$ 取小數第 2 位，機率取 4 位）為主答案，並於括號內附精確計算值對照。

---

## 📊 全 16 題快速答案總表 (Quick Answer Summary)

| 題號 | 章節主題 | 各小題最終答案（Z 表 4 位小數為主 / 括號內為精確值） |
| :---: | :--- | :--- |
| **Q1** | Ch5 離散均勻分配 | **1)** $f(x)=0.25\ge 0$ 且 $\sum f(x)=1$；**2)** `0.25`；**3)** `0.50` |
| **Q2** | Ch5 經驗離散分配 | **1)** `1.3087`（四捨五入 $f(x)$ 版 `1.3085`）；**2)** `1.7104`（四捨五入版 `1.7103`）；**3)** `2.0447` |
| **Q3** | Ch5 投資組合與相關係數 | **1)** $\sigma_x=5\%, \sigma_y=1\%$，**Stock 1** 風險較高；**2)** $\rho_{xy} = -0.60$（中度負線性相關） |
| **Q4** | Ch5 二項分配 | **1)** `19.7` 人；**2)** $\text{Var}(x) = 11.9382$，$\sigma \approx 3.4552$（`3.46`） |
| **Q5** | Ch5 卜瓦松分配 | **1)** `0.2240`；**2)** `0.5768`（精確 `0.576810`） |
| **Q6** | Ch5 超幾何分配（撲克牌） | **1)** `0.0399`（`0.039930`）；**2)** `0.2995`（`0.299474`）；**3)** `0.6588`（`0.658842`）；**4)** `0.3412`（`0.341158`） |
| **Q7** | Ch6 連續均勻分配 | **1)** `0.50`；**2)** `0.25`；**3)** `130 minutes`（`2 hours, 10 minutes`） |
| **Q8** | Ch6 常態分配（家庭所得） | **1)** `0.2389`（`0.2374`）；**2)** `0.2089`（`0.2091`）；**3)** `\$119,111`（`\$119,163.44`） |
| **Q9** | Ch6 常態分配（考試成績） | **1)** `3.59%`（`3.61%`）；**2)** `48.18%`（`48.10%`）；**3)** $\approx 0$（精確 $5.36 \times 10^{-9}$） |
| **Q10** | Ch6 指數分配（等候時間） | **1)** $f(x)=\frac{1}{26}e^{-x/26}\;(x\ge 0)$；**2)** `0.2462`；**3)** `0.0099` |
| **Q11** | Ch7 點估計量 | **1)** $\bar{x} = 82$；**2)** $s \approx 9.6389$（`9.64`，$s^2 \approx 92.9091$） |
| **Q12** | Ch7 $\bar{x}$ 抽樣分配與 FPC | **1)** 不含 FPC `1.2965`，含 FPC `1.2902`；**2)** **No**（$n/N=0.01 \le 0.05$）；**3)** `0.8764`（精確 `0.8771`；含 FPC `0.8788`） |
| **Q13** | Ch7 $\bar{p}$ 抽樣分配（吸菸率） | **1)** 近似常態，$E(\bar{p})=0.15$，$\sigma_{\bar{p}} \approx 0.0230$（`0.023049`）；**2)** `0.9182`（精確 `0.9173`） |
| **Q14** | Ch7 $\bar{p}$ 抽樣分配（電話調查） | **單題)** $E(\bar{p})=0.40$，$\sigma_{\bar{p}} \approx 0.0245$，$z=-1.02 \implies$ `0.8461`（精確 `0.8463`） |
| **Q15** | Ch7 $\bar{p}$ 抽樣分配（交通罰單） | **1)** 近似常態，$E(\bar{p})=0.15$，$\sigma_{\bar{p}} \approx 0.0292$（`0.029155`）；**2)** `0.6970`（精確 `0.6965`） |
| **Q16** | Ch7 $\bar{p}$ 抽樣分配（USPS） | **1)** 近似常態、免 FPC，$E(\bar{p})=0.043$，$\sigma_{\bar{p}} \approx 0.0006$；**2)** `0.9050`（精確 `0.9043`） |

---

## 📝 各題逐題完整解答 (Step-by-Step Solutions)

> 💡 **使用說明**：每題皆提供可直接抄寫繳交的 **English Solution**，以及幫助考前複習的 **中文觀念解析與易錯提醒**。

---

### Q1. Mailing Machine Maintenance (Ch5: Discrete Uniform Distribution)

**Problem Statement**:  
A technician provides maintenance for mailing machines at companies in the Phoenix area. Depending on the type of malfunction, the service call can take 1, 2, 3, or 4 hours. The different types of malfunctions occur at about the same frequency.  

1) Show that your probability distribution satisfies the conditions required for a discrete probability function. (4 points)  
2) What is the probability a service call will take three hours? (2 points)  
3) A service call has just come in, but the type of malfunction is unknown. It is 3:00 p.m. and service technicians usually get off at 5:00 p.m. What is the probability the service technician will have to work overtime to fix the machine today? (2 points)

#### ✍️ Submission-Ready English Solution

Let $x$ be the random variable representing the duration (in hours) of a service call, where $x \in \{1, 2, 3, 4\}$. Since the different types of malfunctions occur at about the same frequency, each value is equally likely, giving a discrete uniform probability distribution:

$$f(x) = \frac{1}{4} = 0.25, \quad x = 1, 2, 3, 4$$

| $x$ (Hours) | $f(x) = P(X = x)$ |
| :---: | :---: |
| $1$ | $0.25$ |
| $2$ | $0.25$ |
| $3$ | $0.25$ |
| $4$ | $0.25$ |
| **Total** | **$1.00$** |

1. **Verification of discrete probability function conditions**:  
   - **Non-negativity**: $f(x) = 0.25 \ge 0$ for every $x \in \{1, 2, 3, 4\}$.  
   - **Sum to 1**: $\sum_{x=1}^{4} f(x) = f(1) + f(2) + f(3) + f(4) = 0.25 + 0.25 + 0.25 + 0.25 = 1$.  
   Since both required conditions are satisfied, $f(x)$ is a valid discrete probability function.

2. **Probability that a service call takes three hours**:
   $$P(x = 3) = f(3) = \mathbf{0.25}$$

3. **Probability of working overtime**:  
   From 3:00 p.m. to 5:00 p.m. there are $5 - 3 = 2$ hours remaining in the regular workday. The technician will have to work overtime if the service call takes **more than 2 hours** (i.e., $x = 3$ or $x = 4$):
   $$P(\text{overtime}) = P(x > 2) = f(3) + f(4) = 0.25 + 0.25 = \mathbf{0.50}$$

#### 💡 中文觀念解析與易錯提醒

- **關鍵考點**：離散機率質量函數（PMF）的兩大公理：$f(x) \ge 0$ 與 $\sum f(x) = 1$（對應教材 [5.2 節](../../../Study_Materials/統計學/Chapter_5_教材.md#sec-2)）。
- **易錯提醒**：第 (1) 小題佔 4 分，務必同時寫出機率分布表（或定義式 $f(x)=0.25$）並逐條檢驗兩個條件；第 (3) 小題若恰好耗時 2 小時（5:00 p.m. 準時完工）**不算加班**，因此是 $x > 2$（即 $x \in \{3, 4\}$），不是 $x \ge 2$。

---

### Q2. Coffee Consumption Poll (Ch5: Empirical Discrete Probability Distribution, Expected Value & Variance)

**Problem Statement**:  
In Gallup's Annual Consumption Habits Poll, telephone interviews were conducted for a random sample of 1014 adults aged 18 and over. One of the questions was, "How many cups of coffee, if any, do you drink on an average day?" The following table shows the results obtained (Gallup website).  
Define a random variable $x$ = number of cups of coffee consumed on an average day. Let $x = 4$ represent four or more cups.  

| Number of Cups per Day ($x$) | Number of Responses |
| :---: | :---: |
| 0 | 365 |
| 1 | 264 |
| 2 | 193 |
| 3 | 91 |
| 4 or more ($x=4$) | 101 |

1) Compute the expected value of $x$. (2 points)  
2) Compute the variance of $x$. (2 points)  
3) Suppose we are only interested in adults who drink at least one cup of coffee on an average day. For this group, let $y$ = the number of cups of coffee consumed on an average day. Compute the expected value of $y$. (2 points)

#### ✍️ Submission-Ready English Solution

Total sample size: $N = 365 + 264 + 193 + 91 + 101 = 1014$.  
Using relative frequencies, the probability distribution of $x$ is:

| $x$ | Frequency | $f(x) = \text{Freq}/1014$ | $x f(x)$ | $x^2 f(x)$ |
| :---: | :---: | :---: | :---: | :---: |
| $0$ | $365$ | $365/1014 \approx 0.3600$ | $0.0000$ | $0.0000$ |
| $1$ | $264$ | $264/1014 \approx 0.2604$ | $0.2604$ | $0.2604$ |
| $2$ | $193$ | $193/1014 \approx 0.1903$ | $0.3807$ | $0.7613$ |
| $3$ | $91$ | $91/1014 \approx 0.0897$ | $0.2692$ | $0.8077$ |
| $4$ | $101$ | $101/1014 \approx 0.0996$ | $0.3984$ | $1.5937$ |
| **Total** | **$1014$** | **$1.0000$** | **$1327/1014 \approx 1.3087$** | **$3471/1014 \approx 3.4231$** |

1. **Expected value of $x$**:
   $$E(x) = \mu = \sum x f(x) = \frac{0(365) + 1(264) + 2(193) + 3(91) + 4(101)}{1014} = \frac{1327}{1014} \approx \mathbf{1.3087}\text{ cups}$$
   *(Note: If computed directly from 4-decimal rounded probabilities $f(x)$, $E(x) \approx 1.3085$.)*

2. **Variance of $x$**:
   $$E(x^2) = \sum x^2 f(x) = \frac{0^2(365) + 1^2(264) + 2^2(193) + 3^2(91) + 4^2(101)}{1014} = \frac{3471}{1014} \approx 3.423077$$
   $$\text{Var}(x) = \sigma^2 = E(x^2) - [E(x)]^2 = \frac{3471}{1014} - \left(\frac{1327}{1014}\right)^2 \approx 3.423077 - 1.712640 \approx \mathbf{1.7104}$$
   *(Note: Using 4-decimal rounded probabilities yields $\text{Var}(x) \approx 1.7103$; standard deviation $\sigma \approx 1.3078$.)*

3. **Expected value of $y$ (adults drinking at least 1 cup per day, $x \ge 1$)**:  
   The restricted group has $1014 - 365 = 649$ adults ($264 + 193 + 91 + 101 = 649$).  
   The conditional probability distribution of $y \in \{1, 2, 3, 4\}$ is:
   $$f(1) = \frac{264}{649} \approx 0.4068, \quad f(2) = \frac{193}{649} \approx 0.2974, \quad f(3) = \frac{91}{649} \approx 0.1402, \quad f(4) = \frac{101}{649} \approx 0.1556$$
   $$E(y) = \sum y f(y) = \frac{1(264) + 2(193) + 3(91) + 4(101)}{649} = \frac{1327}{649} \approx \mathbf{2.0447}\text{ cups}$$
   *(Equivalently, $E(y) = \dfrac{E(x)}{P(x \ge 1)} = \dfrac{1327/1014}{649/1014} = \dfrac{1327}{649} \approx 2.0447$.)*

#### 💡 中文觀念解析與易錯提醒

- **關鍵考點**：經驗機率分配之 $E(X)$ 與簡化變異數公式 $\text{Var}(X) = E(X^2) - [E(X)]^2$（對應教材 [5.3 節](../../../Study_Materials/統計學/Chapter_5_教材.md#sec-3)），以及條件機率分配的期望值重正規化（分母從 $1014$ 縮小為 $649$）。
- **易錯提醒**：第 (3) 小題絕不能直接拿原表的 $f(x)$ 去加權（那樣分母還是 $1014$，總和不到 1）；必須先剔除 $x=0$ 的 365 人，重新以 $649$ 為分母計算條件機率。

---

### Q3. Stock Portfolio Risk and Correlation (Ch5: Bivariate Distributions & Covariance)

**Problem Statement**:  
A person is interested in constructing a portfolio. Two stocks are being considered. Let $x$ = percent return for an investment in stock 1, and $y$ = percent return for an investment in stock 2. The expected return and variance for stock 1 are $E(x) = 8.45\%$ and $\text{Var}(x) = 25$. The expected return and variance for stock 2 are $E(y) = 3.20\%$ and $\text{Var}(y) = 1$. The covariance between the returns is $\sigma_{xy} = -3$.  

1) Using the standard deviation as a measure of risk, which of these stocks is the riskier investment? (2 points)  
2) Compute the correlation coefficient for $x$ and $y$ and comment on the relationship between the returns for the two stocks. (4 points)

#### ✍️ Submission-Ready English Solution

1. **Standard deviations and risk comparison**:
   $$\sigma_x = \sqrt{\text{Var}(x)} = \sqrt{25} = \mathbf{5\%}$$
   $$\sigma_y = \sqrt{\text{Var}(y)} = \sqrt{1} = \mathbf{1\%}$$
   Since $\sigma_x = 5\% > \sigma_y = 1\%$, **Stock 1 ($x$) is the riskier investment** because its returns have greater variability around the expected return.

2. **Correlation coefficient and interpretation**:
   $$\rho_{xy} = \frac{\sigma_{xy}}{\sigma_x \sigma_y} = \frac{-3}{5 \times 1} = \mathbf{-0.60}$$
   **Comment**: A correlation coefficient of $\rho_{xy} = -0.60$ indicates a **moderate negative linear relationship** between the returns of Stock 1 and Stock 2. When Stock 1 experiences above-average returns, Stock 2 tends to experience below-average returns (and vice versa). Therefore, combining these two stocks in a portfolio can help **diversify and reduce overall portfolio risk**.

#### 💡 中文觀念解析與易錯提醒

- **關鍵考點**：標準差為變異數開根號 $\sigma = \sqrt{\text{Var}}$，相關係數 $\rho_{xy} = \frac{\sigma_{xy}}{\sigma_x \sigma_y}$（對應教材 [5.4 節](../../../Study_Materials/統計學/Chapter_5_教材.md#sec-4)）。
- **易錯提醒**：計算 $\rho_{xy}$ 的分母必須放**標準差** $\sigma_x \sigma_y = 5 \times 1 = 5$，切勿誤代入變異數 $25 \times 1$！

---

### Q4. College Degree Attainment (Ch5: Binomial Distribution)

**Problem Statement**:  
PBS News Hour reported in 2014 that 39.4% of Americans between the ages of 25 and 64 have at least a two-year college degree (PBS website). Assume that 50 Americans between the ages of 25 and 64 are selected randomly.  

1) What is the expected number of people with at least a two-year college degree? (2 points)  
2) What are the variance and standard deviation for the number of people with at least a two-year college degree? (4 points)

#### ✍️ Submission-Ready English Solution

Let $x$ be the number of people in the sample with at least a two-year college degree. Since there are $n = 50$ independent trials with constant success probability $p = 0.394$, $x$ follows a binomial distribution: $x \sim \text{Binomial}(n = 50,\; p = 0.394)$.

1. **Expected value**:
   $$E(x) = np = 50 \times 0.394 = \mathbf{19.7}\text{ people}$$

2. **Variance and standard deviation**:
   $$\text{Var}(x) = \sigma^2 = np(1 - p) = 50 \times 0.394 \times (1 - 0.394) = 50 \times 0.394 \times 0.606 = \mathbf{11.9382}$$
   $$\sigma = \sqrt{\text{Var}(x)} = \sqrt{11.9382} \approx \mathbf{3.4552}\text{ people (or } 3.46\text{)}$$

#### 💡 中文觀念解析與易錯提醒

- **關鍵考點**：二項分配期望值 $E(X) = np$、變異數 $\text{Var}(X) = np(1-p)$（對應教材 [5.5 節](../../../Study_Materials/統計學/Chapter_5_教材.md#sec-5)）。
- **易錯提醒**：期望值 `19.7` **不需要**四捨五入為整數 `20`，期望值是長期平均概念，保留小數即可。

---

### Q5. Bank Customer Arrivals (Ch5: Poisson Distribution)

**Problem Statement**:  
Customer arrivals at a bank are random and independent; the probability of an arrival in any one-minute period is the same as the probability of an arrival in any other one-minute period. Answer the following questions, assuming a mean arrival rate of three customers per minute.  

1) What is the probability of exactly three arrivals in a one-minute period? (2 points)  
2) What is the probability of at least three arrivals in a one-minute period? (2 points)

#### ✍️ Submission-Ready English Solution

Let $x$ be the number of customer arrivals in a one-minute period. Because arrivals are random, independent, and occur at a constant mean rate $\mu = 3$ per minute, $x$ follows a Poisson distribution with PMF:
$$f(x) = \frac{\mu^x e^{-\mu}}{x!} = \frac{3^x e^{-3}}{x!}, \quad x = 0, 1, 2, \dots$$

1. **Probability of exactly three arrivals**:
   $$P(x = 3) = f(3) = \frac{3^3 e^{-3}}{3!} = \frac{27 \times e^{-3}}{6} = 4.5 e^{-3} \approx 4.5 \times 0.049787 \approx \mathbf{0.2240}$$

2. **Probability of at least three arrivals ($x \ge 3$)**:  
   Using the complement rule, $P(x \ge 3) = 1 - P(x \le 2) = 1 - [f(0) + f(1) + f(2)]$:
   - $f(0) = \dfrac{3^0 e^{-3}}{0!} = e^{-3} \approx 0.0498$ (`0.049787`)
   - $f(1) = \dfrac{3^1 e^{-3}}{1!} = 3 e^{-3} \approx 0.1494$ (`0.149361`)
   - $f(2) = \dfrac{3^2 e^{-3}}{2!} = 4.5 e^{-3} \approx 0.2240$ (`0.224042`)

   $$P(x \ge 3) = 1 - (0.049787 + 0.149361 + 0.224042) = 1 - 0.423190 = \mathbf{0.5768}$$
   *(Using 4-decimal intermediate values: $1 - (0.0498 + 0.1494 + 0.2240) = 1 - 0.4232 = 0.5768$.)*

#### 💡 中文觀念解析與易錯提醒

- **關鍵考點**：卜瓦松分配滿足「各等長區間發生機率相同」與「不相交區間彼此獨立」兩條件，利用餘事件 $1 - P(X \le 2)$ 求解右尾（對應教材 [5.6 節](../../../Study_Materials/統計學/Chapter_5_教材.md#sec-6)）。
- **易錯提醒**：$P(x \ge 3)$ 的補集是 $x \le 2$（包含 $0, 1, 2$），千萬不可漏掉 $f(0)$，也不可誤把 $f(3)$ 減掉！

---

### Q6. Five-Card Poker Hand (Ch5: Hypergeometric Distribution)

**Problem Statement**:  
A deck of playing cards contains 52 cards, four of which are aces. What is the probability that the deal of a five-card poker hand provides?  

1) A pair of aces? (2 points)  
2) Exactly one ace? (2 points)  
3) No aces? (2 points)  
4) At least one ace? (2 points)

#### ✍️ Submission-Ready English Solution

Since 5 cards are dealt **without replacement** from a finite deck of $N = 52$ cards containing $r = 4$ aces (and $N - r = 48$ non-aces), let $x$ be the number of aces in the $n = 5$ card hand. Then $x$ follows a hypergeometric distribution:
$$f(x) = \frac{\binom{r}{x}\binom{N - r}{n - x}}{\binom{N}{n}} = \frac{\binom{4}{x}\binom{48}{5 - x}}{\binom{52}{5}}$$
where $\binom{52}{5} = \dfrac{52 \times 51 \times 50 \times 49 \times 48}{5 \times 4 \times 3 \times 2 \times 1} = 2{,}598{,}960$.

1. **A pair of aces ($x = 2$)**:
   $$f(2) = \frac{\binom{4}{2}\binom{48}{3}}{\binom{52}{5}} = \frac{6 \times 17{,}296}{2{,}598{,}960} = \frac{103{,}776}{2{,}598{,}960} \approx \mathbf{0.0399}\quad (\text{exact: } 0.039930)$$

2. **Exactly one ace ($x = 1$)**:
   $$f(1) = \frac{\binom{4}{1}\binom{48}{4}}{\binom{52}{5}} = \frac{4 \times 194{,}580}{2{,}598{,}960} = \frac{778{,}320}{2{,}598{,}960} \approx \mathbf{0.2995}\quad (\text{exact: } 0.299474)$$

3. **No aces ($x = 0$)**:
   $$f(0) = \frac{\binom{4}{0}\binom{48}{5}}{\binom{52}{5}} = \frac{1 \times 1{,}712{,}304}{2{,}598{,}960} = \frac{1{,}712{,}304}{2{,}598{,}960} \approx \mathbf{0.6588}\quad (\text{exact: } 0.658842)$$

4. **At least one ace ($x \ge 1$)**:
   $$P(x \ge 1) = 1 - P(x = 0) = 1 - 0.658842 \approx \mathbf{0.3412}\quad (\text{exact: } 0.341158)$$

#### 💡 中文觀念解析與易錯提醒

- **關鍵考點**：有限母體**不放回抽樣**屬於超幾何分配（對應教材 [5.7 節](../../../Study_Materials/統計學/Chapter_5_教材.md#sec-7)）；$n/N = 5/52 \approx 9.62\% > 5\%$，因此**不可**用二項分配逼近，必須使用精確超幾何組合數公式。
- **易錯提醒**：「A pair of aces」在五張牌中代表**剛好兩張 A**（其餘三張從 48 張非 A 中選出），而非「至少兩張 A」。

---

### Q7. Delta Airlines Flight Time (Ch6: Continuous Uniform Distribution)

**Problem Statement**:  
Delta Airlines quotes a flight time of 2 hours, 5 minutes for its flights from Cincinnati to Tampa. Suppose we believe that actual flight times are uniformly distributed between 2 hours and 2 hours, 20 minutes.  

1) What is the probability that the flight will be no more than 5 minutes late? (2 points)  
2) What is the probability that the flight will be more than 10 minutes late? (2 points)  
3) What is the expected flight time? (2 points)

#### ✍️ Submission-Ready English Solution

Convert all times to minutes. The quoted flight time is $125$ minutes (2 hours, 5 minutes).  
Let $x$ be the actual flight time in minutes. Then $x \sim \text{Uniform}(a = 120,\; b = 140)$, with PDF:
$$f(x) = \begin{cases} \dfrac{1}{140 - 120} = \dfrac{1}{20} = 0.05, & 120 \le x \le 140 \\ 0, & \text{elsewhere} \end{cases}$$

1. **No more than 5 minutes late**:  
   Being no more than 5 minutes late than the quoted 125 minutes means $x \le 125 + 5 = 130$ minutes:
   $$P(120 \le x \le 130) = \frac{130 - 120}{140 - 120} = \frac{10}{20} = \mathbf{0.50}$$

2. **More than 10 minutes late**:  
   Being more than 10 minutes late than 125 minutes means $x > 125 + 10 = 135$ minutes:
   $$P(135 < x \le 140) = \frac{140 - 135}{140 - 120} = \frac{5}{20} = \mathbf{0.25}$$

3. **Expected flight time**:
   $$E(x) = \frac{a + b}{2} = \frac{120 + 140}{2} = \mathbf{130\text{ minutes}}\text{ (or } \mathbf{2\text{ hours, } 10\text{ minutes}}\text{)}$$

#### 💡 中文觀念解析與易錯提醒

- **關鍵考點**：連續均勻分配 $U(a, b)$ 之機率等於「子區間寬度 / 總寬度」，期望值為區間中點 $(a+b)/2$（對應教材 [6.2 節](../../../Study_Materials/統計學/Chapter_6_教材.md#sec-2)）。
- **易錯提醒**：看清題目基準！**表定飛行時間是 2 小時 5 分（125 分鐘）**，不是 2 小時（120 分鐘）；所以遲到 5 分鐘以內是 $\le 130$ 分、遲到超過 10 分鐘是 $> 135$ 分。

---

### Q8. Maryland Household Income (Ch6: Normal Distribution & Inverse Normal)

**Problem Statement**:  
According to Money magazine, Maryland had the highest median annual household income of any state in 2018 at \$75,847. Assume that annual household income in Maryland follows a normal distribution with a median of \$75,847 and standard deviation of \$33,800.  

1) What is the probability that a household in Maryland has an annual income of \$100,000 or more? (2 points)  
2) What is the probability that a household in Maryland has an annual income between \$50,000 and \$70,000? (2 points)  
3) What is the annual income of a household in the 90th percentile of annual household income in Maryland? (2 points)

#### ✍️ Submission-Ready English Solution

Since the normal distribution is symmetric, its mean equals its median: $\mu = 75{,}847$ dollars and $\sigma = 33{,}800$ dollars. Let $x \sim N(75{,}847,\; 33{,}800^2)$.

1. **Probability of annual income of \$100,000 or more**:
   $$z = \frac{100{,}000 - 75{,}847}{33{,}800} = \frac{24{,}153}{33{,}800} \approx 0.7146 \approx 0.71$$
   Using the standard normal table, $\Phi(0.71) = P(Z \le 0.71) = 0.7611$:
   $$P(x \ge 100{,}000) = 1 - P(Z \le 0.71) = 1 - 0.7611 = \mathbf{0.2389}\quad (\text{exact without rounding } z\text{: } 0.2374)$$

2. **Probability of annual income between \$50,000 and \$70,000**:
   $$z_1 = \frac{50{,}000 - 75{,}847}{33{,}800} = \frac{-25{,}847}{33{,}800} \approx -0.7647 \approx -0.76$$
   $$z_2 = \frac{70{,}000 - 75{,}847}{33{,}800} = \frac{-5{,}847}{33{,}800} \approx -0.1730 \approx -0.17$$
   From the Z-table, $\Phi(-0.17) = 0.4325$ and $\Phi(-0.76) = 0.2236$:
   $$P(50{,}000 \le x \le 70{,}000) = \Phi(-0.17) - \Phi(-0.76) = 0.4325 - 0.2236 = \mathbf{0.2089}\quad (\text{exact: } 0.2091)$$

3. **90th percentile of annual household income**:  
   We seek $x$ such that $P(X \le x) = 0.90$. From the standard normal table, the $z$-value with cumulative left-tail area closest to $0.9000$ is $z = 1.28$ (since $\Phi(1.28) = 0.8997$; exact $z_{0.10} \approx 1.2816$):
   $$x = \mu + z\sigma = 75{,}847 + 1.28(33{,}800) = 75{,}847 + 43{,}264 = \mathbf{\$119,111}\quad (\text{exact: }\mathbf{\$119,163.44})$$

#### 💡 中文觀念解析與易錯提醒

- **關鍵考點**：常態分配對稱性使「平均數 = 中位數 = 眾數」，以及標準化 $z = \frac{x-\mu}{\sigma}$ 正反查表（對應教材 [6.3](../../../Study_Materials/統計學/Chapter_6_教材.md#sec-3) 與 [6.4 節](../../../Study_Materials/統計學/Chapter_6_教材.md#sec-4)）。
- **易錯提醒**：第 (2) 小題兩個端點都在平均數左側，因此兩個 $z$ 值都是**負數**，區間機率為「較大的左尾 $\Phi(-0.17)$ 減去較小的左尾 $\Phi(-0.76)$」，別把正負號看反。

---

### Q9. Multiple-Choice Examination Scores (Ch6: Normal Distribution Comparison)

**Problem Statement**:  
Consider a multiple-choice examination with 50 questions. Assume that the examination scores of students who have done their homework and attended lectures are normally distributed with a mean of 37.5 and a standard deviation of 3.06.  

1) A student must obtain a score of 43 or higher to receive a grade of A. What percentage of these students will receive a grade of A? (2 points)  
2) A student who obtains a score between 35 and 39 will receive a grade of C. What percentage of these students will receive a grade of C? (2 points)  
3) Assume that the examination scores of students who have neither attended lectures nor completed their homework are normally distributed with a mean of 12.5 and a standard deviation of 3.06. What is the probability that such a student will obtain a score of 30 or higher and pass the examination? (2 points)

#### ✍️ Submission-Ready English Solution

1. **Percentage receiving a grade of A ($x \ge 43$)**:  
   Given $x \sim N(\mu = 37.5,\; \sigma^2 = 3.06^2)$:
   $$z = \frac{43 - 37.5}{3.06} = \frac{5.5}{3.06} \approx 1.7974 \approx 1.80$$
   From the Z-table, $\Phi(1.80) = 0.9641$:
   $$P(x \ge 43) = 1 - \Phi(1.80) = 1 - 0.9641 = 0.0359 = \mathbf{3.59\%}\quad (\text{exact: } 3.61\%)$$

2. **Percentage receiving a grade of C ($35 \le x \le 39$)**:
   $$z_1 = \frac{35 - 37.5}{3.06} = \frac{-2.5}{3.06} \approx -0.8170 \approx -0.82$$
   $$z_2 = \frac{39 - 37.5}{3.06} = \frac{1.5}{3.06} \approx 0.4902 \approx 0.49$$
   From the Z-table, $\Phi(0.49) = 0.6879$ and $\Phi(-0.82) = 0.2061$:
   $$P(35 \le x \le 39) = \Phi(0.49) - \Phi(-0.82) = 0.6879 - 0.2061 = 0.4818 = \mathbf{48.18\%}\quad (\text{exact: } 48.10\%)$$

3. **Probability that a non-attending/no-homework student passes ($y \ge 30$)**:  
   Given $y \sim N(\mu = 12.5,\; \sigma^2 = 3.06^2)$:
   $$z = \frac{30 - 12.5}{3.06} = \frac{17.5}{3.06} \approx 5.7190 \approx 5.72$$
   Because $z = 5.72$ lies far beyond standard Z-table limits (e.g., $z > 3.09$ or $z > 3.5$), the upper-tail probability is **virtually zero**:
   $$P(y \ge 30) = P(Z \ge 5.72) \approx \mathbf{0}\quad (\text{exact: } 5.36 \times 10^{-9})$$

#### 💡 中文觀念解析與易錯提醒

- **關鍵考點**：題目已明確假設考試分數服從常態分配（對應 Anderson 14e Chapter 6 課本習題），直接對目標分數標準化查 Z 表即可，無需另做二項分配之連續性校正。
- **易錯提醒**：第 (1)、(2) 小題題目問的是 **What percentage**，記得將小數乘以 $100\%$ 表達為百分比（`3.59%`、`48.18%`）；第 (3) 小題 $z \approx 5.72$ 遠超過標準常態表上界，寫「virtually 0（趨近於 0）」最符合標準教科書答案格式。

---

### Q10. Kroger Que-Vision Waiting Time (Ch6: Exponential Distribution)

**Problem Statement**:  
Do you find waiting in line inconvenient? The supermarket chain Kroger has implemented computer simulation and information technology to minimize the average wait time for customers across its 2300 stores. Through the utilization of a novel system named Que-Vision, enabling Kroger to enhance the accuracy of predicting when shoppers will be checking out, the company successfully reduced the average customer waiting time to a mere 26 seconds.  

1) Assume that Kroger waiting times are exponentially distributed. Show the probability density function of waiting time at Kroger. (2 points)  
2) What is the probability that a customer will have to wait between 15 and 30 seconds? (2 points)  
3) What is the probability that a customer will have to wait more than 2 minutes? (2 points)

#### ✍️ Submission-Ready English Solution

Let $x$ be the customer waiting time in **seconds**, with mean $\mu = 26$ seconds.

1. **Probability density function (PDF)**:
   $$f(x) = \begin{cases} \dfrac{1}{26} e^{-x/26}, & x \ge 0 \\ 0, & x < 0 \end{cases}$$

2. **Probability of waiting between 15 and 30 seconds**:  
   Using the exponential CDF $F(x) = P(X \le x) = 1 - e^{-x/26}$:
   $$P(15 \le x \le 30) = F(30) - F(15) = \left(1 - e^{-30/26}\right) - \left(1 - e^{-15/26}\right) = e^{-15/26} - e^{-30/26}$$
   $$= e^{-0.576923} - e^{-1.153846} \approx 0.561624 - 0.315421 = \mathbf{0.2462}$$

3. **Probability of waiting more than 2 minutes**:  
   Convert 2 minutes to seconds: $2\text{ minutes} = 120\text{ seconds}$ (to match the unit of $\mu = 26$ seconds):
   $$P(x > 120) = 1 - F(120) = e^{-120/26} = e^{-4.615385} \approx \mathbf{0.0099}\quad (\text{exact: } 0.009898)$$

#### 💡 中文觀念解析與易錯提醒

- **關鍵考點**：指數分配 PDF $f(x)=\frac{1}{\mu}e^{-x/\mu}$ 與 CDF $F(x)=1-e^{-x/\mu}$（對應教材 [6.5 節](../../../Study_Materials/統計學/Chapter_6_教材.md#sec-5)）。
- **易錯提醒**：第 (3) 小題一定要把 **2 minutes 換算成 120 seconds**，若直接代入 $x = 2$ 會與 $\mu = 26$ 秒單位衝突而算錯！

---

### Q11. Pinot Noir Wine Scores (Ch7: Point Estimation)

**Problem Statement**:  
According to Wine-Searcher, wine critics generally use a wine-scoring scale to communicate their opinions on the relative quality of wines. Wine scores range from 0 to 100, with a score of 95–100 indicating a great wine, 90–94 indicating an outstanding wine, 85–89 indicating a very good wine, 80–84 indicating a good wine, 75–79 indicating a mediocre wine, and below 75 indicating that the wine is not recommended. Random ratings of a pinot noir recently produced by a newly established vineyard in 2018 follow:  
`87, 91, 86, 82, 72, 91, 60, 77, 80, 79, 83, 96`  

1) Develop a point estimate of mean wine score for this pinot noir. (2 points)  
2) Develop a point estimate of the standard deviation for wine scores received by this pinot noir. (2 points)

#### ✍️ Submission-Ready English Solution

Sample size $n = 12$.

1. **Point estimate of the population mean ($\bar{x}$)**:
   $$\sum_{i=1}^{12} x_i = 87 + 91 + 86 + 82 + 72 + 91 + 60 + 77 + 80 + 79 + 83 + 96 = 984$$
   $$\bar{x} = \frac{\sum_{i=1}^{n} x_i}{n} = \frac{984}{12} = \mathbf{82}$$

2. **Point estimate of the population standard deviation ($s$)**:  
   Compute the sum of squared deviations from $\bar{x} = 82$:
   $$\begin{aligned}
   \sum_{i=1}^{12} (x_i - \bar{x})^2 &= (87-82)^2 + (91-82)^2 + (86-82)^2 + (82-82)^2 + (72-82)^2 + (91-82)^2 \\
   &\quad + (60-82)^2 + (77-82)^2 + (80-82)^2 + (79-82)^2 + (83-82)^2 + (96-82)^2 \\
   &= 25 + 81 + 16 + 0 + 100 + 81 + 484 + 25 + 4 + 9 + 1 + 196 = 1022
   \end{aligned}$$
   $$s^2 = \frac{\sum_{i=1}^{n} (x_i - \bar{x})^2}{n - 1} = \frac{1022}{12 - 1} = \frac{1022}{11} \approx 92.9091$$
   $$s = \sqrt{\frac{1022}{11}} \approx \mathbf{9.6389}\quad (\text{or } 9.64)$$

#### 💡 中文觀念解析與易錯提醒

- **關鍵考點**：以樣本平均數 $\bar{x}$ 作為 $\mu$ 的點估計量，以樣本標準差 $s$ 作為 $\sigma$ 的點估計量（對應教材 [7.2 節](../../../Study_Materials/統計學/Chapter_7_教材.md#sec-2)）。
- **易錯提醒**：樣本變異數 $s^2$ 的分母必須是自由度 **$n - 1 = 11$**，不可誤除以 $n = 12$！

---

### Q12. Employee Age Sampling Distribution (Ch7: Sampling Distribution of $\bar{x}$, FPC & CLT)

**Problem Statement**:  
To estimate the mean age for a population of 4000 employees, a simple random sample of 40 employees is selected.  

1) If the population standard deviation is 8.2 years, compute the standard error both with and without the finite population correction factor. (4 points)  
2) Would you use the finite population correction factor in calculating the standard error of the mean? Explain. (4 points)  
3) What is the probability that the sample mean age of the employees will be within $\pm 2$ years of the population mean age? (2 points)

#### ✍️ Submission-Ready English Solution

Given $N = 4000$, $n = 40$, and $\sigma = 8.2$ years.

1. **Standard error of the mean ($\sigma_{\bar{x}}$)**:  
   - **Without finite population correction factor (FPC)**:
     $$\sigma_{\bar{x}} = \frac{\sigma}{\sqrt{n}} = \frac{8.2}{\sqrt{40}} \approx \frac{8.2}{6.324555} \approx \mathbf{1.2965}\text{ years}$$
   - **With finite population correction factor (FPC)**:
     $$\text{FPC} = \sqrt{\frac{N - n}{N - 1}} = \sqrt{\frac{4000 - 40}{4000 - 1}} = \sqrt{\frac{3960}{3999}} \approx 0.995112$$
     $$\sigma_{\bar{x}} = \sqrt{\frac{N - n}{N - 1}}\left(\frac{\sigma}{\sqrt{n}}\right) \approx 0.995112 \times 1.296534 \approx \mathbf{1.2902}\text{ years}$$

2. **Should the FPC be used?**:  
   **No.** We check the sampling fraction:
   $$\frac{n}{N} = \frac{40}{4000} = 0.01 = 1\% \le 0.05$$
   Because the sample size is at most $5\%$ of the population size ($n/N \le 0.05$), the finite population correction factor ($\approx 0.9951$) is very close to $1$ and produces only a negligible difference ($1.2902$ vs. $1.2965$). Under the standard $5\%$ rule of thumb, the population is treated as infinite and the FPC is omitted.

3. **Probability that $\bar{x}$ is within $\pm 2$ years of $\mu$**:  
   Since $n = 40 \ge 30$, by the **Central Limit Theorem**, $\bar{x}$ is approximately normally distributed with $E(\bar{x}) = \mu$ and $\sigma_{\bar{x}} = 1.2965$ (without FPC, as justified in part 2):
   $$z = \frac{\pm 2}{\sigma_{\bar{x}}} = \frac{\pm 2}{1.296534} \approx \pm 1.5426 \approx \pm 1.54$$
   From the Z-table, $\Phi(1.54) = 0.9382$ and $\Phi(-1.54) = 0.0618$:
   $$P(\mu - 2 \le \bar{x} \le \mu + 2) = \Phi(1.54) - \Phi(-1.54) = 0.9382 - 0.0618 = \mathbf{0.8764}\quad (\text{exact: } 0.8771)$$
   *(Note: If $\sigma_{\bar{x}} = 1.2902$ with FPC is used instead, $z \approx \pm 1.55$, giving $\Phi(1.55)-\Phi(-1.55) = 0.9394 - 0.0606 = 0.8788$, exact $0.8789$.)*

#### 💡 中文觀念解析與易錯提醒

- **關鍵考點**：有限母體校正因子（FPC）公式 $\sqrt{\frac{N-n}{N-1}}$ 與 $n/N \le 0.05$ 省略門檻、中央極限定理 $n \ge 30$（對應教材 [7.3](../../../Study_Materials/統計學/Chapter_7_教材.md#sec-3) 與 [7.4 節](../../../Study_Materials/統計學/Chapter_7_教材.md#sec-4)）。
- **易錯提醒**：第 (2) 小題回答「No」時，務必明確算出比率 $\frac{40}{4000} = 0.01 \le 0.05$ 並說明 FPC 趨近於 1 的理由；第 (3) 小題沿用第 (2) 小題建議（不使用 FPC）的 `1.2965` 計算最為一致。

---

### Q13. Australian Smokers Proportion (Ch7: Sampling Distribution of $\bar{p}$)

**Problem Statement**:  
Reuters reports that 15 percent of Australians smoke. By introducing tough laws banning brand labels on cigarette packages, Australia hopes to ultimately reduce the percentage of people smoking to 10%. Answer the following questions based on a sample of 240 Australians.  

1) Show the sampling distribution of $\bar{p}$ (written $p$ in the prompt), the proportion of Australians who are smokers. (Show the expected value and standard deviation) (6 points)  
2) What is the probability the sample proportion will be within $\pm .04$ of the population proportion? (2 points)

#### ✍️ Submission-Ready English Solution

Given current population proportion $p = 0.15$ and sample size $n = 240$ (treated as an infinite population since $N$ is national population, $n/N \le 0.05$).

1. **Sampling distribution of the sample proportion ($\bar{p}$)**:  
   - **Check normal approximation conditions**:
     $$np = 240(0.15) = 36 \ge 5, \qquad n(1 - p) = 240(0.85) = 204 \ge 5$$
     Since both $np \ge 5$ and $n(1 - p) \ge 5$, the sampling distribution of $\bar{p}$ is **approximately normal**.
   - **Expected value**:
     $$E(\bar{p}) = p = \mathbf{0.15}$$
   - **Standard deviation (standard error)**:
     $$\sigma_{\bar{p}} = \sqrt{\frac{p(1 - p)}{n}} = \sqrt{\frac{0.15(1 - 0.15)}{240}} = \sqrt{\frac{0.1275}{240}} = \sqrt{0.00053125} \approx \mathbf{0.0230}\quad (\text{exact: } 0.023049)$$
   Hence, $\bar{p} \;\dot{\sim}\; N(0.15,\; 0.0230^2)$.

2. **Probability that $\bar{p}$ is within $\pm 0.04$ of $p = 0.15$**:
   $$z = \frac{\pm 0.04}{\sigma_{\bar{p}}} = \frac{\pm 0.04}{0.023049} \approx \pm 1.7354 \approx \pm 1.74$$
   *(Using rounded $\sigma_{\bar{p}} = 0.0230$ also yields $0.04/0.0230 \approx 1.7391 \approx 1.74$.)*  
   From the Z-table, $\Phi(1.74) = 0.9591$ and $\Phi(-1.74) = 0.0409$:
   $$P(0.11 \le \bar{p} \le 0.19) = \Phi(1.74) - \Phi(-1.74) = 0.9591 - 0.0409 = \mathbf{0.9182}\quad (\text{exact: } 0.9173)$$

> **📌 Supplementary Reference (If evaluating the future target $p = 0.10$)**:  
> Note that the 10% figure in the prompt describes Australia's policy goal rather than the current population parameter ($p = 0.15$). In case the grading rubric also checks the $p = 0.10$ case for $n = 240$:  
>
> - $np = 24 \ge 5$, $n(1-p) = 216 \ge 5$ (approximately normal), $E(\bar{p}) = 0.10$, $\sigma_{\bar{p}} = \sqrt{\frac{0.10(0.90)}{240}} \approx 0.0194$ (`0.019365`).  
> - Within $\pm 0.04$: $z = \pm \frac{0.04}{0.019365} \approx \pm 2.07 \implies \Phi(2.07) - \Phi(-2.07) = 0.9808 - 0.0192 = 0.9616$ (exact: `0.9611`).

#### 💡 中文觀念解析與易錯提醒

- **關鍵考點**：樣本比例 $\bar{p}$ 的抽樣分配、常態逼近雙重門檻（$np \ge 5$ 且 $n(1-p) \ge 5$）與比例標準誤 $\sigma_{\bar{p}} = \sqrt{\frac{p(1-p)}{n}}$（對應教材 [7.6 節](../../../Study_Materials/統計學/Chapter_7_教材.md#sec-6)）。
- **易錯提醒**：第 (1) 小題佔 6 分，除了計算 $E(\bar{p})$ 與 $\sigma_{\bar{p}}$ 外，務必寫出「分配形狀為近似常態（Approximately Normal）」並驗證 $np \ge 5$ 與 $n(1-p) \ge 5$ 才不會被扣步驟分。

---

### Q14. Marketing Research Telephone Surveys (Ch7: Sampling Distribution of $\bar{p}$)

**Problem Statement**:  
A market research firm conducts telephone surveys with a 40% historical response rate. What is the probability that in a new sample of 400 telephone numbers, at least 150 individuals will cooperate and respond to the questions? In other words, what is the probability that the sample proportion will be at least $150/400 = .375$? (2 points)

#### ✍️ Submission-Ready English Solution

Given $p = 0.40$ and $n = 400$:

- **Check normal approximation conditions**:
  $$np = 400(0.40) = 160 \ge 5, \qquad n(1 - p) = 400(0.60) = 240 \ge 5$$
  Thus, $\bar{p}$ is approximately normally distributed with:
  $$E(\bar{p}) = p = 0.40$$
  $$\sigma_{\bar{p}} = \sqrt{\frac{p(1 - p)}{n}} = \sqrt{\frac{0.40(0.60)}{400}} = \sqrt{0.0006} \approx 0.0245\quad (\text{exact: } 0.024495)$$

- **Probability that $\bar{p} \ge 0.375$**:
  $$z = \frac{0.375 - 0.40}{0.024495} = \frac{-0.025}{0.024495} \approx -1.0206 \approx -1.02$$
  From the Z-table, $\Phi(-1.02) = 0.1539$:
  $$P(\bar{p} \ge 0.375) = 1 - P(Z \le -1.02) = 1 - 0.1539 = \mathbf{0.8461}\quad (\text{exact: } 0.8463)$$

#### 💡 中文觀念解析與易錯提醒

- **關鍵考點**：題目已將「至少 150 人配合」轉化為樣本比例 $\bar{p} \ge 0.375$，直接標準化求右尾面積即可。
- **易錯提醒**：因 $0.375 < 0.40$，$z = -1.02$ 為負數，而題目問的是「**at least**（大於等於）」，所以結果必大於 $0.5$（即 $1 - 0.1539 = 0.8461$）。

---

### Q15. All-Driver Automobile Insurance Traffic Tickets (Ch7: Sampling Distribution of $\bar{p}$)

**Problem Statement**:  
The proportion of individuals insured by the All-Driver Automobile Insurance Company who received at least one traffic ticket during a five-year period is $.15$.  

1) Show the sampling distribution of $\bar{p}$ (written $p$ in the prompt) if a random sample of 150 insured individuals is used to estimate the proportion having received at least one ticket. (2 points)  
2) What is the probability that the sample proportion will be within $\pm .03$ of the population proportion? (2 points)

#### ✍️ Submission-Ready English Solution

Given $p = 0.15$ and $n = 150$ (large customer population, $n/N \le 0.05$).

1. **Sampling distribution of $\bar{p}$**:  
   - **Check normal approximation conditions**:
     $$np = 150(0.15) = 22.5 \ge 5, \qquad n(1 - p) = 150(0.85) = 127.5 \ge 5$$
     Both conditions hold, so $\bar{p}$ is **approximately normally distributed**.
   - **Expected value and standard error**:
     $$E(\bar{p}) = p = \mathbf{0.15}$$
     $$\sigma_{\bar{p}} = \sqrt{\frac{p(1 - p)}{n}} = \sqrt{\frac{0.15(0.85)}{150}} = \sqrt{0.00085} \approx \mathbf{0.0292}\quad (\text{exact: } 0.029155)$$
   Thus, $\bar{p} \;\dot{\sim}\; N(0.15,\; 0.0292^2)$.

2. **Probability that $\bar{p}$ is within $\pm 0.03$ of $p = 0.15$**:
   $$z = \frac{\pm 0.03}{0.029155} \approx \pm 1.0290 \approx \pm 1.03$$
   *(Using rounded $\sigma_{\bar{p}} = 0.0292$ also gives $0.03/0.0292 \approx 1.0274 \approx 1.03$.)*  
   From the Z-table, $\Phi(1.03) = 0.8485$ and $\Phi(-1.03) = 0.1515$:
   $$P(0.12 \le \bar{p} \le 0.18) = \Phi(1.03) - \Phi(-1.03) = 0.8485 - 0.1515 = \mathbf{0.6970}\quad (\text{exact: } 0.6965)$$

#### 💡 中文觀念解析與易錯提醒

- **關鍵考點**：$np = 22.5 \ge 5$ 且 $n(1-p) = 127.5 \ge 5$，滿足比例常態逼近條件；注意 $\sigma_{\bar{p}}$ 取 4 位小數 `0.0292` 或精確值 `0.029155` 算出的 $z$ 皆四捨五入至 `1.03`。

---

### Q16. USPS Undeliverable Mailpieces (Ch7: Sampling Distribution of $\bar{p}$, Large Population & Small Percentage)

**Problem Statement**:  
Of the 155 billion mailpieces the U.S. Postal Service (USPS) processed and delivered in 2017, 4.3% were undeliverable as addressed. Suppose that a brief questionnaire about USPS service is attached to each mailpiece in a random sample of 114,250 mailpieces.  

1) What is the sampling distribution of the sample proportion of undeliverable mailpieces $\bar{p}$ (written $p$ in the prompt) for this study? (Please also provide the rationale.) (4 points)  
2) What is the probability that the sample proportion of undeliverable mailpieces $\bar{p}$ will be within $.1\%$ of the population proportion of undeliverable mailpieces? (2 points)

#### ✍️ Submission-Ready English Solution

Given $N = 155{,}000{,}000{,}000$ ($155$ billion), $n = 114{,}250$, and $p = 0.043$.

1. **Sampling distribution of $\bar{p}$ and rationale**:  
   - **Check normal approximation conditions**:
     $$np = 114{,}250 \times 0.043 = 4{,}912.75 \ge 5, \qquad n(1 - p) = 114{,}250 \times 0.957 = 109{,}337.25 \ge 5$$
     Since both $np \ge 5$ and $n(1 - p) \ge 5$, the sampling distribution of $\bar{p}$ is **approximately normal**.
   - **Check whether FPC is needed**:
     $$\frac{n}{N} = \frac{114{,}250}{155{,}000{,}000{,}000} \approx 7.37 \times 10^{-7} \le 0.05$$
     Because the sampling fraction is far below $5\%$, the finite population correction factor is not needed.
   - **Expected value and standard error**:
     $$E(\bar{p}) = p = \mathbf{0.043}$$
     $$\sigma_{\bar{p}} = \sqrt{\frac{p(1 - p)}{n}} = \sqrt{\frac{0.043(0.957)}{114{,}250}} = \sqrt{\frac{0.041151}{114{,}250}} \approx \mathbf{0.0006}\quad (\text{exact: } 0.00060015)$$
   Thus, $\bar{p} \;\dot{\sim}\; N(0.043,\; 0.0006^2)$.

2. **Probability that $\bar{p}$ is within $0.1\%$ ($\pm 0.001$) of $p = 0.043$**:  
   Note that $0.1\% = 0.001$:
   $$z = \frac{\pm 0.001}{0.00060015} \approx \pm 1.6662 \approx \pm 1.67$$
   *(Using $\sigma_{\bar{p}} = 0.0006$ also gives $0.001/0.0006 = 1.6667 \approx 1.67$.)*  
   From the Z-table, $\Phi(1.67) = 0.9525$ and $\Phi(-1.67) = 0.0475$:
   $$P(0.042 \le \bar{p} \le 0.044) = \Phi(1.67) - \Phi(-1.67) = 0.9525 - 0.0475 = \mathbf{0.9050}\quad (\text{exact: } 0.9043)$$

#### 💡 中文觀念解析與易錯提醒

- **關鍵考點**：題目特別要求「Please also provide the rationale」，因此第 (1) 小題必須同時寫出兩個理由：① $np \ge 5$ 與 $n(1-p) \ge 5$（確認常態性）；② $n/N \le 0.05$（確認無需 FPC）。
- **易錯提醒**：第 (2) 小題的 **`.1%`** 是 **0.1%**，換算成小數是 **`0.001`**，千萬不要看漏 `%` 而誤代入 `0.1` 或 `0.01`！
