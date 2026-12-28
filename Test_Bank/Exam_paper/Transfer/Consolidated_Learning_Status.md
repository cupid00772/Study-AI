# 116 台聯大 A4（清大資工）綜合學習狀態追蹤表 (Consolidated Learning Status)

> **核心目標**：清大資工二年級（加權 `微積分×2 + 計概×2 + 英文×1 = 500`，115 正取門檻 `442`，你的 115 總分 `408` → 116 穩錄目標 `454–476`）
> **更新機制**：由 `Mock Exam Generator v2.0`、`Question Sweeper v2.0` 與 **Task Commander「刷題戰情室」** 自動同步更新。
> **歷史備份**：2026-06 考前狀態已歸檔於 `./Test_Bank/Exam_paper/Transfer/archive/2026_06_115_final/`。

> **燈號與記憶衰減定義**：
> - 🟢 **穩固**：近期測驗正確率 $\ge 90\%$ 且信心標籤為「會寫」，未超過半衰期。
> - 🟡 **待喚醒 / 尚可**：觀念在但偶有粗心、靠猜，或已超過記憶半衰期（需間隔抽考回馬槍）。
> - 🔴 **優先修補**：115 實考失分點、觀念混淆或公式遺忘，半衰期縮短至 3–5 天高頻追殺。

---

## 📐 微積分 (Calculus｜權重 ×2｜115: 84 → 目標: 92–96)

| 章節 (Chapter) | 狀態 | 上次複習日 | 半衰期(天) | 下次抽考日 | 信心穩定度 | 易錯盲點與 115 實戰紀錄 |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| 1. 極限與連續 (Limits & Continuity) | 🟡 | 2026-06-27 | 10 | 2026-11-26 | 待喚醒 | 斜漸近線公式與 $1^\infty$ 極限易遺忘 |
| 2. 導數與切線應用 (Derivatives & Tangent Lines) | 🔴 | 2026-06-27 | 5 | 2026-11-25 | 脆化 | **115 甲1 (-8)**：雙拋物線公切線聯立解算錯且漏解 |
| 3. 積分與微積分基本定理 (Integrals & FTC) | 🔴 | 2026-06-27 | 5 | 2026-11-25 | 波動 | **115 甲5**：變上限 FTC 忽略 $x>0$ 多寫 `±(16/5)` |
| 4. 積分的應用 (弧長/旋轉體/曲面/質心) | 🔴 | 2026-06-15 | 7 | 2026-11-25 | 脆化 | 115 未考（116 高機率反彈）；弧長、旋轉曲面 $2\pi y ds$、質心公式易忘 |
| 5. 積分技巧與瑕積分 (Techniques & Improper Integrals) | 🔴 | 2026-06-15 | 7 | 2026-11-25 | 脆化 | 115 未考；瑕積分拆邊極限與 $\tan^{-1}x$ 分部積分易錯 |
| 6. 數列與無窮級數 (Sequences & Series) | 🟡 | 2026-06-27 | 7 | 2026-11-26 | 待喚醒 | Maclaurin 展開正負號與收斂端點檢驗需喚醒 |
| 7. 參數方程式與極座標 (Parametric & Polar) | 🟡 | 2026-06-15 | 10 | 2026-11-27 | 待喚醒 | 極座標對稱性與積分上下限易混淆 |
| 8. 偏導數與方向導數 (Partial & Directional Derivatives) | 🟡 | 2026-06-15 | 10 | 2026-11-27 | 待喚醒 | 方向導數易忘單位化；Clairaut 連續性前提 |
| 9. 多變數極值與 Lagrange (Multivariable Extrema) | 🟡 | 2026-06-27 | 10 | 2026-11-28 | 待喚醒 | 115 三題全對，需維持有界閉區間與內部臨界點手感 |
| 10. 多重積分與變數代換 (Multiple Integrals & Jacobian) | 🔴 | 2026-06-27 | 5 | 2026-11-25 | 波動 | **115 乙I 失分**：邊界 $v \in [0,1]$ 抄成 $[-1,0]$；球座標 $\rho^2\sin\phi$ 易忘 |
| 11. 向量微積分 (Line/Surface Integrals, Green/Stokes/Div) | 🔴 | 2026-12-27 | 5 | 2027-01-01 | 脆化 | 115 未考（116 反彈高危）；Stokes vs Divergence 邊界與法向量易混；[2026-12-27 刷題待補] 純量線積分與曲面面積分（NB-CALC-484）、純量線積分與曲面面積分（NB-CALC-481）、純量線積分與曲面面積分（NB-CALC-479） |

---

