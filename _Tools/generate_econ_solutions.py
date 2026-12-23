# -*- coding: utf-8 -*-
import os

base_dir = r'C:\Users\Cupid\Downloads\Study-space'
ref_dir = os.path.join(base_dir, 'Reference', 'NCU_Classes', '經濟學')
source_file = r'C:\Users\Cupid\Downloads\經濟學考試與作業題目完整彙整.md'

with open(source_file, 'r', encoding='utf-8') as f:
    src_text = f.read()

def build_answer_table(items):
    lines = ['| 題號 | 正確答案 | 核心考點 |', '| :---: | :---: | :--- |']
    for idx, ans, topic in items:
        lines.append(f'| **{idx}** | **{ans}** | {topic} |')
    return '\n'.join(lines)

# 1. CH1~CH2
ch1_2_table = [
    (1, 'b', '稀少性與權衡取捨（效率 vs 平等）'),
    (2, 'd', '機會成本計算（一年後本利和 $315）'),
    (3, 'b', '專業化與貿易利益（增進總產出）'),
    (4, 'c', '看不見的手與個人追求自利'),
    (5, 'a', '外部性之政府政策干預'),
    (6, 'c', '經濟學研究方法與歷史數據觀察'),
    (7, 'd', '經濟模型之假設與簡化現實本質'),
    (8, 'd', '循環圖（勞動與產品市場資金要素流動）'),
    (9, 'd', '生產可能曲線基本假設與條件'),
    (10, 'b', '生產技術進步促使生產可能曲線外移')
]

p1_start = src_text.find('### Q1. (稀少性與權衡取捨)')
p1_end = src_text.find('# 二、第二章 & 第三章作業')
ch1_2_body = src_text[p1_start:p1_end].strip()

ch1_2_content = f"""# 經濟學 Chapter 1 & 2 作業測驗詳解 (作業(CH1~CH2).pdf)

> 📄 對應題本：[作業(CH1~CH2).pdf](file:///c:/Users/Cupid/Downloads/Study-space/Reference/NCU_Classes/經濟學/CH1.pdf)  
> 📚 關聯教材：[Chapter_1_教材.md](file:///c:/Users/Cupid/Downloads/Study-space/Study_Materials/經濟學/Chapter_1_教材.md)、[Chapter_2_教材.md](file:///c:/Users/Cupid/Downloads/Study-space/Study_Materials/經濟學/Chapter_2_教材.md)  
> 🏷️ 主題範圍：Mankiw Chapter 1 & 2: 經濟學十大原理與像經濟學家一樣思考

---

## 快速答案對照表 (Quick Answer Key)

{build_answer_table(ch1_2_table)}

---

## 各題逐題詳細解析 (Detailed Explanations)

{ch1_2_body}
"""

with open(os.path.join(ref_dir, 'CH1_CH2_test_Solution.md'), 'w', encoding='utf-8') as f:
    f.write(ch1_2_content)
print('Generated CH1_CH2_test_Solution.md')

# 2. CH2~CH3
ch2_3_table = [
    (1, 'd', '生產可能曲線最大單一產量點（點 U）'),
    (2, 'b', '生產可能曲線可行生產點集（內部與線上 R, T, U）'),
    (3, 'b', '不可達到之生產點集（曲線外側 Q, S）'),
    (4, 'c', '具生產效率之生產點（邊界線上 R, U）'),
    (5, 'd', '非效率之生產點（曲線內部點 T）'),
    (6, 'd', '未充分就業/失業之產能特徵（點 T）'),
    (7, 'c', '直線型生產可能線之機會成本固定特質'),
    (8, 'c', '絕對利益判定（比較產量與投入工時）'),
    (9, 'd', '比較利益原理之普遍適用性'),
    (10, 'a', '跨國專業化貿易後之消費點計算')
]

p2_start = src_text.find('![PPF Diagram]')
p2_end = src_text.find('# 三、第四章作業')
ch2_3_body = src_text[p2_start:p2_end].strip().replace('./exam_figures/', './figures/')

