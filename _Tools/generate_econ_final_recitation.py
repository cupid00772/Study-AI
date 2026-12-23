import json
import os
import re

items = [
    # ============================================================
    # 第一優先：高頻計算、必考模型、作業高危陷阱與核心區分 (P1: 27 題)
    # ============================================================
    {
        "id": "q1",
        "priority": 1,
        "ch": "Ch10",
        "q": "負外部性 vs. 正外部性的市場失靈方向、價格/數量均衡比較（含技術外溢差異）與矯正工具？",
        "source": "CH10.pdf P.9~22 & CH10 作業 Q2/Q4/Q8",
        "a": """<strong>【負外部性 (Negative Externality)】</strong>
<ul>
  <li><strong>社會成本</strong>：<code>MSC = MPC + MEC</code>（供給線下方為私人 MPC，上方為社會 MSC）。</li>
  <li><strong>失靈結果</strong>：市場自由均衡 <code>Q_m &gt; Q*</code>（<strong>過度生產</strong>），且 <code>P_m &lt; P*</code>。</li>
  <li><strong>矯正方式</strong>：課徵庇古矯正稅 <code>t* = MEC</code>（於 Q* 處），使供給線上移與 MSC 重合。</li>
  <li>⚠️ <strong>過度矯正稅陷阱 (CH10 作業 Q8)</strong>：若外部成本為 $6 卻課 $8 的稅，供給線被推高至 MSC 之上，稅後產量反而<strong>低於</strong>社會最適量 <code>Q*</code>！</li>
</ul>
<strong>【正外部性 (Positive Externality)】</strong>
<ul>
  <li><strong>社會價值</strong>：<code>MSB = MPB + MEB</code>（需求線上方為 MSB）。</li>
  <li><strong>失靈結果</strong>：市場自由均衡 <code>Q_m &lt; Q*</code>（<strong>生產不足</strong>）。</li>
  <li><strong>價格方向高危陷阱 (CH10 作業 Q2)</strong>：
    <ul>
      <li><strong>消費面正外部性（非技術外溢，如教育、疫苗）</strong>：MSB 高於需求，沿正斜率供給線往右上方移 → <code>Q* &gt; Q_m</code> 且 <strong><code>P* &gt; P_m</code></strong>。</li>
      <li><strong>生產面技術外溢（Technology Spillover）</strong>：政府補貼壓低供給線右移 → <code>Q* &gt; Q_m</code> 且 <strong><code>P* &lt; P_m</code></strong>。</li>
    </ul>
  </li>
</ul>"""
    },
    {
        "id": "q2",
        "priority": 1,
        "ch": "Ch10",
        "q": "【必考計算陷阱】正外部性政府補貼後的總剩餘 (TS) 雙算法：為何 Method 1 絕對不能再扣補貼金額？",
        "source": "CH10.pdf P.17~22 [Positive Externality Welfare Analysis]",
        "a": """<strong>【兩大等價演算法（結果必然完全相同）】</strong>
<ul>
  <li><strong>Method 1（資源法）</strong>：<code>TS = SV - SC</code>（社會總價值 − 社會總生產成本）。
    <br>⚠️ <strong>高危陷阱</strong>：算出 <code>SV - SC</code> 後，<strong>絕對不要再減掉政府補貼金額</strong>！因為補貼只是政府與私人之間「左手進右手出」的<strong>移轉性支付 (Transfer Payment)</strong>，並未消耗真實社會資源。</li>
  <li><strong>Method 2（部門加總法）</strong>：<code>TS = CS + PS + EB - GE</code>（消費者剩餘 + 生產者剩餘 + 外部利益 − 政府補貼支出）。
    <br>只有在用此法拆解各部門利得時，才必須減去政府支出 <code>GE</code> 以防重複計算。</li>
</ul>
<strong>【Figure A 差額題提醒 (CH10 作業 Q4)】</strong><br>
若題目問「社會成本 <code>P_SC</code> 超過買方評價 <code>P_D</code> 剛好 $3 的產量」，直接列式 <code>P_SC(Q) - P_D(Q) = 3</code> 求解，勿誤當成 <code>MEC = 3</code>。"""
    },
    {
        "id": "q3",
        "priority": 1,
        "ch": "Ch10",
        "q": "【Figure 4 必考】減污技術進步導致「對污染權的需求曲線左移」時，庇古矯正稅 vs. 可交易許可證的結果差異？",
        "source": "CH10.pdf P.37~48 [Corrective Tax vs. Tradable Pollution Permits / Figure 4]",
        "a": """當廠商減污技術進步，對污染權的邊際價值降低 → <strong>對污染權的需求曲線向左移動</strong>：
<ul>
  <li><strong>庇古矯正稅 (Corrective Tax)</strong>：稅率 <code>t</code> 固定（<strong>供給線為水平線</strong>）。需求左移後 → <strong>價格（稅率）不變、污染排放量下降！</strong>（更能激勵持續減排）。</li>
  <li><strong>可交易污染許可證 (Tradable Permits)</strong>：政府鎖死總配額 <code>Q</code>（<strong>供給線為垂直線</strong>）。需求左移後 → <strong>污染排放量不變、許可證市場價格下跌！</strong></li>
</ul>
<strong>【許可證交易雙贏條件】</strong><br>
只要 <code>MAC_L &lt; P_permit &lt; MAC_H</code>（低減排成本廠的邊際減排成本 ＜ 許可證價格 ＜ 高成本廠的邊際減排成本），雙方交易皆獲利；計算<strong>社會實質總成本</strong>時，<strong>許可證買賣金額在社會內部一正一負互抵，只加總各廠「實際工程減排費用」</strong>！"""
    },
    {
        "id": "q4",
        "priority": 1,
        "ch": "Ch10",
        "q": "寇斯定理 (Coase Theorem) 的成立要件與核心結論？法律改變初始產權歸屬會影響「效率」還是「分配」？",
        "source": "CH10.pdf P.51~56 [Coase Theorem & Why Private Solutions Do Not Always Work]",
        "a": """<strong>【寇斯定理完整陳述】</strong><br>
如果私人各方能夠在<strong>零交易成本 (Zero Transaction Costs)</strong> 下協商資源配置，且<strong>產權明確界定 (Well-defined Property Rights)</strong>，則無論初始產權歸屬於誰，私人市場都能透過協商自行解決外部性問題，達到<strong>有效率的資源配置</strong>。<br><br>
<strong>【效率 vs. 分配關鍵區分】</strong>
<ul>
  <li><strong>最終效率配置（是否生產／排污量）</strong>：<strong>完全不受</strong>初始產權歸屬影響（取決於雙方邊際利益與損害之大小比較）。</li>
  <li><strong>所得／財富分配（誰付錢給誰）</strong>：<strong>直接受到影響</strong>！獲得產權的一方可以收補償金，福利較高。</li>
</ul>
<strong>【私人協商實務失靈三大主因 (P.55~56)】</strong>
<ol>
  <li><strong>高交易成本 (Transaction Costs)</strong>（如聘請律師、談判與簽約成本高於潛在利益）。</li>
  <li><strong>固執僵局 / 議價破局 (Stubbornness / Bargaining Breakdown)</strong>（雙方對價金各不相讓，錯失雙贏協議）。</li>
  <li><strong>協調困難 (Coordination Problems)</strong>（涉及人數過多，如數百萬居民與工廠難以協調）。</li>
</ol>"""
    },
    {
        "id": "q5",
        "priority": 1,
        "ch": "Ch11",
        "q": "四大財貨矩陣 (排他性 × 消費敵對性) 怎麼分？請特別標記道路、Wi-Fi、消防保護、垃圾郵件 (Spam)！",
        "source": "CH11.pdf P.5~14, P.35~37 [Figure 1 Four Types of Goods]",
        "a": """依「<strong>排他性 (Excludable)</strong>：能否阻止不付費者使用」與「<strong>消費敵對性 (Rival in Consumption)</strong>：多一人消費是否減少他人享受」分為四類：
<ul>
  <li><strong>私有財 (Private Goods)</strong> — <strong>排他 ＋ 敵對</strong>：冰淇淋、衣服、<strong>尖峰塞車且收費的道路</strong>。</li>
  <li><strong>俱樂部財 (Club Goods / Natural Monopoly)</strong> — <strong>排他 ＋ 非敵對</strong>：有線電視、密碼鎖 Wi-Fi、<strong>不塞車但收費的道路</strong>、⚠️ <strong>消防保護 (Fire Protection，Figure 1 紅框考點)</strong>。</li>
  <li><strong>共有資源 (Common Resources)</strong> — <strong>非排他 ＋ 敵對</strong>：公海魚類、清新空氣、<strong>免費但塞車的道路</strong>、⚠️ <strong>垃圾郵件 (Spam，P.35~37)</strong>（濫發降低收件人對所有廣告信的點擊率）。</li>
  <li><strong>公共財 (Public Goods)</strong> — <strong>非排他 ＋ 非敵對</strong>：國防、基礎科學研究、龍捲風警報、<strong>免費且不塞車的道路</strong>。</li>
</ul>
⚠️ <strong>口訣</strong>：經濟學分類<strong>不看「是否由政府出資」</strong>，道路題永遠先檢查「收費嗎（排他）？塞車嗎（敵對）？」"""
    },
    {
        "id": "q6",
        "priority": 1,
        "ch": "Ch11",
        "q": "公共財市場需求為何必須「垂直加總」？為何通過成本效益分析 (CBA) 的提案，在均攤費用公投中仍可能被否決？",
        "source": "CH11.pdf P.17~25 [Public Goods, Free-Rider & Cost-Benefit Analysis]",
        "a": """<strong>【垂直加總原則 (Vertical Summation)】</strong><br>
私有財是每人買不同數量、付相同價格（水平加總需求線）；公共財則是<strong>同一數量由全體共同享用</strong>，故必須在相同數量下將每人的願付價格<strong>垂直加總</strong>：<code>MSB = Σ MB_i</code>。<br><br>
<strong>【CBA 通過卻遭公投否決的原因】</strong>
<ul>
  <li><strong>CBA (Cost-Benefit Analysis)</strong> 衡量<strong>利益總強度</strong>：<code>Σ MB_i &gt; TC</code> 即具社會效率。</li>
  <li><strong>均攤稅負多數決公投</strong>只看「同意／反對」<strong>票數（正負號）不看強度</strong>：若利益高度集中於少數高評價者（例如 A 值 $300，B、C 各值 $50、$100，總利 $450 &gt; 總本 $360），但每人均攤 $120 時，B 與 C 皆淨損失而投反對票（2 票反對 vs. 1 票贊成），提案仍會遭否決！</li>
</ul>
<strong>【核心失靈方向對比】</strong>：<strong>公共財＝正外部性＝市場供給太少</strong>（搭便車問題）；<strong>共有資源＝負外部性＝市場使用太兇</strong>（共有財悲劇）。"""
    },
    {
        "id": "q7",
        "priority": 1,
        "ch": "Ch11",
        "q": "共有財悲劇 (Tragedy of the Commons) 的數學均衡條件：社會最適 vs. 自由進入均衡各令誰等於成本 c？",
        "source": "CH11.pdf P.29~34 [Common Resources & Tragedy of the Commons]",
        "a": """設每人使用共有資源（如牧場放羊、漁場捕魚）的投入成本為 <code>c</code>：
<ul>
  <li><strong>社會最適數量 (Social Optimum)</strong>：考量新增加 1 單位會擠壓他人產量的外部成本，令 <strong>邊際產值 <code>MP = c</code></strong>（社會總淨利極大化）。</li>
  <li><strong>自由進入均衡 (Free-Access / Tragedy)</strong>：個別使用者只看自己平均分到的好處，不斷湧入直到 <strong>平均產值 <code>AP = c</code></strong>（所有經濟租金與淨利潤被耗盡歸零，產出過度且無效率！）。</li>
</ul>
<strong>【共有資源四大解決對策 (P.31~34)】</strong>
<ol>
  <li><strong>直接管制數量</strong>（如規定捕魚配額、禁漁期）。</li>
  <li><strong>課徵使用費／矯正稅</strong>（如收費道路、入園費）。</li>
  <li><strong>拍賣可交易許可證</strong>（如美國 FCC 無線頻譜拍賣）。</li>
  <li><strong>確立明確財產權（私有化）</strong>（將土地分塊出售給私人；如非洲象私有化後存活率<strong>改善</strong>而非惡化，CH11 作業 Q7）。</li>
</ol>"""
    },
    {
        "id": "q8",
        "priority": 1,
        "ch": "Ch12",
        "q": "平均稅率 (ATR) vs. 邊際稅率 (MTR) 的公式、衡量意義與分段累進稅必考計算陷阱？",
        "source": "CH12.pdf P.21~24 & CH12 作業 Q6/Q8",
        "a": """<strong>【公式與衡量意義】</strong>
<ul>
  <li><strong>平均稅率 (Average Tax Rate, ATR)</strong>：<code>ATR = 總稅額 / 總所得</code> → 衡量納稅人<strong>整體稅負犧牲程度</strong>（用於判斷累進／比例／累退）。</li>
  <li><strong>邊際稅率 (Marginal Tax Rate, MTR)</strong>：<code>MTR = Δ稅額 / Δ所得</code> → 衡量多賺 $1 須多繳多少稅，<strong>決定工作、加班與儲蓄誘因的扭曲程度</strong>！</li>
</ul>
<strong>【兩大高危計算陷阱】</strong>
<ol>
  <li><strong>累進稅必須「分段累加」計算總稅額</strong>：例（CH12 作業 Q6），$0~$20,000 稅率 5%（$1,000）、$20,000~$40,000 稅率 15%（$3,000）、$40,000 以上 20%；所得 $50,000 時總稅額 = <code>1,000 + 3,000 + (10,000 × 20%) = $6,000</code>；此時 <strong>ATR = 12%</strong>，但 <strong>MTR = 20%</strong>（看最後 $1 落在哪個級距！）。</li>
  <li><strong>多重稅負（如所得稅＋薪資稅＋消費稅）</strong>：邊際稅率直接<strong>相加</strong>。</li>
</ol>"""
    },
    {
        "id": "q9",
        "priority": 1,
        "ch": "Ch12",
        "q": "定額稅 (Lump-Sum Tax) 的邊際稅率 (MTR)、無謂損失 (DWL) 與效率／公平評價？",
        "source": "CH12.pdf P.23~24 & CH12 作業 Q8",
        "a": """<strong>【定義】</strong>：對每個人無論所得高低、工作與否，一律課徵<strong>相同固定金額</strong>的稅（例如每人每年固定繳 $2,000）。<br><br>
<strong>【三大必考特性】</strong>
<ul>
  <li><strong>邊際稅率 (MTR)</strong>：永遠是 <strong><code>0%</code></strong>！（因為多賺 $1 稅額變動 <code>ΔT = 0</code>；⚠️ 絕不可把 <code>$2,000 / 所得</code> 的 ATR 誤選成 MTR！）。</li>
  <li><strong>效率 (Efficiency)</strong>：<strong>所有稅制中最具效率！</strong>因為完全不扭曲工作與儲蓄決策（<strong><code>DWL = 0</code></strong>），且稽徵行政成本極低。</li>
  <li><strong>公平 (Equity)</strong>：實務極少採用，因為它屬於<strong>極度累退稅</strong>——低所得者的平均稅率遠高於富人，社會普遍視為極度不公平。</li>
</ul>"""
    },
    {
        "id": "q10",
        "priority": 1,
        "ch": "Ch12",
        "q": "如何嚴格判定累進稅 (Progressive)、比例稅 (Proportional) 與累退稅 (Regressive)？富人繳較多錢一定是累進稅嗎？",
        "source": "CH12.pdf P.31~32 [Vertical Equity & Three Tax Systems]",
        "a": """<strong>【唯一判定標準：看「平均稅率 (ATR = 稅額 / 所得)」隨所得上升如何變化！】</strong>
<ul>
  <li><strong>累進稅 (Progressive)</strong>：高所得者的 <strong>ATR 高於</strong>低所得者（比例 ↑）。</li>
  <li><strong>比例稅 (Proportional / Flat)</strong>：所有所得階層的 <strong>ATR 完全相同</strong>（比例不變）。</li>
  <li><strong>累退稅 (Regressive)</strong>：高所得者的 <strong>ATR 低於</strong>低所得者（比例 ↓）。</li>
</ul>
⚠️ <strong>經典反向陷阱</strong>：<br>
「富人繳稅的絕對金額比窮人多」<strong>不一定</strong>是累進稅！例如：窮人賺 $20,000 繳 $4,000（ATR = 20%），富人賺 $100,000 繳 $10,000（ATR = 10%）；富人雖繳比較多錢（$10,000 &gt; $4,000），但因比例下降，此稅仍屬<strong>累退稅</strong>！"""
    },
    {
        "id": "q11",
        "priority": 1,
        "ch": "Ch12",
        "q": "租稅公平兩大原則（受益原則 vs. 能力付費原則）？垂直公平與水平公平歸屬哪一項原則？",
        "source": "CH12.pdf P.26~34 [Benefits Principle & Ability-to-Pay Principle]",
        "a": """<ul>
  <li><strong>受益原則 (Benefits Principle)</strong>：依人們<strong>享受政府服務的利益多寡</strong>來納稅（使用者付費精神）。
    <br><em>實例</em>：汽油稅（修復道路）、國家公園門票、機場建設費。</li>
  <li><strong>能力付費原則 (Ability-to-Pay Principle)</strong>：依個人<strong>經濟負擔能力</strong>決定稅負（基於公平與「等額犧牲」觀點），延伸出兩大子原則：
    <ol>
      <li><strong>垂直公平 (Vertical Equity)</strong>：負擔能力<strong>較強者（高所得）應繳納較多稅</strong>（衍生出累進／比例／累退之爭論）。</li>
      <li><strong>水平公平 (Horizontal Equity)</strong>：負擔能力<strong>相同者應繳納相同的稅</strong>（實務難點：醫療費、婚姻狀態、扶養親屬該如何認定能力相等？）。</li>
    </ol>
  </li>
</ul>
⚠️ <strong>歸屬陷阱</strong>：垂直公平與水平公平<strong>皆屬於「能力付費原則」</strong>，絕非受益原則！"""
    },
    {
        "id": "q12",
        "priority": 1,
        "ch": "Ch13",
        "q": "經濟利潤 vs. 會計利潤的公式差異？自有資金創業與自有房產租金上漲如何影響兩者？",
        "source": "CH13.pdf P.4~12 [Explicit vs. Implicit Costs & Economic vs. Accounting Profit]",
        "a": """<strong>【核心公式】</strong>
<ul>
  <li><strong>會計利潤 (Accounting Profit)</strong> ＝ <code>TR − 外顯成本 (Explicit Costs)</code></li>
  <li><strong>經濟利潤 (Economic Profit)</strong> ＝ <code>TR − (外顯成本 + 隱含成本 Implicit Costs)</code></li>
  <li>因為隱含成本 ≥ 0，故<strong>經濟利潤 ≤ 會計利潤</strong>（經濟利潤 = 0 即代表「正常利潤」，剛好彌補所有機會成本）。</li>
</ul>
<strong>【兩大經典考題】</strong>
<ol>
  <li><strong>自有資金 vs. 銀行借貸（相同利率 r）</strong>：總經濟成本<strong>完全相同</strong>！借錢利息是外顯成本，自有資金放棄的利息是隱含成本；差別僅在會計利潤不同。</li>
  <li><strong>自有店面周圍租金上漲</strong>：雖無實際現金流出（會計利潤不變），但放棄的轉租收入增加 → <strong>隱含成本上升 → 經濟利潤等額下降</strong>！</li>
</ol>"""
    },
    {
        "id": "q13",
        "priority": 1,
        "ch": "Ch13",
        "q": "七大短期成本公式 (FC, VC, TC, AFC, AVC, ATC, MC) 與產量鏡像關係 (MC = w/MPL)？【注意 ATC 求 MC 陷阱】",
        "source": "CH13.pdf P.26~55 & CH12 作業第 3 頁教授特別提示",
        "a": """<strong>【七大成本公式（CH12 作業 p.3 特別提示必背！）】</strong>
<ul>
  <li><code>TC = FC + VC</code> ｜ <code>AFC = FC / Q</code>（隨 Q 遞減）｜ <code>AVC = VC / Q</code></li>
  <li><code>ATC = TC / Q = AFC + AVC</code></li>
  <li><code>MC = ΔTC / ΔQ = ΔVC / ΔQ</code>（邊際產量遞減時 MC 上升）</li>
</ul>
<strong>【成本與生產函數鏡像關係（工資為 w）】</strong>
<ul>
  <li><code>MC = w / MP_L</code>（<code>MP_L</code> 遞減 ⟺ <code>MC</code> 上升；總成本曲線越來越陡峭！）</li>
  <li><code>AVC = w / AP_L</code></li>
</ul>
⚠️ <strong>【超高頻計算陷阱：給定 ATC 求 MC】</strong><br>
已知 <code>Q = 100</code> 時 <code>ATC = $50</code>，<code>Q = 101</code> 時 <code>ATC = $51</code>，第 101 單位的 <code>MC</code> <strong>絕不是 $51</strong>！<br>
正確做法：<code>MC_101 = (101 × 51) − (100 × 50) = 5,151 − 5,000 = $151</code>，再用 <code>MR ≥ MC</code> 判斷是否接單！"""
    },
    {
        "id": "q14",
        "priority": 1,
        "ch": "Ch13",
        "q": "MC 曲線與 AVC、ATC 的幾何關係與「有效率規模 (Efficient Scale)」定義？",
        "source": "CH13.pdf P.40~48 [Cost Curves & Efficient Scale]",
        "a": """<ul>
  <li><strong>GPA 平均與邊際鐵律</strong>：
    <ul>
      <li>只要 <code>MC &lt; ATC</code>，多生產 1 單位會<strong>拉低</strong> ATC（ATC 下降）。</li>
      <li>只要 <code>MC &gt; ATC</code>，多生產 1 單位會<strong>拉高</strong> ATC（ATC 上升）。</li>
      <li>因此 <strong><code>MC</code> 曲線必由下而上精準穿過 <code>AVC</code> 與 <code>ATC</code> 的最低點</strong>！</li>
    </ul>
  </li>
  <li><strong>有效率規模 (Efficient Scale, P.45)</strong>：使短期平均總成本 <strong><code>ATC</code> 達到最低點</strong>所對應的產量（滿足 <code>MC = min ATC</code>）。</li>
  <li><strong>ATC 與 AVC 的垂直距離</strong>：等於 <code>AFC (= FC / Q)</code>，因此隨產量 <code>Q</code> 增加，兩條曲線會越來越靠近（但永不相交）。</li>
</ul>"""
    },
    {
        "id": "q15",
        "priority": 1,
        "ch": "Ch13",
        "q": "定額固定稅 (執照費) vs. 從量稅 (每單位稅) 分別如何移動 FC, VC, TC, AFC, AVC, ATC, MC 曲線？",
        "source": "CH13.pdf P.51~55 & P.78~79 [Tax Shifts on Short-Run Cost Curves]",
        "a": """<ul>
  <li><strong>定額稅／固定執照費（Lump-Sum Tax，不隨產量 Q 變動）</strong>：
    <ul>
      <li><strong>上升（上移）</strong>：<code>FC ↑</code>、<code>TC ↑</code>、<code>AFC ↑</code>、<code>ATC ↑</code>。</li>
      <li><strong>完全不變</strong>：<code>VC</code>、<code>AVC</code>、<strong><code>MC</code>（<code>ΔFC / ΔQ = 0</code>，短期邊際成本絕不受影響！）</strong>。</li>
    </ul>
  </li>
  <li><strong>從量稅（Per-Unit Tax，每多生產 1 單位多繳 $t）</strong>：
    <ul>
      <li><strong>上升（上移）</strong>：<code>VC ↑</code>、<code>TC ↑</code>、<code>AVC ↑</code>、<code>ATC ↑</code>、<strong><code>MC ↑</code>（向上平移 $t）</strong>。</li>
      <li><strong>完全不變</strong>：<code>FC</code>、<code>AFC</code>。</li>
    </ul>
  </li>
</ul>
⚠️ 考題看到「政府調高每年固定營業執照費」問短期 <code>MC</code> → 一律回答<strong>「完全不變」</strong>！"""
    },
    {
        "id": "q16",
        "priority": 1,
        "ch": "Ch19",
        "q": "人力資本理論 (Human Capital) vs. 信號理論 (Signaling Theory) 的核心差異與「高教補貼政策」推論相反處？",
        "source": "CH19.pdf P.17~22 [Human Capital vs. Signaling]",
        "a": """<ul>
  <li><strong>人力資本理論 (Human Capital Theory)</strong>：
    <ul>
      <li><strong>核心</strong>：教育與培訓能<strong>實質提升勞工生產力</strong>（<code>MP_L ↑ → W ↑</code>）。</li>
      <li><strong>政策推論</strong>：<strong>支持</strong>政府以公帑補貼教育（可提升全社會總產出）。</li>
    </ul>
  </li>
  <li><strong>信號理論 (Signaling Theory)</strong>：
    <ul>
      <li><strong>核心</strong>：教育<strong>不提升任何生產力</strong>；大學文憑只是天生高能力者（取得學位心理成本較低）向雇主傳遞「我很優秀」的<strong>低成本篩選信號</strong>。</li>
      <li><strong>政策推論</strong>：<strong>反對</strong>盲目補貼高教！補貼只會造成「文憑通膨」與社會資源浪費，不增加任何真實生產力。</li>
    </ul>
  </li>
</ul>"""
    },
    {
        "id": "q17",
        "priority": 1,
        "ch": "Ch19",
        "q": "完全競爭市場能透過「利潤動機」自發消除哪一種歧視？哪兩種歧視是市場競爭「無法消除」的？",
        "source": "CH19.pdf P.38~41 [Economic Analysis of Discrimination]",
        "a": """<ul>
  <li><strong>可被市場自發修正消除 → 雇主歧視 (Employer Discrimination)</strong>：
    <br>若多數雇主對某族群存有偏見而壓低其工資，無偏見的廠商會大量聘用這批「物美價廉」的勞工，享有<strong>更低生產成本與更高利潤</strong>；長期下，無偏見廠商擴張並將有偏見的雇主淘汰出市場。</li>
  <li><strong>市場競爭無法根除的兩種歧視 (P.40~41)</strong>：
    <ol>
      <li><strong>顧客偏好歧視 (Customer Preferences)</strong>：若顧客寧可多付錢只給特定族群服務，廠商即使沒有偏見，為了賺錢仍會迎合顧客偏好而區隔聘僱。</li>
      <li><strong>政府政策／法規強制歧視 (Government Policies)</strong>：法律強制隔離或差別待遇時，自由競爭機制無力推翻法規。</li>
    </ol>
  </li>
</ul>"""
    },
    {
        "id": "q18",
        "priority": 1,
        "ch": "Ch20",
        "q": "所得重分配三大政治哲學比較：效益主義 (Utilitarianism)、羅爾斯自由主義 (Liberalism) 與諾齊克自由意志主義 (Libertarianism)？",
        "source": "CH20.pdf P.20~24 [Political Philosophies of Redistributing Income]",
        "a": """<ol>
  <li><strong>效益主義 (Utilitarianism)</strong>：
    <ul>
      <li><strong>目標</strong>：最大化全體社會成員的<strong>總效用 (Total Utility)</strong>。</li>
      <li><strong>論據與限制</strong>：依據「貨幣邊際效用遞減」支持重分配；但受限於奧肯「<strong>漏桶效應 (Leaky Bucket)</strong>」（高稅負扭曲誘因與行政損耗造成 DWL）。</li>
    </ul>
  </li>
  <li><strong>自由主義 (Liberalism — John Rawls)</strong>：
    <ul>
      <li><strong>目標</strong>：在「<strong>無知之幕 (Veil of Ignorance)</strong>」下採取<strong>極大化極小準則 (Maximin Criterion)</strong>，最大化社會<strong>最弱勢者</strong>的福利（將重分配視為全民「社會保險」）。</li>
      <li>⚠️ <strong>陷阱</strong>：<strong>不主張絕對平均主義</strong>！只要適度不均能激勵生產、連帶提升最底層實質福利，羅爾斯允許該不均存在。</li>
    </ul>
  </li>
  <li><strong>自由意志主義 (Libertarianism — Robert Nozick)</strong>：
    <ul>
      <li><strong>目標</strong>：強調<strong>程序公平 (Fair Process) 優於結果公平</strong>；反對政府強制所得重分配，追求<strong>機會均等</strong>而非結果均等。</li>
    </ul>
  </li>
</ol>"""
    },
    {
        "id": "q19",
        "priority": 1,
        "ch": "Ch20",
        "q": "負所得稅 (Negative Income Tax) 公式與符號陷阱？EITC 與貧窮陷阱 (Poverty Trap / 100% 有效邊際稅率)？",
        "source": "CH20.pdf P.31~37 [Policies to Reduce Poverty]",
        "a": """<strong>【負所得稅 (Negative Income Tax, P.31~32)】</strong>
<ul>
  <li><strong>公式</strong>：<code>Tax = t × Y − Subsidy</code></li>
  <li>⚠️ <strong>符號陷阱</strong>：若算出 <code>Tax = −$5,000</code>（負數），代表政府退補 $5,000 給家戶！<br>
    <strong>可支配所得</strong> ＝ <code>Y − Tax = Y − (−$5,000) = Y + $5,000</code>（絕非減去 $5,000！）。</li>
</ul>
<strong>【EITC (勞動所得稅額扣抵，P.33~34)】</strong><br>
規定<strong>「必須有工作收入」</strong>才能獲得稅額扣抵或退稅，因此能同時扶貧且<strong>不打擊工作意願</strong>（不涵蓋無業者、殘疾失能者）。<br><br>
<strong>【貧窮陷阱 (Poverty Trap, P.36~37)】</strong><br>
若政府規定低收入戶「每多賺 $1 工資，就同步取消 $1 社會福利」，即使窮人法定所得稅率很低，其<strong>有效邊際稅率 (Effective MTR) 仍高達 100%</strong>，嚴重摧毀底層勞工找工作或加班的動機！"""
    },
    {
        "id": "q20",
        "priority": 1,
        "ch": "Ch21",
        "q": "預算限制線斜率、消費者最適均衡條件 (MRS = Px/Py) 與 MRS > Px/Py 時的調整方向？",
        "source": "CH21.pdf P.4~13, P.28~34 [Budget Constraint & Consumer Optimization]",
        "a": """<strong>【預算限制線 (Budget Constraint)】</strong>
<ul>
  <li>方程式：<code>P_X Q_X + P_Y Q_Y = I</code>（橫軸為 X、縱軸為 Y）。</li>
  <li>斜率：<strong><code>−P_X / P_Y</code></strong>（⚠️ 橫軸商品價格 <code>P_X</code> 在分子，絕勿寫顛倒！）。</li>
  <li>所有商品價格與名目所得同時上漲相同比例（如皆 +15%）：<strong>預算線完全不動</strong>！</li>
</ul>
<strong>【消費者最適均衡條件 (Tangency Condition)】</strong>
<div style="text-align:center;margin:6px 0;font-weight:bold;color:#2563eb;">
MRS_XY = P_X / P_Y &nbsp;⟺&nbsp; MU_X / P_X = MU_Y / P_Y
</div>
<strong>【失衡調整方向（高頻考題）】</strong><br>
若 <code>MRS_XY &gt; P_X / P_Y</code>（代表消費者主觀願放棄的 Y <strong>大於</strong>市場要求的 Y → 覺得 X 很划算！），應<strong>增加 X、減少 Y</strong> 消費，直到邊際替代率遞減至相等為止。"""
    },
    {
        "id": "q21",
        "priority": 1,
        "ch": "Ch21",
        "q": "價格下降時的替代效果 (SE) 與所得效果 (IE) 如何移動與分解？季芬財 (Giffen Good) 成立的雙重條件？",
        "source": "CH21.pdf P.35~49 [Income & Substitution Effects / Giffen Goods]",
        "a": """<strong>【SE 與 IE 幾何定義】</strong>
<ul>
  <li><strong>替代效果 (SE)</strong>：<strong>沿著原本的無異曲線</strong>移動（維持效用不變，僅反映相對價格變動）。<strong>永遠遵守需求法則</strong>（X 降價 → SE 必使 X 消費量<strong>增加</strong>！）。</li>
  <li><strong>所得效果 (IE)</strong>：<strong>跨至較高的無異曲線</strong>移動（反映實質購買力提升）。方向取決於財貨屬性：
    <ul>
      <li><strong>正常財 (Normal Good)</strong>：X 降價 → IE 使 X <strong>增加</strong>（與 SE 同向，總效果必增）。</li>
      <li><strong>一般劣等財 (Inferior Good)</strong>：X 降價 → IE 使 X <strong>減少</strong>（與 SE 反向，但 <code>|SE| &gt; |IE|</code>，總效果仍增）。</li>
    </ul>
  </li>
</ul>
<strong>【季芬財 (Giffen Good) 成立雙條件】</strong>
<ol>
  <li>必須是<strong>劣等財 (Inferior Good)</strong>（佔預算比例極高，如愛爾蘭馬鈴薯、講義 Cup O' Soup）。</li>
  <li>所得效果強度<strong>壓過</strong>替代效果（<strong><code>|IE| &gt; |SE|</code></strong>），導致降價時總買量反減、<strong>需求曲線呈正斜率</strong>！</li>
</ol>
⚠️ <strong>陷阱</strong>：<strong>所有季芬財必為劣等財</strong>，但並非所有劣等財都是季芬財；且季芬財的 <strong>SE 依然符合反方向法則</strong>！"""
    },
    {
        "id": "q22",
        "priority": 1,
        "ch": "Ch21",
        "q": "後彎勞動供給曲線 (Backward-Bending Labor Supply) 為何出現？橫軸是「工時」還是「休閒」？樂透中獎有無 SE？",
        "source": "CH21.pdf P.50~57 [Application 2: Wages & Labor Supply]",
        "a": """<strong>【圖形軸線定義（高頻陷阱）】</strong><br>
縱軸＝消費金額，橫軸＝<strong>休閒時數 (Hours of Leisure)</strong>（不是工作時數！），休閒的價格（機會成本）就是<strong>時薪 <code>w</code></strong>。<br><br>
<strong>【工資上升 (w ↑) 的兩種拉鋸效果】</strong>
<ul>
  <li><strong>替代效果 (SE)</strong>：休閒變貴 → <strong>減少休閒、增加工時</strong>（勞動供給線正斜率）。</li>
  <li><strong>所得效果 (IE)</strong>：假設休閒為正常財，勞工變更有錢 → <strong>增加休閒、減少工時</strong>。</li>
  <li>若 <strong><code>|IE| &gt; |SE|</code></strong>：漲薪反而讓勞工減少工時 → 形成<strong>後彎勞動供給曲線</strong>！</li>
</ul>
<strong>【樂透中獎（非勞動所得暴增、時薪 w 不變）】</strong><br>
因相對價格（時薪）未變，故 <strong><code>SE = 0</code></strong>！只有純 <strong><code>IE</code></strong> 使休閒增加、工時減少。"""
    },
    {
        "id": "q23",
        "priority": 1,
        "ch": "Ch21",
        "q": "跨期消費儲蓄模型：利率 (r) 上升對「儲蓄者」的年輕消費、儲蓄量與老年消費各有什麼確定／不確定影響？",
        "source": "CH21.pdf P.58~64 [Application 3: Interest Rates & Household Saving]",
        "a": """橫軸＝年輕期消費，縱軸＝老年期消費，跨期預算線斜率＝<strong><code>−(1 + r)</code></strong>（年輕消費的價格是放棄的未來消費 <code>1 + r</code>）。<br><br>
<strong>【利率上升 (r ↑) 對儲蓄者 (Saver) 的兩股效果】</strong>
<ul>
  <li><strong>替代效果 (SE)</strong>：年輕消費變貴（儲蓄報酬率變高）→ 年輕消費 ↓、<strong>儲蓄 ↑</strong>、老年消費 ↑。</li>
  <li><strong>所得效果 (IE)</strong>：儲蓄利息變多、實質變有錢 → 假設兩期消費皆為正常財，年輕消費 ↑、<strong>儲蓄 ↓</strong>、老年消費 ↑。</li>
</ul>
<strong>【淨結果判斷（必考表）】</strong>
<ul>
  <li><strong>老年期消費</strong>：SE 與 IE 同向皆為「↑」→ <strong>必然增加！</strong></li>
  <li><strong>年輕期消費與儲蓄量</strong>：SE 與 IE 反向衝突 → <strong>增減不確定（取決於 |SE| vs |IE|）</strong>！只有當 <code>|SE| &gt; |IE|</code> 時儲蓄才會上升。</li>
</ul>"""
    },
    {
        "id": "q24",
        "priority": 1,
        "ch": "Ch22",
        "q": "資訊不對稱四大支柱：一眼區分「道德危機 vs. 逆向選擇」與「發送訊號 (Signaling) vs. 篩選 (Screening)」！",
        "source": "CH22.pdf P.5~22 & CH22 作業 Q5/Q6",
        "a": """<strong>【道德危機 vs. 逆向選擇（看發生時間點）】</strong>
<ul>
  <li><strong>道德危機 (Moral Hazard)</strong>：交易<strong>後</strong>的<strong>「隱藏行為」</strong>（Hidden Action）——如員工偷懶、投保後開車變粗心、高管濫用公款。<br>
    <em>三大對策 (P.12)</em>：加強監督、效率工資、延遲給付（如年終獎金/股票閉鎖期）。</li>
  <li><strong>逆向選擇 (Adverse Selection)</strong>：交易<strong>前</strong>的<strong>「隱藏特徵」</strong>（Hidden Characteristic）——如二手車檸檬市場、健康保險吸引高風險者投保（歐巴馬健保禁止拒保既往症的同時須配「強制納保」防止逆向選擇）。</li>
</ul>
<strong>【Signaling vs. Screening（看「誰」發動！CH22 作業 Q5/Q6 高危陷阱）】</strong>
<ul>
  <li><strong>發送訊號 (Signaling)</strong>：<strong>有資訊方</strong>主動採取高成本行動證明自己好 → <em>例</em>：二手車商給保固、學生拿名校文憑、廠商砸巨額廣告。</li>
  <li><strong>篩選 (Screening)</strong>：<strong>無資訊方</strong>設計檢驗或階梯菜單，誘使有資訊方自我揭露 → <em>例</em>：投保前體檢、高自負額低保費車險、電信商推三階資費讓用戶自選！</li>
</ul>"""
    },
    {
        "id": "q25",
        "priority": 1,
        "ch": "Ch22",
        "q": "政治經濟學三大理論對比：孔多塞投票悖論 (Condorcet)、亞羅不可能定理 (Arrow) 與中間選民定理 (Median Voter)？",
        "source": "CH22.pdf P.27~40 & CH22 作業 Q8",
        "a": """<ol>
  <li><strong>孔多塞投票悖論 (Condorcet Paradox, P.27~30)</strong>：兩兩多數決彙總社會偏好時可能<strong>違反遞移性 (Transitivity)</strong> 而形成循環（A 勝 B、B 勝 C、C 勝 A），導致<strong>「投票議程順序」左右最終贏家</strong>！</li>
  <li><strong>亞羅不可能定理 (Arrow's Impossibility Theorem, P.31~34)</strong>：<strong>不存在任何完美投票制度</strong>能同時滿足四大理想性質：(1) 一致同意、(2) 遞移性、(3) 獨立無關備選方案 (IIA)、(4) 無獨裁者。<br>
    <em>常見違反</em>：多數決違反<strong>遞移性</strong>；Borda Count 計分法違反 <strong>IIA</strong>。</li>
  <li><strong>中間選民定理 (Median Voter Theorem, P.35~40)</strong>：在單維度偏好的兩兩多數決中，最終勝出方案必為<strong>中間選民（中位數，由小到大排正中央第 <code>(n+1)/2</code> 位）</strong>的偏好！<br>
    ⚠️ <strong>陷阱</strong>：看<strong>中位數 (Median)</strong>，絕不是眾數 (Mode)！（解釋兩黨大選會向中間靠攏）。</li>
</ol>"""
    },
    {
        "id": "q26",
        "priority": 1,
        "ch": "Ch28",
        "q": "勞動力、失業率 (u-rate)、勞動參與率 (LFPR) 公式與「怯志工作者 (Discouraged Workers)」對失業率的逆向影響？",
        "source": "CH28.pdf P.4~7, P.15~18 [Measuring Unemployment]",
        "a": """<strong>【三大統計公式】</strong>
<ul>
  <li><code>Labor Force (勞動力) = Employed (就業者) + Unemployed (失業者)</code></li>
  <li><code>失業率 (u-rate) = (Unemployed / Labor Force) × 100%</code></li>
  <li><code>勞動參與率 (LFPR) = (Labor Force / Adult Population) × 100%</code></li>
</ul>
⚠️ <strong>兩大高危計算陷阱</strong>：
<ol>
  <li><strong>分母陷阱</strong>：計算失業率的分母絕對是<strong>「勞動力」</strong>，絕不是「總成年人口」！</li>
  <li><strong>怯志工作者 (Discouraged Workers)</strong>：想工作但灰心停止積極尋職者，會被改列為<strong>非勞動力 (Not in the Labor Force)</strong>——同時自「失業者分子」與「勞動力分母」剔除，導致不景氣時官方失業率數值<strong>反而人為下降（低估實情）</strong>！</li>
</ol>"""
    },
    {
        "id": "q27",
        "priority": 1,
        "ch": "Ch28",
        "q": "摩擦性失業 vs. 結構性失業的本質區分（含 tastes/skills 陷阱）與「工資高於均衡三大成因」？",
        "source": "CH28.pdf P.34~53 & CH28 作業 Q5",
        "a": """<strong>【本質區分】</strong>
<ul>
  <li><strong>摩擦性失業 (Frictional Unemployment)</strong>：市場上有合適職缺，但勞工尋找並配對需要時間（轉換工作、畢業尋職、部門產業移轉）。<br>
    ⚠️ <strong>CH28 作業 Q5 高危陷阱</strong>：勞工花時間尋找符合「個人偏好 (tastes)」與「<strong>個人技能 (skills)</strong>」的工作，<strong>兩者皆屬摩擦性失業</strong>（別看到 skills 就誤選結構性！）。</li>
  <li><strong>結構性失業 (Structural Unemployment)</strong>：實質工資被卡在高於市場出清點（<strong><code>W &gt; W* ⟹ L_S &gt; L_D</code></strong>），導致市場上的<strong>職缺總數根本不夠</strong>所有人就業。</li>
</ul>
<strong>【維持工資剛性高於均衡的三大體制原因 (P.44~53)】</strong>
<ol>
  <li><strong>最低工資法 (Minimum-Wage Laws)</strong>（主要影響低技能與青少年勞工）。</li>
  <li><strong>工會集體協商 (Unions &amp; Collective Bargaining)</strong>（會員獲高薪，但排除在外的非會員失業增加）。</li>
  <li><strong>效率工資理論 (Efficiency Wages)</strong>（廠商為提高產能自願支付高薪）。</li>
</ol>"""
    },

    # ============================================================
    # 第二優先：必背定義、原則、個案分類與統計觀念 (P2: 27 題)
    # ============================================================
    {
        "id": "q28",
        "priority": 2,
        "ch": "Ch10",
        "q": "外部性定義與「The Club (方向盤鎖) vs. Lojack」防盜器經典對比？為何社會最適不是「零污染」？",
        "source": "CH10.pdf P.3~5, P.45~46 [Externalities & Clean Environment as Normal Good]",
        "a": """<ul>
  <li><strong>外部性定義</strong>：某人的經濟行為對未參與該交易的<strong>旁觀者 (Bystander)</strong> 造成影響，卻<strong>未經由市場價格支付或獲得補償</strong>。</li>
  <li><strong>The Club (方向盤鎖) → 負外部性</strong>：外觀醒目，只會逼使小偷改偷隔壁沒鎖的車（轉嫁偷車風險）。</li>
  <li><strong>Lojack (隱藏式衛星追蹤器) → 正外部性</strong>：隱藏於車內，提高破案率並威懾全體偷車賊，惠及所有車主。</li>
  <li><strong>為何不追求「零污染」(P.45~46)</strong>：<strong>潔淨環境是正常財 (所得彈性 &gt; 0)</strong> 且遵循需求法則；消除最後一單位污染的邊際社會成本極高，社會最適是令 <code>MB = MSC</code> 而非將經濟產出歸零。</li>
</ul>"""
    },
    {
        "id": "q29",
        "priority": 2,
        "ch": "Ch10",
        "q": "庇古稅 (Corrective Tax) 與直接管制 (Regulation) 相比的兩大優點？為何汽油稅是極佳的矯正稅？",
        "source": "CH10.pdf P.30~36 [Command-and-Control vs. Corrective Taxes]",
        "a": """<strong>【庇古稅優於統一排放標準管制的兩大經濟優點】</strong>
<ol>
  <li><strong>成本極小化 (Cost-Effective)</strong>：讓減排成本較低（<code>MAC_i &lt; t</code>）的廠商主動多減排，高成本廠商繳稅，以最低社會總成本達成相同減排目標。</li>
  <li><strong>持續創新誘因</strong>：統一標準達標後就沒有誘因再進步；矯正稅則讓廠商每多減 1 單位都能持續省稅，激勵研發更省錢的環保技術！</li>
</ol>
<strong>【汽油稅 (Gas Tax) 一稅兼治三大負外部性 (P.34)】</strong><br>
同時矯正：(1) <strong>交通壅塞 (Congestion)</strong>、(2) <strong>交通事故風險 (Accidents)</strong>、(3) <strong>空氣污染與碳排 (Pollution)</strong>。"""
    },
    {
        "id": "q30",
        "priority": 2,
        "ch": "Ch11",
        "q": "搭便車問題 (Free-Rider Problem) 定義？私人市場應對非排他性的兩種商業模式？",
        "source": "CH11.pdf P.17~19 [The Free-Rider Problem]",
        "a": """<ul>
  <li><strong>搭便車者 (Free Rider)</strong>：享受某項財貨帶來的利益，卻<strong>拒絕為此付費</strong>的人（源自<strong>非排他性</strong>）。這使私人企業無法透過定價收回成本，造成公共財供給不足或完全無人提供。</li>
  <li><strong>市場與政府解方</strong>：
    <ul>
      <li>政府介入：利用強制稅收籌資（如國防、燈塔、基礎研究）。</li>
      <li>私人創新：轉化為俱樂部財（如付費加密有線電視、密碼鎖）或搭配廣告補貼（如免費無線電視/YouTube、收費私人園藝觀賞）。</li>
    </ul>
  </li>
</ul>"""
    },
    {
        "id": "q31",
        "priority": 2,
        "ch": "Ch11",
        "q": "基礎設施橋樑維修缺口個案 (CH11 P.43~47) 與財產權 (Property Rights) 在解決市場失靈上的核心角色？",
        "source": "CH11.pdf P.3, P.38~39, P.43~47 [Importance of Property Rights & Infrastructure Gap]",
        "a": """<ul>
  <li><strong>基礎設施缺口 (P.43~47)</strong>：因實質汽油稅長期隨通膨縮水、經費不足，導致橋樑維修量（如 4,000 座）低於社會最適維修量（如 6,000 座），產生顯著的無謂損失 (DWL)。</li>
  <li><strong>財產權的核心地位</strong>：許多市場失靈（外部性與共有財悲劇）的根本原因都是<strong>缺乏明確歸屬的財產權</strong>——私人院子有主人愛惜維護，但無主公路與公海卻被濫用污染。政府透過立法建立並執法保障產權，讓成本與利益重新「內部化」。</li>
</ul>"""
    },
    {
        "id": "q32",
        "priority": 2,
        "ch": "Ch12",
        "q": "美國各級政府稅收主力來源與「租稅三大成本」（含為何行政負擔也是無謂損失）？",
        "source": "CH12.pdf P.10~12, P.19 [Taxes and Efficiency / Administrative Burden]",
        "a": """<strong>【美國稅收結構速記 (P.10~11)】</strong>
<ul>
  <li><strong>聯邦政府 (Federal)</strong>：主力為<strong>個人所得稅 (~45%)</strong> 與<strong>薪資稅 (~35%)</strong>（社安與健保稅）。</li>
  <li><strong>州與地方政府 (State &amp; Local)</strong>：主力為<strong>銷售稅 (Sales Tax)</strong> 與<strong>財產稅 (Property Tax)</strong>。</li>
</ul>
<strong>【租稅三大成本 (P.12, P.19)】</strong>
<ol>
  <li>稅金本身（由納稅人轉交給政府的移轉支付）。</li>
  <li><strong>無謂損失 (Deadweight Loss)</strong>：扭曲消費、工作與儲蓄決策所造成的效率損失。</li>
  <li><strong>行政負擔 (Administrative Burden)</strong>：納稅人報稅耗費的時間、會計師費與合法避稅規劃所消耗的資源——<strong>這些真實資源既未成為稅收也未創造產出，因此也屬於無謂損失！</strong></li>
</ol>"""
    },
    {
        "id": "q33",
        "priority": 2,
        "ch": "Ch12",
        "q": "消費稅 vs. 所得稅的儲蓄誘因差異？為何 IRA、401(k) 退休帳戶與加值稅 (VAT) 都具消費稅特性？",
        "source": "CH12.pdf P.15~18 [Consumption Tax vs. Income Tax]",
        "a": """<ul>
  <li><strong>所得稅的重複課稅扭曲</strong>：當期所得先課一次稅，省下來拿去投資賺到的「利息收益」未來又要再課一次稅，嚴重<strong>壓低儲蓄誘因</strong>（稅制扭曲跨期選擇）。</li>
  <li><strong>消費稅的優點</strong>：只對「實際花掉的消費」課稅，<strong>不對儲蓄利息重複課稅</strong>，能恢復儲蓄與資本累積誘因。</li>
  <li><strong>實務案例 (IRA / 401(k) / VAT)</strong>：美國個人退休帳戶（IRA、401(k)）允許存入的儲蓄當下免稅、未來提領消費時才課稅；歐洲加值稅（VAT）亦針對消費鏈課稅，皆具<strong>消費稅特性</strong>。</li>
</ul>"""
    },
    {
        "id": "q34",
        "priority": 2,
        "ch": "Ch12",
        "q": "什麼是「婚姻懲罰 (Marriage Penalty)」與「婚姻補貼 (Marriage Subsidy)」？為何稅制無法同時達成三個目標？",
        "source": "CH12.pdf P.35~38 [The Marriage Tax]",
        "a": """<ul>
  <li><strong>定義</strong>：夫妻合併申報所得稅時，若兩人婚後總稅負<strong>高於</strong>各自單身申報總和 → <strong>婚姻懲罰</strong>（常見於收入相近的<strong>雙薪伴侶</strong>，合計所得跳入更高累進級距）；若<strong>低於</strong>各自單身總和 → <strong>婚姻補貼</strong>（常見於<strong>單薪家庭</strong>）。</li>
  <li><strong>不可能三角（稅制兩難）</strong>：任何所得稅制無法同時滿足以下三項目標：
    <ol>
      <li><strong>累進稅率 (Progressivity)</strong></li>
      <li><strong>婚姻中立 (Marriage Neutrality)</strong>（結婚與否不影響總稅負）</li>
      <li><strong>水平公平 (Horizontal Equity)</strong>（相同總所得的家庭繳相同稅）</li>
    </ol>
  </li>
</ul>"""
    },
    {
        "id": "q35",
        "priority": 2,
        "ch": "Ch12",
        "q": "「租稅歸宿 (Tax Incidence)」在企業所得稅與毛皮奢侈品稅上的實務教訓？誰才是真正的納稅人？",
        "source": "CH12.pdf P.39~43 [Tax Incidence and Tax Equity]",
        "a": """<ul>
  <li><strong>核心原則</strong>：最終承受稅負的永遠是<strong>「人」（勞工、消費者、股東）</strong>，絕不是企業大樓本身；且稅負主要落在<strong>供需彈性較小（較難逃離市場）</strong>的一方。</li>
  <li><strong>企業所得稅 (Corporate Income Tax)</strong>：企業只是「代收稅員 (Tax Collector)」。長期下資本可自由外移（富彈性），企業稅最終透過降低薪資與提高物價，由<strong>勞工與消費者</strong>共同分攤相當比例。</li>
  <li><strong>毛皮大衣／遊艇奢侈品稅</strong>：富人對奢侈品需求<strong>極富彈性</strong>（可改買替代品或海外買），而造船師傅／工匠短期難轉業（供給缺乏彈性），結果原本想「劫富」的奢侈品稅反傷及基層<strong>勞工</strong>！</li>
</ul>"""
    },
    {
        "id": "q36",
        "priority": 2,
        "ch": "Ch13",
        "q": "邊際產量遞減 (Diminishing Marginal Product) 的定義？它是否代表「總產量下降」？與總成本曲線形狀有何關係？",
        "source": "CH13.pdf P.13~25 [Production Function & Diminishing Marginal Product]",
        "a": """<ul>
  <li><strong>定義</strong>：短期固定其他生產要素（如廠房機器）下，每多雇用 1 單位勞工所增加的額外產出（<code>MP_L = ΔQ / ΔL</code>）隨勞工人數增加而逐步下降。</li>
  <li>⚠️ <strong>常見誤解</strong>：<code>MP_L</code> 遞減<strong>不代表</strong>總產量下降！只要 <code>MP_L &gt; 0</code>，總產量仍在持續上升，只是增幅變慢（<strong>生產函數斜率越來越平坦</strong>）。</li>
  <li><strong>與總成本曲線的鏡像關係</strong>：因為多產出 1 單位商品需要投入越來越多的額外工人，故<strong>總成本曲線 (TC) 的斜率越來越陡峭</strong>（即邊際成本 <code>MC</code> 上升）。</li>
</ul>"""
    },
    {
        "id": "q37",
        "priority": 2,
        "ch": "Ch13",
        "q": "長期平均總成本 (LRATC) 三大區域：規模經濟、規模不經濟、固定規模報酬的定義與核心成因？",
        "source": "CH13.pdf P.56~73 [Costs in the Short Run and Long Run / Economies of Scale]",
        "a": """長期下所有要素（含廠房大小）皆可調整，<code>LRATC</code> 為無數條短期 <code>SRATC</code> 的<strong>下包絡線 (Envelope)</strong>：
<ol>
  <li><strong>規模經濟 (Economies of Scale)</strong>：產量增加時 <strong><code>LRATC ↓</code></strong>（向下傾斜）。<br>
    <em>核心成因</em>：大規模下員工得以進行<strong>專業化分工 (Specialization)</strong>。</li>
  <li><strong>固定規模報酬 (Constant Returns to Scale)</strong>：產量增加時 <strong><code>LRATC</code> 維持水平不變</strong>（如產量加倍、總成本也剛好加倍）。</li>
  <li><strong>規模不經濟 (Diseconomies of Scale)</strong>：產量增加時 <strong><code>LRATC ↑</code></strong>（向上傾斜）。<br>
    <em>核心成因</em>：龐大組織出現<strong>管理與協調溝通瓶頸 (Coordination Problems)</strong>。</li>
</ol>"""
    },
    {
        "id": "q38",
        "priority": 2,
        "ch": "Ch19",
        "q": "完全競爭勞動市場的均衡工資決定公式？什麼是「補償性工資差異 (Compensating Differentials)」？",
        "source": "CH19.pdf P.3~5 [Equilibrium Wage & Compensating Differentials]",
        "a": """<ul>
  <li><strong>競爭市場均衡工資</strong>：<code>W = VMP_L = P × MP_L</code>（工資等於勞動的邊際產值）。</li>
  <li><strong>補償性工資差異 (Compensating Differentials)</strong>：為了彌補不同工作之間<strong>非金錢負面特性</strong>（如高危險性、髒亂、大夜班、無趣環境）所產生的薪資差額。
    <ul>
      <li>危險／環境惡劣的工作（如煤礦工、大夜班）→ 供給較少 → <strong>均衡工資較高</strong>。</li>
      <li>舒適、有趣或高社會名望的工作 → 供給充沛 → 均衡工資相對較低。</li>
    </ul>
  </li>
</ul>"""
    },
    {
        "id": "q39",
        "priority": 2,
        "ch": "Ch19",
        "q": "超級巨星現象 (Superstar Phenomenon) 的兩大必備條件？效率工資的 4 大理由與最低工資法的差異？",
        "source": "CH19.pdf P.13~15, P.24 [Superstars & Efficiency Wages]",
        "a": """<strong>【超級巨星現象兩大必備條件 (P.13~15)】</strong>
<ol>
  <li>市場上每位顧客都強烈偏好<strong>最好的生產者</strong>。</li>
  <li>科技允許最好的生產者以<strong>接近零的邊際成本</strong>同時服務全球所有顧客（如串流、轉播；故頂尖球員/歌手是巨星，但頂尖木匠/家教受物理時間限制不是！）。</li>
</ol>
<strong>【廠商自願支付高於均衡之「效率工資」的 4 大理由 (P.24)】</strong>
<ol>
  <li><strong>勞工健康 (Worker Health)</strong>（開發中國家尤顯著）。</li>
  <li><strong>降低離職流動率 (Worker Turnover)</strong>（省下重新招募訓練費）。</li>
  <li><strong>提高員工品質 (Worker Quality)</strong>（吸引高素質應徵者，避免逆向選擇）。</li>
  <li><strong>提升員工努力度 (Worker Effort)</strong>（加大失業成本以杜絕偷懶怠工）。</li>
</ol>
<em>與最低工資差異</em>：最低工資是<strong>政府法律強制</strong>的下限；效率工資是<strong>雇主自願</strong>為利潤極大化發放的高薪。"""
    },
    {
        "id": "q40",
        "priority": 2,
        "ch": "Ch19",
        "q": "為何未控制的「原始工資差距」不等於歧視？即使控制了人力資本後的殘差差距為何仍難 100% 斷定是歧視？",
        "source": "CH19.pdf P.28~35 [Measuring Labor-Market Discrimination]",
        "a": """<ul>
  <li><strong>原始平均工資差距</strong>：多半反映客觀條件差異（教育程度、工作經驗年資、工時長短、職業選擇與補償性風險差異），故絕不能直接等同於市場歧視。</li>
  <li><strong>控制變數後的統計殘差</strong>：計量模型仍可能存在<strong>難以量化的遺漏變數 (Omitted Variables)</strong>，例如求職動機強度、談判技巧、職業彈性、家庭照護分工差異或未記錄的技能品質，因此仍無法 100% 確證全屬歧視所致。</li>
</ul>"""
    },
    {
        "id": "q41",
        "priority": 2,
        "ch": "Ch20",
        "q": "官方「貧窮線 (Poverty Line)」怎麼訂？衡量所得不均與貧窮時的「三大統計盲點」為何？",
        "source": "CH20.pdf P.9~15 [Poverty Line & Problems in Measuring Inequality]",
        "a": """<ul>
  <li><strong>貧窮線 (P.9~12)</strong>：美國聯邦政府設定的<strong>絕對貧窮指標</strong>，等於提供一戶家庭<strong>基本足夠營養食物成本的 3 倍</strong>（每年隨通貨膨脹調整）。</li>
  <li><strong>官方統計低估窮人真實生活水準的三大盲點 (P.13~15)</strong>：
    <ol>
      <li><strong>忽略實物移轉給付 (In-Kind Transfers)</strong>（如食物券、公營住宅、醫療補助未計入現金所得）。</li>
      <li><strong>忽略經濟生命週期 (Economic Life Cycle)</strong>（年輕求學與退休年長者當期所得低，不代表一輩子貧窮）。</li>
      <li><strong>忽略暫時性 vs. 永久性所得 (Transitory vs. Permanent Income)</strong>（平滑消費顯示生活水準取決於長期永久所得而非單年波動）。</li>
    </ol>
  </li>
</ul>"""
    },
    {
        "id": "q42",
        "priority": 2,
        "ch": "Ch20",
        "q": "經濟學家為何說「實物給付 (如食物券)」的效用往往低於等額現金？什麼是奧肯「漏水的桶子」？",
        "source": "CH20.pdf P.20~21, P.35 [Leaky Bucket & In-Kind Transfers]",
        "a": """<ul>
  <li><strong>實物給付 vs. 現金補助</strong>：現金允許窮人依自身偏好與邊際效用最大化自由分配支出；實物給付強迫消費特定品項，限制選擇且常引發黑市折價變賣（效用 ≤ 等額現金）。</li>
  <li><strong>奧肯「漏水的桶子」(Arthur Okun's Leaky Bucket)</strong>：透過高稅率進行重分配時，會造成行政損耗並打擊工作／儲蓄誘因（產生 DWL）；從富人手中抽取的 $1，到達窮人手中往往已「漏掉」一部分而小於 $1。</li>
</ul>"""
    },
    {
        "id": "q43",
        "priority": 2,
        "ch": "Ch21",
        "q": "無異曲線 (Indifference Curve) 的四大基本性質？為何兩條無異曲線絕對不能相交（反證法）？",
        "source": "CH21.pdf P.14~23 [Four Properties of Indifference Curves]",
        "a": """<strong>【四大性質】</strong>
<ol>
  <li><strong>較高的無異曲線偏好高於較低的</strong>（多多益善 More is better）。</li>
  <li><strong>負斜率</strong>（少一種商品必須補償更多另一種才能維持效用不變）。</li>
  <li><strong>不相交 (Do Not Cross)</strong>。</li>
  <li><strong>向原點凸出 (Bowed Inward)</strong>（反映<strong>邊際替代率 MRS 遞減</strong>：物以稀為貴，消費者越願意放棄豐富商品換取稀缺商品）。</li>
</ol>
<strong>【不相交反證法 (P.20)】</strong><br>
若兩條無異曲線相交於點 <code>A</code>，並在兩條線上各取 <code>B</code> 與 <code>C</code> 使 <code>B</code> 的兩種商品皆嚴格多於 <code>C</code>。由同線無異得 <code>B ~ A</code> 且 <code>A ~ C</code>，再由<strong>遞移性 (Transitivity)</strong> 推得 <code>B ~ C</code>，直接與「多多益善（<code>B ≻ C</code>）」矛盾！"""
    },
    {
        "id": "q44",
        "priority": 2,
        "ch": "Ch21",
        "q": "完全替代品 (Perfect Substitutes) vs. 完全互補品 (Perfect Complements) 的無異曲線形狀與 MRS？哪類替代效果大？",
        "source": "CH21.pdf P.24~27 [Extreme Examples of Indifference Curves]",
        "a": """<ul>
  <li><strong>完全替代品 (Perfect Substitutes)</strong>（例：10 元硬幣與兩個 5 元硬幣、可口可樂與百事可樂）：
    <br>形狀為<strong>負斜率直線</strong>；<code>MRS</code> 為<strong>固定常數</strong>。</li>
  <li><strong>完全互補品 (Perfect Complements)</strong>（例：左腳鞋與右腳鞋）：
    <br>形狀為<strong>直角 L 型</strong>（只在頂點增加才有更多效用）。</li>
  <li><strong>替代效果 (SE) 比較</strong>：曲線越平坦（<strong>替代品</strong>），相對價格變動時的<strong>替代效果 (SE) 顯著大於</strong>彎曲陡峭的互補品！</li>
</ul>"""
    },
    {
        "id": "q45",
        "priority": 2,
        "ch": "Ch22",
        "q": "行為經濟學 (Behavioral Economics) 三大發現：有限理性 (Satisficers)、最後通牒賽局與跨期不一致？",
        "source": "CH22.pdf P.41~46 [Behavioral Economics]",
        "a": """<ol>
  <li><strong>有限理性與系統性偏誤 (Bounded Rationality, P.41~42)</strong>：人類不是完美計算機，多為「<strong>滿意者 (Satisficers)</strong>」，常犯三大偏誤：(a) <strong>過度自信</strong>、(b) <strong>過度看重生動的小樣本觀察</strong>、(c) <strong>抗拒改變既有想法</strong>。</li>
  <li><strong>公平感與最後通牒賽局 (Ultimatum Game, P.43~45)</strong>：理性模型預測 B 會接受任何 $1 以上提案，但實驗中 B 會拒絕 99–1 的羞辱分配，A 通常提出 70–30 或 60–40。
    <br>⚠️ <strong>陷阱</strong>：B 在 70–30 下仍會接受，代表人們是<strong>在公平感與自身利益間權衡</strong>，而非完全不自利！</li>
  <li><strong>跨期不一致 (Inconsistent Over Time, P.46)</strong>：偏好即時滿足導致難以執行長期計畫（如存錢少、練跑少）；解方為使用<strong>承諾機制 (Commitment Device)</strong>（如強迫儲蓄、預約罰款）。</li>
</ol>"""
    },
    {
        "id": "q46",
        "priority": 2,
        "ch": "Ch22",
        "q": "委託人—代理人問題 (Principal-Agent Problem) 與「降低員工偷懶道德危機」的三大工具？",
        "source": "CH22.pdf P.5~12 [Moral Hazard & Remedies]",
        "a": """<ul>
  <li><strong>角色定義</strong>：<strong>代理人 (Agent)</strong>（如員工、高管、受保人）代表<strong>委託人 (Principal)</strong>（如老闆、股東、保險公司）執行任務；因委託人無法完美監督代理人的行為，便產生<strong>道德危機 (Moral Hazard)</strong>。</li>
  <li><strong>老闆降低道德危機的三大制度對策 (P.12)</strong>：
    <ol>
      <li><strong>加強監督 (Better Monitoring)</strong>（如隱藏攝影機、績效稽核）。</li>
      <li><strong>高工資／效率工資 (High Wages)</strong>（增加員工被開除的機會成本）。</li>
      <li><strong>延遲給付 (Delayed Payment)</strong>（如年終獎金、退休金、股權歸屬期，一旦被抓到偷懶即喪失未來給付）。</li>
    </ol>
  </li>
</ul>"""
    },
    {
        "id": "q47",
        "priority": 2,
        "ch": "Ch28",
        "q": "美國勞工統計局 (BLS) 如何劃分成年人口三大類？「全職大學生每週打工 2 小時」屬於哪一類？",
        "source": "CH28.pdf P.4~7 [How Is Unemployment Measured?]",
        "a": """<strong>【成年人口 (16 歲以上) 三大互斥分類】</strong>
<ol>
  <li><strong>就業者 (Employed)</strong>：調查週內從事<strong>有酬工作（至少 1 小時）</strong>（含兼職、臨時缺勤如病假休假）或無酬家族企業工時達標者。</li>
  <li><strong>失業者 (Unemployed)</strong>：目前無工作、隨時可上工，且過去 <strong>4 週內有積極尋找工作</strong>者（或暫時被資遣等待召回者）。</li>
  <li><strong>非勞動力 (Not in the Labor Force)</strong>：全職學生、家庭主婦/夫、退休人員、以及<strong>怯志工作者</strong>。</li>
</ol>
<strong>【經典案例】</strong>全職大學生每週在咖啡店有酬打工 2 小時 → 屬於<strong>「就業者 (Employed)」</strong>！"""
    },
    {
        "id": "q48",
        "priority": 2,
        "ch": "Ch28",
        "q": "自然失業率 (Natural Rate of Unemployment) vs. 循環性失業 (Cyclical Unemployment) 的關係？",
        "source": "CH28.pdf P.25~26, P.31~33 [Natural vs. Cyclical Unemployment]",
        "a": """<ul>
  <li><strong>自然失業率</strong>：經濟體在長期圍繞波動的正常基準失業率 ＝ <strong>摩擦性失業 ＋ 結構性失業</strong>（即使景氣正常也不為零！）。</li>
  <li><strong>循環性失業</strong>：實際失業率與自然失業率的短期偏離（<code>Cyclical = u_actual − u_natural</code>）：
    <ul>
      <li>經濟<strong>衰退 (Recession)</strong> 時：循環性失業 <strong>&gt; 0</strong>（總需求不足）。</li>
      <li>經濟<strong>繁榮擴張 (Boom)</strong> 時：循環性失業可能 <strong>&lt; 0</strong>。</li>
    </ul>
  </li>
</ul>"""
    },
    {
        "id": "q49",
        "priority": 2,
        "ch": "Ch28",
        "q": "失業保險 (Unemployment Insurance) 的利弊兩面？以及「多數失業週期短，但總失業多是長期的」詭論？",
        "source": "CH28.pdf P.27~30, P.40~42 [Duration of Unemployment & UI]",
        "a": """<ul>
  <li><strong>失業保險 (UI) 利弊</strong>：
    <ul>
      <li><em>正面效益</em>：提供非自願失業者所得安全網，並讓勞工有餘裕找到更契合技能的職缺（改善配對品質）。</li>
      <li><em>負面效果</em>：降低尋職的急迫性（道德危機），<strong>拉長失業期間、略微推高自然失業率</strong>。</li>
    </ul>
  </li>
  <li><strong>失業期間詭論 (P.27~30)</strong>：多數失業事件都是短暫的（很快就找到下一份工作，流動周轉快），但在任何單一時點抽樣觀測時，大多數「正處於失業狀態的總人週數」卻高度集中在<strong>少數長期失業者</strong>身上！</li>
</ul>"""
    },
    {
        "id": "q50",
        "priority": 2,
        "ch": "基礎",
        "q": "【全書通用】中點法彈性公式 (Midpoint Method) 與總收益測試 (Total Revenue Test)？",
        "source": "CH5 [Elasticity] — 公告註明通用全書概念會重複出現",
        "a": """<strong>【中點法彈性公式（消除起迄點方向差異）】</strong>
<div style="text-align:center;margin:6px 0;font-weight:bold;color:#2563eb;">
E_d = [ (Q₂ − Q₁) / ((Q₁ + Q₂)/2) ] ÷ [ (P₂ − P₁) / ((P₁ + P₂)/2) ]
</div>
<strong>【總收益測試 (TR = P × Q)】</strong>
<ul>
  <li><strong>富有彈性 (<code>|E_d| &gt; 1</code>)</strong>：降價 → <strong>TR ↑</strong>（價量變動幅度由量主導，方向相反）。</li>
  <li><strong>缺乏彈性 (<code>|E_d| &lt; 1</code>)</strong>：漲價 → <strong>TR ↑</strong>（方向相同）。</li>
  <li><strong>單位彈性 (<code>|E_d| = 1</code>)</strong>：調價時 <strong>TR 不變</strong>（總收益極大點）。</li>
</ul>"""
    },
    {
        "id": "q51",
        "priority": 2,
        "ch": "基礎",
        "q": "【全書通用】無謂損失 (DWL) 隨彈性與稅額平方如何變化？租稅歸宿的核心決定因子？",
        "source": "CH6 & CH8 [Tax Incidence & Costs of Taxation]",
        "a": """<ul>
  <li><strong>DWL 與供需彈性</strong>：供給與需求<strong>越富有彈性</strong>，課稅造成的數量萎縮幅度越大，<strong>無謂損失 (DWL) 越大</strong>。</li>
  <li><strong>DWL 與稅額平方 (<code>DWL ∝ T²</code>)</strong>：當稅率加倍（<code>2T</code>）時，DWL 暴增為原本的 <strong>4 倍 (<code>2²</code>)</strong>；稅收則呈現先增後減的<strong>拉弗曲線 (Laffer Curve)</strong>！</li>
  <li><strong>租稅歸宿鐵律</strong>：不論法定稅單開給買方或賣方，<strong>實質稅負皆較集中於「缺乏彈性（較無選擇）」的一方</strong>（例如對需求缺乏彈性的香菸課稅，主要負擔落在菸民消費者）。</li>
</ul>"""
    },
    {
        "id": "q52",
        "priority": 2,
        "ch": "基礎",
        "q": "【全書通用】邊際決策準則與「沉沒成本 (Sunk Cost)」？需求量變動 vs. 需求變動？",
        "source": "CH1 & CH4 [Core Principles & Supply-Demand Shifts]",
        "a": """<ul>
  <li><strong>邊際決策準則</strong>：當且僅當 <strong><code>MB ≥ MC</code></strong>（邊際利益 ≥ 邊際成本）時執行；已發生且無法收回的<strong>沉沒成本 (Sunk Cost) 一律忽略</strong>！</li>
  <li><strong>需求量變動 (Change in Quantity Demanded)</strong>：由商品<strong>自身價格</strong>變動引發 → <strong>在同一條需求曲線上「點移動」</strong>。</li>
  <li><strong>需求變動 (Change in Demand)</strong>：由非價格外生變數（所得、偏好、相關品價格、預期、買家數）引發 → <strong>整條需求曲線左右「平移」</strong>。</li>
</ul>"""
    },
    {
        "id": "q53",
        "priority": 2,
        "ch": "Ch13",
        "q": "【個案應用】Walmart 大型量販店 vs. 7-Eleven 小型超商 (CH13 P.67~73) 對應哪一組成本曲線觀念？",
        "source": "CH13.pdf P.67~73 [Case Study: Short-Run vs. Long-Run ATC]",
        "a": """對應「<strong>短期平均總成本 (SRATC) 與產量規模匹配</strong>」：
<ul>
  <li><strong>低產量／低客流量市場</strong>（社區巷口）：小規模店型（如 7-Eleven）的 <code>SRATC</code> <strong>低於</strong>大型量販店（因為大店固定成本攤不下來）。</li>
  <li><strong>高產量／高客流量市場</strong>（郊區大型商圈）：大規模量販店（如 Walmart）享有<strong>規模經濟</strong>，<code>SRATC</code> 顯著低於小超商。</li>
</ul>"""
    },
    {
        "id": "q54",
        "priority": 2,
        "ch": "Ch21",
        "q": "【個案應用】音樂串流月費制（吃到飽）為何能比單曲計費創造更大的消費者剩餘 (CS)？",
        "source": "CH21.pdf P.65~69 [Streaming Music & Consumer Surplus]",
        "a": """<ul>
  <li>在單曲計費（如每首 $1）下，消費者只聽到邊際願付價值 ≥ $1 的歌，且存在價格抑制造成的損失。</li>
  <li>在<strong>固定月費吃到飽制</strong>下，多聽一首歌的<strong>邊際價格為 $0</strong>，消費者會一路聽到需求線與橫軸交點（<code>MB = 0</code>），其<strong>消費者剩餘 ＝ 零價位下需求曲線完整三角面積 − 固定月費</strong>，顯著高於單曲計費！</li>
</ul>"""
    },

    # ============================================================
    # 第三優先：易錯對比、是非細節、進階案例與補漏考點 (P3: 18 題)
    # ============================================================
    {
        "id": "q55",
        "priority": 3,
        "ch": "Ch10",
        "q": "什麼是「氣候變遷與碳排」的外部性類型？為何開發中國家與已開發國家對環保願意投入的比例不同？",
        "source": "CH10.pdf P.45~46 [Climate Change & Environmental Quality]",
        "a": """<ul>
  <li>溫室氣體碳排屬於<strong>全球性負外部性</strong>（排放國享受經濟產出，全球各國共同承受極端氣候成本，跨國協調成本極高）。</li>
  <li><strong>潔淨環境是正常財 (Normal Good)</strong>：隨著所得提高，人們對環境品質的需求增加，故富裕國家通常願意比貧窮國家制定更嚴格的環保標準。</li>
</ul>"""
    },
    {
        "id": "q56",
        "priority": 3,
        "ch": "Ch10",
        "q": "政府對付外部性四大工具總整理：Command-and-Control、庇古稅/補貼、可交易許可證、私人協商？",
        "source": "CH10.pdf P.27~56 [Public Policies & Private Solutions]",
        "a": """<ol>
  <li><strong>命令與管制 (Command-and-Control)</strong>：直接規定上限或指定技術（成本效率差、缺乏創新誘因）。</li>
  <li><strong>市場基礎工具 — 庇古稅／補貼</strong>：固定價格 <code>t</code>，由廠商決定減排量（技術進步時量降）。</li>
  <li><strong>市場基礎工具 — 可交易污染許可證</strong>：固定總排放量 <code>Q</code>，由市場交易決定價格（技術進步時價跌）。</li>
  <li><strong>私人解決方案</strong>：道德規範、慈善機構、相關產業合併內部化、簽訂契約與<strong>寇斯協商</strong>。</li>
</ol>"""
    },
    {
        "id": "q57",
        "priority": 3,
        "ch": "Ch11",
        "q": "「公立學校／收費公立醫院／收費塞車高速公路」是否為經濟學上的「公共財」？",
        "source": "CH11.pdf P.8, P.11 [Common Misconception: Gov't vs. Public Good]",
        "a": """<strong>皆不是！</strong><br>
經濟學定義公共財嚴格看<strong>「非排他性 ＋ 非敵對性」</strong>，與是否由政府出資經營無關：
<ul>
  <li>尖峰塞車且收費的高速公路 → 可收費排他、塞車敵對 → <strong>私有財</strong>！</li>
  <li>有入學/收費門檻且名額會擠滿的公立學校 → <strong>私有財</strong>（或俱樂部財若不擁擠）。</li>
</ul>"""
    },
    {
        "id": "q58",
        "priority": 3,
        "ch": "Ch11",
        "q": "講義舉例的現代共有資源中，為何「公海漁業 (Ocean Fish)」比國內牧場更難管制？",
        "source": "CH11.pdf P.35~37 [Some Important Common Resources]",
        "a": """因為公海屬於<strong>跨國域無主水域</strong>，缺乏單一主權政府的執法管轄權，需要多個國家同時簽署並遵守國際條約，各國皆有搭便車偷捕的動機，因此執法與產權界定成本極高。"""
    },
    {
        "id": "q59",
        "priority": 3,
        "ch": "Ch12",
        "q": "所得稅稅率表中的「邊際稅率」與「政府總稅收」之間有何拉弗曲線概念關聯？稅改常難兩全的核心拉扯為何？",
        "source": "CH12.pdf P.12~45 [Efficiency-Equity Tradeoff]",
        "a": """<ul>
  <li>所有稅制設計的核心皆面臨<strong>「效率 (Efficiency)」與「公平 (Equity)」的根本權衡 (Tradeoff)</strong>：定額稅最有效率卻極度不公；高累進所得稅較符合垂直公平，卻因高 MTR 產生嚴重 DWL 與避稅行政負擔。</li>
  <li><strong>拉弗曲線 (Laffer Curve)</strong>：邊際稅率過高時，工作與投資誘因大幅萎縮導致稅基崩塌，進一步加稅反而可能讓政府總稅收下降。</li>
</ul>"""
    },
    {
        "id": "q60",
        "priority": 3,
        "ch": "Ch12",
        "q": "「能力付費原則」下的水平公平在實務上常引發哪 3 項具體爭議？",
        "source": "CH12.pdf P.34 [Horizontal Equity Challenges]",
        "a": """判斷兩個名目所得相同的家庭是否「負擔能力真相同」時常爭議不斷，例如：
<ol>
  <li><strong>重大醫療支出差異</strong>（一戶健康、一戶需付高額醫藥費）。</li>
  <li><strong>扶養人數與育兒成本差異</strong>。</li>
  <li><strong>婚姻狀態差異</strong>（雙薪 vs. 單薪的婚姻稅難題）。</li>
</ol>"""
    },
    {
        "id": "q61",
        "priority": 3,
        "ch": "Ch13",
        "q": "短期 vs. 長期「邊際產量遞減」與「規模不經濟」的本質差異？為何不可混為一談？",
        "source": "CH13.pdf P.19, P.61~65 [Diminishing MP vs. Diseconomies of Scale]",
        "a": """<ul>
  <li><strong>邊際產量遞減 (Diminishing MP)</strong>：<strong>短期現象</strong>——廠房與機器<strong>固定不變</strong>，不斷塞入更多工人造成擁擠與邊際產出下滑。</li>
  <li><strong>規模不經濟 (Diseconomies of Scale)</strong>：<strong>長期現象</strong>——連廠房、機器、人員<strong>全部等比例擴張</strong>後，組織過於龐大導致管理協調失靈、<code>LRATC</code> 上揚。</li>
</ul>"""
    },
    {
        "id": "q62",
        "priority": 3,
        "ch": "Ch13",
        "q": "典型的長期 U 型平均總成本曲線 (LRATC) 左、中、右三段各對應什麼規模報酬？",
        "source": "CH13.pdf P.60~65 [Long-Run ATC Shape]",
        "a": """<ul>
  <li><strong>左段（低產量，向下傾斜）</strong>：<strong>規模經濟</strong>（專業化分工帶來成本優勢）。</li>
  <li><strong>中段（中產量，平坦底部）</strong>：<strong>固定規模報酬</strong>（最小有效率規模範圍）。</li>
  <li><strong>右段（高產量，向上傾斜）</strong>：<strong>規模不經濟</strong>（管理協調瓶頸拉高成本）。</li>
</ul>"""
    },
    {
        "id": "q63",
        "priority": 3,
        "ch": "Ch19",
        "q": "工會 (Unions) 在提升會員工資時對「非工會產業勞工」與「整體經濟」會造成什麼間接外溢效果？",
        "source": "CH19.pdf & CH28.pdf [Effects of Unions]",
        "a": """<ul>
  <li>工會透過集體協商將產業工資推高至市場出清點以上 → 工會產業的勞動需求量 <code>L_D</code> 下降。</li>
  <li>被排擠出工會產業的失業者將流向<strong>非工會產業</strong>尋職 → 使非工會產業的勞動供給線右移 → <strong>壓低非工會勞工的工資！</strong>（並擴大總體結構性失業）。</li>
</ul>"""
    },
    {
        "id": "q64",
        "priority": 3,
        "ch": "Ch19",
        "q": "教育學歷在「信號理論」成立時，為何名校文憑仍然具有高額薪資溢價？",
        "source": "CH19.pdf P.21~22 [Signaling Equilibrium]",
        "a": """因為對天生高能力者而言，修讀高難度學位所付出的時間與痛苦成本<strong>遠低於</strong>低能力者；因此只有高能力者覺得「花學費買文憑信號是划算的」。雇主雖不認為課堂提升了能力，但仍將學歷當成可靠的篩選指標而支付高薪。"""
    },
    {
        "id": "q65",
        "priority": 3,
        "ch": "Ch20",
        "q": "所得分配衡量的「五等分位法 (Quintiles)」是什麼？貧窮率 (Poverty Rate) 的定義？",
        "source": "CH20.pdf P.4~10 [Income Distribution & Poverty Rate]",
        "a": """<ul>
  <li><strong>五等分位法 (Quintiles)</strong>：將全體家戶依所得由低到高排序後均分為 5 等份（每份 20% 人口），追蹤最高 20% 與最低 20% 各占總所得的百分比變化。</li>
  <li><strong>貧窮率 (Poverty Rate)</strong>：家戶總所得<strong>低於官方貧窮線 (Poverty Line)</strong> 的人口百分比。</li>
</ul>"""
    },
    {
        "id": "q66",
        "priority": 3,
        "ch": "Ch20",
        "q": "扶貧政策中的「最低工資法」與「負所得稅 / EITC」相比，對低技能青少年失業的副作用為何？",
        "source": "CH20.pdf P.29~34 [Antipoverty Policies]",
        "a": """<ul>
  <li><strong>最低工資法</strong>強制推高工資下限，對勞動需求較富彈性的<strong>低技能與青少年</strong>會減少雇用量、引發結構性失業（且部分獲益者反而是中產家庭打工子女）。</li>
  <li><strong>EITC 與負所得稅</strong>由政府直接補貼低薪勞工而不強制拉高雇主用人成本，因此<strong>不會抑制就業需求</strong>。</li>
</ul>"""
    },
    {
        "id": "q67",
        "priority": 3,
        "ch": "Ch21",
        "q": "「所有劣等財都是季芬財」對嗎？請寫出 Cup O' Soup 泡麵漲價的反向邏輯！",
        "source": "CH21.pdf P.48~49 [Cup O' Soup Giffen Good Case]",
        "a": """<strong>錯！</strong>正確邏輯方向是：<strong>所有季芬財必為劣等財，但只有當 <code>|IE| &gt; |SE|</code> 時劣等財才會成為季芬財</strong>。<br>
<em>講義泡麵案例 (P.48~49)</em>：泡麵是窮學生高度仰賴的劣等財；當泡麵漲價使學生實質變窮，他被迫砍掉昂貴的食堂餐數，反而把更多預算拿去買漲價的泡麵果腹 → <strong>價格上升、購買量反增</strong>！"""
    },
    {
        "id": "q68",
        "priority": 3,
        "ch": "Ch21",
        "q": "跨期消費預算線中，若原本消費者是「借款者 (Borrower)」而非儲蓄者，利率上升的淨效果？",
        "source": "CH21.pdf P.58~64 [Interest Rates & Borrowing]",
        "a": """對借款者而言，利率上升使年輕消費變貴（SE 減少當期消費、減少借款），同時利息負擔加重使實質所得下滑（IE 也減少當期消費）→ <strong>年輕消費與借款金額必然雙雙下降</strong>！"""
    },
    {
        "id": "q69",
        "priority": 3,
        "ch": "Ch22",
        "q": "歐巴馬健保 (ACA / Obamacare) 為何在「禁止拒保既往症」的同時，必須強制所有人納保 (Individual Mandate)？",
        "source": "CH22.pdf P.19~20 [Adverse Selection & Health Insurance]",
        "a": """如果保險公司被禁止拒保既往症，且不能依健康狀況差別定價，健康民眾會選擇平時不買保險、等生病了再投保，導致保險池充斥高風險病患、保費飆漲崩潰（<strong>極端逆向選擇</strong>）。因此須配合<strong>強制納保</strong>把健康人群留在風險池裡分攤成本。"""
    },
    {
        "id": "q70",
        "priority": 3,
        "ch": "Ch22",
        "q": "半程馬拉松跑者通常「練得比計畫少，且跑得比預期慢」，對應哪兩種行為經濟學偏誤？",
        "source": "CH22.pdf P.42, P.46 [Overconfidence & Time Inconsistency]",
        "a": """<ol>
  <li><strong>練得比計畫少</strong> → <strong>跨期不一致 (Time Inconsistency)</strong>（貪圖眼前舒適而拖延辛苦訓練）。</li>
  <li><strong>跑得比預期慢</strong> → <strong>過度自信 (Overconfidence)</strong>（高估自身完賽速度與準備程度）。</li>
</ol>"""
    },
    {
        "id": "q71",
        "priority": 3,
        "ch": "Ch28",
        "q": "什麼是「產業部門移轉 (Sectoral Shifts)」？為什麼政府就業輔導中心或再訓練計畫能降低哪一種失業？",
        "source": "CH28.pdf P.35~39 [Job Search & Public Policy]",
        "a": """<ul>
  <li><strong>部門移轉 (Sectoral Shifts)</strong>：消費者偏好或科技變動使不同產業與地區之間的勞動需求改變（如傳統製造萎縮、AI 軟體擴張），勞工跨產業重新尋職必然產生<strong>摩擦性失業</strong>。</li>
  <li><strong>政府就業資訊平台與職訓計畫</strong>能加快媒合資訊流通、加速技能轉換，主要目的在於<strong>縮短摩擦性失業</strong>。</li>
</ul>"""
    },
    {
        "id": "q72",
        "priority": 3,
        "ch": "基礎",
        "q": "【全書通用】國際貿易下：若世界價格 P_W 高於國內均衡價格 P_d，該國成為出口國還是進口國？誰贏誰輸？",
        "source": "CH9 [International Trade] — 全書通用福利分析概念",
        "a": """<ul>
  <li><strong><code>P_W &gt; P_d</code> → 成為出口國 (Exporter)</strong>：國內價格上升至 <code>P_W</code> → <strong>生產者贏 (PS ↑)、消費者輸 (CS ↓)</strong>，但 <code>PS</code> 增幅 ＞ <code>CS</code> 減幅，<strong>國家總福利淨增加</strong>！</li>
  <li><strong><code>P_W &lt; P_d</code> → 成為進口國 (Importer)</strong>：國內價格下降至 <code>P_W</code> → <strong>消費者贏 (CS ↑)、生產者輸 (PS ↓)</strong>，國家總福利淨增加（若課關稅則產生無謂損失 DWL）。</li>
</ul>"""
    }
]

