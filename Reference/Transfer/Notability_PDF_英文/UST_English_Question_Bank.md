# 台聯大 A4 英文完整題庫總表（100 題驗證入庫）

> **更新日期**：2026-12-01｜**說明**：Google Drive `Notability PDF` 未存放英文講義，故整合 115 台聯大英文實考全卷（50 題）、116 喚醒診斷卷（25 題）與擬真七大題型模擬卷 A（25 題），共計 **100 題**。
> **JSON 主題庫**：`./Test_Bank/Question_Bank/Transfer/英文/ust_english_bank.json`

## 一、章節分布（對齊 `UST_Transfer_English/Learning_Status.md`）

| 章節 (Chapter) | 收錄題數 |
| :--- | :---: |
| 1. 學術核心單字與正負態度反義 (Academic Vocabulary) | 31 |
| 2. 形近詞與高頻學術片語 (Confusing Words & Idioms) | 7 |
| 3. 核心文法：假設語氣與倒裝 (Subjunctive & Inversion) | 12 |
| 4. 核心文法：時態一致與主詞動詞一致 (Tense & S-V Agreement) | 9 |
| 5. 克漏字與篇章結構 (Cloze & Discourse Logical Flow) | 7 |
| 6. 句意替換與對話理解 (Sentence Transform & Dialogue) | 6 |
| 7. 學術閱讀理解與推論 (Reading Comprehension) | 28 |

## 二、題型分類統計

| 題型 (`question_type`) | 收錄題數 |
| :--- | :---: |
| 長篇閱讀主旨與推論 | 28 |
| 語境態度與反義單字 | 16 |
| 學術動詞與高頻詞彙 | 15 |
| 假設語氣與倒裝文法 | 12 |
| 時態與主詞動詞一致 | 9 |
| 形近詞與學術片語 | 7 |
| 克漏字與篇章邏輯 | 7 |
| 句意替換與對話理解 | 6 |

## 三、115 實考高頻盲區勘誤

| 編號 | 來源 | 常見錯因 | 正確規則 | 風險 |
| :---: | :--- | :--- | :--- | :---: |
| `UST-ENG-ERR-001` | `115_UST_English_Exam` Q1/Q3/Q5/Q6/Q19 | 語境正負態與反義詞誤判（susceptible/impervious, unequivocal/ambiguous, conceals, representative/negligible, mitigate/exacerbate） | 先圈出 despite / rather than / caution 等態度轉折訊號再核對詞義正負向 | 🔴 高 |
| `UST-ENG-ERR-002` | `115_UST_English_Exam` Q28 | It is essential that every participant provides informed consent. | 必要/意志形容詞 + that 子句須省略 should 用原形動詞 provide，不可因單數主詞加 -s | 🔴 高 |
| `UST-ENG-ERR-003` | `115_UST_English_Exam` Q29 | The data has been carefully analyzed before conclusions were drawn. | 學術英文中 data 為複數且前後時態須與 were drawn 一致，故用複數過去被動 were | 🔴 高 |
| `UST-ENG-ERR-004` | `115_UST_English_Exam` Q22/Q34 | compelling vs competing 形近混淆；mutually exclusive 誤判 | compelling 具說服力的；mutually exclusive 互斥（impossible to combine） | 🟡 中 |

## 四、題庫本體（共 100 題）

### `1. 學術核心單字與正負態度反義 (Academic Vocabulary)`（31 題）

- **`UST-ENG-001`**｜題型：`語境態度與反義單字`｜來源：`115_UST_English_Exam` Q1｜難度：`Hard`
  - **題目**：The committee remained ______ to criticism despite mounting evidence that the policy had failed.
  - **選項**：A) susceptible / B) ancillary / C) conducive / D) impervious
  - **答案**：**(D)**｜**解析**：despite mounting evidence 表轉折：儘管證據顯示政策失敗，委員會仍對批評『不受影響 / 無動於衷 (impervious to)』。(A) susceptible 易受影響為反義干擾。
  - **陷阱提醒**：115 實考 Q1 錯題：混淆 `impervious to` 與 `susceptible to`。
- **`UST-ENG-002`**｜題型：`學術動詞與高頻詞彙`｜來源：`115_UST_English_Exam` Q2｜難度：`Medium`
  - **題目**：The economist warned that prolonged inflation could ______ consumer confidence.
  - **選項**：A) rectify / B) erode / C) bolster / D) expedite
  - **答案**：**(B)**｜**解析**：長期通膨會『侵蝕 / 削弱 (erode)』消費者信心。(A) 矯正；(C) 強化；(D) 加速。
- **`UST-ENG-003`**｜題型：`語境態度與反義單字`｜來源：`115_UST_English_Exam` Q3｜難度：`Hard`
  - **題目**：The professor's remarks were sufficiently ______ to permit multiple interpretations.
  - **選項**：A) lucid / B) cogent / C) ambiguous / D) unequivocal
  - **答案**：**(C)**｜**解析**：permit multiple interpretations（允許多重詮釋）對應『含糊不清 (ambiguous)』。(D) unequivocal 為『明確不含糊』，屬反義干擾。
  - **陷阱提醒**：115 實考 Q3 錯題：誤選反義詞 `unequivocal`。
- **`UST-ENG-004`**｜題型：`學術動詞與高頻詞彙`｜來源：`115_UST_English_Exam` Q4｜難度：`Medium`
  - **題目**：The researcher sought to ______ the variables that might influence participant responses.
  - **選項**：A) aggregate / B) isolate / C) relinquish / D) proliferate
  - **答案**：**(B)**｜**解析**：研究設計常需『區隔 / 分離 (isolate)』干擾變因。
- **`UST-ENG-005`**｜題型：`語境態度與反義單字`｜來源：`115_UST_English_Exam` Q5｜難度：`Hard`
  - **題目**：Critics contend that the proposed solution merely ______ rather than solves the underlying issue.
  - **選項**：A) mitigates / B) addresses / C) alleviates / D) conceals
  - **答案**：**(D)**｜**解析**：rather than solves 表對比：批評者認為該方案只是『掩蓋 (conceals)』問題而非解決根本。(A)(C) 均為部分改善，不如 conceals 強烈對比。
  - **陷阱提醒**：115 實考 Q5 錯題：未抓住 `merely... rather than solves` 負向批判語氣。
- **`UST-ENG-006`**｜題型：`語境態度與反義單字`｜來源：`115_UST_English_Exam` Q6｜難度：`Hard`
  - **題目**：The study's conclusions should be viewed with caution because the sample size was not ______.
  - **選項**：A) negligible / B) representative / C) arbitrary / D) intrinsic
  - **答案**：**(B)**｜**解析**：結論須審慎看待，因為樣本規模不具『代表性 (representative)』。(A) negligible 微不足道的。
  - **陷阱提醒**：115 實考 Q6 錯題：`representative` 與 `negligible` 態度相反。
- **`UST-ENG-007`**｜題型：`學術動詞與高頻詞彙`｜來源：`115_UST_English_Exam` Q7｜難度：`Medium`
  - **題目**：The government introduced measures designed to ______ economic growth.
  - **選項**：A) impede / B) stifle / C) constrain / D) stimulate
  - **答案**：**(D)**｜**解析**：政府推出措施以『刺激 / 促進 (stimulate)』經濟成長。(A)(B)(C) 皆為抑制。
- **`UST-ENG-008`**｜題型：`語境態度與反義單字`｜來源：`115_UST_English_Exam` Q8｜難度：`Medium`
  - **題目**：His explanation was so ______ that even experts struggled to understand it.
  - **選項**：A) obscure / B) transparent / C) coherent / D) succinct
  - **答案**：**(A)**｜**解析**：so ______ that even experts struggled：連專家都難以理解，選『晦澀難懂 (obscure)』。
- **`UST-ENG-009`**｜題型：`語境態度與反義單字`｜來源：`115_UST_English_Exam` Q9｜難度：`Medium`
  - **題目**：The theory has gained widespread acceptance despite its initially ______ reception.
  - **選項**：A) remarkable / B) skeptical / C) favorable / D) enthusiastic
  - **答案**：**(B)**｜**解析**：despite its initially ______ reception 與廣泛接受形成對比，選『懷疑的 (skeptical)』。
- **`UST-ENG-010`**｜題型：`語境態度與反義單字`｜來源：`115_UST_English_Exam` Q10｜難度：`Medium`
  - **題目**：The organization adopted a more ______ strategy in response to increasing financial uncertainty.
  - **選項**：A) arbitrary / B) ambiguous / C) reckless / D) prudent
  - **答案**：**(D)**｜**解析**：面對財務不確定性採取更『審慎明智 (prudent)』的策略。
