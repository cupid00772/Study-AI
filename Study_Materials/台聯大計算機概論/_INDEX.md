# 台聯大 A4 計算機概論 (Computer Science) — 完整講義總覽

> 📅 生成日期：2026-12-24  
> 🎯 目標校系：116 學年度台聯大 A4（清大資工 `405`，權重 $\times 2$，115 實考 `80` → 目標 `90–95+`）  
> 📂 參考來源：
> - Notability 筆記庫（47 份計概 PDF、360 頁、313 題、276 觀念、170 勘誤）：[Notability_CS_Question_Bank.md](./../../Reference/Transfer/Notability_PDF_計概/Notability_CS_Question_Bank.md)
> - 近 10 屆台聯大 A4 考古題（105–115，共 10 份實考卷／**256 題**；110 年疫情停辦筆試）：[歷屆計算機概論_OCR_cache.md](./../../Reference/Transfer/台聯大考古題/計算機概論/歷屆計算機概論_OCR_cache.md)
> - 115 精校詳解與個人診斷：[115_Detailed_Answers.md](./../../Test_Bank/Exam_paper/Transfer/115_Detailed_Answers.md)｜[116 考情評估報告](./../../Reference/Transfer/台聯大考古題/116_台聯大A4_清大資工_近六年考情評估與個人診斷報告.md)｜[Learning_Status.md](./../../Test_Bank/Exam_paper/Transfer/計算機概論/Learning_Status.md)
> - 105 詳解參考：[105_Computer_Science_A4_804.md](./../../Test_Bank/Solutions/105_Computer_Science_A4_804.md)
>
> 📄 講義總規模：**9 章**｜**79 節**｜**222 題原創驗算練習題**（`Easy: 2` / `Medium: 116` / `Hard: 104`）｜**170 / 170 處原筆記勘誤全數整合**｜約 `1.03 MB` / `11,629` 行

---

## 一、章節目錄與總規模

| 章節 | 講義主題 | 節數 | 練習題 (E/M/H) | 引用原筆記勘誤 | 近 10 屆主責題數 (出現率) | 連結 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **Chapter 1** | 資料表示與數位邏輯 (Data Rep & Logic) | 9 | 27 (2/17/8) | 20 處 | 36 題 (9/10) | [開啟](./Chapter_1_教材.md) |
| **Chapter 2** | 計算機組織與記憶體階層 (COA, Cache & I/O) | 9 | 23 (0/13/10) | 15 處 | 23 題 (9/10) | [開啟](./Chapter_2_教材.md) |
| **Chapter 3** | 作業系統 (Operating Systems) | 9 | 27 (0/14/13) | 24 處 | 24 題 (10/10) | [開啟](./Chapter_3_教材.md) |
| **Chapter 4** | C / C++ 程式追蹤、OOP 與 Java | 9 | 24 (0/9/15) | 25 處 | 44 題 (10/10) | [開啟](./Chapter_4_教材.md) |
| **Chapter 5** | 資料結構 (Data Structures) | 10 | 28 (0/14/14) | 29 處 | 32 題 (9/10) | [開啟](./Chapter_5_教材.md) |
| **Chapter 6** | 演算法、複雜度與計算理論 (含 P vs NP & TM) | 9 | 25 (0/12/13) | 17 處 | 31 題 (9/10) | [開啟](./Chapter_6_教材.md) |
| **Chapter 7** | 計算機網路原理 (Computer Networks) | 9 | 24 (0/13/11) | 19 處 | 31 題 (9/10) | [開啟](./Chapter_7_教材.md) |
| **Chapter 8** | 資料庫系統與資訊安全 (DB & InfoSec) | 9 | 26 (0/14/12) | 20 處 | 16 題 (10/10) | [開啟](./Chapter_8_教材.md) |
| **Chapter 9** | 系統軟體、軟工、圖學與 AI 專題 | 6 | 18 (0/10/8) | 4 處 | 19 題 (6/10) | [開啟](./Chapter_9_教材.md) |
| **合計** | **全 9 章完整覆蓋 Notability 47 PDF + 10 屆考古題** | **79** | **222 (2/116/104)** | **170 唯一處**\* | **256 題 (100%)** | — |