print(f"Total ECON final exam items: {len(items)}")

chapters_order = ["Ch10", "Ch11", "Ch12", "Ch13", "Ch19", "Ch20", "Ch21", "Ch22", "Ch28", "基礎"]
ch_counts = {c: 0 for c in chapters_order}
p_counts = {1: 0, 2: 0, 3: 0}
for it in items:
    ch_counts[it["ch"]] = ch_counts.get(it["ch"], 0) + 1
    p_counts[it["priority"]] += 1

print("Chapter counts:", ch_counts)
print("Priority counts:", p_counts)

# Build filter buttons dynamically
filter_buttons_html = f'<button class="btn btn-ch active" data-ch="all" onclick="filterChapter(\'all\')">全部 (<span id="countAll">{len(items)}</span>)</button>\n'
for c in chapters_order:
    cnt = ch_counts.get(c, 0)
    if cnt > 0:
        filter_buttons_html += f'        <button class="btn btn-ch" data-ch="{c}" onclick="filterChapter(\'{c}\')">{c} ({cnt})</button>\n'

html_template = """<!DOCTYPE html>
<html lang="zh-TW">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>ECON 期末背誦表 · 經濟學期末核心考點速記卡 (Ch10~13, Ch19~22, Ch28)</title>
  <style>
    :root {
      --bg: #f8fafc;
      --card-bg: #ffffff;
      --border: #e2e8f0;
      --border-hover: #cbd5e1;
      --text: #0f172a;
      --text-muted: #64748b;
      --primary: #d96570;
      --primary-hover: #be4d58;
      --primary-light: #fff1f2;
      --success: #10b981;
      --success-light: #ecfdf5;
    }

    * { box-sizing: border-box; margin: 0; padding: 0; }

    body {
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, "PingFang TC", "Microsoft JhengHei", sans-serif;
      background: var(--bg);
      color: var(--text);
      line-height: 1.55;
      padding: 32px 16px 80px 16px;
    }

    .container { max-width: 1000px; margin: 0 auto; }

    .breadcrumbs {
      font-size: 13px;
      font-weight: 700;
      color: var(--primary);
      text-transform: uppercase;
      letter-spacing: 0.5px;
      margin-bottom: 8px;
    }

    .title {
      font-size: 32px;
      font-weight: 800;
      color: #0f172a;
      letter-spacing: -0.5px;
      margin-bottom: 12px;
    }

    .exam-banner {
      display: flex;
      flex-wrap: wrap;
      gap: 8px 16px;
      align-items: center;
      font-size: 13px;
      font-weight: 600;
      color: #9a3412;
      background: #fff7ed;
      border: 1px solid #fed7aa;
      border-left: 4px solid #ea580c;
      padding: 10px 16px;
      border-radius: 8px;
      margin-bottom: 14px;
    }

    .description {
      font-size: 14.5px;
      color: #475569;
      line-height: 1.6;
      background: #ffffff;
      border: 1px solid var(--border);
      border-left: 4px solid var(--primary);
      padding: 14px 18px;
      border-radius: 8px;
      margin-bottom: 24px;
    }

    .toolbar-wrapper {
      position: sticky;
      top: 12px;
      z-index: 50;
      background: rgba(248, 250, 252, 0.96);
      backdrop-filter: blur(8px);
      padding: 12px 0 14px 0;
      border-bottom: 1px solid rgba(226, 232, 240, 0.85);
      margin-bottom: 24px;
    }

    .controls-row {
      display: flex;
      flex-wrap: wrap;
      gap: 7px;
      align-items: center;
      margin-bottom: 10px;
    }

    .btn {
      display: inline-flex;
      align-items: center;
      gap: 5px;
      padding: 6px 12px;
      font-size: 12.5px;
      font-weight: 500;
      border-radius: 20px;
      border: 1px solid var(--border);
      background: #ffffff;
      color: #334155;
      cursor: pointer;
      transition: all 0.15s ease;
      user-select: none;
    }

    .btn:hover { background: #f1f5f9; border-color: var(--border-hover); }
    .btn.active { background: var(--primary); color: #ffffff; border-color: var(--primary); font-weight: 600; }

    .btn-ch.active[data-ch="Ch10"] { background: #ea580c; border-color: #ea580c; }
    .btn-ch.active[data-ch="Ch11"] { background: #0284c7; border-color: #0284c7; }
    .btn-ch.active[data-ch="Ch12"] { background: #7c3aed; border-color: #7c3aed; }
    .btn-ch.active[data-ch="Ch13"] { background: #059669; border-color: #059669; }
    .btn-ch.active[data-ch="Ch19"] { background: #db2777; border-color: #db2777; }
    .btn-ch.active[data-ch="Ch20"] { background: #ca8a04; border-color: #ca8a04; }
    .btn-ch.active[data-ch="Ch21"] { background: #2563eb; border-color: #2563eb; }
    .btn-ch.active[data-ch="Ch22"] { background: #4f46e5; border-color: #4f46e5; }
    .btn-ch.active[data-ch="Ch28"] { background: #0f766e; border-color: #0f766e; }
    .btn-ch.active[data-ch="基礎"] { background: #475569; border-color: #475569; }

    .search-box { flex: 1; min-width: 190px; position: relative; }
    .search-input {
      width: 100%;
      padding: 6px 14px 6px 32px;
      font-size: 13px;
      border-radius: 20px;
      border: 1px solid var(--border);
      background: #ffffff;
      outline: none;
    }
    .search-input:focus { border-color: var(--primary); box-shadow: 0 0 0 2px rgba(217, 101, 112, 0.18); }
    .search-icon { position: absolute; left: 11px; top: 50%; transform: translateY(-50%); color: #94a3b8; font-size: 12.5px; pointer-events: none; }

    .progress-container { display: flex; align-items: center; gap: 12px; font-size: 13px; font-weight: 500; color: #475569; }
    .progress-bar-bg { flex: 1; height: 8px; background: #e2e8f0; border-radius: 999px; overflow: hidden; }
    .progress-bar-fill { height: 100%; width: 0%; background: linear-gradient(90deg, #d96570, #10b981); border-radius: 999px; transition: width 0.3s cubic-bezier(0.4, 0, 0.2, 1); }

    .btn-reset { font-size: 12px; color: #64748b; background: none; border: none; cursor: pointer; text-decoration: underline; padding: 0 4px; }
    .btn-reset:hover { color: #dc2626; }

    .section-block { margin-bottom: 36px; }
    .section-header { display: flex; flex-wrap: wrap; align-items: baseline; gap: 10px; margin-bottom: 12px; padding-bottom: 6px; border-bottom: 2px solid #e2e8f0; }
    .section-title { font-size: 18px; font-weight: 700; color: #0f172a; }
    .section-desc { font-size: 13px; color: #64748b; }
    .section-badge-counter { font-size: 12px; font-weight: 600; padding: 2px 8px; border-radius: 12px; background: #e2e8f0; color: #475569; margin-left: auto; }

    .card-list { display: flex; flex-direction: column; gap: 8px; }
    .card { background: var(--card-bg); border: 1px solid var(--border); border-radius: 10px; padding: 12px 16px; transition: all 0.15s ease; }
    .card:hover { border-color: var(--border-hover); box-shadow: 0 2px 4px rgba(0,0,0,0.04); }
    .card.memorized { background: #f8fafc; border-color: #cbd5e1; opacity: 0.84; }
    .card.memorized .card-question { color: #64748b; }

    .card-top { display: flex; align-items: center; gap: 12px; cursor: pointer; }
    .q-num { font-size: 12px; font-weight: 700; color: #64748b; min-width: 32px; flex-shrink: 0; }

    .ch-badge { font-size: 11px; font-weight: 700; padding: 2px 8px; border-radius: 6px; flex-shrink: 0; letter-spacing: 0.3px; }
    .ch-badge.Ch10 { background: #ffedd5; color: #9a3412; }
    .ch-badge.Ch11 { background: #e0f2fe; color: #075985; }
    .ch-badge.Ch12 { background: #ede9fe; color: #5b21b6; }
    .ch-badge.Ch13 { background: #d1fae5; color: #065f46; }
    .ch-badge.Ch19 { background: #fce7f3; color: #9d174d; }
    .ch-badge.Ch20 { background: #fef9c3; color: #854d0e; }
    .ch-badge.Ch21 { background: #dbeafe; color: #1e40af; }
    .ch-badge.Ch22 { background: #e0e7ff; color: #3730a3; }
    .ch-badge.Ch28 { background: #ccfbf1; color: #115e59; }
    .ch-badge.基礎 { background: #f1f5f9; color: #334155; }

    .card-question { flex: 1; font-size: 14.5px; font-weight: 600; color: #1e293b; line-height: 1.45; user-select: text; }
    .card-actions { display: flex; align-items: center; gap: 10px; flex-shrink: 0; }

    .reveal-btn { font-size: 12px; font-weight: 500; color: var(--primary); background: var(--primary-light); border: 1px solid #fecdd3; padding: 4px 10px; border-radius: 6px; cursor: pointer; }
    .reveal-btn:hover { background: #ffe4e6; }

    .check-btn { width: 24px; height: 24px; border-radius: 50%; border: 2px solid #cbd5e1; background: #ffffff; cursor: pointer; display: flex; align-items: center; justify-content: center; padding: 0; color: transparent; transition: all 0.15s ease; }
    .check-btn:hover { border-color: #10b981; }
    .card.memorized .check-btn { background: #10b981; border-color: #10b981; color: #ffffff; }

    .card-answer { margin-top: 12px; padding-top: 12px; border-top: 1px dashed #e2e8f0; font-size: 13.5px; color: #334155; line-height: 1.65; display: none; }
    .card-answer.visible { display: block; animation: fadeIn 0.15s ease-out; }
    @keyframes fadeIn { from { opacity: 0; transform: translateY(-4px); } to { opacity: 1; transform: translateY(0); } }

    .card-answer ul, .card-answer ol { padding-left: 20px; margin: 6px 0; }
    .card-answer li { margin-bottom: 4px; }
    .card-answer code { font-family: Consolas, Monaco, "Courier New", monospace; font-size: 12.5px; background: #f1f5f9; color: #0f172a; padding: 1px 5px; border-radius: 4px; border: 1px solid #e2e8f0; }

    .source-tag { display: flex; align-items: flex-start; gap: 8px; background: #f8fafc; border-left: 3px solid var(--primary); border-radius: 4px; padding: 7px 12px; margin-bottom: 12px; font-size: 12px; color: #334155; }
    .source-tag .source-label { font-weight: 700; color: #1e293b; flex-shrink: 0; }

    @media print {
      body { padding: 0; background: #ffffff; }
      .toolbar-wrapper, .check-btn, .reveal-btn { display: none !important; }
      .card-answer { display: block !important; }
      .card { break-inside: avoid; border: 1px solid #ccc; box-shadow: none; margin-bottom: 10px; }
    }
  </style>
</head>
<body>
  <div class="container">
    <div class="breadcrumbs">經濟學原理 (Economics) · 115-1 期末考 · CH10~13 · CH19~22 · CH28</div>
    <h1 class="title">ECON 期末背誦表</h1>
    <div class="exam-banner">
      <span>🗓️ 考試時間：2026-12-21 (一) 09:00～11:50</span>
      <span>📍 教室：志希館 I-204 / 管二館 I1-105</span>
      <span>📚 範圍：Ch10~13, Ch19~22, Ch28 (+ 全書通用概念)</span>
      <span>⚠️ 必帶學生證及書寫工具；其餘物品放講台、手機靜音</span>
    </div>
    <div class="description">
      只收錄「<strong>考卷上最常考與作業最易踩坑</strong>」的核心內容：福利與稅制計算陷阱、成本曲線位移、消費者 SE/IE 分解、資訊不對稱與投票理論、勞動統計與失業辨析，以及 4 題全書通用基礎速補。<strong>第一優先（27 題）未背熟前請勿往下跳</strong>。<br>
      開啟「<strong>遮住答案</strong>」後先默背再展開對照；背熟按右側圓圈打勾（進度自動儲存於本機）。
    </div>

    <div class="toolbar-wrapper">
      <div class="controls-row">
        <button class="btn active" id="btnToggleHide" onclick="toggleHideAll()">遮住答案</button>
        <button class="btn" id="btnToggleHideMemorized" onclick="toggleHideMemorized()">隱藏已背熟</button>
        <div class="search-box">
          <span class="search-icon">🔍</span>
          <input type="text" class="search-input" id="searchInput" placeholder="搜尋公式、名詞、個案或題號..." oninput="filterSearch()">
        </div>
      </div>
      <div class="controls-row">
        __FILTER_BUTTONS__
      </div>
      <div class="progress-container">
        <span id="progressText">0 / __TOTAL__ 背熟 (0%)</span>
        <div class="progress-bar-bg">
          <div class="progress-bar-fill" id="progressBar"></div>
        </div>
        <button class="btn-reset" onclick="resetChecks()">清除打勾</button>
      </div>
    </div>

    <div class="section-block" id="secP1">
      <div class="section-header">
        <h2 class="section-title">🔥 第一優先：高頻計算、必考模型與作業高危陷阱</h2>
        <span class="section-desc">配分最高、必考計算題與 6 份期末作業反覆出現的扣分陷阱</span>
        <span class="section-badge-counter" id="badgeP1">0 / __P1__</span>
      </div>
      <div class="card-list" id="listP1"></div>
    </div>

    <div class="section-block" id="secP2">
      <div class="section-header">
        <h2 class="section-title">⭐ 第二優先：必背定義、原則分類與核心個案（含全書基礎）</h2>
        <span class="section-desc">選擇／簡答高頻定義、三大政策工具與通用基礎公式</span>
        <span class="section-badge-counter" id="badgeP2">0 / __P2__</span>
      </div>
      <div class="card-list" id="listP2"></div>
    </div>

    <div class="section-block" id="secP3">
      <div class="section-header">
        <h2 class="section-title">💡 第三優先：是非易錯辨析、進階對比與個案延伸</h2>
        <span class="section-desc">講義邊角考點、觀念釐清與反直覺選項排除</span>
        <span class="section-badge-counter" id="badgeP3">0 / __P3__</span>
      </div>
      <div class="card-list" id="listP3"></div>
    </div>
  </div>

  <script>
    const items = __DATA_JSON__;

    let checkedState = {};
    let hideAllAnswers = true;
    let hideMemorized = false;
    let currentChapter = 'all';
    let searchQuery = '';

    function loadStorage() {
      try {
        const saved = localStorage.getItem('econ_final_recitation_checks_v1');
        if (saved) checkedState = JSON.parse(saved);
      } catch (e) { checkedState = {}; }
    }

    function saveStorage() {
      try {
        localStorage.setItem('econ_final_recitation_checks_v1', JSON.stringify(checkedState));
      } catch (e) {}
    }

    function renderCards() {
      const p1List = document.getElementById('listP1');
      const p2List = document.getElementById('listP2');
      const p3List = document.getElementById('listP3');
      p1List.innerHTML = '';
      p2List.innerHTML = '';
      p3List.innerHTML = '';

      items.forEach((item, idx) => {
        const isChecked = !!checkedState[item.id];
        const card = document.createElement('div');
        card.className = `card ${isChecked ? 'memorized' : ''}`;
        card.id = `card-${item.id}`;
        card.dataset.id = item.id;
        card.dataset.ch = item.ch;
        card.dataset.priority = item.priority;

        card.innerHTML = `
          <div class="card-top" onclick="toggleAnswer('${item.id}')">
            <span class="q-num">Q${idx + 1}</span>
            <span class="ch-badge ${item.ch}">${item.ch}</span>
            <span class="card-question">${item.q}</span>
            <div class="card-actions">
              <button class="reveal-btn" id="rev-${item.id}">${hideAllAnswers ? '點一下看答案' : '收合答案'}</button>
              <button class="check-btn" onclick="event.stopPropagation(); toggleCheck('${item.id}')" title="標記為背熟">
                <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">
                  <polyline points="20 6 9 17 4 12"></polyline>
                </svg>
              </button>
            </div>
          </div>
          <div class="card-answer ${hideAllAnswers ? '' : 'visible'}" id="ans-${item.id}">
            <div class="source-tag">
              <span class="source-icon">📍</span>
              <span class="source-label">講義出處：</span>
              <span class="source-text">${item.source}</span>
            </div>
            <div class="answer-content">${item.a}</div>
          </div>
        `;

        if (item.priority === 1) p1List.appendChild(card);
        else if (item.priority === 2) p2List.appendChild(card);
        else p3List.appendChild(card);
      });

      applyFilters();
      updateProgress();
    }

    function toggleAnswer(id) {
      const ans = document.getElementById(`ans-${id}`);
      const btn = document.getElementById(`rev-${id}`);
      if (ans.classList.contains('visible')) {
        ans.classList.remove('visible');
        btn.textContent = '點一下看答案';
      } else {
        ans.classList.add('visible');
        btn.textContent = '收合答案';
      }
    }

    function toggleCheck(id) {
      checkedState[id] = !checkedState[id];
      saveStorage();
      const card = document.getElementById(`card-${id}`);
      if (checkedState[id]) card.classList.add('memorized');
      else card.classList.remove('memorized');
      applyFilters();
      updateProgress();
    }

    function toggleHideAll() {
      hideAllAnswers = !hideAllAnswers;
      const btn = document.getElementById('btnToggleHide');
      if (hideAllAnswers) {
        btn.classList.add('active');
        btn.textContent = '遮住答案';
        document.querySelectorAll('.card-answer').forEach(el => el.classList.remove('visible'));
        document.querySelectorAll('.reveal-btn').forEach(b => b.textContent = '點一下看答案');
      } else {
        btn.classList.remove('active');
        btn.textContent = '顯示全部答案';
        document.querySelectorAll('.card-answer').forEach(el => el.classList.add('visible'));
        document.querySelectorAll('.reveal-btn').forEach(b => b.textContent = '收合答案');
      }
    }

    function toggleHideMemorized() {
      hideMemorized = !hideMemorized;
      const btn = document.getElementById('btnToggleHideMemorized');
      if (hideMemorized) {
        btn.classList.add('active');
        btn.textContent = '顯示已背熟';
      } else {
        btn.classList.remove('active');
        btn.textContent = '隱藏已背熟';
      }
      applyFilters();
    }

    function filterChapter(ch) {
      currentChapter = ch;
      document.querySelectorAll('.btn-ch').forEach(b => {
        if (b.dataset.ch === ch) b.classList.add('active');
        else b.classList.remove('active');
      });
      applyFilters();
    }

    function filterSearch() {
      searchQuery = document.getElementById('searchInput').value.trim().toLowerCase();
      applyFilters();
    }

    function applyFilters() {
      let v1 = 0, v2 = 0, v3 = 0;
      items.forEach(item => {
        const card = document.getElementById(`card-${item.id}`);
        const isMem = !!checkedState[item.id];
        const matchCh = (currentChapter === 'all' || item.ch === currentChapter);
        const matchMem = (!hideMemorized || !isMem);
        let matchSearch = true;
        if (searchQuery) {
          const rawText = (item.q + ' ' + item.a + ' ' + item.ch + ' ' + (item.source || '')).toLowerCase();
          matchSearch = rawText.includes(searchQuery);
        }
        const vis = matchCh && matchMem && matchSearch;
        card.style.display = vis ? 'block' : 'none';
        if (vis) {
          if (item.priority === 1) v1++;
          else if (item.priority === 2) v2++;
          else v3++;
        }
      });
      document.getElementById('secP1').style.display = v1 > 0 ? 'block' : 'none';
      document.getElementById('secP2').style.display = v2 > 0 ? 'block' : 'none';
      document.getElementById('secP3').style.display = v3 > 0 ? 'block' : 'none';
    }

    function updateProgress() {
      const total = items.length;
      let mem = 0, m1 = 0, t1 = 0, m2 = 0, t2 = 0, m3 = 0, t3 = 0;
      items.forEach(item => {
        const isMem = !!checkedState[item.id];
        if (isMem) mem++;
        if (item.priority === 1) { t1++; if (isMem) m1++; }
        else if (item.priority === 2) { t2++; if (isMem) m2++; }
        else { t3++; if (isMem) m3++; }
      });
      const pct = Math.round((mem / total) * 100);
      document.getElementById('progressText').textContent = `${mem} / ${total} 背熟 (${pct}%)`;
      document.getElementById('progressBar').style.width = `${pct}%`;
      document.getElementById('badgeP1').textContent = `${m1} / ${t1}`;
      document.getElementById('badgeP2').textContent = `${m2} / ${t2}`;
      document.getElementById('badgeP3').textContent = `${m3} / ${t3}`;
    }

    let resetPending = false;
    let resetTimer = null;

    function resetChecks() {
      const btn = document.querySelector('.btn-reset');
      if (!resetPending) {
        resetPending = true;
        if (btn) {
          btn.textContent = '再點一次確認清除';
          btn.style.color = '#dc2626';
          btn.style.fontWeight = '700';
        }
        clearTimeout(resetTimer);
        resetTimer = setTimeout(() => {
          resetPending = false;
          if (btn) {
            btn.textContent = '清除打勾';
            btn.style.color = '';
            btn.style.fontWeight = '';
          }
        }, 3000);
        return;
      }
      clearTimeout(resetTimer);
      resetPending = false;
      if (btn) {
        btn.textContent = '清除打勾';
        btn.style.color = '';
        btn.style.fontWeight = '';
      }
      checkedState = {};
      saveStorage();
      document.querySelectorAll('.card').forEach(c => c.classList.remove('memorized'));
      applyFilters();
      updateProgress();
    }

    loadStorage();
    renderCards();
  </script>
</body>
</html>
"""