## 💻 計算機概論 (Computer Science｜權重 ×2｜115: 80 → 目標: 90–95)

| 章節 (Chapter) | 狀態 | 上次複習日 | 半衰期(天) | 下次抽考日 | 信心穩定度 | 易錯盲點與 115 實戰紀錄 |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| 1. 資料表示與數位邏輯 (Data Rep & Logic) | 🟡 | 2026-06-27 | 7 | 2026-11-26 | 待喚醒 | IEEE 754 特殊值 (Inf/NaN)、2's complement 溢位、RCL |
| 2. 計組與記憶體階層 (COA, Cache & Addressing) | 🟡 | 2026-06-27 | 7 | 2026-11-26 | 待喚醒 | Tag/Index/Offset、2D Array Column-major Miss、MMIO |
| 3. 作業系統 (OS: Process, Deadlock, VM) | 🟡 | 2026-06-27 | 7 | 2026-11-26 | 待喚醒 | `fork()` 總進程、Belady's Anomaly、RMS 利用率 |
| 4. C/C++ 程式追蹤與 OOP (Pointers, Static, Virtual) | 🔴 | 2026-06-27 | 5 | 2026-11-25 | 波動 | `virtual` 動態綁定、解構順序、`volatile`、`std::move`/RVO、重載 |
| 5. 資料結構 (Linked List, BST, Heap, Hash) | 🔴 | 2026-06-27 | 5 | 2026-11-25 | 脆化 | **115 Q8**：漏看 `->next`；**115 Q11**：BST Successor (右子樹最小) 與 Predecessor 顛倒 |
| 6. 演算法與複雜度 (Sorting, Master Thm, P vs NP) | 🔴 | 2026-06-27 | 3 | 2026-11-25 | 脆化 | **115 Q19 反覆踩坑**：誤選 `NP = non-polynomial`（正解 $P \subseteq NP$）；圖論演算法比較易混 |
| 7. 網路原理 (TCP/UDP, NAT, CIDR, Ethernet) | 🔴 | 2026-06-27 | 3 | 2026-11-25 | 脆化 | **115 Q7**：Ethernet Preamble 時鐘同步；**115 Q18**：NAT 出網 Source 轉 Public IP:Port；TCP Handshake Flags |
| 8. 資安與資料庫 (Crypto, SQL, SE) | 🟡 | 2026-06-27 | 7 | 2026-11-26 | 待喚醒 | Digital Signature 不保機密性、MAC vs Hash、B-Tree Index |

---

## 📘 英文 (English｜權重 ×1｜115: 80 → 目標: 90–94)

| 章節 (Chapter) | 狀態 | 上次複習日 | 半衰期(天) | 下次抽考日 | 信心穩定度 | 易錯盲點與 115 實戰紀錄 |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| 1. 學術核心單字與正負態度反義 (Academic Vocabulary) | 🔴 | 2026-06-27 | 4 | 2026-11-25 | 脆化 | **115 失分主因 (7/19 錯)**：`impervious`/`unequivocal`/`negligible`/`mitigate` vs `exacerbate`/`empirical` |
| 2. 形近詞與高頻學術片語 (Confusing Words & Idioms) | 🔴 | 2026-12-01 | 3 | 2026-12-04 | 脆化 | **115 Q22** `compelling` vs `competing`；**115 Q34** `mutually exclusive`；[2026-12-01 刷題待補] 形近詞與學術片語（UST-ENG-034）、形近詞與學術片語（UST-ENG-036） |
| 3. 核心文法：假設語氣與倒裝 (Subjunctive & Inversion) | 🔴 | 2026-06-27 | 5 | 2026-11-25 | 波動 | **115 Q28**：`It is essential that + S + V原` 漏判誤加 `+s` |
| 4. 核心文法：時態一致與主詞動詞一致 (Tense & S-V Agreement) | 🟡 | 2026-06-27 | 7 | 2026-11-26 | 波動 | **115 Q29**：過去時態一致 + `data were` |
| 5. 克漏字與篇章結構 (Cloze & Discourse Logical Flow) | 🟡 | 2026-06-18 | 10 | 2026-11-28 | 待喚醒 | 109–114 常考，防 116 題型回歸 |
| 6. 句意替換與對話理解 (Sentence Transform & Dialogue) | 🟡 | 2026-06-18 | 14 | 2026-12-02 | 待喚醒 | 114 特有題型，維持語感 |
| 7. 學術閱讀理解與推論 (Reading Comprehension) | 🟢 | 2026-06-27 | 14 | 2026-12-02 | 穩固 | 115 實考 18/20 (90%)，長文推論表現優異 |