- **`UST-ENG-011`**｜題型：`學術動詞與高頻詞彙`｜來源：`115_UST_English_Exam` Q11｜難度：`Hard`
  - **題目**：Researchers must remain vigilant against ______ bias.
  - **選項**：A) peripheral / B) methodological / C) superficial / D) incidental
  - **答案**：**(B)**｜**解析**：學者須對『方法論上的 (methodological)』偏誤保持警覺。
- **`UST-ENG-012`**｜題型：`學術動詞與高頻詞彙`｜來源：`115_UST_English_Exam` Q18｜難度：`Medium`
  - **題目**：Despite numerous challenges, the company remained ______ throughout the economic downturn.
  - **選項**：A) portable / B) profitable / C) predictable / D) flexible
  - **答案**：**(B)**｜**解析**：Despite numerous challenges 表讓步轉折：經濟低迷下公司仍維持『獲利的 (profitable)』。
- **`UST-ENG-013`**｜題型：`語境態度與反義單字`｜來源：`115_UST_English_Exam` Q19｜難度：`Hard`
  - **題目**：The new policy was implemented to ______ educational disparities.
  - **選項**：A) perpetuate / B) preserve / C) exacerbate / D) mitigate
  - **答案**：**(D)**｜**解析**：推行新政策以『減緩 / 緩和 (mitigate)』教育差距。(C) exacerbate 惡化為反義干擾。
  - **陷阱提醒**：115 實考 Q19 錯題：`mitigate`（減緩）vs `exacerbate`（惡化）寫反。
- **`UST-ENG-014`**｜題型：`學術動詞與高頻詞彙`｜來源：`115_UST_English_Exam` Q20｜難度：`Medium`
  - **題目**：Researchers continue to ______ the factors contributing to climate change.
  - **選項**：A) dominate / B) facilitate / C) investigate / D) celebrate
  - **答案**：**(C)**｜**解析**：研究人員持續『調查探究 (investigate)』造成氣候變遷的因素。
- **`UST-ENG-015`**｜題型：`學術動詞與高頻詞彙`｜來源：`115_UST_English_Exam` Q23｜難度：`Medium`
  - **題目**：The project was delayed due to ______ technical difficulties.
  - **選項**：A) unforeseen / B) familiar / C) ordinary / D) regular
  - **答案**：**(A)**｜**解析**：工程延誤源自『未預見的 (unforeseen)』技術困難。
- **`UST-ENG-016`**｜題型：`學術動詞與高頻詞彙`｜來源：`115_UST_English_Exam` Q24｜難度：`Hard`
  - **題目**：Researchers must ensure that their conclusions are based on ______ evidence.
  - **選項**：A) artificial / B) visual / C) superficial / D) empirical
  - **答案**：**(D)**｜**解析**：學術結論須建立在『實證／經驗的 (empirical)』證據上。(C) superficial 膚淺的。
  - **陷阱提醒**：115 實考 Q24 錯題：`empirical`（實證的）核心字彙盲區。
- **`UST-ENG-017`**｜題型：`語境態度與反義單字`｜來源：`Mock_Exam_116_Diag_01` Q1｜難度：`Hard`
  - **題目**：Unlike earlier alloys that corroded rapidly in saltwater, the newly engineered coating proved completely ______ to marine oxidation.
  - **選項**：A) susceptible / B) vulnerable / C) impervious / D) conducive
  - **答案**：**(C)**｜**解析**：句首 `Unlike earlier alloys that corroded rapidly` 構成強烈反差，故新塗層應「完全不受海洋氧化影響」→ 選 **`impervious` (不受影響的、無法穿透的)**。 - (A) `susceptible` 與 (B) `vulnerable` 皆為「易受影響的」（同義互刪且句意相反）；(D) `conducive to` 為「有助於」。
  - **陷阱提醒**：115 Q1 曾將 `susceptible` 與 `impervious` 正負向搞反！
- **`UST-ENG-018`**｜題型：`語境態度與反義單字`｜來源：`Mock_Exam_116_Diag_01` Q2｜難度：`Hard`
  - **題目**：Urban planners warned that expanding highways without investing in public transit would only ______ traffic congestion rather than relieve it.
  - **選項**：A) mitigate / B) alleviate / C) exacerbate / D) rectify
  - **答案**：**(C)**｜**解析**：後半句 `rather than relieve it`（而非緩解塞車）提示空格必須填負向動詞「加劇、惡化」→ 選 **`exacerbate`**。 - (A) `mitigate` 與 (B) `alleviate` 皆表「緩解」（同義且方向相反）；(D) `rectify` 為「糾正」。
  - **陷阱提醒**：115 Q19 曾在此組反義詞誤判正負向。
- **`UST-ENG-019`**｜題型：`語境態度與反義單字`｜來源：`Mock_Exam_116_Diag_01` Q3｜難度：`Hard`
  - **題目**：Because the contract's phrasing was ______, the court ruled that neither party could claim an alternative interpretation.
  - **選項**：A) ambiguous / B) obscure / C) unequivocal / D) arbitrary
  - **答案**：**(C)**｜**解析**：法院裁定「任何一方都不能主張其他解讀」，說明合約措辭「明確無疑」→ 選 **`unequivocal`**。 - (A) `ambiguous`（模稜兩可）與 (B) `obscure`（晦澀難懂）皆與句意相反；(D) `arbitrary` 為「武斷任意的」。
  - **陷阱提醒**：115 Q3 曾把 `unequivocal` 當成「不明確」而錯選！記住 `un-` + `equivocal`（含糊）= 雙重否定變「絕對明確」。
- **`UST-ENG-020`**｜題型：`語境態度與反義單字`｜來源：`Mock_Exam_116_Diag_01` Q4｜難度：`Medium`
  - **題目**：Although the new compression algorithm requires slightly more RAM, its impact on total battery consumption is statistically ______.
  - **選項**：A) negligible / B) representative / C) profound / D) intrinsic
  - **答案**：**(A)**｜**解析**：`Although` 帶出讓步轉折：雖然多吃一點記憶體，但對電池總耗電的影響在統計上「微不足道、可忽略」→ 選 **`negligible`**。 - (B) `representative` 為「具代表性的」；(C) `profound` 為「深遠的」；(D) `intrinsic` 為「固有的」。
  - **陷阱提醒**：115 Q6 曾誤把 `negligible` 選入樣本代表性句中。
- **`UST-ENG-021`**｜題型：`學術動詞與高頻詞彙`｜來源：`Mock_Exam_116_Diag_01` Q6｜難度：`Medium`
  - **題目**：Speculative hypotheses in physics must eventually be validated by ______ observation rather than purely mathematical elegance.
  - **選項**：A) superficial / B) empirical / C) ancillary / D) ephemeral
  - **答案**：**(B)**｜**解析**：與 `Speculative hypotheses`（臆測假說）和 `purely mathematical` 相對的是「實證的、基於實驗觀察的」→ 選 **`empirical`**。 - (A) `superficial` 表面的；(C) `ancillary` 輔助的；(D) `ephemeral` 短暫的。
  - **陷阱提醒**：115 Q24 曾因不熟 `empirical` 而錯選 `visual`。
- **`UST-ENG-022`**｜題型：`語境態度與反義單字`｜來源：`Mock_Exam_116_Diag_01` Q7｜難度：`Hard`
  - **題目**：Auditors noted that the accounting maneuver merely ______ the firm's structural deficit rather than resolving it.
  - **選項**：A) concealed / B) bolstered / C) expedited / D) corroborated
  - **答案**：**(A)**｜**解析**：會計手法「只是掩蓋而非解決結構性赤字」→ 選 **`concealed`（掩蓋、隱藏）**。 - (B) `bolstered` 支撐強化；(C) `expedited` 加速；(D) `corroborated` 佐證證實。
  - **陷阱提醒**：看到否定語境中的「只是…而非解決」，應挑選「掩蓋/拖延」而非中性詞。
- **`UST-ENG-023`**｜題型：`語境態度與反義單字`｜來源：`Mock_Exam_116_Diag_01` Q9｜難度：`Medium`
  - **題目**：In light of volatile interest rates, the treasury chief advised taking a ______ approach to capital expansion.
  - **選項**：A) reckless / B) prudent / C) trivial / D) redundant
  - **答案**：**(B)**｜**解析**：面對劇烈波動的利率，財政主管建議採取「審慎穩健的」擴張方針 → 選 **`prudent`（謹慎的、深謀遠慮的）**。 - (A) `reckless` 魯莽的；(C) `trivial` 瑣碎的；(D) `redundant` 多餘的。
  - **陷阱提醒**：易與 `proud` 混淆；注意 `prudent` 與 `prudence` 皆指審慎。