> \*註：部分跨章勘誤（如 `NB-CS-ERR-003` Write-back、`NB-CS-ERR-055` UML、`NB-CS-ERR-167` 組合數/二元樹）同時被兩個相關章節引用，去重後共涵蓋 **`NB-CS-ERR-001` ～ `NB-CS-ERR-170` 全部 170 處**，零遺漏。

---

## 二、近 10 屆台聯大 A4 完整考頻矩陣 (105–115，共 256 題)

> 以下採用**互斥主責歸類**（每題歸入 1 個主要章節），確保合計精確等於 10 份實考卷總題數 **256 題**（110 年停辦筆試改書審）。跨章考點如 `107 Q26` Huffman（Ch5/Ch6）、`108 Q22` PL/Compiler（Ch4/Ch9）、`106 Q5` Distributed（Ch3/Ch9）、`107 Q25` Turing Machine（Ch2/Ch6）皆已在對應章節雙向交叉連結。

| 章節 | 105 (30) | 106 (26) | 107 (30) | 108 (30) | 109 (25) | 111 (25) | 112 (20) | 113 (25) | 114 (25) | 115 (20) | 合計題數 | 出現率 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :---: | :---: |
| **Ch1 資料表示與邏輯** | 1,2,3,4,10 | — | 1,2,3,4,5,6 | 11–15,26 | 4,5,7,21 | 1,2,10,14,19 | 1,9,20 | 15,16 | 2,9,12 | 1,2 | **36** | 90% |
| **Ch2 計組/Cache/I/O** | 7 | — | 7,8,11,20,22 | 2 | 1,2 | 3,4,6,12,16,20,21 | 2 | 17 | 10,15,18 | 3,4 | **23** | 90% |
| **Ch3 作業系統** | 5 | 5,23,24,25 | 9,10,19,30 | 1 | 3 | 7,24 | 3,5,8,19 | 7 | 3,20 | 5,6,12,14 | **24** | **100%** |
| **Ch4 C/C++/OOP/Java** | 12–16,25–28 | 13,15,20,26 | 16–18,28 | 22–24 | 9–13 | 22,23,25 | 4 | 2–4,18–20,25 | 11,16,21–25 | 13 | **44** | **100%** |
| **Ch5 資料結構** | 6,23,24,29,30 | 1,4,16,17,21,22 | 13,27 | 18,27 | 8,14–18,20 | — | 10,13,14 | 5,22,24 | 8 | 8,9,11 | **32** | 90% |
| **Ch6 演算法/複雜度/TM** | 17–20,22 | 2,3,14 | 12,24–26 | 9,10,17,25,28 | 19 | — | 11,17 | 8,11,13,14,21,23 | 1,13 | 10,15,19 | **31** | 90% |
| **Ch7 網路原理** | 8,9,11 | 8–12,19 | 21,23,29 | 3,4,21 | 22,24 | 8,9,11 | 6,7,12,18 | — | 4,5,6,14 | 7,18,20 | **31** | 90% |
| **Ch8 資料庫與資安** | 21 | 18 | 15 | 7,8 | 25 | 15,18 | 15,16 | 9 | 7,17,19 | 16,17 | **16** | **100%** |
| **Ch9 系統軟體/軟工/圖學/AI** | — | 6,7 | 14 | 5,6,16,19,20,29,30 | 6,23 | 5,13,17 | — | 1,6,10,12 | — | — | **19** | 60% |

> 📊 **命題趨勢判讀**：
> 1. **三大 100% 必考柱石**：**Ch3 OS**、**Ch4 C/C++/OOP**、**Ch8 DB/資安**（連續 10 屆無缺席）。
> 2. **題量之王**：**Ch4（44 題）** 遠超其他章節，且 113–114 深水年都大量仰賴 C/C++ 指標、`volatile`/`static`、多載、`std::move`/RVO 與動態/靜態綁定拉開鑑別度。
> 3. **奇襲輪動風險**：**Ch9（19 題）** 雖於 114–115 掛零，但曾在 108 佔 7 題、113 佔 4 題（Compiler/Interpreter、Design Pattern、Gouraud/Phong、Meta-reasoning），116 **不可放掉**。
> 4. **105–108 為「單選＋多選（倒扣）」**，**109 起全數轉為「純單選 5 選 1（不倒扣）」**（題數 20 或 25 題，每題 5 或 4 分）；**112 年為中文命題，其餘 9 屆皆為英文命題**，故本套講義維持「中文解說＋英文術語」雙語策略。