html_final = (
    html_template
    .replace("__DATA_JSON__", json.dumps(items, ensure_ascii=False))
    .replace("__FILTER_BUTTONS__", filter_buttons_html.strip())
    .replace("__TOTAL__", str(len(items)))
    .replace("__P1__", str(p_counts[1]))
    .replace("__P2__", str(p_counts[2]))
    .replace("__P3__", str(p_counts[3]))
)

out_dir = "c:/Users/Cupid/Downloads/Study-space/Study_Materials/經濟學"
html_path = os.path.join(out_dir, "ECON_期末背誦表.html")
with open(html_path, "w", encoding="utf-8") as f:
    f.write(html_final)
print(f"Generated: {html_path}")

def clean_html_to_markdown(html_str):
    s = html_str
    code_blocks = []
    def _save_code(m):
        code = m.group(1).replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&").replace("&nbsp;", " ")
        code_blocks.append(f"\n```text\n{code}\n```\n")
        return f"__CODE_BLOCK_{len(code_blocks)-1}__"
    s = re.sub(r'<pre><code>(.*?)</code></pre>', _save_code, s, flags=re.S)
    s = re.sub(r'<pre>(.*?)</pre>', _save_code, s, flags=re.S)
    s = re.sub(r'<div[^>]*>\s*(.*?)\s*</div>', r'\n> **\1**\n', s, flags=re.S)
    s = s.replace("<strong>", "**").replace("</strong>", "**")
    s = s.replace("<em>", "*").replace("</em>", "*")
    s = s.replace("<code>", "`").replace("</code>", "`")
    s = s.replace("<br><br>", "\n\n").replace("<br>", "\n")
    s = s.replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&").replace("&nbsp;", " ")
    tokens = re.split(r'(</?(?:ul|ol|li)>)', s)
    out = []
    depth = 0
    for tok in tokens:
        low = tok.lower()
        if low in ("<ul>", "<ol>"):
            depth += 1
            out.append("\n")
        elif low in ("</ul>", "</ol>"):
            depth = max(0, depth - 1)
            out.append("\n")
        elif low == "<li>":
            indent = "  " * max(0, depth - 1)
            out.append(f"\n{indent}- ")
        elif low == "</li>":
            continue
        else:
            cleaned_tok = re.sub(r'\n[ \t]+', '\n', tok)
            if out and out[-1].endswith("- "):
                cleaned_tok = cleaned_tok.lstrip(" \t\n")
            out.append(cleaned_tok)
    result = "".join(out)
    for idx_cb, cb in enumerate(code_blocks):
        result = result.replace(f"__CODE_BLOCK_{idx_cb}__", cb)
    lines = [line.rstrip() for line in result.split("\n")]
    return re.sub(r'\n{3,}', '\n\n', "\n".join(lines)).strip()