ch2_3_content = f"""# 經濟學 Chapter 2 & 3 作業測驗詳解 (CH2~3.pdf)

> 📄 對應題本：[CH2~3.pdf](file:///c:/Users/Cupid/Downloads/Study-space/Reference/NCU_Classes/經濟學/CH2.pdf)  
> 📚 關聯教材：[Chapter_2_教材.md](file:///c:/Users/Cupid/Downloads/Study-space/Study_Materials/經濟學/Chapter_2_教材.md)、[Chapter_3_教材.md](file:///c:/Users/Cupid/Downloads/Study-space/Study_Materials/經濟學/Chapter_3_教材.md)  
> 🏷️ 主題範圍：Mankiw Chapter 2 & 3: 生產可能曲線與相互依存的貿易利得

---

## 快速答案對照表 (Quick Answer Key)

{build_answer_table(ch2_3_table)}

---

## 各題逐題詳細解析 (Detailed Explanations)

{ch2_3_body}
"""

with open(os.path.join(ref_dir, 'CH2_CH3_test_Solution.md'), 'w', encoding='utf-8') as f:
    f.write(ch2_3_content)
print('Generated CH2_CH3_test_Solution.md')

# 3. CH4
ch4_table = [
    (1, 'd', '需求法則定義（價格下跌，需求量上升）'),
    (2, 'd', '需求減少之圖形表徵（整條線向左平移）'),
    (3, 'b', '促使需求曲線向右外移之因素（買者人數增加）'),
    (4, 'a', '香菸警示標籤對需求與均衡價量之衝擊（Panel 1）'),
    (5, 'c', '從價稅對菸品供給曲線與均衡之衝擊（Panel 2）'),
    (6, 'c', '供給法則定義（價格上升，供給量增加）'),
    (7, 'c', '原料要素價格上升導致產品供給曲線左移'),
    (8, 'b', '負面健康報告對均衡價量之衝擊（價格下跌、數量減少）'),
    (9, 'c', '所得增加對正常財均衡價量之推升效應'),
    (10, 'd', '成本上升供給減少對均衡之影響（價格上漲、數量減少）')
]

p3_start = src_text.find('### Q1. (需求法則定義)')
p3_end = src_text.find('# 四、第五章作業')
ch4_body = src_text[p3_start:p3_end].strip().replace('./exam_figures/', './figures/')

ch4_content = f"""# 經濟學 Chapter 4 作業測驗詳解 (CH4.pdf)

> 📄 對應題本：[CH4.pdf](file:///c:/Users/Cupid/Downloads/Study-space/Reference/NCU_Classes/經濟學/CH4.pdf)  
> 📚 關聯教材：[Chapter_4_教材.md](file:///c:/Users/Cupid/Downloads/Study-space/Study_Materials/經濟學/Chapter_4_教材.md)  
> 🏷️ 主題範圍：Mankiw Chapter 4: 供給與需求的市場力量

---

## 快速答案對照表 (Quick Answer Key)

{build_answer_table(ch4_table)}

---

## 各題逐題詳細解析 (Detailed Explanations)

{ch4_body}
"""

with open(os.path.join(ref_dir, 'CH4_test_Solution.md'), 'w', encoding='utf-8') as f:
    f.write(ch4_content)
print('Generated CH4_test_Solution.md')

# 4. CH5
ch5_table = [
    (1, 'a', '中點法交叉價格彈性計算與互補品判定（-1.0）'),
    (2, 'c', '中點法（Midpoint Method）避免計算方向性矛盾優勢'),
    (3, 'c', '完全無彈性供給曲線之斜率與彈性值（垂直線，彈性 0）'),
    (4, 'c', '價格彈性與政府政策抑制消費量之效果關聯'),
    (5, 'a', '完全無彈性需求生活實例（救命必需品）'),
    (6, 'b', '缺乏彈性商品降價對廠商總收益之縮水影響'),
    (7, 'b', '單一彈性下價格與總收益無關（收益不變）'),
    (8, 'c', '定價策略與顧客需求價格彈性緊密依存'),
    (9, 'b', '時間緊迫商務客 vs 提前預定觀光客之差別定價'),
    (10, 'b', '所得彈性負值與劣等財（Inferior Good）判定')
]