- **`UST-ENG-024`**｜題型：`學術動詞與高頻詞彙`｜來源：`Mock_Exam_116_Diag_01` Q10｜難度：`Hard`
  - **題目**：Statistical analysts warned readers not to ______ correlation with causation when interpreting observational datasets.
  - **選項**：A) isolate / B) relinquish / C) conflate / D) bolster
  - **答案**：**(C)**｜**解析**：統計學名言「切勿把相關性與因果性**混為一談**」→ 選 **`conflate A with B`（將兩者混淆合併）**（115 Passage 3 原文高頻詞！）。 - (A) `isolate` 獨立分離；(B) `relinquish` 放棄；(D) `bolster` 加強。
  - **陷阱提醒**：不認識 `conflate` 時容易誤猜 `isolate`。
- **`UST-ENG-025`**｜題型：`學術動詞與高頻詞彙`｜來源：`Mock_Exam_116_Diag_01` Q11｜難度：`Medium`
  - **題目**：Critics argue that overly restrictive patent laws could ______ innovation by discouraging small startups from entering the market.
  - **選項**：A) stifle / B) foster / C) stimulate / D) facilitate
  - **答案**：**(A)**｜**解析**：過於嚴苛的專利法會「扼殺／壓抑」創新 → 選 **`stifle`**（壓抑、扼殺）。 - (B) `foster`、(C) `stimulate`、(D) `facilitate` 全是正向「促進」，三者同向可直接刪去。
  - **陷阱提醒**：遇到不熟單字時善用「正負態度三同刪去法」能大幅提升準確率。
- **`UST-ENG-026`**｜題型：`學術動詞與高頻詞彙`｜來源：`Mock_Exam_116_Diag_01` Q12｜難度：`Hard`
  - **題目**：Despite the complexity of the legal dispute, the judge delivered a remarkably ______ summary that clarified every point in under two pages.
  - **選項**：A) verbose / B) succinct / C) ambiguous / D) skeptical
  - **答案**：**(B)**｜**解析**：`in under two pages` 且 `clarified every point` 提示「言簡意賅、簡明扼要」→ 選 **`succinct`**。 - (A) `verbose` 冗長的（反義）；(C) `ambiguous` 含糊的；(D) `skeptical` 懷疑的。
  - **陷阱提醒**：115 Q8 曾出現 `succinct` 作為干擾選項，必須確實背熟。
- **`UST-ENG-027`**｜題型：`學術動詞與高頻詞彙`｜來源：`UST_Mock_Exam_A` Q1｜難度：`Medium`
  - **題目**：Due to the sudden economic downturn, the company had to take _______ measures, including laying off 20% of its workforce, to stay afloat.
  - **選項**：A) lucrative / B) drastic / C) ambivalent / D) tentative / E) redundant
  - **答案**：**(B)**｜**解析**：句意為「由於經濟突然衰退，公司不得不採取『激烈的/猛烈的』措施...」。(B) drastic (激烈的、極端的) 最符合語境。(A) lucrative 賺錢的；(C) ambivalent 矛盾的；(D) tentative 暫時的；(E) redundant 多餘的。
  - **陷阱提醒**：台聯大高頻語境搭配詞，注意前後轉折與因果態度詞。
- **`UST-ENG-028`**｜題型：`語境態度與反義單字`｜來源：`UST_Mock_Exam_A` Q2｜難度：`Hard`
  - **題目**：The professor's lecture on quantum physics was so _______ that even the graduate students struggled to grasp the core concepts.
  - **選項**：A) articulate / B) obsolete / C) profound / D) superficial / E) transparent
  - **答案**：**(C)**｜**解析**：句意為「教授的量子物理學演講非常『深奧的』，連研究生都難以理解」。(C) profound (深奧的、意義深遠的) 符合。(A) articulate 口齒伶俐的；(B) obsolete 過時的；(D) superficial 表面的；(E) transparent 透明的。
  - **陷阱提醒**：台聯大高頻語境搭配詞，注意前後轉折與因果態度詞。
- **`UST-ENG-029`**｜題型：`學術動詞與高頻詞彙`｜來源：`UST_Mock_Exam_A` Q3｜難度：`Easy`
  - **題目**：To prevent the spread of the virus, the government has mandated the _______ of all public gatherings until further notice.
  - **選項**：A) endorsement / B) expansion / C) suspension / D) allocation / E) retention
  - **答案**：**(C)**｜**解析**：句意為「為防止病毒傳播，政府已下令『暫停』所有大型聚會」。(C) suspension (暫停、中止) 為正解。(A) endorsement 背書；(B) expansion 擴張；(D) allocation 分配。
  - **陷阱提醒**：台聯大高頻語境搭配詞，注意前後轉折與因果態度詞。
- **`UST-ENG-030`**｜題型：`語境態度與反義單字`｜來源：`UST_Mock_Exam_A` Q4｜難度：`Medium`
  - **題目**：Her _______ dedication to the charity project earned her the respect of the entire community, as she worked tirelessly without any expectation of reward.
  - **選項**：A) malicious / B) sporadic / C) wavering / D) unyielding / E) pragmatic
  - **答案**：**(D)**｜**解析**：句意為「她對慈善計畫『不屈不撓的/堅定的』奉獻贏得了社區的尊重...」。(D) unyielding (不屈服的、堅定的)。(A) malicious 惡意的；(B) sporadic 偶爾發生的；(C) wavering 搖擺不定的。
  - **陷阱提醒**：台聯大高頻語境搭配詞，注意前後轉折與因果態度詞。
- **`UST-ENG-031`**｜題型：`學術動詞與高頻詞彙`｜來源：`UST_Mock_Exam_A` Q5｜難度：`Hard`
  - **題目**：The politician tried to _______ the public's fears by assuring them that the new tax policy would only affect the top one percent of earners.
  - **選項**：A) provoke / B) amplify / C) allay / D) instigate / E) disregard
  - **答案**：**(C)**｜**解析**：句意為「政客試圖『減輕/平息』大眾的恐懼...」。(C) allay (減輕、使平靜)。(A) provoke 挑釁；(B) amplify 放大；(D) instigate 煽動；(E) disregard 忽視。
  - **陷阱提醒**：台聯大高頻語境搭配詞，注意前後轉折與因果態度詞。

### `2. 形近詞與高頻學術片語 (Confusing Words & Idioms)`（7 題）

- **`UST-ENG-032`**｜題型：`形近詞與學術片語`｜來源：`115_UST_English_Exam` Q17｜難度：`Medium`
  - **題目**：The government plans to ______ stricter regulations on environmental protection.
  - **選項**：A) impose / B) expose / C) dispose / D) compose
  - **答案**：**(A)**｜**解析**：固定搭配 `impose regulations on...`（對……施加／實施法規）；區分 expose（揭露）、dispose（處置）、compose（組成）。
- **`UST-ENG-033`**｜題型：`形近詞與學術片語`｜來源：`115_UST_English_Exam` Q21｜難度：`Medium`
  - **題目**：The invention represents a significant technological ______.
  - **選項**：A) breakthrough / B) outcome / C) outbreak / D) downfall
  - **答案**：**(A)**｜**解析**：名詞搭配 `technological breakthrough`（技術突破）；區分 outbreak（爆發）、downfall（垮台）。
- **`UST-ENG-034`**｜題型：`形近詞與學術片語`｜來源：`115_UST_English_Exam` Q22｜難度：`Hard`
  - **題目**：The article presents a ______ argument supported by extensive evidence.
  - **選項**：A) repeating / B) competing / C) compelling / D) departing
  - **答案**：**(C)**｜**解析**：有大量證據支持的論點應為『具說服力的 (compelling)』。(B) competing 競爭的為形近干擾。
  - **陷阱提醒**：115 實考 Q22 錯題：形近詞 `compelling` vs `competing` 混淆。
- **`UST-ENG-035`**｜題型：`形近詞與學術片語`｜來源：`115_UST_English_Exam` Q34｜難度：`Hard`
  - **題目**：What does the phrase "mutually exclusive" in the last sentence of the final paragraph most nearly mean?
  - **選項**：A) Economically beneficial / B) Equally important / C) Impossible to combine / D) Highly desirable
  - **答案**：**(C)**｜**解析**：`mutually exclusive`（互斥）意即無法並存結合 `Impossible to combine`。
  - **陷阱提醒**：115 實考 Q34 錯題：誤判片語 `mutually exclusive` 語意。
- **`UST-ENG-036`**｜題型：`形近詞與學術片語`｜來源：`Mock_Exam_116_Diag_01` Q5｜難度：`Medium`
  - **題目**：The epidemiologist presented ______ clinical data that ultimately convinced the board to revise its vaccination guidelines.
  - **選項**：A) competing / B) compelling / C) complacent / D) complying
  - **答案**：**(B)**｜**解析**：後方 `ultimately convinced the board`（最終說服了委員會）直接對應 **`compelling`（令人信服的、極具說服力的）**。 - (A) `competing` 為「相互競爭的」；(C) `complacent` 為「自滿的」；(D) `complying` 為「遵從的」。
  - **陷阱提醒**：115 Q22 真實字形混淆（`competing` vs `compelling`）。