p1_end = p_counts[1]
p2_start = p1_end + 1
p2_end = p1_end + p_counts[2]
p3_start = p2_end + 1
p3_end = len(items)

md_lines = [
    "# ECON 期末背誦表 (Economics Final Exam Active Recall Sheet)",
    "",
    "> 📚 **課程名稱**：經濟學原理 (Economics) — 張李治華 教授 (NCU, Mankiw 原著)  ",
    "> 🗓️ **考試時間**：**2026-12-21 (一) 09:00～11:50**（志希館 I-204 / 管理二館 I1-105；**必帶學生證與書寫工具**）  ",
    f"> 🎯 **期末考範圍**：**Ch10~13、Ch19~22、Ch28**（含全書通用概念速補，共 **{len(items)} 題**）  ",
    "> 💡 **互動模式**：建議於 Task Commander 或瀏覽器開啟互動網頁：[ECON_期末背誦表.html](./ECON_期末背誦表.html)  ",
    "",
    "---",
    "",
    "## 📌 使用方法與考前衝刺策略",
    "",
    "1. **核心原則**：只收錄「考場必考模型、計算陷阱、講義紅框個案與作業錯題盲區」。",
    f"2. **優先級刷題法**：**第一優先 (P1) {p_counts[1]} 題**為最高頻計算與作業高危陷阱，未背熟前勿跳題。",
    "3. **主動回想 (Active Recall)**：所有答案預設摺疊於 `<details>` 中，務必先在腦中或紙上默寫再展開核對。",
    "4. **考場提醒**：除學生證及書寫工具外，其餘物品請放置講台，手機轉靜音且不得使用。",
    "",
    "---",
    "",
    "## 📑 目錄導覽 (Table of Contents)",
    "",
    "### ⚡ 快速跳轉分區",
    "",
    f"- [🔥 第一優先：高頻計算、必考模型與作業高危陷阱 (Q1 ~ Q{p1_end})](#第一優先高頻計算必考模型與作業高危陷阱)",
    f"- [⭐ 第二優先：必背定義、原則分類與核心個案 (Q{p2_start} ~ Q{p2_end})](#第二優先必背定義原則分類與核心個案含全書基礎)",
    f"- [💡 第三優先：是非易錯辨析、進階對比與個案延伸 (Q{p3_start} ~ Q{p3_end})](#第三優先是非易錯辨析進階對比與個案延伸)",
    "",
    f"### 📋 全 {len(items)} 題總覽索引表",
    "",
    "| 題號 | 優先級 | 章節 | 核心問題 / 考點摘要 | 講義 / 作業出處 |",
    "|:---:|:---:|:---:|:---|:---|"
]