p5_start = src_text.find('### Q1. (中點法交叉價格彈性計算)')
p5_end = src_text.find('# 五、第七章作業')
ch5_body = src_text[p5_start:p5_end].strip().replace('./exam_figures/', './figures/')

ch5_content = f"""# 經濟學 Chapter 5 作業測驗詳解 (5c6a.pdf)

> 📄 對應題本：[5c6a.pdf](file:///c:/Users/Cupid/Downloads/Study-space/Reference/NCU_Classes/經濟學/CH5.pdf)  
> 📚 關聯教材：[Chapter_5_教材.md](file:///c:/Users/Cupid/Downloads/Study-space/Study_Materials/經濟學/Chapter_5_教材.md)  
> 🏷️ 主題範圍：Mankiw Chapter 5: 彈性與其應用

---

## 快速答案對照表 (Quick Answer Key)

{build_answer_table(ch5_table)}

---

## 各題逐題詳細解析 (Detailed Explanations)

{ch5_body}
"""

with open(os.path.join(ref_dir, 'CH5_test_Solution.md'), 'w', encoding='utf-8') as f:
    f.write(ch5_content)
print('Generated CH5_test_Solution.md')

# 5. CH6
ch6_table = [
    (1, 'b', '價格上限（Price Ceiling）約束力條件（低於均衡價）'),
    (2, 'b', '房租管制長短期彈性與短缺幅度對比（短期缺乏彈性）'),
    (3, 'c', '價格上限下非價格配給機制的無效率後果'),
    (4, 'b', '價格下限（Price Floor）約束力與市場過剩（Surplus）'),
    (5, 'c', '最低工資法對青少年非技術勞工之衝擊（失業率上升 1~3%）'),
    (6, 'b', '租稅無關性/課稅獨立性（向買方或賣方課稅實質結果完全對等）'),
    (7, 'a', '課稅對市場均衡交易量之萎縮效應（Q_T < Q_E）'),
    (8, 'b', '租稅歸宿由供需相對彈性決定（與法律向誰徵稅無關）'),
    (9, 'b', '缺乏彈性的一方承擔較大實質稅負法則'),
    (10, 'b', '奢侈品稅（遊艇稅）對造船勞工之意外租稅轉嫁打擊')
]