- **`UST-ENG-037`**｜題型：`形近詞與學術片語`｜來源：`Mock_Exam_116_Diag_01` Q8｜難度：`Medium`
  - **題目**：To curb carbon emissions, the ministry decided to ______ steep tariffs on high-emission industrial imports.
  - **選項**：A) compose / B) dispose / C) impose / D) expose
  - **答案**：**(C)**｜**解析**：課徵關稅／實施法規的固定搭配為 **`impose ... on ...`**（強加、課徵）。 - `compose` 組成/創作；`dispose of` 處理掉；`expose ... to` 暴露於。
  - **陷阱提醒**：`-pose` 詞根四兄弟（impose/expose/dispose/compose）是台聯大極愛考的同根選項組。
- **`UST-ENG-038`**｜題型：`形近詞與學術片語`｜來源：`Mock_Exam_116_Diag_01` Q22｜難度：`Medium`
  - **題目**：In the first sentence of the third paragraph, the phrase **"mutually exclusive"** is closest in meaning to:
  - **選項**：A) equally indispensable / B) financially unsustainable / C) impossible to combine or coexist / D) statistically identical
  - **答案**：**(C)**｜**解析**：`mutually exclusive` 即數學與邏輯中的「互斥」— 兩者無法同時成立或共存結合 (**`impossible to combine or coexist`**)。
  - **陷阱提醒**：115 Q34 曾誤選 `Equally important`！用機率論「互斥事件 $A \cap B = \emptyset$」聯想就永遠不會忘。

### `3. 核心文法：假設語氣與倒裝 (Subjunctive & Inversion)`（12 題）

- **`UST-ENG-039`**｜題型：`假設語氣與倒裝文法`｜來源：`115_UST_English_Exam` Q12｜難度：`Hard`
  - **題目**：Had the data been analyzed more carefully, the error ______ much earlier.
  - **選項**：A) would have been detected / B) had detected / C) detected / D) would detect
  - **答案**：**(A)**｜**解析**：句首 Had + S + Vpp 為與過去事實相反假設倒裝，主句須用 `would have + Vpp`（且 error 被偵測為被動）。
- **`UST-ENG-040`**｜題型：`假設語氣與倒裝文法`｜來源：`115_UST_English_Exam` Q13｜難度：`Medium`
  - **題目**：The proposal requires that every applicant ______ supporting documentation.
  - **選項**：A) submitted / B) submitting / C) submits / D) submit
  - **答案**：**(D)**｜**解析**：意志動詞 `requires that + S + (should) + 原形動詞`，即使主詞 `every applicant` 為單數仍填 `submit`。
- **`UST-ENG-041`**｜題型：`假設語氣與倒裝文法`｜來源：`115_UST_English_Exam` Q15｜難度：`Hard`
  - **題目**：Only after extensive revisions ______ for publication.
  - **選項**：A) the manuscript was accepting / B) the manuscript accepted / C) was the manuscript accepted / D) did the manuscript accept
  - **答案**：**(C)**｜**解析**：`Only after + 介詞片語` 放句首時，主要子句必須主助倒裝且為被動語態：`was the manuscript accepted`。
- **`UST-ENG-042`**｜題型：`假設語氣與倒裝文法`｜來源：`115_UST_English_Exam` Q25｜難度：`Hard`
  - **題目**：If the experiment ______ successfully before the deadline, the researchers would have published the results earlier.
  - **選項**：A) completed / B) was completed / C) had been completed / D) has completed
  - **答案**：**(C)**｜**解析**：主句 `would have published`（與過去相反假設），條件子句須用過去完成式且為主被動一致 `had been completed`。
- **`UST-ENG-043`**｜題型：`假設語氣與倒裝文法`｜來源：`115_UST_English_Exam` Q28｜難度：`Hard`
  - **題目**：It is essential that every participant ______ informed consent.
  - **選項**：A) provided / B) provide / C) providing / D) provides
  - **答案**：**(B)**｜**解析**：`It is essential that + every participant + (should) provide`：必要形容詞觸發假設語氣原形動詞，絕不可選 `provides`。
  - **陷阱提醒**：115 實考 Q28 錯題：受單數 `every participant` 誘騙多加 `-s`。
- **`UST-ENG-044`**｜題型：`假設語氣與倒裝文法`｜來源：`115_UST_English_Exam` Q30｜難度：`Medium`
  - **題目**：The researcher suggested that the survey ______ revised before distribution.
  - **選項**：A) is / B) being / C) was / D) be
  - **答案**：**(D)**｜**解析**：`suggested that + the survey + (should) be revised` 意志動詞後接原形 `be`。
- **`UST-ENG-045`**｜題型：`假設語氣與倒裝文法`｜來源：`Mock_Exam_116_Diag_01` Q13｜難度：`Medium`
  - **題目**：It is imperative that every researcher ______ all potential conflicts of interest prior to manuscript submission.
  - **選項**：A) discloses / B) disclosed / C) disclose / D) disclosing
  - **答案**：**(C)**｜**解析**：`It is imperative / essential / vital / crucial that + S + (should) + V原` 為表必要性的假設語氣，不管主詞 `every researcher` 是單數，動詞**一律用原形 `disclose`**！
  - **陷阱提醒**：115 Q28 真實失分！千萬別被單數主詞 `every researcher` 騙去加 `-s`。
- **`UST-ENG-046`**｜題型：`假設語氣與倒裝文法`｜來源：`Mock_Exam_116_Diag_01` Q15｜難度：`Medium`
  - **題目**：______ the memory leak earlier, the server cluster would not have crashed during peak traffic.
  - **選項**：A) Had the engineers detected / B) If the engineers detected / C) Did the engineers detect / D) Were the engineers to detect
  - **答案**：**(A)**｜**解析**：主句為 `would not have crashed`（與過去事實相反），條件句原為 `If the engineers had detected...`，省略 `If` 後將 `Had` 移至句首倒裝 → **`Had the engineers detected`**。
  - **陷阱提醒**：誤把 `Were ... to V`（與未來相反）與 `Had ... p.p.`（與過去相反）混用。
- **`UST-ENG-047`**｜題型：`假設語氣與倒裝文法`｜來源：`Mock_Exam_116_Diag_01` Q16｜難度：`Medium`
  - **題目**：Only after the peer-review committee completed its second audit ______.
  - **選項**：A) the findings were released to the public / B) released were the findings to the public / C) were the findings released to the public / D) did the findings released to the public
  - **答案**：**(C)**｜**解析**：`Only after + 副詞子句` 置於句首修飾主句時，**主句必須部分倒裝**（助動詞/be 動詞移到主詞前）：**`were the findings released`**。 - (D) 錯：`did` 後不能接被動過去分詞 `released`。
  - **陷阱提醒**：在 (A) 忘記倒裝，或在 (D) 誤用 `did` 搭被動語態。
- **`UST-ENG-048`**｜題型：`假設語氣與倒裝文法`｜來源：`Mock_Exam_116_Diag_01` Q18｜難度：`Medium`
  - **題目**：The ethics board recommended that the outdated consent protocol ______ immediately.
  - **選項**：A) is replaced / B) was replaced / C) be replaced / D) replacing
  - **答案**：**(C)**｜**解析**：`recommend that + S + (should) be + p.p.`：協議是被取代，故用原形被動 **`be replaced`**。
  - **陷阱提醒**：受過去式 `recommended` 影響而誤選 `was replaced`。
- **`UST-ENG-049`**｜題型：`假設語氣與倒裝文法`｜來源：`UST_Mock_Exam_A` Q19｜難度：`Hard`
  - **題目**：Seldom _______ such a remarkable display of talent in a high school musical production.
  - **選項**：A) I have seen / B) have I seen / C) I saw / D) do I see / E) I am seeing
  - **答案**：**(B)**｜**解析**：否定副詞 (Seldom) 放句首，後面子句必須「倒裝 (助動詞 + 主詞 + 動詞)」。(B) 符合現在完成式的倒裝結構。
  - **陷阱提醒**：否定副詞 `Seldom` 置句首必倒裝；意志動詞 `insisted that` 子句用原形動詞 `(should) V`。
- **`UST-ENG-050`**｜題型：`假設語氣與倒裝文法`｜來源：`UST_Mock_Exam_A` Q20｜難度：`Hard`
  - **題目**：The project manager insisted that the software update _______ launched before the end of the fiscal quarter to meet client demands.
  - **選項**：A) is / B) was / C) be / D) has been / E) will be
  - **答案**：**(C)**｜**解析**：意志動詞 (insist, suggest, demand 等) 後接 that 子句時，子句動詞須使用原形動詞（前方省略了 should）。故選 (C) be。
  - **陷阱提醒**：否定副詞 `Seldom` 置句首必倒裝；意志動詞 `insisted that` 子句用原形動詞 `(should) V`。

### `4. 核心文法：時態一致與主詞動詞一致 (Tense & S-V Agreement)`（9 題）