for idx, it in enumerate(items, 1):
    q_brief = it["q"].replace("|", "/")
    if len(q_brief) > 44:
        q_brief = q_brief[:42] + "..."
    src_brief = it["source"].split("[")[0].strip() if "[" in it["source"] else it["source"]
    md_lines.append(f"| [Q{idx}](#{it['id']}) | P{it['priority']} | {it['ch']} | {q_brief} | {src_brief} |")

md_lines.extend(["", "---", ""])

priorities = [
    (1, "第一優先：高頻計算、必考模型與作業高危陷阱", "配分最高、必考計算題與 6 份期末作業反覆出現的扣分陷阱"),
    (2, "第二優先：必背定義、原則分類與核心個案（含全書基礎）", "選擇／簡答高頻定義、三大政策工具與通用基礎公式"),
    (3, "第三優先：是非易錯辨析、進階對比與個案延伸", "講義邊角考點、觀念釐清與反直覺選項排除"),
]

for p_num, p_title, p_desc in priorities:
    md_lines.append(f"## {p_title}")
    md_lines.append(f"> {p_desc}\n")
    for it in [x for x in items if x["priority"] == p_num]:
        idx = items.index(it) + 1
        md_lines.append(f'<a id="{it["id"]}"></a>')
        md_lines.append(f"### Q{idx}. [{it['ch']}] {it['q']}")
        md_lines.append(f"> 📍 **講義出處**：{it['source']}\n")
        md_lines.append("<details>")
        md_lines.append("<summary>👉 點擊展開答案與詳細解析</summary>\n")
        md_lines.append(clean_html_to_markdown(it["a"]))
        md_lines.append("\n</details>\n")
        md_lines.append("[🔝 回到目錄](#-目錄導覽-table-of-contents)\n")
        md_lines.append("---\n")

md_path = os.path.join(out_dir, "ECON_期末背誦表.md")
with open(md_path, "w", encoding="utf-8") as f:
    f.write("\n".join(md_lines))
print(f"Generated: {md_path}")