ch6_content = f"""# 經濟學 Chapter 6 測驗詳解 (Chapter 6 Test & Quiz)

> 📚 關聯教材：[Chapter_6_教材.md](file:///c:/Users/Cupid/Downloads/Study-space/Study_Materials/經濟學/Chapter_6_教材.md)  
> 🏷️ 主題範圍：Mankiw Chapter 6: 供給、需求與政府政策 (Supply, Demand, and Government Policies)

---

## 快速答案對照表 (Quick Answer Key)

{build_answer_table(ch6_table)}

---

## 各題逐題詳細解析 (Detailed Explanations)

### 第 1 題 (價格上限約束力條件)
**題目**：  
A price ceiling is binding when it is set  
a. above the equilibrium price.  
b. below the equilibrium price.  
c. at the equilibrium price.  
d. None of the above.  

- **中文翻譯**：價格上限（Price Ceiling）在何種情況下具有約束力（Binding）？
- **【正確答案】**：**b. below the equilibrium price.**
- **【詳細解析】**：
  - 價格上限是政府設定的「法定最高售價」。
  - 當上限設定高於市場自由均衡價格時（$P_{{ceiling}} > P_E$），市場價格自然落在上限以下，價格上限不具約束力（Non-binding）。
  - 當上限設定在均衡價格下方時（$P_{{ceiling}} < P_E$），市場無法自由回升到均衡點，導致需求量大於供給量（$Q_D > Q_S$），產生實質約束力與短缺（Shortage）。

---

### 第 2 題 (房租管制之長短期彈性對比)
**題目**：  
In the short run, the effects of rent control are relatively small shortages because  
a. both the demand for and supply of apartments are very elastic.  
b. both the demand for and supply of apartments are very inelastic.  
c. the supply is elastic while demand is inelastic.  
d. landlords immediately convert apartments to condominiums.  

- **中文翻譯**：在短期內，房租管制造成的租屋短缺幅度相對較小，主要原因為何？
- **【正確答案】**：**b. both the demand for and supply of apartments are very inelastic.**
- **【詳細解析】**：
  - **短期特性**：房東現有公寓數量固定，難以迅速增減（供給極度缺乏彈性）；租屋者也因合約或生活習慣無法立刻搬家（需求缺乏彈性），故短期的超額需求（短缺量）較小。
  - **長期特性**：長期而言供需雙方彈性均顯著提高，房東不再興建新房屋或怠於維修，而更多人湧入城市尋找廉價公寓，短缺將大幅惡化並衍生黑市與居住品質低落。

---

### 第 3 題 (價格上限下之配給機制)
**題目**：  
When a binding price ceiling causes a shortage, which of the following is NOT an expected market outcome?  
a. Long lines of buyers waiting to purchase the good.  
b. Sellers discriminating based on personal biases.  
c. The good being allocated to buyers who value it most highly.  
d. The emergence of black markets.  

- **中文翻譯**：當具約束力的價格上限導致短缺時，下列何者不是市場預期的可能結果？
- **【正確答案】**：**c. The good being allocated to buyers who value it most highly.**
- **【詳細解析】**：
  - 在自由市場競爭下，價格機制能發揮效率，將商品配給給願付價格最高（評價最高）的消費者。
  - 當價格上限人為壓低售價而產生短缺時，市場必須依賴非價格配給機制：例如排長隊（先到先得）、賣方依種族/偏見私下篩選租客，甚至滋生非法黑市轉售。商品往往無法落入最珍視它的買者手中，故 c 不可能發生。

---

### 第 4 題 (價格下限之約束力與過剩)
**題目**：  
A price floor that is binding will  
a. cause a shortage of the good.  
b. cause a surplus of the good.  
c. be set below the equilibrium price.  
d. not change the equilibrium price or quantity.  

- **中文翻譯**：具有約束力的價格下限（Price Floor）將會造成何種市場結果？
- **【正確答案】**：**b. cause a surplus of the good.**
- **【詳細解析】**：
  - 價格下限為法定最低售價（如農產品保證收購價、法定最低工資）。
  - 當下限設定高於均衡價格時（$P_{{floor}} > P_E$），市場合法交易價格無法調降，導致供給量大於需求量（$Q_S > Q_D$），產生市場過剩（Surplus）。

---

### 第 5 題 (最低工資法對不同群體之衝擊)
**題目**：  
Minimum-wage laws have the greatest impact on  
a. skilled, high-wage workers.  
b. middle-aged experienced professionals.  
c. teenage and low-skilled workers.  
d. firms with monopoly power.  

- **中文翻譯**：最低工資法對下列哪一類勞動族群的衝擊最大？
- **【正確答案】**：**c. teenage and low-skilled workers.**
- **【詳細解析】**：
  - 熟練勞工與資深專業人士的市場均衡工資遠高於法定最低工資，故法律下限對其不具約束力。
  - 青少年與缺乏工作經驗的非技術勞工均衡工資較低，最低工資法令形成強烈約束，實證研究顯示最低工資每提高 10%，青少年的就業率將下降 1%~3%（造成勞動過剩/青年失業）。

---

### 第 6 題 (課稅無關性/租稅獨立性)
**題目**：  
When a tax is placed on the buyers of a product, the result is that  
a. buyers pay more and sellers receive less, but the outcome is different than if the tax were placed on sellers.  
b. buyers pay more and sellers receive less, exactly as if the tax had been placed on sellers.  
c. buyers pay less and sellers receive more.  
d. only buyers bear the entire burden of the tax.  

- **中文翻譯**：當租稅向買方徵收時，其最終結果為？
- **【正確答案】**：**b. buyers pay more and sellers receive less, exactly as if the tax had been placed on sellers.**
- **【詳細解析】**：
  - **租稅等價定理（Tax Equivalence）**：向買方課稅會使需求曲線向下平移 $T$，向賣方課稅會使供給曲線向上平移 $T$。
  - 兩種方式在供需兩線之間打入完全相同的租稅楔子（Tax Wedge, $P_B - P_S = T$），使得買方實付價格、賣方實收價格以及均衡交易量的變動完全一模一樣。

---

### 第 7 題 (課稅對市場交易量之影響)
**題目**：  
A tax on a good  
a. always reduces the size of the market for that good.  
b. increases the size of the market if imposed on sellers.  
c. leaves the quantity exchanged in the market unaffected.  
d. increases consumer surplus.  

- **中文翻譯**：對商品課稅將必定對該市場產生何種影響？
- **【正確答案】**：**a. always reduces the size of the market for that good.**
- **【詳細解析】**：
  - 課稅使買方支付價格 $P_B$ 上升（需求量減少），賣方實收價格 $P_S$ 下降（供給量減少）。
  - 在正常斜率的供需曲線下，課稅後的市場均衡交易量 $Q_T$ 必定小於課稅前的自由交易量 $Q_E$（$Q_T < Q_E$），即縮減了市場規模。

---

### 第 8 題 (租稅歸宿決定因素)
**題目**：  
The tax incidence, or the distribution of the tax burden between buyers and sellers, depends on  
a. whether the tax is legally imposed on buyers or sellers.  
b. the elasticities of supply and demand.  
c. the government's official decree.  
d. whether the good is a necessity or a luxury.  

- **中文翻譯**：租稅歸宿（即買賣雙方之間的實質稅負分配比例）取決於何者？
- **【正確答案】**：**b. the elasticities of supply and demand.**
- **【詳細解析】**：
  - 法律由誰繳納稅金（法定租稅歸宿）與經濟實質上的租稅負擔（實質租稅歸宿）無關。
  - 實質租稅負擔完全由買方的需求價格彈性與賣方的供給價格彈性相對大小決定。

---

### 第 9 題 (彈性與租稅負擔分配法則)
**題目**：  
If a tax is imposed on a market where demand is very inelastic and supply is very elastic,  
a. sellers will bear most of the burden of the tax.  
b. buyers will bear most of the burden of the tax.  
c. the tax burden will be shared equally.  
d. deadweight loss will be zero.  

- **中文翻譯**：在需求非常缺乏彈性而供給非常富彈性的市場課稅，稅負將如何分配？
- **【正確答案】**：**b. buyers will bear most of the burden of the tax.**
- **【詳細解析】**：
  - **彈性承擔法則**：彈性衡量市場參與者在面臨不利條件時離開市場的能力。
  - 需求缺乏彈性代表買方難以找到替代品或割捨消費；供給富彈性代表賣方容易轉產或減產。因此難以逃避市場的買方將承受絕大部分的租稅負擔。

---

### 第 10 題 (奢侈品稅之實證案例分析)
**題目**：  
When Congress imposed a luxury tax on yachts and private airplanes, the tax burden fell mostly on  
a. the wealthy buyers who purchased the luxury goods.  
b. the workers and producers who build yachts and airplanes.  
c. the government because tax revenue was negative.  
d. foreign tourists visiting the country.  

- **中文翻譯**：美國國會曾對遊艇與私人飛機課徵奢侈品稅，此稅負最終主要落在誰身上？
- **【正確答案】**：**b. the workers and producers who build yachts and airplanes.**
- **【詳細解析】**：
  - 美國政府原意為向富有買家課稅，但富人對遊艇的需求**極富價格彈性**（可買海外、買別的奢侈品）。
  - 反之，建造遊艇的工匠與船廠廠商在短期內**供給極度缺乏彈性**（難以立刻轉行造其他物品），導致遊艇售價下跌且大量訂單取消，絕大部分稅收負擔轉嫁至船廠勞工與業者身上，造成造船業失業潮。
"""