- **`UST-ENG-051`**｜題型：`時態與主詞動詞一致`｜來源：`115_UST_English_Exam` Q14｜難度：`Medium`
  - **題目**：The study, together with several follow-up investigations, ______ the hypothesis.
  - **選項**：A) supports / B) are supporting / C) support / D) have supported
  - **答案**：**(A)**｜**解析**：`A, together with B` 動詞隨前主詞 `The study`（單數）一致，故選 `supports`。
- **`UST-ENG-052`**｜題型：`時態與主詞動詞一致`｜來源：`115_UST_English_Exam` Q16｜難度：`Medium`
  - **題目**：The results were inconsistent, ______ difficult to draw definitive conclusions.
  - **選項**：A) which make / B) made it / C) making it / D) it made
  - **答案**：**(C)**｜**解析**：逗號後無連接詞且主詞為整件事，用現在分詞構句 `making it difficult to...` 表自然結果。
- **`UST-ENG-053`**｜題型：`時態與主詞動詞一致`｜來源：`115_UST_English_Exam` Q26｜難度：`Medium`
  - **題目**：The book, along with several journal articles, ______ required reading for the course.
  - **選項**：A) are / B) were / C) have been / D) is
  - **答案**：**(D)**｜**解析**：`The book, along with...` 動詞隨前主詞 `The book`（單數），選 `is`。
- **`UST-ENG-054`**｜題型：`時態與主詞動詞一致`｜來源：`115_UST_English_Exam` Q27｜難度：`Hard`
  - **題目**：By next year, they ______ the project for over five years.
  - **選項**：A) work on / B) will have been working on / C) have worked on / D) worked on
  - **答案**：**(B)**｜**解析**：`By next year` 搭配 `for over five years` 表至未來某時間點已持續一段時間，用未來完成進行式 `will have been working on`。
- **`UST-ENG-055`**｜題型：`時態與主詞動詞一致`｜來源：`115_UST_English_Exam` Q29｜難度：`Hard`
  - **題目**：The data ______ carefully analyzed before conclusions were drawn.
  - **選項**：A) has been / B) was / C) were / D) are
  - **答案**：**(C)**｜**解析**：學術英文 `data` 作複數名詞使用，且後方 `before conclusions were drawn` 要求過去時態一致，故選複數過去被動 `were`。
  - **陷阱提醒**：115 實考 Q29 錯題：忽略過去時態一致與 `data` 複數用法（誤選 `has been`）。
- **`UST-ENG-056`**｜題型：`時態與主詞動詞一致`｜來源：`Mock_Exam_116_Diag_01` Q14｜難度：`Hard`
  - **題目**：The experimental data ______ independently verified by two laboratories before the final report was published.
  - **選項**：A) has been / B) have been / C) were / D) are
  - **答案**：**(C)**｜**解析**：1. 時間副詞子句 `before the final report was published` 為**過去式**，動作發生在過去時間點之前或同屬過去事件，故不可用現在完成式 `has been / have been` 或現在式 `are`。 2. 正式學術英文中 `data`（單數 `datum`）採複數動詞 **`were`**。
  - **陷阱提醒**：115 Q29 曾誤選現在完成式 `has been`，忘記核對後半句 `were drawn` 的過去時態！
- **`UST-ENG-057`**｜題型：`時態與主詞動詞一致`｜來源：`Mock_Exam_116_Diag_01` Q17｜難度：`Medium`
  - **題目**：The lead algorithm, along with several auxiliary preprocessing modules, ______ scheduled for deployment next Monday.
  - **選項**：A) are / B) were / C) is / D) have been
  - **答案**：**(C)**｜**解析**：`A, along with / together with / as well as B` 的真正主詞為前面的 `A`（單數 `The lead algorithm`），且時間為 `next Monday`，故動詞選單數 **`is`**。
  - **陷阱提醒**：被逗號內複數名詞 `modules` 干擾而誤選 `are`。
- **`UST-ENG-058`**｜題型：`時態與主詞動詞一致`｜來源：`Mock_Exam_116_Diag_01` Q19｜難度：`Medium`
  - **題目**：The telemetry logs were heavily corrupted, ______ impossible to reconstruct the exact failure sequence.
  - **選項**：A) which make it / B) made it / C) making it / D) it made
  - **答案**：**(C)**｜**解析**：原句為非限定關代 `, which made it impossible to...`，簡化為分詞構句表結果 → **`making it`**。(A) `which` 指代整件事應為單數 `makes`（且時態不合）；(B)(D) 缺乏連接詞形成 Run-on sentence。
  - **陷阱提醒**：漏看逗號後沒有連接詞，誤選限定動詞 `made it`。
- **`UST-ENG-059`**｜題型：`時態與主詞動詞一致`｜來源：`Mock_Exam_116_Diag_01` Q20｜難度：`Medium`
  - **題目**：By the end of next semester, the research team ______ on this quantum compiler for nearly four years.
  - **選項**：A) will have been working / B) has been working / C) worked / D) is working
  - **答案**：**(A)**｜**解析**：`By + 未來時間點` 搭配 `for + 一段時間` 為**未來完成（進行）式**標準訊號 → **`will have been working`**。
  - **陷阱提醒**：忽略 `By next...` 的未來截止點而誤選現在完成進行式 `has been working`。

### `5. 克漏字與篇章結構 (Cloze & Discourse Logical Flow)`（7 題）

- **`UST-ENG-060`**｜題型：`克漏字與篇章邏輯`｜來源：`UST_Mock_Exam_A` Q6｜難度：`Medium`
  - **題目**：Choose the best word to fill blank **(6)** in the passage *The Future of Urban Commuting*.
  - **選項**：A) facilitate / B) hinder / C) boost / D) guarantee / E) dictate
  - **答案**：**(B)**｜**解析**：亂停在人行道的滑板車會「阻礙 (hinder)」身障人士的行動。(A) 促進；(C) 提升。
  - **陷阱提醒**：先看空格前後轉折詞 (However / Despite / Without) 與固定搭配動詞。
- **`UST-ENG-061`**｜題型：`克漏字與篇章邏輯`｜來源：`UST_Mock_Exam_A` Q7｜難度：`Medium`
  - **題目**：Choose the best word to fill blank **(7)** in the passage *The Future of Urban Commuting*.
  - **選項**：A) demolish / B) bypass / C) revolutionize / D) jeopardize / E) replicate
  - **答案**：**(C)**｜**解析**：儘管有陣痛期，專家相信微移動將會「徹底改變 (revolutionize)」城市交通。(A) 拆除；(B) 繞過；(D) 危害。
  - **陷阱提醒**：先看空格前後轉折詞 (However / Despite / Without) 與固定搭配動詞。
- **`UST-ENG-062`**｜題型：`克漏字與篇章邏輯`｜來源：`UST_Mock_Exam_A` Q8｜難度：`Easy`
  - **題目**：Choose the best word to fill blank **(8)** in the passage *The Future of Urban Commuting*.
  - **選項**：A) consensus / B) contradiction / C) deadlock / D) dilemma / E) diagnosis
  - **答案**：**(A)**｜**解析**：計畫的成功取決於政府與私人企業能否達成「共識 (consensus)」。
  - **陷阱提醒**：先看空格前後轉折詞 (However / Despite / Without) 與固定搭配動詞。
- **`UST-ENG-063`**｜題型：`克漏字與篇章邏輯`｜來源：`UST_Mock_Exam_A` Q9｜難度：`Hard`
  - **題目**：Choose the best word to fill blank **(9)** in the passage *The Future of Urban Commuting*.
  - **選項**：A) maximized / B) overshadowed / C) illuminated / D) verified / E) justified
  - **答案**：**(B)**｜**解析**：若無合作，微移動的潛在好處可能會被大眾的反彈和安全疑慮所「掩蓋/使黯然失色 (overshadowed)」。
  - **陷阱提醒**：先看空格前後轉折詞 (However / Despite / Without) 與固定搭配動詞。
- **`UST-ENG-064`**｜題型：`克漏字與篇章邏輯`｜來源：`UST_Mock_Exam_A` Q10｜難度：`Medium`
  - **題目**：Choose the best word to fill blank **(10)** in the passage *The Future of Urban Commuting*.
  - **選項**：A) traditions / B) stagnation / C) innovation / D) isolation / E) hesitation
  - **答案**：**(C)**｜**解析**：永續城市環境需要在擁抱「創新 (innovation)」與維持秩序間取得平衡。
  - **陷阱提醒**：先看空格前後轉折詞 (However / Despite / Without) 與固定搭配動詞。
