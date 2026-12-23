import json
import os
import re

items = [
    # ============================================================
    # 第一優先：必考計算公式、步驟流程、核心演算法與高危陷阱 (P1: 21 題)
    # ============================================================
    {
        "id": "q1",
        "priority": 1,
        "ch": "Ch6",
        "q": "位址綁定 (Address Binding) 三階段與生成代碼差異？MMU 動態重定位公式與 Limit 暫存器越界邊界陷阱？",
        "source": "OS-ch06.ppt Slide 5~11 [Hardware Address Protection, Address Binding & MMU]",
        "a": """<strong>【位址綁定三階段 (Slide 6~8)】</strong>
<ol>
  <li><strong>Compile Time (編譯時期)</strong>：已知確切位置 → 產生<strong>絕對代碼 (Absolute Code)</strong>；位置變動必須<strong>重新編譯</strong>。</li>
  <li><strong>Load Time (載入時期)</strong>：編譯時未知位置 → 產生<strong>可重定位代碼 (Relocatable Code)</strong>；位置變動只需<strong>重新載入</strong>（執行中不可搬移）。</li>
  <li><strong>Execution / Run Time (執行時期)</strong>：允許執行中動態搬移（Swapping / Paging）→ <strong>必須仰賴硬體 MMU 支援！</strong></li>
</ol>
<strong>【MMU 位址轉換與硬體保護 (Slide 5, 10~11)】</strong>
<ul>
  <li>轉換公式：<strong><code>Physical Address = Logical Address + Relocation (Base) Register</code></strong></li>
  <li>⚠️ <strong>Limit Register 邊界陷阱</strong>：合法邏輯位址必須嚴格滿足 <strong><code>0 ≤ addr &lt; Limit</code></strong>！若 <code>addr == Limit</code>（例如 Limit = <code>0x4000</code> 卻存取 <code>0x4000</code>），硬體立即觸發 <strong>Addressing Error Trap</strong>！</li>
</ul>"""
    },
    {
        "id": "q2",
        "priority": 1,
        "ch": "Ch6",
        "q": "內部碎裂 vs. 外部碎裂的定義、發生場合與解決方法？什麼是 First-fit 的 50% 規則？",
        "source": "OS-ch06.ppt Slide 21~23, 37 [Contiguous Allocation, Fragmentation & Paging]",
        "a": """<ul>
  <li><strong>外部碎裂 (External Fragmentation)</strong>：總剩餘空閒記憶體足夠，但<strong>分散不連續</strong>無法配置。<br>
    <em>發生場合</em>：連續記憶體配置、純分段 (Segmentation)。<br>
    <em>解決方法</em>：<strong>壓實 (Compaction)</strong>（需 Execution-time dynamic binding，I/O 搬移成本極高）、或改採<strong>分頁 (Paging)</strong> 徹底消除。</li>
  <li><strong>內部碎裂 (Internal Fragmentation)</strong>：配置單位大於實際需求，多出來的區塊在<strong>配置內部閒置浪費</strong>。<br>
    <em>發生場合</em>：固定分割、<strong>分頁最後一頁</strong>（最差 <code>1 frame − 1 B</code>，平均 <strong><code>½ frame</code></strong>）、Buddy System。</li>
  <li><strong>50% 規則 (Fifty-Percent Rule)</strong>：First-fit 配置 <code>N</code> 個區塊時，統計上約有 <code>0.5N</code> 個區塊因外部碎裂損失 → <strong>約 1/3 記憶體無法利用</strong>！</li>
</ul>
<strong>【實戰比較】</strong>：模擬顯示 <strong>First-fit</strong> 與 <strong>Best-fit</strong> 在速度與利用率上皆優於 <strong>Worst-fit</strong>；Best-fit 會留下極多難以再利用的微小孔洞。"""
    },
    {
        "id": "q3",
        "priority": 1,
        "ch": "Ch6",
        "q": "分段機制 (Segmentation) 的二維位址結構、分段表轉換步驟與硬體暫存器 (STBR / STLR)？",
        "source": "OS-ch06.ppt Slide 24~30 [Segmentation Architecture & Hardware]",
        "a": """<ul>
  <li><strong>核心概念</strong>：符合<strong>程式設計師視角 (User's View)</strong>，依邏輯模組（main、函式、stack、heap、symbol table）劃分可變長度區段。</li>
  <li><strong>邏輯位址格式</strong>：二維 <strong><code>&lt;s, d&gt;</code></strong>（Segment Number <code>s</code> + Offset <code>d</code>）。</li>
  <li><strong>分段表欄位</strong>：每項含 <code>Base</code>（實體起始位址）與 <code>Limit</code>（該段長度），可附 Valid bit 與 R/W/X 保護位元。</li>
  <li><strong>硬體檢查與轉換步驟</strong>：
    <ol>
      <li>先檢查 <code>s &lt; STLR</code>（Segment-Table Length Register），否則越界 Trap。</li>
      <li>由 <code>STBR + s</code> 查得該段 <code>(Base, Limit)</code>。</li>
      <li>檢查 <strong><code>0 ≤ d &lt; Limit</code></strong>（⚠️ 不可寫 <code>≤</code>！）。</li>
      <li>合法則輸出 <strong><code>Physical Address = Base + d</code></strong>；非法則觸發 <strong>Trap: Addressing Error</strong>。</li>
    </ol>
  </li>
  <li><strong>碎裂特性</strong>：<strong>無內部碎裂</strong>，但因區段長度可變 → <strong>存在外部碎裂</strong>！</li>
</ul>"""
    },
    {
        "id": "q4",
        "priority": 1,
        "ch": "Ch6",
        "q": "分頁機制 (Paging) 位址切割公式、十六進位快速拆解與「內部碎裂」必考計算？",
        "source": "OS-ch06.ppt Slide 31~37 [Paging Address Translation & Internal Fragmentation]",
        "a": """<strong>【位址切割公式】</strong><br>
設邏輯位址空間為 <code>2^m</code> bytes，分頁大小（= 分框 Frame 大小）為 <code>2^n</code> bytes：
<ul>
  <li><strong>頁內偏移量 <code>d</code></strong>：佔低位 <strong><code>n bits</code></strong>（原封不動接在實體位址低位）。</li>
  <li><strong>頁號 <code>p</code></strong>：佔高位 <strong><code>m − n bits</code></strong> → 查分頁表換得框號 <code>f</code> → <code>Physical = (f × 2^n) + d</code>。</li>
  <li><strong>16 進位速解法</strong>：1 個 hex 字元 = 4 bits。例：4 KB = <code>2¹²</code> → <code>d</code> 佔末 <strong>3 碼</strong>！<code>0x00021A3C</code> → <strong><code>p = 0x00021</code>, <code>d = 0xA3C</code></strong>。</li>
</ul>
<strong>【Slide 37 內部碎裂必考計算】</strong><br>
若 Page size = <code>2,048 B</code>，Process size = <code>72,766 B</code>：<br>
<code>72,766 ÷ 2,048 = 35</code> 頁餘 <code>1,086 B</code> → 需配置 36 頁 → 內部碎裂 = <strong><code>2,048 − 1,086 = 962 B</code></strong>！<br>
<em>碎裂特性</em>：<strong>徹底消除外部碎裂</strong>，僅最後一頁存在內部碎裂（平均 <code>½ page size</code>）。"""
    },
    {
        "id": "q5",
        "priority": 1,
        "ch": "Ch6",
        "q": "TLB 有效存取時間 (EAT) 公式？單層 vs. k 層多級分頁表在 TLB Hit / Miss 時各存取主記憶體幾次？",
        "source": "OS-ch06.ppt Slide 39~43 [TLB & Effective Access Time]",
        "a": """設 TLB 搜尋時間為 <code>ε</code>，主記憶體存取時間為 <code>t_m</code>，TLB 命中率為 <code>α</code>：
<div style="text-align:center;margin:6px 0;font-weight:bold;color:#2563eb;">
單層分頁表：EAT = α (ε + t_m) + (1 − α) (ε + 2·t_m)
</div>
<strong>【Slide 43 經典數值驗算（<code>ε = 20 ns, t_m = 100 ns</code>）】</strong>
<ul>
  <li>命中 <code>α = 80%</code> → <code>0.80×120 + 0.20×220 = 96 + 44 = 140 ns</code>。</li>
  <li>命中 <code>α = 99%</code> → <code>0.99×120 + 0.01×220 = 118.8 + 2.2 = 121 ns</code>。</li>
</ul>
<strong>【推廣至 <code>k</code> 級多層分頁表（高頻陷阱）】</strong>
<ul>
  <li><strong>TLB Hit</strong>：只需存取主記憶體 <strong>1 次</strong>（直接讀資料）→ <code>ε + t_m</code>。</li>
  <li><strong>TLB Miss</strong>：需查 <code>k</code> 級分頁表 ＋ 讀實際資料 = <strong><code>k + 1</code> 次</strong>記憶體存取！→ <code>ε + (k + 1)·t_m</code>。<br>
    <em>例</em>：3 級分頁、<code>t_m = 80 ns, ε = 0, α = 95%</code> → <code>0.95×80 + 0.05×(4×80) = 76 + 16 = 92 ns</code>！</li>
</ul>"""
    },
    {
        "id": "q6",
        "priority": 1,
        "ch": "Ch6",
        "q": "分頁表三大進階結構比較：階層式分頁 (Hierarchical)、雜湊分頁 (Hashed) 與倒置分頁表 (Inverted Page Table)？",
        "source": "OS-ch06.ppt Slide 48~58 [Structure of the Page Table]",
        "a": """<ol>
  <li><strong>階層式分頁 (Hierarchical / Multi-level Paging)</strong>：
    <ul>
      <li>將分頁表本身再分頁（<code>[p₁ | p₂ | d]</code>），未使用的虛擬空間無須配置內層表。</li>
      <li><em>經典計算（32-bit, 4 KB page, 4 B PTE）</em>：每 Frame 可存 <code>4KB/4B = 2¹⁰</code> 項 → <code>p₁(10) | p₂(10) | d(12)</code>。</li>
      <li><em>Slide 51（32-bit, 1 KB page, 4 B PTE）</em>：<code>p₁(12) | p₂(10) | d(10)</code>（Forward-mapped）。</li>
      <li><em>缺點</em>：64-bit 系統層數太多（5~7 層），TLB Miss 記憶體存取次數過高。</li>
    </ul>
  </li>
  <li><strong>雜湊分頁表 (Hashed Page Table)</strong>：適用 <code>&gt;32-bit</code> 稀疏空間；節點含 <code>(虛擬頁號 p, 框號 f, next 指標)</code>；變體為<strong>叢集分頁表 (Clustered)</strong>。</li>
  <li><strong>倒置分頁表 (Inverted Page Table, IPT)</strong>：
    <ul>
      <li><strong>全系統全域只有 1 張表</strong>，以<strong>「實體 Frame 編號」為索引</strong>，項目存 <code>(PID, p)</code>。</li>
      <li><em>優點</em>：極致省 RAM（表大小僅正比於實體記憶體，不隨虛擬空間膨脹）。</li>
      <li><em>缺點</em>：查表慢（須靠 Hash + TLB 加速），且<strong>極難實作 Shared Memory（共享記憶體）</strong>！</li>
    </ul>
  </li>
</ol>"""
    },
    {
        "id": "q7",
        "priority": 1,
        "ch": "Ch7",
        "q": "需求分頁 (Demand Paging) 中「Page Fault 處理 6 大步驟」必考申論流程？Valid-Invalid Bit 在此章的兩種涵義？",
        "source": "OS-ch07.ppt Slide 11~15 [Valid-Invalid Bit & Steps in Handling a Page Fault]",
        "a": """<strong>【Valid-Invalid Bit 涵義 (Slide 11~12)】</strong>
<ul>
  <li><code>v (valid)</code>：合法頁面，且<strong>目前已載入實體記憶體 (RAM) 中</strong>。</li>
  <li><code>i (invalid)</code>：兩種可能——(1) 非法位址（越界），<strong>或</strong> (2) 合法頁面但<strong>目前仍在磁碟 Swap Space 尚未載入</strong>。</li>
</ul>
<strong>【Page Fault Service Routine 六大步驟 (Slide 15 必背！)】</strong>
<ol>
  <li>CPU 存取標記為 <code>i</code> 的頁面 → MMU 觸發 <strong>Page Fault Trap</strong> 中斷給 OS。</li>
  <li>OS 查詢 PCB 內部表格，判定是否為合法存取：<strong>非法 → 終止行程 (Segmentation Fault)</strong>；合法但不在 RAM → 繼續處理。</li>
  <li>尋找一個空閒實體分框（<strong>Free Frame</strong>）；若無空框則啟動<strong>頁面替換 (Page Replacement)</strong>。</li>
  <li>發出磁碟 I/O 請求，將目標頁面從磁碟 <strong>Swap Space 讀入該 Free Frame</strong>（等待期間行程進入 Waiting 狀態）。</li>
  <li>磁碟 I/O 完成中斷後，更新 PCB 與分頁表（填入新 Frame 編號，並將旗標改為 <strong><code>v</code></strong>）。</li>
  <li><strong>重新啟動 (Restart)</strong> 剛才被中斷的那條 CPU 指令，繼續執行。</li>
</ol>"""
    },
    {
        "id": "q8",
        "priority": 1,
        "ch": "Ch7",
        "q": "Demand Paging 有效存取時間 (EAT) 公式？計算時必防的「單位換算陷阱」與 Clean/Dirty 比例加權？",
        "source": "OS-ch07.ppt Slide 16~18 [Performance of Demand Paging]",
        "a": """設主記憶體存取時間為 <code>t_m</code>，Page Fault 機率為 <code>p</code>（<code>0 ≤ p ≤ 1</code>），平均 Page Fault 處理時間為 <code>t_pf</code>：
<div style="text-align:center;margin:6px 0;font-weight:bold;color:#2563eb;">
EAT = (1 − p) × t_m + p × t_pf
</div>
⚠️ <strong>兩大高危計算陷阱</strong>：
<ol>
  <li><strong>單位統一陷阱</strong>：<code>t_m</code> 單位是<strong>奈秒 (ns = 10⁻⁹ s)</strong>，<code>t_pf</code> 單位是<strong>毫秒 (ms = 10⁻³ s)</strong>，兩者差了 <strong><code>10⁶</code> 倍</strong>！務必全部統一換成 <code>ns</code> 再計算！<br>
    <em>例</em>：<code>t_m = 200 ns, t_pf = 8 ms = 8,000,000 ns</code>，要求效能降幅 ≤ 10%（<code>EAT ≤ 220 ns</code>）：<br>
    <code>200 + 7,999,800 p ≤ 220 → p ≤ 20 / 7,999,800 ≈ 2.5 × 10⁻⁶ (0.00025%)</code>。</li>
  <li><strong>Dirty / Clean 加權平均</strong>：若被替換頁有 70% 未修改 (Clean, 5 ms)、30% 已修改 (Dirty, 10 ms) → <code>t_pf = 0.7×5 + 0.3×10 = 6.5 ms = 6,500,000 ns</code>（<strong>未修改頁不必寫回磁碟</strong>！）。</li>
</ol>"""
    },
    {
        "id": "q9",
        "priority": 1,
        "ch": "Ch7",
        "q": "寫入時複製 (Copy-on-Write, COW) 如何優化 fork()？與傳統 fork() 及 vfork() 的三大差異？",
        "source": "OS-ch07.ppt Slide 20~22 [Copy-on-Write]",
        "a": """<strong>【COW 運作機制 (Slide 20~22)】</strong>
<ul>
  <li>呼叫 <code>fork()</code> 時<strong>不立即複製任何實體頁面</strong>，只複製分頁表，讓父子行程共享相同 Frame 並全數標記為 <strong>唯讀 + COW</strong>。</li>
  <li>只要雙方僅讀取 → 零複製開銷！</li>
  <li>一旦任一方試圖<strong>寫入 (Write)</strong> 共享頁（主要是可寫的 <strong>Data/Stack 段</strong>）→ 觸發 Protection Trap → OS 配置新 Free Frame、複製該單一頁面、更新修改者的分頁表並改回 R/W，再繼續執行。</li>
</ul>
<strong>【三者對比】</strong>
<ul>
  <li><strong>傳統 <code>fork()</code></strong>：立即完整複製所有頁面（子行程緊接 <code>exec()</code> 時完全浪費）。</li>
  <li><strong>COW <code>fork()</code></strong>：延遲複製、父子可並行、安全且高效（現代 OS 標準）。</li>
  <li><strong><code>vfork()</code></strong>：連分頁表都不複製，<strong>父行程強制暫停 (Suspended)</strong>，子行程直接共用父行程位址空間；若修改資料會毀損父行程（僅限立刻呼叫 <code>exec()</code> 或 <code>_exit()</code>）。</li>
</ul>"""
    },
    {
        "id": "q10",
        "priority": 1,
        "ch": "Ch7",
        "q": "什麼是 Belady 異常 (Belady's Anomaly)？哪種演算法會發生？為何 OPT 與 LRU (堆疊演算法) 絕不會發生？",
        "source": "OS-ch07.ppt Slide 29~37 [FIFO, Belady's Anomaly, OPT & LRU]",
        "a": """<ul>
  <li><strong>Belady's Anomaly 定義</strong>：給予行程<strong>更多實體分框 (Frames)</strong>，Page Fault 次數<strong>反而增加</strong>的反直覺異常現象！</li>
  <li><strong>會發生的演算法</strong>：<strong>FIFO</strong>（經典序列 <code>1,2,3,4,1,2,5,1,2,3,4,5</code>：3 個框 → <strong>9 次</strong> fault；4 個框 → <strong>10 次</strong> fault！）。</li>
  <li><strong>絕不發生的演算法 — 堆疊演算法 (Stack Algorithms)</strong>：<strong>OPT</strong> 與 <strong>LRU</strong>。<br>
    <em>數學保證</em>：配置 <code>n</code> 個 Frames 時留在記憶體內的頁面集合，<strong>永遠是</strong>配置 <code>n + 1</code> 個 Frames 頁面集合的<strong>子集</strong>（Inclusion Property），故增加 Frame 保證 Page Fault <strong>不會增加（≤）</strong>！</li>
</ul>
<strong>【三者核心替換準則】</strong>
<ul>
  <li><strong>FIFO</strong>：淘汰最早進入記憶體者（簡單但差，有 Belady 異常）。</li>
  <li><strong>OPT</strong>：淘汰<strong>未來最久不被使用</strong>者（理論最佳標竿，但無法預知未來）。</li>
  <li><strong>LRU</strong>：淘汰<strong>過去最久未被使用</strong>者（效能極佳，但硬體計數器/堆疊開銷高）。</li>
</ul>"""
    },
    {
        "id": "q11",
        "priority": 1,
        "ch": "Ch7",
        "q": "二次機會時鐘演算法 (Clock / Second-Chance) 如何逼近 LRU？增強型二次機會 (r, m) 四大淘汰優先順序？",
        "source": "OS-ch07.ppt Slide 38~40 [Second-Chance & Enhanced Second-Chance Algorithm]",
        "a": """<strong>【Second-Chance / Clock 演算法 (Slide 38~39)】</strong>
<ul>
  <li>頁面排成環狀佇列，每頁維護 1 個 <strong>Reference Bit (r)</strong>，時鐘指針循環掃描：
    <ul>
      <li>若 <code>r = 1</code>：給予二次機會 → <strong>將 <code>r</code> 清為 <code>0</code></strong>，指針前進。</li>
      <li>若 <code>r = 0</code>：即為犧牲者（Victim）！替換新頁並設新頁 <code>r = 1</code>，指針前進一格。</li>
    </ul>
  </li>
  <li><em>若繞一整圈全為 1</em>：全部清成 0 後，退化淘汰起點頁（類似 FIFO）。</li>
</ul>
<strong>【增強型二次機會 (Enhanced Second-Chance, Slide 40)】</strong><br>
依序考量 <strong><code>(Reference Bit, Modify/Dirty Bit)</code></strong>，淘汰優先順序由<strong>最佳（先淘汰）→ 最差</strong>：
<ol>
  <li><strong><code>(0, 0)</code></strong>：最近未用、未修改 → <strong>最佳犧牲者</strong>（不必寫回磁碟！）。</li>
  <li><strong><code>(0, 1)</code></strong>：最近未用、已修改 → 需寫回磁碟。</li>
  <li><strong><code>(1, 0)</code></strong>：最近剛用、未修改 → 很可能再被使用。</li>
  <li><strong><code>(1, 1)</code></strong>：最近剛用、已修改 → 最差犧牲者（最晚淘汰）。</li>
</ol>"""
    },
    {
        "id": "q12",
        "priority": 1,
        "ch": "Ch7",
        "q": "系統抖動 (Thrashing) 的定義、惡性循環連鎖機制與 OS 正確緊急處置方式？",
        "source": "OS-ch07.ppt Slide 47~50 [Thrashing & Locality Model]",
        "a": """<strong>【定義】</strong>：行程耗費在<strong>換頁 I/O（Swapping pages in and out）</strong>的時間遠多於真正執行指令的時間，系統吞吐量呈斷崖式暴跌。<br><br>
<strong>【惡性循環連鎖流程 (Slide 47)】</strong>
<ol>
  <li>行程分配到的 Frame 數 <strong>＜ 當前 Working Set</strong> → Page Fault 暴增。</li>
  <li>大量行程阻塞排隊等待磁碟 I/O → <strong>CPU 利用率急遽下滑</strong>。</li>
  <li>CPU 排程器<strong>誤判「系統負載太輕」</strong> → <strong>拉高多元程式規劃度</strong>（放更多新行程進 RAM）。</li>
  <li>實體 RAM 更擁擠，每個行程分到的 Frame 更少 → 全面陷入全面 Thrashing！</li>
</ol>
<strong>【正確處置方式】</strong><br>
<strong>降低多元程式規劃度 (Decrease degree of multiprogramming)</strong>——主動將部分行程 <strong>Suspend / Swap out</strong>，回收其 Frames 分配給剩餘行程；並搭配 <strong>Local / Priority replacement</strong> 防止抖動擴散！"""
    },
    {
        "id": "q13",
        "priority": 1,
        "ch": "Ch7",
        "q": "工作集模型 (Working-Set Model) 參數 Δ、需求總量 D 與防抖動不等式？PFF (Page-Fault Frequency) 控制邏輯？",
        "source": "OS-ch07.ppt Slide 51~55 [Working-Set Model & PFF]",
        "a": """<strong>【工作集模型 (Working-Set Model, Slide 51~53)】</strong>
<ul>
  <li><strong><code>Δ</code> (Working-Set Window)</strong>：最近 <code>Δ</code> 次記憶體參考次數的滑動視窗。
    <ul>
      <li><code>Δ</code> 太小 → 無法涵蓋整個 locality；<code>Δ</code> 太大 → 混雜多個 localities；<code>Δ = ∞</code> → 整支程式。</li>
    </ul>
  </li>
  <li><strong><code>WSS_i</code></strong>：行程 <code>P_i</code> 在最近 <code>Δ</code> 次參考中的相異分頁個數。</li>
  <li><strong>總需求框數 <code>D = Σ WSS_i</code></strong>：若 <strong><code>D &gt; m</code>（實體總框數）→ 必定發生 Thrashing！</strong>OS 必須暫停或換出部分行程。</li>
</ul>
<strong>【分頁錯誤頻率法 (PFF, Slide 54~55)】</strong><br>
設定可接受的 Page Fault 率上界 (Upper bound) 與下界 (Lower bound)，搭配 Local replacement：
<ul>
  <li>Fault 率 <strong>&gt; 上界</strong> → 行程缺 Frame → <strong>增加分配 Frame</strong>。</li>
  <li>Fault 率 <strong>&lt; 下界</strong> → 行程 Frame 過剩 → <strong>收回部分 Frame</strong>。</li>
</ul>"""
    },
    {
        "id": "q14",
        "priority": 1,
        "ch": "Ch7",
        "q": "核心記憶體配置：Buddy System vs. Slab Allocator 差異？為何核心不能直接用一般使用者分頁配置？",
        "source": "OS-ch07.ppt Slide 56~60 [Allocating Kernel Memory: Buddy System & Slab]",
        "a": """<strong>【為何核心記憶體須獨立管理 (Slide 56)】</strong>
<ol>
  <li>硬體裝置進行 <strong>DMA</strong> 時常要求核心緩衝區<strong>實體記憶體連續</strong>。</li>
  <li>核心頻繁配置極小資料結構（PCB、inode 等數十~數百 bytes），一般 4 KB 分頁會造成驚人內部碎裂。</li>
</ol>
<strong>【Buddy System 夥伴系統 (Slide 57~58)】</strong>
<ul>
  <li><strong>Power-of-2 配置器</strong>：將請求<strong>向上對齊 2 的次方</strong>（例：請求 35 KB 配 64 KB、130 KB 配 256 KB，總內部碎裂 = 29 + 126 = <strong>155 KB</strong>！）。</li>
  <li>優點：釋放時可快速與空閒夥伴<strong>合併 (Coalesce)</strong>；缺點：<strong>內部碎裂大（最高近 50%）</strong>。</li>
</ul>
<strong>【Slab Allocator 平板配置器 (Slide 59~60)】</strong>
<ul>
  <li>每種核心資料結構建立專屬 <strong>Cache</strong> → 內含 1 或多個實體連續分頁構成的 <strong>Slab</strong> → 精確切出與該結構等大的 <strong>Objects</strong>（三狀態：Full / Partial / Empty）。</li>
  <li>優點：<strong>零（極小）內部碎裂</strong>、預先初始化物件免重複配置開銷、分配極速。</li>
</ul>"""
    },
    {
        "id": "q15",
        "priority": 1,
        "ch": "Ch8",
        "q": "磁碟存取時間組成公式與「平均旋轉延遲 (Average Rotational Latency)」計算公式（含單位換算）？",
        "source": "OS-ch08.ppt Slide 3~6 [Magnetic Disk Performance]",
        "a": """<strong>【完整 I/O 存取時間四要素 (Slide 6)】</strong>
<div style="text-align:center;margin:6px 0;font-weight:bold;color:#2563eb;">
Total I/O Time = Seek Time + Rotational Latency + Transfer Time + Controller Overhead
</div>
<ul>
  <li><strong>Seek Time (尋道時間)</strong>：磁臂移至目標磁柱（HDD 最主要延遲來源，約 3~12 ms）。</li>
  <li><strong>Rotational Latency (旋轉延遲)</strong>：等待目標磁區轉到磁頭下方。轉速為 <code>R</code> RPM 時：
    <ul>
      <li>轉一圈時間 <code>T_rev = 60 / R</code> 秒。</li>
      <li><strong>平均旋轉延遲（轉半圈）= <code>30 / R</code> 秒 = <code>30,000 / R</code> ms</strong>！</li>
      <li><em>速記常用值</em>：<code>7,200 RPM → 4.17 ms</code>；<code>10,000 RPM → 3.0 ms</code>；<code>15,000 RPM → 2.0 ms</code>。</li>
    </ul>
  </li>
  <li><strong>Transfer Time (傳輸時間)</strong>：<code>Data Size / Transfer Rate</code>（實務常遠小於尋道與旋轉延遲）。</li>
</ul>"""
    },
    {
        "id": "q16",
        "priority": 1,
        "ch": "Ch8",
        "q": "六大磁碟排程演算法總整理：FCFS、SSTF、SCAN、C-SCAN、LOOK、C-LOOK 折返點與飢餓差異？",
        "source": "OS-ch08.ppt Slide 16~27 [Disk Scheduling Algorithms]",
        "a": """<ul>
  <li><strong>FCFS</strong>：先到先服務 → 無飢餓，但磁臂亂甩、總距離極大（Slide 18 例：<strong>640 磁柱</strong>）。</li>
  <li><strong>SSTF</strong>：挑距當前磁頭最近的請求 → 類似 SJF，平均距離短（Slide 19 例：<strong>236 磁柱</strong>），但<strong>⚠️ 易引發遠端飢餓 (Starvation)</strong>！</li>
  <li><strong>SCAN (電梯演算法)</strong>：單向掃描服務至<strong>實體端點（0 或 Max）</strong>才掉頭折返 → 無飢餓，但剛掉頭區與遠端區等待不均。</li>
  <li><strong>C-SCAN (環形掃描)</strong>：單向服務至端點後，<strong>空車不服務直接拉回另一端起點（0）</strong>再掃描 → 提供<strong>最均勻的等待時間</strong>。</li>
  <li><strong>LOOK / C-LOOK</strong>：改良 SCAN / C-SCAN，<strong>只需走到該方向「最後一個請求」即立刻折返</strong>（不觸碰實體邊界 0 與 Max）→ 現代 OS 實務最優選擇！</li>
</ul>
⚠️ <strong>考場計算提醒</strong>：永遠看清題目給的「<strong>目前磁頭方向</strong>」與「<strong>是否要求計算回程空跑距離</strong>（教科書標準題 C-SCAN/C-LOOK <strong>有計入</strong>拉回距離！）」。"""
    },
    {
        "id": "q17",
        "priority": 1,
        "ch": "Ch8",
        "q": "RAID 0、1、4、5、6 全比較表：最小硬碟數、空間利用率、容錯顆數與 RAID 4 的致命瓶頸？",
        "source": "OS-ch08.ppt Slide 28~30 [RAID Levels]",
        "a": """<ul>
  <li><strong>RAID 0 (條帶化 Striping)</strong>：最少 2 顆 ｜ 利用率 <strong>100%</strong> ｜ 容錯 <strong>0 顆</strong>（任壞 1 顆全毀，可靠度比單碟還差）。</li>
  <li><strong>RAID 1 (鏡像 Mirroring)</strong>：最少 2 顆 ｜ 利用率 <strong>50%</strong> ｜ 容錯 1 顆（每對 2 顆中）｜ 成本最高但可靠度高。</li>
  <li><strong>RAID 4 (專用同位元碟)</strong>：最少 3 顆 ｜ 利用率 <code>(N−1)/N</code> ｜ 容錯 1 顆 ｜ ⚠️ <strong>致命弱點：單一 Parity 碟寫入瓶頸！</strong>每次小寫入都得更新同一顆專用碟。</li>
  <li><strong>RAID 5 (分散式同位元檢查)</strong>：最少 3 顆 ｜ 利用率 <strong><code>(N−1)/N</code></strong> ｜ 容錯 <strong>1 顆</strong> ｜ Parity 輪流分散於所有磁碟，徹底消除 RAID 4 瓶頸！</li>
  <li><strong>RAID 6 (P+Q 雙重同位元檢查)</strong>：最少 4 顆 ｜ 利用率 <strong><code>(N−2)/N</code></strong> ｜ 容錯 <strong>任意 2 顆同時損壞</strong>！</li>
</ul>"""
    },
    {
        "id": "q18",
        "priority": 1,
        "ch": "Ch8",
        "q": "【必考機率證明】RAID 0+1 (RAID 01) vs. RAID 1+0 (RAID 10) 的結構讀法與「隨機壞 2 顆存活率」對比？",
        "source": "OS-ch08.ppt Slide 29, 31 [RAID (0+1) and (1+0)]",
        "a": """<strong>【口訣：從左唸到右＝先做左邊、再做右邊】</strong>
<ul>
  <li><strong>RAID 0+1 (Striped then Mirrored)</strong>：先兩組做 RAID 0 條帶，再互為 RAID 1 鏡像。</li>
  <li><strong>RAID 1+0 / RAID 10 (Mirrored then Striped)</strong>：先兩兩做 RAID 1 鏡像對，再做 RAID 0 條帶。</li>
</ul>
<strong>【4 顆硬碟隨機壞 2 顆（共 C(4,2) = 6 種組合）存活機率計算】</strong>
<ul>
  <li><strong>RAID 0+1</strong>：設 G₁=(0,1), G₂=(2,3)。只要各壞 1 顆（4 種）兩組全殘毀 → 僅壞同一組（2 種）存活 → 存活率 = <strong><code>2/6 = 33.3%</code></strong>！</li>
  <li><strong>RAID 1+0</strong>：設 M₁=(0,1), M₂=(2,3)。只有壞同一鏡像對（2 種）才毀滅 → 各壞 1 顆（4 種）完全存活 → 存活率 = <strong><code>4/6 = 66.7%</code></strong>！（可靠度是 RAID 01 的 <strong>2 倍</strong>！）。</li>
</ul>
<em>空間利用率</em>：兩者皆為 <strong>50%</strong>。"""
    },
    {
        "id": "q19",
        "priority": 1,
        "ch": "Ch8",
        "q": "鏡像磁碟 (RAID 1) 的「平均資料遺失時間 (MTTDL)」公式與 Slide 28 經典數值計算？",
        "source": "OS-ch08.ppt Slide 28 [RAID Structure: MTTF, MTTR & MTTDL]",
        "a": """若兩顆獨立失效的鏡像磁碟，單碟平均失效時間為 <code>MTTF</code>，平均修復時間為 <code>MTTR</code>：
<div style="text-align:center;margin:6px 0;font-weight:bold;color:#2563eb;">
MTTDL = MTTF² / (2 × MTTR)
</div>
<strong>【Slide 28 講義原題驗算】</strong><br>
單碟 <code>MTTF = 100,000</code> 小時，<code>MTTR = 10</code> 小時：<br>
<code>MTTDL = (100,000)² / (2 × 10) = 10¹⁰ / 20 = 500 × 10⁶ 小時 ≈ 57,000 年！</code><br>
<em>關鍵洞察</em>：加入 <strong>Hot Spare（熱備援碟）</strong>可立即啟動重建、大幅縮短 <code>MTTR</code>，讓整體 <code>MTTDL</code> 成反比飆升！"""
    },
    {
        "id": "q20",
        "priority": 1,
        "ch": "Ch7",
        "q": "【程式結構大陷阱】二維陣列 Int[128,128] data 每列占 1 頁時，先走 j 再走 i vs. 先走 i 再走 j 各觸發幾次 Page Fault？",
        "source": "OS-ch07.ppt Slide 64 [Other Issues – Program Structure]",
        "a": """假設語言採<strong>列優先 (Row-major)</strong> 儲存（每一列剛好 1 頁，共 128 頁），且分配給行程的 Frame 遠少於 128：
<ul>
  <li><strong>Program 1（外層 <code>j</code>、內層 <code>i</code> → 跨列跳躍存取）</strong>：<br>
    <code>data[0,0], data[1,0], data[2,0]...</code> 每次存取都跳換新的一頁 → 產生 <strong><code>128 × 128 = 16,384 次</code> Page Fault</strong>！</li>
  <li><strong>Program 2（外層 <code>i</code>、內層 <code>j</code> → 循序同列存取）</strong>：<br>
    <code>data[0,0], data[0,1], data[0,2]...</code> 整列寫完才換下一頁 → 僅產生 <strong><code>128 次</code> Page Fault</strong>！（差距 <strong>128 倍</strong>！）。</li>
</ul>"""
    },
    {
        "id": "q21",
        "priority": 1,
        "ch": "Ch8",
        "q": "磁碟排程手算演練：0~199 磁柱，磁頭在 53，佇列 {98, 183, 37, 122, 14, 124, 65, 67}，SSTF / SCAN / C-LOOK 總移動距離？",
        "source": "OS-ch08.ppt Slide 17~26 [Disk Scheduling Worked Example]",
        "a": """<ul>
  <li><strong>FCFS</strong>：<code>53→98→183→37→122→14→124→65→67</code> = <strong>640</strong>。</li>
  <li><strong>SSTF</strong>：<code>53→65→67→37→14→98→122→124→183</code> = 12+2+30+23+84+24+2+59 = <strong>236</strong>。</li>
  <li><strong>SCAN</strong>：
    <ul>
      <li>若<strong>向左 (往 0)</strong>：<code>53→37→14→0→65→67→98→122→124→183</code> = <code>(53−0) + (183−0) = 236</code>。</li>
      <li>若<strong>向右 (往 199)</strong>：<code>53→65→67→98→122→124→183→199→37→14</code> = <code>(199−53) + (199−14) = 331</code>。</li>
    </ul>
  </li>
  <li><strong>C-LOOK（向右）</strong>：<code>53→65→67→98→122→124→183 → (飛回14) → 37</code> = <code>(183−53) + (183−14) + (37−14) = 130+169+23 = 322</code>。</li>
</ul>
⚠️ <em>註</em>：OS-ch08 Slide 21 原版圖註誤印 208（Silberschatz 舊版筆誤，實際 53+183 = 236）；考場寫出完整路徑與分段減法最保險！"""
    },

    # ============================================================
    # 第二優先：定義、架構比較、硬體機制與重要觀念 (P2: 19 題)
    # ============================================================
    {
        "id": "q22",
        "priority": 2,
        "ch": "Ch6",
        "q": "動態載入 (Dynamic Loading) vs. 動態連結 (Dynamic Linking / Shared Libraries) 差異與優點？",
        "source": "OS-ch06.ppt Slide 12 [Dynamic Linking & Shared Libraries]",
        "a": """<ul>
  <li><strong>動態載入 (Dynamic Loading)</strong>：副程式只有在<strong>被呼叫時 (when called)</strong> 才載入記憶體；未使用的錯誤處理常式永不佔用 RAM，且<strong>不需要 OS 特別支援</strong>（由程式設計師設計）。</li>
  <li><strong>動態連結 (Dynamic Linking / DLL / .so)</strong>：連結延遲至<strong>執行時期</strong>完成；透過一小段 <strong>Stub</strong> 定位系統函式庫，<strong>多個行程可共用同一份函式庫實體</strong>，大幅省記憶體與磁碟空間（需要 OS 協助共享保護）。</li>
</ul>"""
    },
    {
        "id": "q23",
        "priority": 2,
        "ch": "Ch6",
        "q": "Swapping 與 Context Switch 效能開銷 (Slide 16 數值範例)？為何現代系統通常關閉完整 Swapping？",
        "source": "OS-ch06.ppt Slide 13~16 [Swapping & Context Switch Time]",
        "a": """<ul>
  <li><strong>Swapping 概念</strong>：暫時將整個行程移出記憶體至 Backing Store (Swap Space)，之後再移回。</li>
  <li><strong>Slide 16 計算範例</strong>：行程大小 <code>100 MB</code>、磁碟傳輸率 <code>50 MB/s</code>：
    <ul>
      <li>Swap out = <code>100 / 50 = 2 秒 = 2,000 ms</code>；Swap in = <code>2,000 ms</code> → 總切換延遲高達 <strong><code>4,000 ms</code> (4 秒)</strong>！</li>
    </ul>
  </li>
  <li><strong>為何平時關閉</strong>：整支搬移太慢；現代 OS 平時只在 RAM 快耗盡時啟動，且改採較輕量的<strong>分頁層級置換 (Paging)</strong>。</li>
</ul>"""
    },
    {
        "id": "q24",
        "priority": 2,
        "ch": "Ch6",
        "q": "First-fit、Best-fit、Worst-fit 三種動態分割配置策略的規則與效能結論？",
        "source": "OS-ch06.ppt Slide 21 [Dynamic Storage-Allocation Problem]",
        "a": """<ul>
  <li><strong>First-fit (首次符合)</strong>：從頭掃描，配置<strong>第一個夠大</strong>的孔洞（速度最快）。</li>
  <li><strong>Best-fit (最佳符合)</strong>：掃描全表（除非已排序），配置<strong>夠大且剩餘空間最小</strong>的孔洞（產生最碎小無用的孔洞）。</li>
  <li><strong>Worst-fit (最差符合)</strong>：掃描全表，配置<strong>最大</strong>的孔洞（希望切完剩餘塊仍夠大，但實務最差）。</li>
  <li><strong>效能結論</strong>：<strong>First-fit</strong> 與 <strong>Best-fit</strong> 在時間與空間利用率皆優於 Worst-fit；First-fit 通常最快且不輸 Best-fit。</li>
</ul>"""
    },
    {
        "id": "q25",
        "priority": 2,
        "ch": "Ch6",
        "q": "TLB 中的 ASID (Address-Space Identifier) 有什麼作用？沒有 ASID 會產生什麼切換懲罰？",
        "source": "OS-ch06.ppt Slide 41 [TLB & ASIDs]",
        "a": """<ul>
  <li><strong>作用</strong>：<code>ASID</code> 儲存於每個 TLB 項目中，用來<strong>唯一識別該筆虛擬頁→框號對映屬於哪一個行程</strong>，並提供位址空間保護。</li>
  <li><strong>沒有 ASID 的懲罰</strong>：每次發生 <strong>Context Switch</strong> 時，OS 必須<strong>清空整個 TLB (Flush TLB)</strong>，防止新行程誤讀舊行程的快取映射，造成切換後大量 TLB Miss（冷啟動懲罰）！</li>
</ul>"""
    },
    {
        "id": "q26",
        "priority": 2,
        "ch": "Ch6",
        "q": "分頁系統中的「共享頁面 (Shared Pages)」成立條件？什麼是 Reentrant Code (可重入程式碼)？",
        "source": "OS-ch06.ppt Slide 46~47 [Shared Pages]",
        "a": """<ul>
  <li><strong>共享程式碼必備條件</strong>：必須是<strong>唯讀 (Read-only) 且不可自我修改的可重入程式碼 (Reentrant Code / Pure Code)</strong>（例：文字編輯器、編譯器、視窗系統）。</li>
  <li><strong>實作方式</strong>：多個行程的分頁表直接指向同一組實體 Frames 存放唯一一份程式碼，但各自維護私有的 Data/Stack Frames（邏輯編號甚至可不同）。</li>
</ul>"""
    },
    {
        "id": "q27",
        "priority": 2,
        "ch": "Ch6",
        "q": "64 位元架構為什麼極少單純使用階層式分頁？分頁大小 (Page Size) 增大與縮小的兩難權衡？",
        "source": "OS-ch06.ppt Slide 37, 53~54 & OS-ch07.ppt Slide 62",
        "a": """<ul>
  <li><strong>64-bit 階層式分頁問題 (Slide 53)</strong>：若 page = 4 KB (12 bits)，剩下 52 bits 頁號，若每層 10 bits 需高達 <strong>5~6 層</strong>，外層表仍龐大且 TLB Miss 須存取 RAM 5~6 次，延遲過大！→ 實務改採 <strong>Hashed / Clustered / Inverted Page Table</strong>。</li>
  <li><strong>Page Size 權衡</strong>：
    <ul>
      <li><strong>Page 越小</strong>：內部碎裂越小、局部性較精準；但<strong>分頁表變巨大</strong>、Page Fault 次數增、磁碟 I/O 效率差。</li>
      <li><strong>Page 越大</strong>：分頁表縮小、TLB Reach 變大、I/O 傳輸效率高；但<strong>內部碎裂變大</strong>（實務趨勢：逐代變大，如 Solaris 支援 8 KB 與 4 MB 雙尺寸）。</li>
    </ul>
  </li>
</ul>"""
    },
    {
        "id": "q28",
        "priority": 2,
        "ch": "Ch7",
        "q": "虛擬記憶體 (Virtual Memory) 相較傳統全載入模式的三大核心優勢？純需求分頁 (Pure Demand Paging) 定義？",
        "source": "OS-ch07.ppt Slide 3~5, 14 [Virtual Memory & Pure Demand Paging]",
        "a": """<strong>【虛擬記憶體三大優勢】</strong>
<ol>
  <li>行程邏輯位址空間<strong>可遠大於實體 RAM 容量</strong>（允許部分載入 Partially-loaded）。</li>
  <li>單一行程耗費較少實體 Frame → 可提高<strong>多元程式規劃度</strong>與 CPU 利用率。</li>
  <li>減少載入與 Swapping 的磁碟 I/O 搬移量 → 程式啟動與切換更快。</li>
</ol>
<strong>【純需求分頁 (Pure Demand Paging, Slide 14)】</strong><br>
行程啟動時 <strong>0 個分頁在記憶體中</strong>；第一條指令一執行就立刻引發 Page Fault，此後絕不預載任何未被參考的頁面（啟動初期 Fault 率高，隨局部性建立後趨緩）。"""
    },
    {
        "id": "q29",
        "priority": 2,
        "ch": "Ch7",
        "q": "Page Replacement (頁面替換) 的 Modify / Dirty Bit 有什麼效能作用？",
        "source": "OS-ch07.ppt Slide 26~27 [Basic Page Replacement & Modify Bit]",
        "a": """<ul>
  <li>每個分頁表項目維護 1 個 <strong>Modify Bit (Dirty Bit)</strong>：當該頁自從載入 RAM 後被任何寫入指令修改過，硬體自動設為 <code>1</code>。</li>
  <li><strong>效能效益</strong>：淘汰犧牲者頁面時，若 <strong><code>Dirty Bit == 0</code>（未修改）</strong>，因磁碟上仍有完全一致的副本，<strong>可直接覆寫釋放，免除昂貴的磁碟寫回 I/O！</strong>（寫入成本減半）。</li>
</ul>"""
    },
    {
        "id": "q30",
        "priority": 2,
        "ch": "Ch7",
        "q": "分框配置策略：Equal vs. Proportional vs. Priority Allocation？Global vs. Local Replacement 優缺點對比？",
        "source": "OS-ch07.ppt Slide 43~46 [Allocation of Frames & Global vs. Local]",
        "a": """<strong>【配置策略】</strong>
<ul>
  <li><strong>Equal (平均配置)</strong>：<code>m</code> 個框均分給 <code>n</code> 個行程（每人 <code>m/n</code>）。</li>
  <li><strong>Proportional (比例配置)</strong>：依行程虛擬大小比例分配 <strong><code>a_i = (s_i / Σs_j) × m</code></strong>。</li>
  <li><strong>Priority (優先權配置)</strong>：依優先權取代大小比例分配，Fault 時可搶奪低優先權行程的框。</li>
</ul>
<strong>【Global vs. Local 替換】</strong>
<ul>
  <li><strong>Global (全域)</strong>：可從<strong>全系統所有 Frames</strong> 搶犧牲者 → <strong>整體吞吐量較高（較常用）</strong>，但單一行程執行時間不可預測、恐被惡劣行程拖累連鎖 Thrashing。</li>
  <li><strong>Local (區域)</strong>：只能從<strong>自己配到的 Frames</strong> 選犧牲者 → 效能穩定且可隔離 Thrashing，但可能造成部分閒置 RAM 利用率低落。</li>
</ul>"""
    },
    {
        "id": "q31",
        "priority": 2,
        "ch": "Ch7",
        "q": "TLB Reach 的公式是什麼？如何增大 TLB Reach（兩種方法與副作用）？",
        "source": "OS-ch07.ppt Slide 63 [Other Issues – TLB Reach]",
        "a": """<ul>
  <li><strong>定義</strong>：透過 TLB 一次可直接映射存取的記憶體總容量範圍：
    <br><strong><code>TLB Reach = (TLB Size) × (Page Size)</code></strong>（理想上須涵蓋行程的 Working Set）。</li>
  <li><strong>兩種擴增方法</strong>：
    <ol>
      <li><strong>加大 Page Size</strong>（如 4 KB → 4 MB）→ 缺點：<strong>內部碎裂上升</strong>。</li>
      <li><strong>支援多種頁面尺寸 (Multiple Page Sizes)</strong> → 僅讓需要大連續資料的行程選用大頁（兼顧效能與低碎裂，如 Solaris / Linux HugePages）。</li>
    </ol>
  </li>
</ul>"""
    },
    {
        "id": "q32",
        "priority": 2,
        "ch": "Ch7",
        "q": "什麼是 Prepaging (預先分頁)？划算的成本條件公式？什麼是 I/O Interlock (Locking Pages)？",
        "source": "OS-ch07.ppt Slide 61, 65 [Prepaging & I/O Interlock]",
        "a": """<ul>
  <li><strong>Prepaging (Slide 61)</strong>：行程啟動或被喚醒時預先一次載入多個頁面以降低啟動期 Fault。設預載 <code>s</code> 頁且實際會用到比例為 <code>α</code>：
    <br>須比較「省下 <code>s·α</code> 次 Fault 成本」與「白載 <code>s·(1−α)</code> 頁的浪費」→ <code>α</code> 接近 <strong>1 划算</strong>、接近 <strong>0 虧損</strong>。</li>
  <li><strong>I/O Interlock (Slide 65)</strong>：當某頁面正進行硬體 <strong>DMA 裝置讀寫</strong>時，必須將該頁<strong>鎖定 (Lock / Pin)</strong> 在實體記憶體中，<strong>禁止被頁面替換演算法選為犧牲者淘汰</strong>（否則 I/O 會覆寫到其他行程的資料！）。</li>
</ul>"""
    },
    {
        "id": "q33",
        "priority": 2,
        "ch": "Ch7",
        "q": "計數型替換演算法 LFU vs. MFU 定義？Page-Buffering Algorithms 的三大優化手法？",
        "source": "OS-ch07.ppt Slide 41~42 [Counting & Page-Buffering Algorithms]",
        "a": """<ul>
  <li><strong>LFU (Least Frequently Used)</strong>：淘汰<strong>存取計數最小</strong>的頁面（假設常用頁計數高）。</li>
  <li><strong>MFU (Most Frequently Used)</strong>：淘汰<strong>存取計數最大</strong>的頁面（論點：計數最小者可能才剛被載入、尚未來得及使用）。</li>
  <li><strong>Page-Buffering 三大手法 (Slide 42)</strong>：
    <ol>
      <li>永遠維護一個 <strong>Free Frame 緩衝池</strong>，Fault 時立即讀入，再擇機汰出 victim。</li>
      <li>維護 Modified 頁面清單，磁碟閒置時批次寫回並清為 clean。</li>
      <li>保留 Free Frame 裡原本的舊內容並記錄標籤，若在重用前再次被參考即可零 I/O 直接撿回！</li>
    </ol>
  </li>
</ul>"""
    },
    {
        "id": "q34",
        "priority": 2,
        "ch": "Ch8",
        "q": "磁碟幾何四大名詞 (Platter, Track, Sector, Cylinder)？為何「Cylinder」對減少尋道極重要？",
        "source": "OS-ch08.ppt Slide 4~5, 10 [Magnetic Disks & Disk Structure]",
        "a": """<ul>
  <li><strong>Platter (磁盤)</strong>：高速旋轉的圓形塗磁盤片。</li>
  <li><strong>Track (磁軌)</strong>：單一盤面上的同心圓資料軌道。</li>
  <li><strong>Sector (磁區)</strong>：磁軌切分出的最小讀寫單元（傳統 512 B，現代多 4 KB）。</li>
  <li><strong>Cylinder (磁柱)</strong>：<strong>所有盤面上半徑相同的磁軌集合</strong> → 因所有磁頭固定在同一條磁頭臂上同步移動，故<strong>無須移動磁臂（零 Seek Time）</strong>即可存取同一磁柱的所有資料！</li>
</ul>
<em>1D 映射順序 (Slide 10)</em>：<code>Sector 0</code> = 最外圈磁柱、第一軌的第一個磁區 → 填滿同磁柱各軌後再往內圈磁柱推進。"""
    },
    {
        "id": "q35",
        "priority": 2,
        "ch": "Ch8",
        "q": "固態硬碟 (SSD) 與傳統機械硬碟 (HDD) 在物理機制、抹寫單位與排程需求上的三大差異？",
        "source": "OS-ch08.ppt Slide 8 [Solid-State Disks]",
        "a": """<ol>
  <li><strong>無機械部件</strong>：SSD 的 <strong>Seek Time 與 Rotational Latency 皆為 0</strong>，隨機讀寫極快、抗震省電（介面常直連 PCIe 免受舊匯流排瓶頸）。</li>
  <li><strong>無法直接覆寫 (No In-place Overwrite)</strong>：NAND Flash 以 <strong>Page</strong> 為讀寫單位、但必須以較大的 <strong>Block</strong> 為單位<strong>先抹除 (Erase) 才能重寫</strong> → 需仰賴 <strong>FTL</strong> 與 <strong>Wear Leveling</strong> 均勻分散寫入以延長壽命。</li>
  <li><strong>不需磁碟排程演算法</strong>：因無磁頭尋道延遲，SSTF / SCAN / C-LOOK 對 SSD 幾乎無效益。</li>
</ol>"""
    },
    {
        "id": "q36",
        "priority": 2,
        "ch": "Ch8",
        "q": "三大儲存連接架構比較：Host-Attached (DAS / SCSI / FC)、NAS 與 SAN 的本質與通訊協定差異？",
        "source": "OS-ch08.ppt Slide 11~15 [Disk Attachment, NAS & SAN]",
        "a": """<ul>
  <li><strong>Host-Attached Storage (DAS)</strong>：直接透過本地 I/O 匯流排連接（SATA/SAS/SCSI；SCSI 可接 16 裝置，每 Target 含 8 LUN）。</li>
  <li><strong>NAS (Network-Attached Storage)</strong>：透過區域網路（TCP/UDP/IP）遠端掛載<strong>「檔案系統 (File-level)」</strong>，常用協定為 <strong>NFS、CIFS</strong>（透過 RPC）。（註：<strong>iSCSI</strong> 則是用 IP 網路承載 <strong>Block-level</strong> SCSI 指令）。</li>
  <li><strong>SAN (Storage Area Network)</strong>：由低延遲 <strong>Fibre Channel (FC) 交換器</strong>（24-bit 位址空間）連接<strong>多台主機 ↔ 多座儲存陣列</strong>，提供高彈性擴充之 <strong>Block-level</strong> 儲存網路。</li>
</ul>"""
    },
    {
        "id": "q37",
        "priority": 2,
        "ch": "Ch8",
        "q": "磁碟初始化三階段（Low-level Format / Partition / Logical Format）與 ECC 的作用？",
        "source": "OS-ch08.ppt Slide 10 [Low-Level Formatting] & Ch12 Concepts",
        "a": """<ol>
  <li><strong>低階／實體格式化 (Low-level / Physical Format)</strong>：通常於工廠端完成，劃分每個 Sector（含 <code>Header + Data + ECC 錯誤更正碼</code>）。ECC 可自動偵測並修復微小位元錯誤。</li>
  <li><strong>磁碟分割 (Partitioning)</strong>：將磁柱群劃分成獨立的邏輯分割區 (Volumes)。</li>
  <li><strong>邏輯格式化 (Logical Format / Make Filesystem)</strong>：寫入檔案系統資料結構（Inode / FAT / 目錄 / Free-space map）。</li>
</ol>"""
    },
    {
        "id": "q38",
        "priority": 2,
        "ch": "Ch8",
        "q": "壞軌處理兩大技術（Sector Sparing vs. Sector Slipping）與 Swap Space 兩種存放形式比較？",
        "source": "OS-ch08.ppt Slide 10 [Bad Sectors] & Ch12 Disk/Swap Management",
        "a": """<strong>【壞軌管理】</strong>
<ul>
  <li><strong>Sector Sparing / Forwarding (磁區備用/轉發)</strong>：磁碟控制器於每軌預留備用磁區，遇壞軌直接在硬體層將邏輯編號<strong>重新映射 (Remap)</strong> 至備用磁區（OS 無感）。</li>
  <li><strong>Sector Slipping (磁區滑動)</strong>：將壞軌之後的所有磁區依序向後滑移一格，<strong>維持邏輯連續性與循序讀取效能</strong>。</li>
</ul>
<strong>【Swap Space 存放形式】</strong>
<ul>
  <li><strong>一般檔案系統內的大檔案</strong>：彈性易調整，但每次存取皆須走訪目錄/Inode，較慢。</li>
  <li><strong>獨立原始分割區 (Raw Partition)</strong>：<strong>現代主流</strong>，完全跳過檔案系統開銷，連續高速讀寫。</li>
</ul>"""
    },
    {
        "id": "q39",
        "priority": 2,
        "ch": "Ch8",
        "q": "Stable-Storage (穩定儲存體) 實作原理：磁碟寫入的 3 種可能結果與「雙實體區塊寫入復原流程」？",
        "source": "OS-ch08.ppt Slide 36~37 [Stable-Storage Implementation]",
        "a": """<strong>【磁碟寫入的 3 種可能結果 (Slide 36)】</strong>
<ol>
  <li><strong>Successful completion</strong>：資料完整正確寫入。</li>
  <li><strong>Partial failure</strong>：傳輸中途當機，部分磁區是新資料、正在寫的那格可能損毀。</li>
  <li><strong>Total failure</strong>：寫入尚未開始即當機，磁碟保留完整舊資料。</li>
</ol>
<strong>【雙實體區塊安全更新流程 (Slide 37)】</strong><br>
每個邏輯區塊對應 <strong>2 個獨立實體區塊</strong>（常用 NVRAM 加速其中一塊）：
<ol>
  <li>先寫入第 1 個實體區塊。</li>
  <li>確認第 1 塊成功後，再寫入第 2 個實體區塊。</li>
  <li><strong>兩塊都寫成功才宣告完成！</strong>（當機復原時，若一塊損毀就用另一塊覆蓋；若兩塊皆完好但內容不同，代表寫第 2 塊前中斷，用第 1 塊覆蓋第 2 塊）。</li>
</ol>"""
    },
    {
        "id": "q40",
        "priority": 2,
        "ch": "Ch6",
        "q": "什麼是 Logical Address vs. Physical Address？何時兩者相同、何時兩者不同？",
        "source": "OS-ch06.ppt Slide 9 [Logical vs. Physical Address Space]",
        "a": """<ul>
  <li><strong>Logical Address (邏輯／虛擬位址)</strong>：由 <strong>CPU 產生</strong>的位址。</li>
  <li><strong>Physical Address (實體位址)</strong>：實際送往記憶體匯流排、由<strong>記憶體單元 (MAR)</strong> 看到的位址。</li>
  <li><strong>何時相同？</strong> → <strong>Compile-time</strong> 與 <strong>Load-time</strong> 位址綁定方案中，兩者完全相同。</li>
  <li><strong>何時不同？</strong> → <strong>Execution-time</strong> 綁定方案中（需 MMU），兩者截然不同！</li>
</ul>"""
    },

    # ============================================================
    # 第三優先：進階補充、名詞辨析、實務權衡與是非題常客 (P3: 14 題)
    # ============================================================
    {
        "id": "q41",
        "priority": 3,
        "ch": "Ch6",
        "q": "MS-DOS 在 Intel 80x86 上用幾個重定位暫存器？Solaris 支援哪兩種 Page Size？",
        "source": "OS-ch06.ppt Slide 10, 37",
        "a": """<ul>
  <li>MS-DOS on Intel 80x86 使用 <strong>4 個重定位暫存器</strong>（CS, DS, SS, ES）。</li>
  <li>Solaris 支援雙分頁大小：<strong>8 KB 與 4 MB</strong>（減輕大型應用的分頁表與 TLB 負擔）。</li>
</ul>"""
    },
    {
        "id": "q42",
        "priority": 3,
        "ch": "Ch6",
        "q": "一般 TLB 的大小範圍通常多大？為何某些 TLB 項目會被設為「Wired Down」？",
        "source": "OS-ch06.ppt Slide 41 [TLB Size & Wired Down]",
        "a": """<ul>
  <li>TLB 屬於昂貴的硬體關聯式快取（Associative Memory），典型大小僅 <strong>64 ~ 1,024 個項目</strong>。</li>
  <li><strong>Wired Down (永久鎖定)</strong>：針對作業系統核心關鍵頁面，鎖定於 TLB 中禁止被替換，確保核心常式享有永久高速位址轉換。</li>
</ul>"""
    },
    {
        "id": "q43",
        "priority": 3,
        "ch": "Ch6",
        "q": "分頁表存放在哪裡？PTBR 與 PTLR 各記錄什麼？Valid-Invalid Bit 無法完全取代 PTLR 嗎？",
        "source": "OS-ch06.ppt Slide 39, 44~45 [PTBR, PTLR & Valid-Invalid Bit]",
        "a": """<ul>
  <li>分頁表通常存放在<strong>主記憶體 (Main Memory)</strong> 中。</li>
  <li><strong>PTBR (Page-Table Base Register)</strong>：指向目前行程分頁表的起始位址（Context Switch 僅需切換 PTBR 值）。</li>
  <li><strong>PTLR (Page-Table Length Register)</strong>：記錄分頁表的長度／項目數，可節省不滿最大虛擬空間行程的表格記憶體浪費。</li>
</ul>"""
    },
    {
        "id": "q44",
        "priority": 3,
        "ch": "Ch6",
        "q": "為什麼「64-bit 分頁表」若用 3 層或 4 層仍不夠理想？Clustered Page Table 的特色？",
        "source": "OS-ch06.ppt Slide 53~55 [64-bit & Clustered Page Tables]",
        "a": """<ul>
  <li>即使 3 層分頁，第 2 層外層表仍高達 <code>2³⁴ bytes</code>（16 GB），且未命中 TLB 需多次記憶體查表。</li>
  <li><strong>Clustered Page Table (叢集分頁表)</strong>：為 Hashed Page Table 的 64-bit 變體，差別在於<strong>每個雜湊項目同時對應多個連續頁面（如 16 頁）</strong>，極適合稀疏位址空間（Sparse Address Spaces）。</li>
</ul>"""
    },
    {
        "id": "q45",
        "priority": 3,
        "ch": "Ch6",
        "q": "Pure Segmentation vs. Pure Paging 的 4 維度速查對比（定址維度、大小決定者、碎裂、共享保護）？",
        "source": "OS-ch06.ppt Slide 24~38",
        "a": """<ol>
  <li><strong>定址維度</strong>：Segmentation 為<strong>二維</strong> <code>&lt;s, d&gt;</code>；Paging 對程式設計師為<strong>一維</strong>（硬體切 <code>&lt;p, d&gt;</code>）。</li>
  <li><strong>區塊大小</strong>：Segmentation 可變長（程式/編譯器決定）；Paging <strong>固定 2 的次方</strong>（硬體決定）。</li>
  <li><strong>碎裂</strong>：Segmentation <strong>外部碎裂</strong>；Paging <strong>內部碎裂</strong>（最後一頁平均半頁）。</li>
  <li><strong>保護與共享</strong>：Segmentation 依語意模組劃分，保護/共享極直覺自然。</li>
</ol>"""
    },
    {
        "id": "q46",
        "priority": 3,
        "ch": "Ch7",
        "q": "指令重啟難題 (Instruction Restart) 為何會發生於 Block Move 指令？如何解決？",
        "source": "OS-ch07.ppt Slide 15~16 [Restarting Instructions]",
        "a": """若一條 <code>block move</code>（複製記憶體區塊）指令橫跨頁面邊界，在寫入目的地頁面的半途中觸發 Page Fault，且來源與目的地區塊<strong>彼此重疊</strong>，直接重啟指令可能讀到已被改寫的資料！<br>
<em>解法</em>：硬體在修改任何位置之前先試存取兩端頁面確認不會 Fault，或透過臨時暫存器保存被修改位置的原始狀態以便復原。"""
    },
    {
        "id": "q47",
        "priority": 3,
        "ch": "Ch7",
        "q": "Working Set 近似追蹤法 (Slide 53)：間隔計時器 + Reference Bit 的運作與為何「不完全精準」？",
        "source": "OS-ch07.ppt Slide 53 [Keeping Track of the Working Set]",
        "a": """<ul>
  <li><strong>例（<code>Δ = 10,000</code>）</strong>：每 <code>5,000</code> 時間單位觸發計時中斷，將所有頁的 Reference Bit 複製進記憶體的 <strong>2 bits 歷史欄</strong>並清零。只要任一位元 = 1 → 判定在 Working Set 內。</li>
  <li><strong>為何不精準</strong>：無法區分某頁是在該 5,000 單位區間的「第 1 次」還是「第 4,999 次」被存取（誤差最高達 5,000）。</li>
  <li><strong>改良</strong>：提高取樣頻率（如用 10 bits、每 1,000 時間單位中斷一次）。</li>
</ul>"""
    },
    {
        "id": "q48",
        "priority": 3,
        "ch": "Ch7",
        "q": "Slab Allocator 中 Slab 的三種狀態為何？配置新物件時優先從哪個狀態取用？",
        "source": "OS-ch07.ppt Slide 59~60 [Slab Allocation]",
        "a": """<ul>
  <li><strong>三種狀態</strong>：<strong><code>Full</code></strong>（全滿）、<strong><code>Partial</code></strong>（部分已用、部分空閒）、<strong><code>Empty</code></strong>（全空）。</li>
  <li><strong>配置順序</strong>：優先從 <strong><code>Partial</code></strong> 取用 → 若無則從 <strong><code>Empty</code></strong> 取用 → 若連 Empty 都沒有，才向系統申請配置新的 Slab。</li>
</ul>"""
    },
    {
        "id": "q49",
        "priority": 3,
        "ch": "Ch7",
        "q": "Zero-Fill-on-Demand (ZFOD) 與 Demand Paging 在行程堆疊／堆積 (Stack / Heap) 擴張時的角色？",
        "source": "OS-ch07.ppt Slide 19 [Demand Paging Optimizations]",
        "a": """配置新的空白頁面給行程時，為避免洩漏前一個行程殘留在 Frame 中的敏感資料，OS 會在頁面首次被存取時才將其內容全部清零（Zero-fill-on-demand），同時兼顧安全性與延遲分配效率。"""
    },
    {
        "id": "q50",
        "priority": 3,
        "ch": "Ch8",
        "q": "磁帶 (Magnetic Tape) 的隨機存取速度與現代主要用途？",
        "source": "OS-ch08.ppt Slide 9 [Magnetic Tape]",
        "a": """<ul>
  <li>隨機存取速度比硬碟慢約 <strong>1,000 倍</strong>；但循序傳輸速率高（≥ 140 MB/s）。</li>
  <li>主要用途：<strong>長期備份 (Backup)</strong>、冷資料封存與跨系統巨量資料搬運（LTO、T10000）。</li>
</ul>"""
    },
    {
        "id": "q51",
        "priority": 3,
        "ch": "Ch8",
        "q": "什麼是「磁碟頻寬 (Disk Bandwidth)」？為何排程演算法通常寫成 OS 獨立模組？",
        "source": "OS-ch08.ppt Slide 16, 27 [Disk Bandwidth & Selecting Algorithm]",
        "a": """<ul>
  <li><strong>Disk Bandwidth</strong> ＝ <code>總傳輸位元組數 ÷ (第一個請求發出至最後一個傳輸完成之總時間)</code>。</li>
  <li>因最佳排程會隨請求負載型態與檔案配置方式改變，寫成<strong>獨立模組</strong>可方便系統管理員或 OS 動態替換（預設通常選 <strong>SSTF 或 LOOK</strong>）。</li>
</ul>"""
    },
    {
        "id": "q52",
        "priority": 3,
        "ch": "Ch8",
        "q": "RAID 三大附加企業功能：Snapshot (快照)、Replication (異地抄寫) 與 Hot Spare (熱備援碟)？",
        "source": "OS-ch08.ppt Slide 32 [Other RAID Features]",
        "a": """<ul>
  <li><strong>Snapshot (快照)</strong>：記錄檔案系統在某一時間點改變前的檢視狀態（利於快速還原）。</li>
  <li><strong>Replication (異地抄寫)</strong>：跨獨立站點自動複製寫入（分同步/非同步，用於災難復原 Disaster Recovery）。</li>
  <li><strong>Hot Spare (熱備援碟)</strong>：平時閒置待命，一旦陣列有硬碟故障立刻自動頂替並重建資料，顯著<strong>縮短 MTTR</strong>。</li>
</ul>"""
    },
    {
        "id": "q53",
        "priority": 3,
        "ch": "Ch8",
        "q": "RAID 本身「無法」偵測或防止什麼問題？Solaris ZFS 的兩大突破性設計？",
        "source": "OS-ch08.ppt Slide 33~35 [ZFS Extensions]",
        "a": """<ul>
  <li><strong>RAID 的盲點</strong>：只能防範「整顆硬碟故障」，<strong>無法偵測靜默資料損毀 (Silent Data Corruption) 或其他邏輯錯誤</strong>。</li>
  <li><strong>Solaris ZFS 兩大突破</strong>：
    <ol>
      <li><strong>全路徑 Checksums</strong>：將所有 Data 與 Metadata 的校驗碼存放在父指標中，能偵測並自動修正損毀。</li>
      <li><strong>Pooled Storage (儲存池)</strong>：移除傳統 Volume 與 Partition，像 <code>malloc/free</code> 一樣讓多個檔案系統彈性共享同一磁碟池。</li>
    </ol>
  </li>
</ul>"""
    },
    {
        "id": "q54",
        "priority": 3,
        "ch": "Ch8",
        "q": "Head Crash (磁頭撞擊) 定義？為何磁碟的 OS 排程未必完全主宰實際讀寫順序？",
        "source": "OS-ch08.ppt Slide 3, 27 [Head Crash & Drive Controller Queuing]",
        "a": """<ul>
  <li><strong>Head Crash</strong>：讀寫磁頭直接接觸高速旋轉的磁盤表面，造成物理刮傷與永久資料毀損。</li>
  <li><strong>OS 排程限制 (Slide 27)</strong>：現代硬碟控制器本身內建小型緩衝區與內部佇列，會自行重排請求順序；且 OS 難以精確得知磁盤目前的旋轉角度（Rotational Latency）。</li>
</ul>"""
    }
]