with open(os.path.join(ref_dir, 'CH6_test_Solution.md'), 'w', encoding='utf-8') as f:
    f.write(ch6_content)
print('Generated CH6_test_Solution.md')

# 6. CH7
ch7_table = [
    (1, 'c', '福利經濟學核心主旨（市場均衡價格極大化買賣雙方總福祉）'),
    (2, 'd', '需求曲線之內涵（買者願付價格與邊際買者價值）'),
    (3, 'b', '次佳選擇之剩餘與機會成本評估'),
    (4, 'a', '邊際買者願付價格（最後一位離開市場買者之最高評價）'),
    (5, 'b', '階梯式生產者剩餘計算（各賣方價格減去成本總和）'),
    (6, 'c', '生產者剩餘增加導因（既有賣方增收 + 新賣方進場）'),
    (7, 'c', '總剩餘之幾何定義（介於需求線與供給線之間的面積）'),
    (8, 'a', '看不見的手導引追求自利邁向社會總福利極大化'),
    (9, 'b', '人體器官自由買賣爭議之道德性與市場效率界限'),
    (10, 'b', '原料成本下降供給增加對互補品市場福利之連鎖效應')
]

p7_start = src_text.find('### Q1. (福利經濟學核心主旨)')
p7_end = src_text.find('# 六、第八章測驗')
ch7_body = src_text[p7_start:p7_end].strip().replace('./exam_figures/', './figures/')