- **`UST-ENG-065`**｜題型：`克漏字與篇章邏輯`｜來源：`UST_Mock_Exam_A` Q17｜難度：`Easy`
  - **題目**：Read the following sentences from a short paragraph about sleep deprivation. One of them does NOT fit the logical flow of the passage. Which one is it?
  - **選項**：A) Chronic sleep deprivation has been linked to a variety of severe health issues. / B) Individuals who consistently get less than six hours of sleep are at a higher risk for heart disease. / C) Many successful entrepreneurs attribute their achievements to waking up at 4:00 AM every day. / D) Furthermore, lack of adequate rest can severely impair cognitive functions such as memory and decision-making. / E) Over time, these physical and mental tolls can significantly decrease a person's overall quality of life.
  - **答案**：**(C)**｜**解析**：整段在討論「睡眠剝奪 (sleep deprivation)」的負面影響（心臟病、認知功能受損等），只有 (C) 在講成功企業家早上4點起床，與「睡眠不足的危害」邏輯不符。
  - **陷阱提醒**：找出段落核心主題句與承接代名詞 (`these tolls`, `this shift`)，刪除偏題句。
- **`UST-ENG-066`**｜題型：`克漏字與篇章邏輯`｜來源：`UST_Mock_Exam_A` Q18｜難度：`Medium`
  - **題目**：Read the following sentences from a short paragraph about the history of photography. One of them does NOT fit the logical flow of the passage. Which one is it?
  - **選項**：A) The invention of the camera obscura laid the foundational principles for capturing images. / B) In the 19th century, chemical processes were developed to permanently fix images onto physical surfaces. / C) Digital cameras eventually replaced film, drastically changing how photos are stored and shared. / D) Many modern smartphones now feature multiple lenses for ultra-wide and telephoto photography. / E) This shift to digital technology made photography more accessible to the general public than ever before.
  - **答案**：**(D)**｜**解析**：文章依時間軸講述攝影歷史（暗箱 -> 19世紀化學顯影 -> 數位相機取代底片 -> 讓大眾更容易接觸攝影）。(D) 突然跳到現代智慧型手機的多鏡頭技術細節，打斷了整體科技演進與普及性的歷史脈絡。
  - **陷阱提醒**：找出段落核心主題句與承接代名詞 (`these tolls`, `this shift`)，刪除偏題句。

### `6. 句意替換與對話理解 (Sentence Transform & Dialogue)`（6 題）

- **`UST-ENG-067`**｜題型：`句意替換與對話理解`｜來源：`UST_Mock_Exam_A` Q11｜難度：`Hard`
  - **題目**：Choose the option that best preserves the meaning of: > Had the management team foreseen the supply chain disruptions, they would have diversified their suppliers earlier.
  - **選項**：A) The management team foresaw the disruptions and diversified their suppliers. / B) Because they diversified their suppliers, the management team avoided supply chain disruptions. / C) The management team did not foresee the disruptions, so they failed to diversify their suppliers in time. / D) The management team will diversify their suppliers if they foresee any future disruptions. / E) Diversifying suppliers caused the management team to experience supply chain disruptions.
  - **答案**：**(C)**｜**解析**：原句為與過去事實相反的假設語氣倒裝 `Had + S + Vpp..., S + would have + Vpp...`，意即「如果管理層當初有預見...他們早就會...」。事實是：他們沒有預見，所以沒有提早分散供應商。(C) 完美表達此意。
  - **陷阱提醒**：假設語氣倒裝 (`Had S Vpp`) 與 `Not only... but also` 為句意替換高頻考法。
- **`UST-ENG-068`**｜題型：`句意替換與對話理解`｜來源：`UST_Mock_Exam_A` Q12｜難度：`Medium`
  - **題目**：Choose the option that best preserves the meaning of: > Not only does regular exercise improve cardiovascular health, but it also enhances cognitive function and reduces stress.
  - **選項**：A) Regular exercise improves cognitive function at the expense of cardiovascular health. / B) Reducing stress is the only proven benefit of regular cardiovascular exercise. / C) Besides boosting heart health, working out regularly benefits the brain and lowers stress levels. / D) You must choose between improving your heart health or reducing your stress when exercising. / E) Cognitive function and stress levels are unaffected by cardiovascular workouts.
  - **答案**：**(C)**｜**解析**：原句使用 `Not only... but also...` 句型，表示規律運動既能改善心血管，也能提升認知與減壓。(C) Besides (除了...之外還有) 完美替換。
  - **陷阱提醒**：假設語氣倒裝 (`Had S Vpp`) 與 `Not only... but also` 為句意替換高頻考法。
- **`UST-ENG-069`**｜題型：`句意替換與對話理解`｜來源：`UST_Mock_Exam_A` Q13｜難度：`Easy`
  - **題目**：Choose the option that best preserves the meaning of: > The committee rejected the proposal on the grounds that it lacked a feasible financial plan.
  - **選項**：A) The proposal was approved despite its weak financial plan. / B) The committee turned down the proposal because its financial plan was impractical. / C) The committee rejected the financial plan but accepted the rest of the proposal. / D) A feasible financial plan was the only thing the committee liked about the proposal. / E) The proposal was rejected because it requested too much financial support.
  - **答案**：**(B)**｜**解析**：`on the grounds that` (基於...理由)。(B) 的 `because` 與 `impractical` 準確替換了原句的 `lacked a feasible`。
  - **陷阱提醒**：假設語氣倒裝 (`Had S Vpp`) 與 `Not only... but also` 為句意替換高頻考法。
- **`UST-ENG-070`**｜題型：`句意替換與對話理解`｜來源：`UST_Mock_Exam_A` Q14｜難度：`Medium`
  - **題目**：**Student**: I received a C on my midterm paper. I really thought I addressed all the prompts clearly.     **Professor**: Your thesis was strong, but your supporting arguments lacked concrete evidence. You need to integrate more peer-reviewed sources.     **Student**: I see. I guess I relied too much on my own interpretations rather than academic literature.  **What is the main reason for the student's low grade?**
  - **選項**：A) The thesis statement was confusing and off-topic. / B) The student plagiarized from academic literature. / C) The student failed to answer the essay prompts. / D) The arguments were not backed up by sufficient scholarly evidence. / E) The professor lost the student's bibliography page.
  - **答案**：**(D)**｜**解析**：教授提到「supporting arguments lacked concrete evidence... integrate more peer-reviewed sources」，指其論點缺乏學術文獻的具體證據支持。
  - **陷阱提醒**：注意口語慣用語（如 `hold me back`、`store credit`）的言外之意。
- **`UST-ENG-071`**｜題型：`句意替換與對話理解`｜來源：`UST_Mock_Exam_A` Q15｜難度：`Medium`
  - **題目**：**Colleague A**: Are you going to apply for the overseas branch manager position?     **Colleague B**: I'm tempted, but the thought of uprooting my family right now is holding me back.     **Colleague A**: Well, opportunities like this are few and far between. It might be worth a discussion with your spouse.  **What does Colleague B's response imply?**
  - **選項**：A) He is definitely not going to apply for the position. / B) He is hesitant to apply because of his family situation. / C) He has already discussed the opportunity with his family. / D) He thinks the position overseas does not pay enough. / E) He believes there will be many similar opportunities in the future.
  - **答案**：**(B)**｜**解析**：B 說 "the thought of uprooting my family right now is holding me back" (要全家連根拔起搬遷的想法讓我卻步)，代表他因為家庭因素而猶豫。
  - **陷阱提醒**：注意口語慣用語（如 `hold me back`、`store credit`）的言外之意。
- **`UST-ENG-072`**｜題型：`句意替換與對話理解`｜來源：`UST_Mock_Exam_A` Q16｜難度：`Easy`
  - **題目**：**Customer**: I’d like to return this jacket. The zipper broke after I wore it only twice.     **Clerk**: I apologize for the inconvenience. Unfortunately, since you've removed the tags and don't have the receipt, I can only offer you store credit.     **Customer**: That's frustrating, but I suppose I can use it to buy a pair of shoes I've been eyeing.  **What will likely happen next?**
  - **選項**：A) The customer will receive a full cash refund. / B) The customer will exchange the jacket for a new one. / C) The customer will leave the store without returning the jacket. / D) The clerk will repair the broken zipper for the customer. / E) The customer will accept store credit and potentially purchase shoes.
  - **答案**：**(E)**｜**解析**：店員只能提供 store credit (店家購物金)，顧客雖無奈但說 "I suppose I can use it to buy a pair of shoes I've been eyeing" (我想我可以用它來買我看上的一雙鞋)，故選 (E)。
  - **陷阱提醒**：注意口語慣用語（如 `hold me back`、`store credit`）的言外之意。

### `7. 學術閱讀理解與推論 (Reading Comprehension)`（28 題）

- **`UST-ENG-073`**｜題型：`長篇閱讀主旨與推論`｜來源：`115_UST_English_Exam` Q31｜難度：`Medium`
  - **題目**：What is the primary focus of the passage?
  - **選項**：A) Educational objectives / B) Labor shortages / C) Political systems / D) University funding
  - **答案**：**(A)**｜**解析**：首段即點出高等教育長期爭論實用技能 vs 知性培養，即『教育目標 (Educational objectives)』。