---

## 三、115 實考個人失誤 5 題急救索引（80 → 92+ 最直接槓桿）

| 115 題號 | 所屬章節 | 考場誤選原因 | 唯一正解與防呆鐵則 | 直達章節 |
| :---: | :---: | :--- | :--- | :---: |
| **Q7** | Ch7 網路 | 誤以為 Ethernet Preamble 攜帶目的 MAC | **時鐘同步 (Clock synchronization)**；7B Preamble + 1B SFD | [Ch7 §4](./Chapter_7_教材.md#sec-4) |
| **Q8** | Ch5 資料結構 | 粗心看漏 `->next` 誤選 `newNode = p->next` | **先連後斷**：`newNode->next = p->next; p->next = newNode;` | [Ch5 §2](./Chapter_5_教材.md#sec-2) |
| **Q11** | Ch5 資料結構 | 混淆 Predecessor (10) 與 Successor (25) | **Successor = 右子樹最小 (25)**；Predecessor = 左子樹最大 (10) | [Ch5 §6](./Chapter_5_教材.md#sec-6) |
| **Q18** | Ch7 網路 | 出網封包 Source IP 留成私網 `192.168.1.10:5000` | 出網改 **Source = NAT Public `203.0.113.8:40001`**，Dest 維持外部伺服器 | [Ch7 §6](./Chapter_7_教材.md#sec-6) |
| **Q19** | Ch6 演算法 | 誤背 `NP = Non-polynomial`（另見原筆記 `ERR-168` 寫成「驗證久」） | **NP = Nondeterministic Polynomial（多項式可驗證）**；$P \subseteq NP$ | [Ch6 §8](./Chapter_6_教材.md#sec-8) |

---

## 四、跨章節知識關聯圖

```mermaid
graph TD
    CH1["Chapter 1: 資料表示與邏輯<br>(補數/IEEE 754/K-map/RCL)"]
    CH2["Chapter 2: 計組與記憶體階層<br>(定址/Cache/MMIO/DMA/RAID)"]
    CH3["Chapter 3: 作業系統<br>(Process/fork/RMS/Deadlock/VM)"]
    CH4["Chapter 4: C/C++/OOP/Java<br>(指標/static/virtual/RVO/Scheme)"]
    CH5["Chapter 5: 資料結構<br>(LL/Stack/BST/Heap/Hash/AVL)"]
    CH6["Chapter 6: 演算法與計算理論<br>(Master Thm/Sort/Graph/P vs NP/TM)"]
    CH7["Chapter 7: 計算機網路<br>(Ethernet/CIDR/NAT/IPv6/TCP-UDP)"]
    CH8["Chapter 8: 資料庫與資安<br>(NF/SQL/ACID/CAP/RSA/Hybrid/MAC)"]
    CH9["Chapter 9: 系統軟體/軟工/圖學/AI<br>(Compiler/Testing/GoF/Shading/AI)"]

    CH1 --> CH2
    CH1 --> CH4
    CH1 -->|"XOR/OTP/CRC"| CH7
    CH1 -->|"Lossy/Lossless 壓縮"| CH9
    CH2 -->|"位址/TLB/DMA/Disk"| CH3
    CH2 -->|"2D Cache Miss"| CH5
    CH2 -->|"圖靈機概念"| CH6
    CH3 -->|"fork/volatile/IPC"| CH4
    CH4 -->|"指標實作結構"| CH5
    CH4 -->|"編譯階段/OOP/UML"| CH9
    CH5 -->|"MST/Shortest Path/Huffman"| CH6
    CH5 -->|"B-Tree Index"| CH8
    CH7 -->|"DNS/TLS/DDoS/VPN/MITM"| CH8
    CH6 -->|"複雜度下界/NPC/密碼學基礎"| CH8

    click CH1 href "./Chapter_1_教材.md" "開啟 Chapter 1"
    click CH2 href "./Chapter_2_教材.md" "開啟 Chapter 2"
    click CH3 href "./Chapter_3_教材.md" "開啟 Chapter 3"
    click CH4 href "./Chapter_4_教材.md" "開啟 Chapter 4"
    click CH5 href "./Chapter_5_教材.md" "開啟 Chapter 5"
    click CH6 href "./Chapter_6_教材.md" "開啟 Chapter 6"
    click CH7 href "./Chapter_7_教材.md" "開啟 Chapter 7"
    click CH8 href "./Chapter_8_教材.md" "開啟 Chapter 8"
    click CH9 href "./Chapter_9_教材.md" "開啟 Chapter 9"
```

---

## 五、116 抗遺忘複習優先序（對齊 `Learning_Status.md` 半衰期）

| 優先級 | 章節 | 目前狀態 | 建議半衰期 | 衝刺順序與重點策略 |
| :---: | :--- | :---: | :---: | :--- |
| 🔴 **P0** | Ch6 演算法 (`§8 P vs NP`) | 🔴 脆化 | **3 天** | 優先清零 `P vs NP`、`ERR-168`、`Master Thm` 延伸與圖論五演算法差異 |
| 🔴 **P0** | Ch7 網路 (`§4, §6`) | 🔴 脆化 | **3 天** | 強制默寫 Ethernet Preamble、NAT 雙向轉換、`CIDR /26, /30`、IPv6 nibble `/60`、TCP Flags |
| 🔴 **P0** | Ch4 C/C++/OOP (`§2, §4–7`) | 🔴 波動 | **5 天** | 實戰手追 `static` 遞迴、`virtual` 綁定、預設參數歧義、`const T&` 重載、`std::move`/RVO |
| 🔴 **P0** | Ch5 資料結構 (`§2, §6, §9`) | 🔴 脆化 | **5 天** | 嚴格訓練看清 `->next` 欄位、BST Successor vs Predecessor、Heap 0/1-indexed、Linear Probing |
| 🟡 **P1** | Ch1 / Ch2 / Ch3 / Ch8 | 🟡 待喚醒 | **7 天** | 快速喚醒 IEEE 754 特殊值、Cache Tag/Index/Offset、Page Table、`fork()`、RMS、SQL `HAVING`、Hybrid/MAC |
| 🟢 **P2** | Ch9 系統軟體/軟工/圖學/AI | ⚪ 防禦 | **10–14 天** | 精讀速記表與速查卡片即可，防範 108/113 型輪動突襲（Interpreter、Factory Method、Phong/Gouraud） |

---

## 六、全科考前必背精選 20 條

1. **IEEE 754 Single (32-bit)**：`1 S | 8 E (Bias 127) | 23 M`（隱藏前導 `1.`）；`E=255, M=0` 為 `±Inf`，`E=255, M≠0` 為 `NaN`。
2. **2's Complement 溢位判定**：同號相加得異號；或硬體 $C_{\text{in,MSB}} \oplus C_{\text{out,MSB}} = 1$（符號擴充複製 **MSB**）。
3. **三條匯流排方向**：Address Bus **單向**；Data Bus 與 Control Bus **雙向**。
4. **Byte-addressable 定址位元與 Cache 切分**：$2^k\text{ B} \to k$ bits；$\text{Tag} = \text{AddrBits} - \text{IndexBits} - \text{OffsetBits}$；Index 依 **Set 數** 決定（非總容量指數）。
5. **Memory Hierarchy 速度與介質**：Register > SRAM (Cache, 不需 Refresh) > DRAM (Main Mem, 需 Refresh) > SSD > HDD > Tape。
6. **Disk Average Access Time** $= \text{Seek} + \frac{1}{2}\text{Rotational Time} + \text{Transfer}$；RAID 3 (Byte/Bit)/4 (Block) 獨立 Parity，RAID 5 分散 Parity，RAID 6 雙 Parity。
7. **Process 狀態轉移**：I/O 完成 → **Ready**、Timer interrupt → **Ready**；**絕無** Waiting → Running 直接轉移。
8. **Deadlock 四要件與避免**：Mutual Exclusion / Hold & Wait / No Preemption / Circular Wait（**不含 Starvation**）；RAG 多實例有 Cycle **不一定** Deadlock；Unsafe **不一定** Deadlock；保證不死結最少資源 $m_{\min} = \sum(Max_i - 1) + 1$。
9. **Page Table Size 與 Belady's Anomaly**：單層大小 $= 2^{VA - \text{offset}} \times \text{PTE size}$；**FIFO 與 Second Chance** 皆可能發生 Belady's Anomaly，**OPT / LRU** 為 Stack Algorithm 不會。
10. **C/C++ 四大殺手關鍵字**：`static`（跨呼叫保留狀態）、`volatile`（禁止最佳化，非 atomic/thread-safe）、`virtual`（啟用動態綁定與防子類解構洩漏）、`std::move(foo())`（破壞 RVO / Copy Elision，於 C++14 特別顯著）。
11. **Linked List 插入鐵則**：**先連後斷** — `newNode->next = p->next; p->next = newNode;`；看題時用筆圈出 `->next` 防止誤看。
12. **BST 刪除雙子節點**：**Inorder Successor = 右子樹最小值**；**Inorder Predecessor = 左子樹最大值**。
13. **二元樹與 Heap 公式**：第 $i$ 層最多 $2^{i-1}$、高 $k$ 最多 $2^k-1$、$n_0 = n_2 + 1$；Heap **0-indexed** 父節點 $\lfloor (i-1)/2 \rfloor$，**1-indexed** $\lfloor i/2 \rfloor$；Bottom-up BuildHeap 為 **$O(n)$**。
14. **排序與圖論複雜度黃金對照**：幾乎已排序選 **Insertion Sort** ($O(n)$)；Binary Search 樹高 $\lceil \log_2(n+1) \rceil$（用 $\log_2$ 非 $\ln$）；Dijkstra 不可負邊、Bellman-Ford 可負邊偵測負環、Floyd-Warshall **`k` 最外層**。
15. **P vs NP 終極鐵則**：**NP = Nondeterministic Polynomial（多項式時間可驗證）**，絕非 Non-polynomial；$P \subseteq NP$；$NPC \subseteq NP$（驗證快！）；若 $P \neq NP$ 則 $NPC \cap P = \emptyset$。
16. **Ethernet Preamble 與 802.11 CSMA/CA**：Preamble (7B) + SFD (1B) 用於 **時鐘同步**；802.11 有 IFS / Backoff / RTS-CTS / NAV，**沒有 CD**。
17. **CIDR / NAT / IPv6**：可用主機數 $2^{32-n}-2$（`/26` → 62）；NAT 出網改 **Source = Public IP:Port**、回程改 Dest = Private IP:Port；IPv6 無 Broadcast、淘汰 NAT 與 ARP（改 NDP）、`::` 限用一次、nibble 每 4 bits。
18. **TCP vs UDP 與 Email Port**：TCP 3-way (`SYN → SYN+ACK → ACK`)；Live streaming 用 **UDP**；SMTP(25 寄) / POP3(110 收) / IMAP(143 收) / DNS(53) / DHCP(67,68) / FTP(21 控制, 20 資料)；**Web-based Mail Client↔Web Server 用 HTTP(80)/HTTPS(443)**。
19. **SQL / 正規化 / 索引 / 交易**：`WHERE` 濾列、`HAVING` 濾群組；1NF(原子值) → 2NF(無部分相依) → 3NF(無遞移相依) → BCNF(決定因子皆超鍵)；範圍查詢建 **B-Tree Index**；ACID 之 A 為全做或全不做、C 為維持完整性；CAP 最多三選二。
20. **Hybrid Encryption / Digital Signature / MAC**：Hybrid = **對稱加密資料 + 收件者公鑰加密 Session Key**；Digital Signature = 完整性 + 認證 + 不可否認（**無**機密性）；MAC = 完整性 + 認證（**無**不可否認、**無**機密性）。

---

## 七、歷屆試題與原筆記已知瑕疵／勘誤高危提醒

> 以下為跨章節實作 Python / `g++` / `sqlite3` 驗算與直接調閱原卷 PDF 後確認之**高風險陷阱**（完整 170 處 Notability 勘誤請參閱各章末尾清冊）：

| 類別 | 來源編號 | 關鍵誤區 / 原卷瑕疵 | 經實測驗證之正確結論 |
| :--- | :--- | :--- | :--- |
| **原筆記致命勘誤** | `NB-CS-ERR-168` | `考前看.pdf` p.7 寫 NP-Complete「驗證久」 | NPC $\subseteq$ NP，**驗證快（多項式時間）**！ |
| **原筆記致命勘誤** | `NB-CS-ERR-014, 165` | `A(2,3)=29, A(3,2)=9` 寫反 | **`A(2,3)=9`、`A(3,2)=29`** |
| **原筆記致命勘誤** | `NB-CS-ERR-093` | NAT 圖內外網 IP 標籤相反 | LAN 私有 IP `192.168.x.x`、WAN 公開 IP |
| **原筆記致命勘誤** | `NB-CS-ERR-153` | 稱 Second Chance 不會有 Belady's Anomaly | 屬非 Stack Algorithm，**仍可能發生**（Python 已證 `6→7 PF`） |
| **原筆記致命勘誤** | `NB-CS-ERR-131` | Floyd-Warshall 把 `k` 放最內層 | **`k` 必須是最外層**（`for k -> for i -> for j`） |
| **原筆記致命勘誤** | `NB-CS-ERR-023, 024` | Control Bus 單向；DRAM 快、SRAM 慢 | Control Bus **雙向**；**SRAM 快於 DRAM** |
| **原筆記致命勘誤** | `NB-CS-ERR-138` | Binary Search 樹高用自然對數 `ln` | 必用 **$\log_2$**：$\lceil \log_2(n+1) \rceil$ |
| **原卷/舊詳解勘誤** | `105 Q4` | 舊 `105_Computer_Science_A4_804.md` 誤認 (A) 有打字錯 | 經重查原始 PDF 與 Python 驗算：`5.75 + 161.875 = 167.625`，精確吻合 **(A)** |
| **OCR 勘誤** | `106 Q14` | OCR 誤辨為 `j < t*i` | 原 PDF 為 **`j < i*i`**，正確複雜度為 **$\Theta(M^4) = O(N^4)$** |
| **原卷數學爭議** | `114 Q9` | 題幹假設 `0x73 + 0x94` 觸發 overflow | 實際 `+115 + (-108) = +7`，`Cin=Cout=1`，**`OF=0`**（詳見 [Ch1 §2](./Chapter_1_教材.md#sec-2)） |
| **原卷假設缺漏** | `114 Q19` | AES-256 100GB/hr 未寫單次操作 block size | 若按標準 16B/op 為 174 執行緒；選 (E) `2778` 需額外假設 `1B/op`（詳見 [Ch8 §8](./Chapter_8_教材.md#sec-8)） |
| **C++ 求值順序** | `114 Q25` | 題卷拆兩行 `cout` 印 `12 12` | 若合併為單一 `cout << f(3) << " " << f(2);`，在 C++14 右至左求值會得不同結果（詳見 [Ch4 §4](./Chapter_4_教材.md#sec-4)） |
| **未定義行為 UB** | `111 Q25` | `(*in--)++` 對單一變數位址減一 | x86 GCC 多數得 `50`，但 ISO C 中形成 `&c - 1` 屬 UB（詳見 [Ch4 §2](./Chapter_4_教材.md#sec-2)） |

---

## 八、與其他 Skills 的整合使用建議

本講義已完全產生完畢，接下來你可以：

1. **Mock Exam Generator**：依本講義各章範圍直接生成 116 台聯大 A4 全真模擬考卷＋詳解＋Task Commander 互動 `.exam.json`（例：「幫我出 116 台聯大計概模擬考，重點考 Ch4/Ch5/Ch6/Ch7」）。
2. **Question Sweeper**：針對易忘與 115 失分章節逐章地毯式掃題並更新間隔複習排程（例：「幫我掃題台聯大計概 Chapter 6 §8 P vs NP 與 Chapter 7 §6 NAT」）。
3. **直接複習講義**：從各章 Mermaid 樹狀圖點擊跳轉至指定節，搭配複選框追蹤進度，並善用每節末尾「無劇透 Answer Key」自我檢測。