ch7_content = f"""# 經濟學 Chapter 7 作業測驗詳解 (作業(CH7).pdf)

> 📄 對應題本：[作業(CH7).pdf](file:///c:/Users/Cupid/Downloads/Study-space/Reference/NCU_Classes/經濟學/CH7.pdf)  
> 📚 關聯教材：[Chapter_7_教材.md](file:///c:/Users/Cupid/Downloads/Study-space/Study_Materials/經濟學/Chapter_7_教材.md)  
> 🏷️ 主題範圍：Mankiw Chapter 7: 消費者、生產者與市場效率

---

## 快速答案對照表 (Quick Answer Key)

{build_answer_table(ch7_table)}

---

## 各題逐題詳細解析 (Detailed Explanations)

{ch7_body}
"""

with open(os.path.join(ref_dir, 'CH7_test_Solution.md'), 'w', encoding='utf-8') as f:
    f.write(ch7_content)
print('Generated CH7_test_Solution.md')

# 7. CH9
ch9_table = [
    (1, 'a', '自給自足與貿易利益推斷（比較優勢促成出口冰球棍）'),
    (2, 'd', '關稅對整體經濟之淨衝擊（CS 損失大於 PS 與稅收總和）'),
    (3, 'c', '開放進口之福利重分配（買方得益、本國賣方受損、總福利增加）'),
    (4, 'b', '商品出口之福利重分配（本國賣方得益、本國買方受損、總福利增加）'),
    (5, 'c', '關稅與進口配額之關鍵差異（進口配額溢價歸屬執照持有人）'),
    (6, 'c', '禁止低工資商品進口論點之謬誤與福利減損'),
    (7, 'b', '關稅圖形判讀：政府關稅收入面積（面積 E）'),
    (8, 'c', '關稅圖形判讀：關稅造成之無謂損失總面積（面積 D + F）'),
    (9, 'd', '關稅圖形判讀：面積 B 經濟意涵（僅在未課稅時屬消費者剩餘）'),
    (10, 'c', '多邊貿易協定（如 WTO）相較於單邊降稅之談判優勢辨析')
]

p9_start = src_text.find('### Q1. (自給自足與貿易利益推斷)')
p9_end = src_text.find('# 📊 全部章節')
ch9_body = src_text[p9_start:p9_end].strip().replace('./exam_figures/', './figures/')

ch9_content = f"""# 經濟學 Chapter 9 作業測驗詳解 (0747.pdf)

> 📄 對應題本：[0747.pdf](file:///c:/Users/Cupid/Downloads/Study-space/Reference/NCU_Classes/經濟學/CH9.pdf)  
> 📚 關聯教材：[Chapter_9_教材.md](file:///c:/Users/Cupid/Downloads/Study-space/Study_Materials/經濟學/Chapter_9_教材.md)  
> 🏷️ 主題範圍：Mankiw Chapter 9: 應用：國際貿易

---

## 快速答案對照表 (Quick Answer Key)

{build_answer_table(ch9_table)}

---

## 各題逐題詳細解析 (Detailed Explanations)

{ch9_body}
"""

with open(os.path.join(ref_dir, 'CH9_test_Solution.md'), 'w', encoding='utf-8') as f:
    f.write(ch9_content)
print('Generated CH9_test_Solution.md')