- **`UST-ENG-074`**｜題型：`長篇閱讀主旨與推論`｜來源：`115_UST_English_Exam` Q32｜難度：`Medium`
  - **題目**：Which of the following can be inferred from the passage about the relationship between vocational and liberal education?
  - **選項**：A) Universities should abandon liberal education in favor of vocational training. / B) The two approaches are fundamentally incompatible. / C) Vocational education is more valuable than liberal education. / D) The distinction between the two approaches may be less significant than traditionally assumed.
  - **答案**：**(D)**｜**解析**：末段首句 `the distinction between these goals may be overstated` 對應 (D) 兩者差異不如傳統假設般巨大。
- **`UST-ENG-075`**｜題型：`長篇閱讀主旨與推論`｜來源：`115_UST_English_Exam` Q33｜難度：`Medium`
  - **題目**：According to the second paragraph, what role should universities play?
  - **選項**：A) Cultivate broader intellectual capacities / B) Focus exclusively on employment / C) Avoid professional training / D) Reduce academic standards
  - **答案**：**(A)**｜**解析**：第二段主張培養批判思考、倫理推理與公民參與，即更廣泛的知性能力。
- **`UST-ENG-076`**｜題型：`長篇閱讀主旨與推論`｜來源：`115_UST_English_Exam` Q35｜難度：`Medium`
  - **題目**：According to recent studies, what combination of qualities do employers increasingly seek in graduates?
  - **選項**：A) Technical expertise, communication skills, adaptability, and independent thought / B) Communication skills, adaptability, and civic engagement / C) Technical expertise, adaptability, and leadership ability / D) Technical expertise, communication skills, and professional experience
  - **答案**：**(A)**｜**解析**：末段明確列舉：`technical expertise`, `communication skills`, `adaptability`, and `independent thought`。
- **`UST-ENG-077`**｜題型：`長篇閱讀主旨與推論`｜來源：`115_UST_English_Exam` Q36｜難度：`Medium`
  - **題目**：How would you best describe the author's attitude toward the issue discussed in the passage?
  - **選項**：A) Indifferent / B) Strongly liberal / C) Balanced / D) Strongly vocational
  - **答案**：**(C)**｜**解析**：文章並陳職業與博雅兩派觀點，末段主張整合，態度平衡客觀 (`Balanced`)。
- **`UST-ENG-078`**｜題型：`長篇閱讀主旨與推論`｜來源：`115_UST_English_Exam` Q37｜難度：`Medium`
  - **題目**：Which of the following statements would the author most likely agree with?
  - **選項**：A) Technical training should replace critical thinking. / B) Liberal education is obsolete. / C) Universities should abandon vocational programs. / D) Educational goals can be integrated.
  - **答案**：**(D)**｜**解析**：末句 `advocate integrating vocational and liberal educational objectives` 支持 (D) 教育目標可整合。
- **`UST-ENG-079`**｜題型：`長篇閱讀主旨與推論`｜來源：`115_UST_English_Exam` Q38｜難度：`Medium`
  - **題目**：According to the passage, how does the traditional view characterize scientific progress?
  - **選項**：A) Revolutionary / B) Cyclical / C) Cumulative / D) Unpredictable
  - **答案**：**(C)**｜**解析**：首句 `steady accumulation of knowledge` 直接對應 (C) Cumulative（累積的）。
- **`UST-ENG-080`**｜題型：`長篇閱讀主旨與推論`｜來源：`115_UST_English_Exam` Q39｜難度：`Medium`
  - **題目**：Why do historians of science challenge the traditional view of scientific progress?
  - **選項**：A) Science lacks objectivity / B) Theories never change / C) Progress may involve major disruptions / D) Discoveries are accidental
  - **答案**：**(C)**｜**解析**：首段指出重大進展常伴隨 `conceptual upheaval`（觀念劇變/斷裂）。
- **`UST-ENG-081`**｜題型：`長篇閱讀主旨與推論`｜來源：`115_UST_English_Exam` Q40｜難度：`Medium`
  - **題目**：According to the passage, what does the term "normal science" refer to?
  - **選項**：A) Scientific revolutions / B) Interdisciplinary research / C) Failed experiments / D) Research conducted within an accepted framework
  - **答案**：**(D)**｜**解析**：第二段定義 `normal science` 為研究人員在既有典範框架 (`shared frameworks`) 內進行研究。
- **`UST-ENG-082`**｜題型：`長篇閱讀主旨與推論`｜來源：`115_UST_English_Exam` Q41｜難度：`Medium`
  - **題目**：According to Kuhn's theory, when do scientific revolutions occur?
  - **選項**：A) When anomalies accumulate / B) When funding increases / C) When technology advances / D) When researchers cooperate
  - **答案**：**(A)**｜**解析**：第二段：`when anomalies accumulate... scientific revolutions may occur`。
- **`UST-ENG-083`**｜題型：`長篇閱讀主旨與推論`｜來源：`115_UST_English_Exam` Q42｜難度：`Medium`
  - **題目**：What can be inferred about Kuhn's view of scientific progress?
  - **選項**：A) Scientific advancement sometimes requires abandoning established assumptions. / B) Scientific paradigms prevent meaningful progress. / C) Scientific revolutions occur frequently in all disciplines. / D) Scientific knowledge develops in a completely predictable manner.
  - **答案**：**(A)**｜**解析**：由典範轉移定義可推知科學進步有時須放棄既有假設。
- **`UST-ENG-084`**｜題型：`長篇閱讀主旨與推論`｜來源：`115_UST_English_Exam` Q43｜難度：`Medium`
  - **題目**：What does the passage suggest about Kuhn's ideas today?
  - **選項**：A) They are universally accepted. / B) They have been completely rejected. / C) They are outdated. / D) They remain influential.
  - **答案**：**(D)**｜**解析**：末段末句 `Kuhn's work continues to influence discussions` 對應 (D) 仍具影響力。
- **`UST-ENG-085`**｜題型：`長篇閱讀主旨與推論`｜來源：`115_UST_English_Exam` Q44｜難度：`Hard`
  - **題目**：What is the primary purpose of the passage?
  - **選項**：A) To explain and evaluate Kuhn's theory / B) To criticize modern science / C) To discuss laboratory methods / D) To compare scientific disciplines
  - **答案**：**(A)**｜**解析**：全文既解釋 Kuhn 典範與革命理論，也於第三段呈現學界爭議，屬於『解釋與評析 (`explain and evaluate`)』。
  - **陷阱提醒**：115 實考 Q44 錯題：主旨辨識須兼顧介紹與第三段正反評估。
- **`UST-ENG-086`**｜題型：`長篇閱讀主旨與推論`｜來源：`115_UST_English_Exam` Q45｜難度：`Medium`
  - **題目**：What is the primary purpose of the passage?
  - **選項**：A) To advocate eliminating peer review / B) To explain the history of academic publishing / C) To discuss the benefits and challenges of open-access publishing / D) To criticize government research funding
  - **答案**：**(C)**｜**解析**：首段講優點、二段講批評挑戰、三段講平衡，總目標為探討開放取用出版的利弊挑戰。
- **`UST-ENG-087`**｜題型：`長篇閱讀主旨與推論`｜來源：`115_UST_English_Exam` Q46｜難度：`Medium`
  - **題目**：According to proponents of open-access publishing, what is one of its major benefits?
  - **選項**：A) Reduced scientific collaboration / B) Stricter government regulation / C) Higher subscription fees / D) Broader access to research findings
  - **答案**：**(D)**｜**解析**：首段提及免費公開取用可促進公平與能見度 (`Broader access to research findings`)。
- **`UST-ENG-088`**｜題型：`長篇閱讀主旨與推論`｜來源：`115_UST_English_Exam` Q47｜難度：`Medium`
  - **題目**：Which of the following would the author most likely support?
  - **選項**：A) Replacing peer review with automated evaluation systems. / B) Expanding access to research while maintaining rigorous quality standards. / C) Restricting access to publicly funded research. / D) Eliminating all publication fees for academic journals.
  - **答案**：**(B)**｜**解析**：末段末句主張在平衡可及性 (`accessibility`) 與品質標準 (`quality`) 間尋求永續方案。
- **`UST-ENG-089`**｜題型：`長篇閱讀主旨與推論`｜來源：`115_UST_English_Exam` Q48｜難度：`Medium`
  - **題目**：Which of the following best describes the author's approach to discussing open-access publishing?
  - **選項**：A) Dismissive and indifferent / B) Persuasive and enthusiastic / C) Analytical and evidence-based / D) Critical and skeptical
  - **答案**：**(C)**｜**解析**：文章提出支持與反對論據並客觀分析，語氣屬於分析且以證據為基礎 (`Analytical and evidence-based`)。