print(f"Total OS final exam items: {len(items)}")

ch_counts = {"Ch6": 0, "Ch7": 0, "Ch8": 0}
p_counts = {1: 0, 2: 0, 3: 0}
for it in items:
    ch_counts[it["ch"]] = ch_counts.get(it["ch"], 0) + 1
    p_counts[it["priority"]] += 1

print("Chapter counts:", ch_counts)
print("Priority counts:", p_counts)

html_template = """<!DOCTYPE html>
<html lang="zh-TW">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>OS 期末背誦表 · 作業系統期末核心考點速記卡 (Ch6~Ch8)</title>
  <style>
    :root {
      --bg: #f8fafc;
      --card-bg: #ffffff;
      --border: #e2e8f0;
      --border-hover: #cbd5e1;
      --text: #0f172a;
      --text-muted: #64748b;
      --primary: #2563eb;
      --primary-hover: #1d4ed8;
      --primary-light: #eff6ff;
      --success: #10b981;
      --accent-ch6: #2563eb;
      --accent-ch7: #7c3aed;
      --accent-ch8: #0d9488;
    }

    * { box-sizing: border-box; margin: 0; padding: 0; }

    body {
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, "PingFang TC", "Microsoft JhengHei", sans-serif;
      background: var(--bg);
      color: var(--text);
      line-height: 1.55;
      padding: 32px 16px 80px 16px;
    }

    .container { max-width: 980px; margin: 0 auto; }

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
      color: #1e40af;
      background: #eff6ff;
      border: 1px solid #bfdbfe;
      border-left: 4px solid #2563eb;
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
      padding: 12px 0 16px 0;
      border-bottom: 1px solid rgba(226, 232, 240, 0.85);
      margin-bottom: 24px;
    }

    .controls-row { display: flex; flex-wrap: wrap; gap: 8px; align-items: center; margin-bottom: 12px; }

    .btn {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 7px 13px;
      font-size: 13px;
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

    .btn-ch.active[data-ch="Ch6"] { background: var(--accent-ch6); border-color: var(--accent-ch6); }
    .btn-ch.active[data-ch="Ch7"] { background: var(--accent-ch7); border-color: var(--accent-ch7); }
    .btn-ch.active[data-ch="Ch8"] { background: var(--accent-ch8); border-color: var(--accent-ch8); }

    .search-box { flex: 1; min-width: 180px; position: relative; }
    .search-input {
      width: 100%;
      padding: 7px 14px 7px 32px;
      font-size: 13.5px;
      border-radius: 20px;
      border: 1px solid var(--border);
      background: #ffffff;
      outline: none;
    }
    .search-input:focus { border-color: var(--primary); box-shadow: 0 0 0 2px rgba(37, 99, 235, 0.15); }
    .search-icon { position: absolute; left: 11px; top: 50%; transform: translateY(-50%); color: #94a3b8; font-size: 13px; pointer-events: none; }

    .progress-container { display: flex; align-items: center; gap: 12px; font-size: 13px; font-weight: 500; color: #475569; }
    .progress-bar-bg { flex: 1; height: 8px; background: #e2e8f0; border-radius: 999px; overflow: hidden; }
    .progress-bar-fill { height: 100%; width: 0%; background: linear-gradient(90deg, #2563eb, #10b981); border-radius: 999px; transition: width 0.3s cubic-bezier(0.4, 0, 0.2, 1); }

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
    .card.memorized { background: #f8fafc; border-color: #cbd5e1; opacity: 0.85; }
    .card.memorized .card-question { color: #64748b; }

    .card-top { display: flex; align-items: center; gap: 12px; cursor: pointer; }
    .q-num { font-size: 12px; font-weight: 700; color: #64748b; min-width: 30px; flex-shrink: 0; }

    .ch-badge { font-size: 11px; font-weight: 700; padding: 2px 8px; border-radius: 6px; flex-shrink: 0; letter-spacing: 0.3px; }
    .ch-badge.Ch6 { background: #dbeafe; color: #1e40af; }
    .ch-badge.Ch7 { background: #ede9fe; color: #5b21b6; }
    .ch-badge.Ch8 { background: #ccfbf1; color: #115e59; }

    .card-question { flex: 1; font-size: 14.5px; font-weight: 600; color: #1e293b; line-height: 1.45; user-select: text; }
    .card-actions { display: flex; align-items: center; gap: 10px; flex-shrink: 0; }

    .reveal-btn { font-size: 12px; font-weight: 500; color: var(--primary); background: var(--primary-light); border: 1px solid #dbeafe; padding: 4px 10px; border-radius: 6px; cursor: pointer; }
    .reveal-btn:hover { background: #dbeafe; }

    .check-btn { width: 24px; height: 24px; border-radius: 50%; border: 2px solid #cbd5e1; background: #ffffff; cursor: pointer; display: flex; align-items: center; justify-content: center; padding: 0; color: transparent; transition: all 0.15s ease; }
    .check-btn:hover { border-color: #10b981; }
    .card.memorized .check-btn { background: #10b981; border-color: #10b981; color: #ffffff; }

    .card-answer { margin-top: 12px; padding-top: 12px; border-top: 1px dashed #e2e8f0; font-size: 13.5px; color: #334155; line-height: 1.65; display: none; }
    .card-answer.visible { display: block; animation: fadeIn 0.15s ease-out; }
    @keyframes fadeIn { from { opacity: 0; transform: translateY(-4px); } to { opacity: 1; transform: translateY(0); } }

    .card-answer ul, .card-answer ol { padding-left: 20px; margin: 6px 0; }
    .card-answer li { margin-bottom: 4px; }
    .card-answer code { font-family: Consolas, Monaco, "Courier New", monospace; font-size: 12.5px; background: #f1f5f9; color: #0f172a; padding: 1px 5px; border-radius: 4px; border: 1px solid #e2e8f0; }

    .source-tag { display: flex; align-items: flex-start; gap: 8px; background: #f8fafc; border-left: 3px solid #3b82f6; border-radius: 4px; padding: 7px 12px; margin-bottom: 12px; font-size: 12px; color: #334155; }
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
    <div class="breadcrumbs">作業系統 (Operating Systems) · 115-1 期末考 · CH6 · CH7 · CH8</div>
    <h1 class="title">OS 期末背誦表</h1>
    <div class="exam-banner">
      <span>🗓️ 考試時間：2026-12-24 (四) 09:10</span>
      <span>📍 教室：志希館 I-204</span>
      <span>📚 範圍：Ch6 (主記憶體) · Ch7 (虛擬記憶體) · Ch8 (大量儲存與 RAID)</span>
      <span>📖 教材：OS-ch06~08.ppt (Silberschatz 恐龍書體系)</span>
    </div>
    <div class="description">
      只收錄「<strong>考卷必考計算、申論步驟與最易扣分邊界陷阱</strong>」：MMU/Limit、TLB EAT、多層與倒置分頁表、Page Fault 六步、Demand Paging EAT 單位換算、Belady 異常、Clock `(r,m)` 順位、Thrashing 與工作集、Buddy/Slab、磁碟存取與排程手算、RAID 0~6 / 10 vs 01 存活機率與 MTTDL。<strong>第一優先（21 題）未背熟前請勿往下跳</strong>。<br>
      開啟「<strong>遮住答案</strong>」後先默背再展開對照；背熟按右側圓圈打勾（進度自動儲存於本機）。
    </div>

    <div class="toolbar-wrapper">
      <div class="controls-row">
        <button class="btn active" id="btnToggleHide" onclick="toggleHideAll()">遮住答案</button>
        <button class="btn" id="btnToggleHideMemorized" onclick="toggleHideMemorized()">隱藏已背熟</button>
        <span style="border-left: 1px solid #cbd5e1; height: 20px; margin: 0 4px;"></span>
        <button class="btn btn-ch active" data-ch="all" onclick="filterChapter('all')">全部 (<span id="countAll">__TOTAL__</span>)</button>
        <button class="btn btn-ch" data-ch="Ch6" onclick="filterChapter('Ch6')">Ch6 (__C6__)</button>
        <button class="btn btn-ch" data-ch="Ch7" onclick="filterChapter('Ch7')">Ch7 (__C7__)</button>
        <button class="btn btn-ch" data-ch="Ch8" onclick="filterChapter('Ch8')">Ch8 (__C8__)</button>

        <div class="search-box">
          <span class="search-icon">🔍</span>
          <input type="text" class="search-input" id="searchInput" placeholder="搜尋公式、演算法、RAID 或頁碼..." oninput="filterSearch()">
        </div>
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
        <h2 class="section-title">🔥 第一優先：必考計算公式、申論流程與高危陷阱</h2>
        <span class="section-desc">配分最高、手寫流程題、必背公式與常見計算失分陷阱</span>
        <span class="section-badge-counter" id="badgeP1">0 / __P1__</span>
      </div>
      <div class="card-list" id="listP1"></div>
    </div>

    <div class="section-block" id="secP2">
      <div class="section-header">
        <h2 class="section-title">⭐ 第二優先：簡答定義、硬體機制與核心架構對比</h2>
        <span class="section-desc">名詞定義、管理策略與 NAS/SAN/Stable-Storage 等架構重點</span>
        <span class="section-badge-counter" id="badgeP2">0 / __P2__</span>
      </div>
      <div class="card-list" id="listP2"></div>
    </div>

    <div class="section-block" id="secP3">
      <div class="section-header">
        <h2 class="section-title">💡 第三優先：講義補充細節、實務權衡與是非題常客</h2>
        <span class="section-desc">投影片延伸數字、ZFS、工作集近似追蹤與易忽略邊角考點</span>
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
        const saved = localStorage.getItem('os_final_recitation_checks_v1');
        if (saved) checkedState = JSON.parse(saved);
      } catch (e) { checkedState = {}; }
    }

    function saveStorage() {
      try {
        localStorage.setItem('os_final_recitation_checks_v1', JSON.stringify(checkedState));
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
    .replace("__TOTAL__", str(len(items)))
    .replace("__C6__", str(ch_counts.get("Ch6", 0)))
    .replace("__C7__", str(ch_counts.get("Ch7", 0)))
    .replace("__C8__", str(ch_counts.get("Ch8", 0)))
    .replace("__P1__", str(p_counts[1]))
    .replace("__P2__", str(p_counts[2]))
    .replace("__P3__", str(p_counts[3]))
)

out_dir = "c:/Users/Cupid/Downloads/Study-space/Study_Materials/作業系統"
html_path = os.path.join(out_dir, "OS_期末背誦表.html")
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
    "# OS 期末背誦表 (Operating Systems Final Exam Active Recall Sheet)",
    "",
    "> 📚 **課程名稱**：作業系統 (Operating Systems) — 陳以錚 教授 (NCU IM, Silberschatz 恐龍書體系)  ",
    "> 🗓️ **考試時間**：**2026-12-24 (四) 09:10**（志希館 I-204）  ",
    f"> 🎯 **期末考範圍**：**Ch6 (主記憶體管理)、Ch7 (虛擬記憶體管理)、Ch8 (大量儲存與 RAID)**（共 **{len(items)} 題**）  ",
    "> 💡 **互動模式**：建議於 Task Commander 或瀏覽器開啟互動網頁：[OS_期末背誦表.html](./OS_期末背誦表.html)  ",
    "",
    "---",
    "",
    "## 📌 使用方法與考前衝刺策略",
    "",
    "1. **核心原則**：只收錄「考場必考公式、申論流程、PPT 原題數值與最易扣分邊界條件」。",
    f"2. **優先級刷題法**：**第一優先 (P1) {p_counts[1]} 題**為最高頻計算與申論核心，未熟練前勿跳題。",
    "3. **主動回想 (Active Recall)**：所有答案預設摺疊於 `<details>` 中，務必先默寫再展開核對。",
    "4. **勘誤校註**：`Q21` 已註記 `OS-ch08.ppt Slide 21` 原版圖註 208 與實際算式 `53 + 183 = 236` 之差異，並修正了舊教材練習題解答中兩處選項筆誤（Ch6 2-Q2 應為 D、Ch6 4-Q2 應為 B）。",
    "",
    "---",
    "",
    "## 📑 目錄導覽 (Table of Contents)",
    "",
    "### ⚡ 快速跳轉分區",
    "",
    f"- [🔥 第一優先：必考計算公式、申論流程與高危陷阱 (Q1 ~ Q{p1_end})](#第一優先必考計算公式申論流程與高危陷阱)",
    f"- [⭐ 第二優先：簡答定義、硬體機制與核心架構對比 (Q{p2_start} ~ Q{p2_end})](#第二優先簡答定義硬體機制與核心架構對比)",
    f"- [💡 第三優先：講義補充細節、實務權衡與是非題常客 (Q{p3_start} ~ Q{p3_end})](#第三優先講義補充細節實務權衡與是非題常客)",
    "",
    f"### 📋 全 {len(items)} 題總覽索引表",
    "",
    "| 題號 | 優先級 | 章節 | 核心問題 / 考點摘要 | 講義出處 (Slide) |",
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
    (1, "第一優先：必考計算公式、申論流程與高危陷阱", "配分最高、手寫流程題、必背公式與常見計算失分陷阱"),
    (2, "第二優先：簡答定義、硬體機制與核心架構對比", "名詞定義、管理策略與 NAS/SAN/Stable-Storage 等架構重點"),
    (3, "第三優先：講義補充細節、實務權衡與是非題常客", "投影片延伸數字、ZFS、工作集近似追蹤與易忽略邊角考點"),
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

md_path = os.path.join(out_dir, "OS_期末背誦表.md")
with open(md_path, "w", encoding="utf-8") as f:
    f.write("\n".join(md_lines))
print(f"Generated: {md_path}")