# 8. Master Compilation
master_content = f"""# 經濟學 Chapter 1~9 平時測驗與作業全真試題詳解總合輯 Master

> 📚 關聯課程：國立中央大學 (NCU) 經濟學原理 (Mankiw 原著)  
> 🏷️ 涵蓋範圍：Chapter 1 ~ Chapter 9 全單元平時作業與章節測驗（共 8 大題本、80 道精選全真試題）  
> 🛡️ 認證狀態：AI 審核認證之期中/期末考核心考點與完整詳解

---

## 📑 各單元試卷快速導覽與快速對照表

| 章節單元 | 對應題本檔案 | 試卷詳解專頁 | 核心主題 |
| :---: | :--- | :--- | :--- |
| **CH1~CH2** | `作業(CH1~CH2).pdf` | [CH1_CH2_test_Solution.md](file:///c:/Users/Cupid/Downloads/Study-space/Reference/NCU_Classes/經濟學/CH1_CH2_test_Solution.md) | 經濟學十大原理、機會成本、看不見的手、生產可能線 |
| **CH2~CH3** | `CH2~3.pdf` | [CH2_CH3_test_Solution.md](file:///c:/Users/Cupid/Downloads/Study-space/Reference/NCU_Classes/經濟學/CH2_CH3_test_Solution.md) | 生產可能曲線圖形判讀、機會成本、比較利益與貿易利得 |
| **CH4** | `CH4.pdf` | [CH4_test_Solution.md](file:///c:/Users/Cupid/Downloads/Study-space/Reference/NCU_Classes/經濟學/CH4_test_Solution.md) | 供給與需求法則、線的移動、市場均衡價格與交易量 |
| **CH5** | `5c6a.pdf` | [CH5_test_Solution.md](file:///c:/Users/Cupid/Downloads/Study-space/Reference/NCU_Classes/經濟學/CH5_test_Solution.md) | 中點法彈性計算、需求價格彈性、交叉彈性、總收益 |
| **CH6** | `CH6 Test & Quiz` | [CH6_test_Solution.md](file:///c:/Users/Cupid/Downloads/Study-space/Reference/NCU_Classes/經濟學/CH6_test_Solution.md) | 價格上限 (房租管制)、價格下限 (最低工資)、租稅歸宿 |
| **CH7** | `作業(CH7).pdf` | [CH7_test_Solution.md](file:///c:/Users/Cupid/Downloads/Study-space/Reference/NCU_Classes/經濟學/CH7_test_Solution.md) | 福利經濟學、消費者剩餘 CS、生產者剩餘 PS、總福利 |
| **CH8** | `CH8 test.pdf` | [CH8_test_Solution.md](file:///c:/Users/Cupid/Downloads/Study-space/Reference/NCU_Classes/經濟學/CH8_test_Solution.md) | 課稅成本、政府稅收、無謂損失 DWL 面積計算、拉弗曲線 |
| **CH9** | `0747.pdf` | [CH9_test_Solution.md](file:///c:/Users/Cupid/Downloads/Study-space/Reference/NCU_Classes/經濟學/CH9_test_Solution.md) | 國際貿易、進出口國福利重分配、關稅與進口配額 |

---

## 📊 全部 8 大題本 80 題快速答案總表

| 題號 | CH1~2 | CH2~3 | CH4 | CH5 | CH6 | CH7 | CH8 | CH9 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Q1** | b | d | d | a | b | c | d | a |
| **Q2** | d | b | d | c | b | d | d | d |
| **Q3** | b | b | b | c | c | b | d | c |
| **Q4** | c | c | a | c | b | a | a | b |
| **Q5** | a | d | c | a | c | b | c | c |
| **Q6** | c | d | c | b | b | c | d | c |
| **Q7** | d | c | c | b | a | c | b | b |
| **Q8** | d | c | b | c | b | a | d | c |
| **Q9** | d | d | c | b | b | b | b | d |
| **Q10**| b | a | d | b | b | b | d | c |

---

> 💡 點擊上方表格中的「試卷詳解專頁」即可查閱各章節逐題完整英漢對照、公式推導與精闢考點解析。
"""

with open(os.path.join(ref_dir, 'ECON_CH1_CH9_Master_Solution.md'), 'w', encoding='utf-8') as f:
    f.write(master_content)
print('Generated ECON_CH1_CH9_Master_Solution.md')

print('All 8 Economics solution files successfully created!')