- **`UST-ENG-090`**｜題型：`長篇閱讀主旨與推論`｜來源：`115_UST_English_Exam` Q49｜難度：`Medium`
  - **題目**：Which of the following statements would the author most likely agree with?
  - **選項**：A) All open-access journals are predatory. / B) Open access can be valuable if quality standards are maintained. / C) Subscription-based journals should be abolished immediately. / D) Peer review is unnecessary in modern publishing.
  - **答案**：**(B)**｜**解析**：由第三段與結語可知，只要維持嚴謹同儕審查品質，Open access 具高度價值。
- **`UST-ENG-091`**｜題型：`長篇閱讀主旨與推論`｜來源：`115_UST_English_Exam` Q50｜難度：`Medium`
  - **題目**：Which of the following concerns about open-access publishing is discussed by critics in the passage?
  - **選項**：A) Open-access publishing reduces the visibility of research. / B) Open-access journals discourage scientific collaboration. / C) Financial barriers may shift from readers to researchers. / D) Governments prohibit researchers from publishing freely.
  - **答案**：**(C)**｜**解析**：第二段明確指出 APCs 將財務負擔從讀者轉嫁給研究者 (`shifting financial burdens from readers to researchers`)。
- **`UST-ENG-092`**｜題型：`長篇閱讀主旨與推論`｜來源：`Mock_Exam_116_Diag_01` Q21｜難度：`Medium`
  - **題目**：What is the primary purpose of the passage?
  - **選項**：A) To argue that deep neural networks should be banned from medical settings / B) To examine the tension between AI transparency and performance, and discuss balanced governance / C) To prove that proprietary software always outperforms open-source models / D) To trace the early mathematical history of neural networks
  - **答案**：**(B)**｜**解析**：第一段提出演算法透明的必要性，第二段指出可解釋性與準確度的張力，第三段提出風險分級治理（risk-tiered governance）的平衡方案，故選 **(B)**。
  - **陷阱提醒**：115 Q44 曾在主旨題粗心失分；主旨選項若有極端詞（`banned`, `always`）通常直接淘汰。
- **`UST-ENG-093`**｜題型：`長篇閱讀主旨與推論`｜來源：`Mock_Exam_116_Diag_01` Q23｜難度：`Medium`
  - **題目**：According to the second paragraph, why do deep neural networks often resist simple human explanation?
  - **選項**：A) They rely on outdated historical census data. / B) They capture complex, non-linear interactions across millions of parameters. / C) They lack empirical validation in real-world benchmarks. / D) Regulators prohibit developers from documenting their code.
  - **答案**：**(B)**｜**解析**：第二段第二句明言：`precisely because they capture intricate, non-linear interactions across millions of parameters`，對應 **(B)**。
  - **陷阱提醒**：留意 `intricate` 換字改寫為 `complex`。
- **`UST-ENG-094`**｜題型：`長篇閱讀主旨與推論`｜來源：`Mock_Exam_116_Diag_01` Q24｜難度：`Medium`
  - **題目**：Which regulatory approach would the author most likely endorse based on the final paragraph?
  - **選項**：A) Enforcing identical explainability rules on every commercial and medical AI tool / B) Applying stricter transparency and auditing standards to high-risk domains while keeping lighter oversight for low-risk tools / C) Eliminating all external auditing to maximize predictive accuracy / D) Replacing machine learning models with manual human review in all sectors
  - **答案**：**(B)**｜**解析**：末段提出 `risk-tiered governance`（風險分級治理）：高風險關鍵應用要求嚴格可解釋性與外部稽核，低風險商業工具則可採定期基準測試，完全對應 **(B)**。
  - **陷阱提醒**：(A) 正好與 `Rather than imposing a rigid one-size-fits-all mandate` 相反。
- **`UST-ENG-095`**｜題型：`長篇閱讀主旨與推論`｜來源：`Mock_Exam_116_Diag_01` Q25｜難度：`Medium`
  - **題目**：How would you best describe the author's tone throughout the passage?
  - **選項**：A) Alarmist and hostile toward AI research / B) Dismissive of regulatory concerns / C) Balanced and analytical / D) Sarcastic and informal
  - **答案**：**(C)**｜**解析**：文章客觀並列支持透明派與重視效能派論點，最後以務實的分級治理收尾，屬於典型的學術 **`Balanced and analytical`** 語氣。
  - **陷阱提醒**：避開情緒化字眼 (`alarmist`, `hostile`, `dismissive`, `sarcastic`)。
- **`UST-ENG-096`**｜題型：`長篇閱讀主旨與推論`｜來源：`UST_Mock_Exam_A` Q21｜難度：`Medium`
  - **題目**：What is the primary purpose of the passage?
  - **選項**：A) To provide a historical overview of how clothing manufacturing evolved. / B) To argue that sustainable fashion is too expensive for the average consumer. / C) To expose the negative environmental and ethical impacts of the fast fashion industry. / D) To praise fast fashion for making trendy clothes affordable to everyone. / E) To explain why synthetic fibers are superior to natural natural fibers.
  - **答案**：**(C)**｜**解析**：主旨題。文章第一段先介紹快時尚的崛起，接著馬上點出 "However, this seemingly beneficial accessibility masks a multitude of hidden costs, primarily environmental and ethical." 隨後兩段分別論述環境與道德的負面影響，故選 (C)。
  - **陷阱提醒**：先定位段落轉折詞 `However` 與結論段作者主張。
- **`UST-ENG-097`**｜題型：`長篇閱讀主旨與推論`｜來源：`UST_Mock_Exam_A` Q22｜難度：`Easy`
  - **題目**：According to the passage, which of the following is a direct environmental consequence of fast fashion?
  - **選項**：A) An increase in international flights transporting garments. / B) The release of microplastics into the ocean from washing clothes. / C) The depletion of natural cotton reserves worldwide. / D) A decrease in the use of fossil fuels for manufacturing. / E) The collapse of factory buildings due to poor construction.
  - **答案**：**(B)**｜**解析**：細節題。第二段明確提到 "When clothes are washed, they shed microplastics into the ocean..."，故選 (B)。
  - **陷阱提醒**：先定位段落轉折詞 `However` 與結論段作者主張。
- **`UST-ENG-098`**｜題型：`長篇閱讀主旨與推論`｜來源：`UST_Mock_Exam_A` Q23｜難度：`Hard`
  - **題目**：What does the passage suggest about the phrase "democratized style" in the first paragraph?
  - **選項**：A) It means that politicians now dictate fashion trends. / B) It implies that fashion has become a voting issue in developing countries. / C) It refers to making fashionable clothing affordable and accessible to the general public. / D) It describes a system where consumers vote on which styles should be produced. / E) It indicates that fashion models are chosen from diverse backgrounds.
  - **答案**：**(C)**｜**解析**：字意推論題。"democratize" 原意為民主化，在此處指快時尚讓原本昂貴的潮流服飾變得平價，讓「大眾都能輕易取得 (affordable and accessible to the general public)」，故選 (C)。
  - **陷阱提醒**：先定位段落轉折詞 `However` 與結論段作者主張。
- **`UST-ENG-099`**｜題型：`長篇閱讀主旨與推論`｜來源：`UST_Mock_Exam_A` Q24｜難度：`Medium`
  - **題目**：Based on the passage, why is it difficult to promote sustainable fashion alternatives?
  - **選項**：A) Sustainable clothes are generally less fashionable than fast fashion items. / B) Consumers prefer synthetic fibers because they are easier to wash. / C) Governments actively ban the sale of sustainable clothing brands. / D) Sustainable fashion is often viewed as elitist because of its higher cost. / E) Ethical brands do not produce enough clothing to meet global demand.
  - **答案**：**(D)**｜**解析**：細節題。第四段提到 "...these alternatives are frequently criticized for being elitist due to their higher price points."，說明永續時尚因為太貴而被認為是菁英主義，難以推廣。
  - **陷阱提醒**：先定位段落轉折詞 `However` 與結論段作者主張。
- **`UST-ENG-100`**｜題型：`長篇閱讀主旨與推論`｜來源：`UST_Mock_Exam_A` Q25｜難度：`Medium`
  - **題目**：What can be inferred about the author’s stance on the responsibility for reforming the fashion industry?
  - **選項**：A) The author believes that only governments have the power to fix the industry. / B) The author thinks consumers should boycott all fashion brands immediately. / C) The author argues that change requires both corporate accountability enforced by laws and a shift in consumer behavior. / D) The author feels that fashion brands will voluntarily improve their practices without external pressure. / E) The author suggests that developing countries should stop accepting outsourced manufacturing jobs.
  - **答案**：**(C)**｜**解析**：推論題。最後一段指出 "Governments must enforce stricter regulations... Simultaneously, consumers need to shift their mindset..."，代表作者認為改革需要政府（法規/企業責任）和消費者雙管齊下。
  - **陷阱提醒**：先定位段落轉折詞 `However` 與結論段作者主張。

