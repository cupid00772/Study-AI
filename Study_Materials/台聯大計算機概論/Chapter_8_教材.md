# Chapter 8: 資料庫系統與資訊安全 (Database Systems & Information Security)

> 📅 生成日期：2026-12-24
> 🎯 目標考試：116 台聯大 A4 清大資工（90–95+ 頂標）
> 📄 來源檔案：
> - `./../../Reference/Transfer/Notability_PDF_計概/Notability_CS_Question_Bank.md`（`NB-CS-CON-238` ~ `NB-CS-CON-274`、`NB-CS-285` ~ `NB-CS-312`、原筆記勘誤 20 處）
> - `./../../Reference/Transfer/台聯大考古題/計算機概論/歷屆計算機概論_OCR_cache.md`（106 Q18、107 Q15、108 Q7/8、109 Q25、111 Q15/18、112 Q15/16、113 Q9、114 Q7/17/19、115 Q16/17）
> - `./../../Reference/Transfer/台聯大考古題/計算機概論/105計算機概論(A4,804).pdf` p.5（105 Q21 原卷核對，補齊 OCR 漏字）
> - `./../../Test_Bank/Exam_paper/Transfer/計算機概論/Learning_Status.md`（狀態：🟡 待喚醒；115 Q16/Q17 答對，重點修補 Digital Signature / MAC / DB Index / 2PL / CAP / RSA / 114 Q19 吞吐批判分析）

---

## 🗺️ 知識架構總覽 (Tree Diagram)

```mermaid
flowchart LR
    Root(["Chapter 8: 資料庫系統與資訊安全"])

    Root --> Sec1["1. DBMS 與三層架構"]
    Sec1 --> S1A["External / Conceptual / Internal"]
    Sec1 --> S1B["資料獨立性與透通性"]
    Sec1 --> S1C["DB vs Data Mart vs DW vs OLAP"]

    Root --> Sec2["2. 關聯模型、鍵值與 ERD/EER"]
    Sec2 --> S2A["Super/Candidate/PK/AK/FK 階層"]
    Sec2 --> S2B["三大完整性 (FK 可 NULL 非 0)"]
    Sec2 --> S2C["ERD 四類屬性、基數比與 Crow's Foot"]
    Sec2 --> S2D["Fan Trap 與 EER 特殊化"]

    Root --> Sec3["3. 功能相依與正規化"]
    Sec3 --> S3A["三大更新異常與 Armstrong 公理"]
    Sec3 --> S3B["屬性閉包與無損分割"]
    Sec3 --> S3C["1NF → 2NF → 3NF → BCNF"]

    Root --> Sec4["4. SQL 與關聯式代數"]
    Sec4 --> S4A["DDL / DML / DQL / DCL"]
    Sec4 --> S4B["GROUP BY / HAVING 與聚合 NULL"]
    Sec4 --> S4C["IS NULL / BETWEEN / LIKE / EXISTS"]
    Sec4 --> S4D["σ, π, ∪, -, ×, NATURAL JOIN"]

    Root --> Sec5["5. 索引、ACID 與交易並行"]
    Sec5 --> S5A["B-Tree 範圍查詢索引 (114 Q17)"]
    Sec5 --> S5B["ACID 特性與 WAL / Log / Commit"]
    Sec5 --> S5C["2PL 兩階段鎖定與 Deadlock/Livelock"]

    Root --> Sec6["6. NoSQL 與 CAP 理論"]
    Sec6 --> S6A["Scale-out 與彈性 Schema"]
    Sec6 --> S6B["KV / Wide-Column / Doc / Memory / Graph"]
    Sec6 --> S6C["CAP (CP vs AP) 與 BASE"]

    Root --> Sec7["7. 資安目標、攻擊與防禦"]
    Sec7 --> S7A["CIANA 與 AAA (105 Q21, 111 Q15)"]
    Sec7 --> S7B["病毒/勒索/DDoS/Web/Zero-day"]
    Sec7 --> S7C["Firewall / IDS / IPS / VPN / Ports"]

    Root --> Sec8["8. 對稱、非對稱、RSA 與混合加密"]
    Sec8 --> S8A["凱撒密碼 (112 Q16) 與 One-Time Pad"]
    Sec8 --> S8B["AES/KDC vs RSA/CA (105 Q21, 106 Q18)"]
    Sec8 --> S8C["RSA 手算 (107 Q15) 與 Hybrid (115 Q17)"]
    Sec8 --> S8D["AES-256 吞吐估算批判 (114 Q19)"]

    Root --> Sec9["9. 雜湊、數位簽章、MAC 與區塊鏈"]
    Sec9 --> S9A["Hash 性質與生日攻擊"]
    Sec9 --> S9B["Digital Signature (無保密性! 112 Q15)"]
    Sec9 --> S9C["MAC / HMAC (114 Q7) 與 CA 憑證"]
    Sec9 --> S9D["隱寫術 (109 Q25) 與 PoW vs PoS"]

    click Sec1 href "#sec-1" "👉 前往 1. DBMS 與三層架構"
    click Sec2 href "#sec-2" "👉 前往 2. 關聯模型、鍵值與 ERD/EER"
    click Sec3 href "#sec-3" "👉 前往 3. 功能相依與正規化"
    click Sec4 href "#sec-4" "👉 前往 4. SQL 與關聯式代數"
    click Sec5 href "#sec-5" "👉 前往 5. 索引、ACID 與交易並行"
    click Sec6 href "#sec-6" "👉 前往 6. NoSQL 與 CAP 理論"
    click Sec7 href "#sec-7" "👉 前往 7. 資安目標、攻擊與防禦"
    click Sec8 href "#sec-8" "👉 前往 8. 對稱、非對稱、RSA 與混合加密"
    click Sec9 href "#sec-9" "👉 前往 9. 雜湊、數位簽章、MAC 與區塊鏈"
```

<a id="tree-diagram"></a>

### 🎯 本章學習進度檢核（完成後打勾，建立成就反饋）

- [ ] [1. DBMS、ANSI/SPARC 三層架構與資料透通性](#sec-1)
- [ ] [2. 關聯式模型、鍵值階層、完整性與 ERD/EER](#sec-2)
- [ ] [3. 功能相依、Armstrong 公理與正規化 (1NF–BCNF)](#sec-3)
- [ ] [4. SQL 語言、群組聚合與關聯式代數](#sec-4)
- [ ] [5. 資料庫索引、查詢最佳化與交易管理 (ACID & 2PL)](#sec-5)
- [ ] [6. NoSQL 四大類型與 CAP 理論](#sec-6)
- [ ] [7. 資安目標 (CIANA)、威脅與防禦架構](#sec-7)
- [ ] [8. 對稱加密、非對稱加密、RSA 與混合加密](#sec-8)
- [ ] [9. 雜湊、數位簽章、MAC、隱寫術與區塊鏈](#sec-9)

---

## 📖 知識點教材

<a id="sec-1"></a>
### 1. DBMS、ANSI/SPARC 三層架構與資料透通性 (DBMS & 3-Schema Architecture)

#### 📌 核心概念
> - **資料庫管理系統（Database Management System, DBMS）**：介於使用者／應用程式與實體資料庫（Database, DB）之間的軟體層，負責資料定義、查詢最佳化、並行控制、復原與存取權限管理（例如 PostgreSQL、MySQL、Oracle、SQLite）。
> - **ANSI/SPARC 三層式綱目架構（Three-Schema Architecture）**：透過層級抽象把「使用者看到的視圖」與「磁碟上的實體儲存」解耦：
>   1. **外部層（External Level / View Schema）**：依角色權限呈現不同視表（View），隱藏無關或機密欄位（如財務部門只看到 `Sno, Salary`，福委會只看到 `Sno, Name, Birth`）。
>   2. **概念層（Conceptual Level / Logical Schema）**：描述整個資料庫的邏輯結構、所有屬性、資料型態、關聯與完整性限制（如完整 `Employee(Sno, Name, Birth, Salary)`）；全系統僅有**一份**概念綱目。
>   3. **內部層（Internal Level / Physical Schema）**：描述實體儲存細節，包括檔案組織、記錄配置、壓縮、加密與索引（B+Tree、Hash）；中繼資料（Metadata）統一記錄於**資料字典（Data Dictionary / System Catalog）**中。
> - **資料獨立性（Data Independence）**：修改下層綱目時，不需要重寫上層綱目或應用程式的能力。
>   - **邏輯資料獨立性（Logical Data Independence）**：修改**概念層**（如新增欄位、拆表）時，不需修改**外部層**與應用程式（實務上透過調整 View 映射維持，較難達成）。
>   - **實體資料獨立性（Physical Data Independence）**：修改**內部層**（如建立 B-Tree 索引、搬移至 SSD、變更檔案儲存格式）時，不需修改**概念層**與上層 SQL 查詢（DBMS 最核心且最易達成的獨立性）。
> - **資料透通性（Transparency）**：在分散式資料庫中，隱藏底層複雜度，使使用者感覺彷彿操作單一本地資料庫。常見面向包括：
>   - **位置透通性（Location Transparency）**：使用者不需知道資料存在哪一台伺服器。
>   - **重複透通性（Replication Transparency）**：使用者不需知道資料是否有跨節點副本。
>   - **網路透通性（Network Transparency）**：隱藏通訊協定與網路拓樸細節。
>   - **錯誤／故障透通性（Failure Transparency）**：單一節點故障時，系統自動容錯切換而不中斷交易。
> - **資料生態系（DB vs Data Mart vs Data Warehouse vs OLAP）**：日常營運交易使用 **OLTP**（Online Transaction Processing），高層決策分析則將多源資料經 **ETL**（Extract, Transform, Load）清洗彙整至 **Data Warehouse（資料倉儲）** 或部門級 **Data Mart（資料市集）**，再透過 **OLAP**（Online Analytical Processing）進行多維度切片分析（Slice, Dice, Roll-up, Drill-down）。

#### 📐 關鍵公式 / 架構對應
> - **三層映射鏈（Mapping Chain）**：
>   $$\text{External View} \xleftrightarrow{\text{Logical Data Independence}} \text{Conceptual Schema} \xleftrightarrow{\text{Physical Data Independence}} \text{Internal Schema} \longleftrightarrow \text{Stored DB}$$
> - **資料字典（Data Dictionary / Catalog）**：儲存「關於資料的資料（Metadata）」，含綱目定義、限制（如 `Sno` 唯一）、索引統計資訊（供查詢最佳化器估算成本）與權限。
> - **口訣**：**外—概—內**；**改概不改外＝邏輯獨立**，**改內不改概＝實體獨立**。

#### 💡 重要觀念提醒
> - **OLTP vs OLAP vs Data Mart vs Data Warehouse 必背比較**：
>
> | 比較項目 | Operational DB (OLTP) | Data Warehouse (DW) | Data Mart | OLAP |
> | :--- | :--- | :--- | :--- | :--- |
> | 核心目的 | 即時日常交易處理 | 跨部門歷史決策支援 | 單一部門/主題分析子集 | 多維度統計與切片查詢引擎 |
> | 資料特性 | 最新狀態、高度正規化（減異常） | 歷史累積、常採星狀/雪花綱目（Star/Snowflake） | 規模小、聚焦單一業務線 | 預先彙總資料立方體（Data Cube） |
> | 讀寫型態 | 大量短小讀寫（INSERT/UPDATE） | 批次載入（ETL）、大量讀取 | 批次載入、高頻讀取 | 唯讀複雜聚合查詢為主 |
> | 代表技術 | PostgreSQL, MySQL, Oracle | Snowflake, BigQuery, Redshift | 部門級 BI 資料庫 | MDX / 多維 Pivot / Cube |
>
> - **常見誤解**：
>   - 誤以為「建立索引會影響 SQL 查詢語法」→ 錯！索引屬於內部層最佳化，受惠於**實體資料獨立性**，原本的 `SELECT` 語句完全不需改動。
>   - 誤以為「View 會自動複製一份實體資料表」→ 錯！一般 View（虛擬視表）僅保存查詢定義於 Data Dictionary，存取時才動態展開（只有 **Materialized View 實體化視表** 才真正落盤佔空間）。

#### 📊 範例
> **題目**：某大學教務系統於 `Course_Enrollment` 資料表中執行兩項變更：
> (1) DBA 為了加速期末成績查詢，將 `score` 欄位新增一棵 B+Tree 索引，並將資料檔遷移至 RAID-10 陣列。
> (2) 學校將原本 `Student` 表的單一欄位 `address` 拆成 `city`、`zip`、`street` 三欄，但「圖書館借書系統」所使用的 View 仍透過字串串接提供 `address` 欄位。
> 試問 (1)、(2) 分別仰賴 ANSI/SPARC 三層架構中的哪一種資料獨立性？為何？
>
> **逐步解答**：
> 1. 變更 (1) 僅修改**內部層（Internal Schema）**的索引與實體儲存配置，概念層綱目與 SQL 查詢語句完全未變 → 依賴**實體資料獨立性（Physical Data Independence）**。
> 2. 變更 (2) 修改了**概念層（Conceptual Schema）**的屬性結構，但外部層透過 View 映射維持既有 `address` 欄位介面，使圖書館系統程式無需改寫 → 依賴**邏輯資料獨立性（Logical Data Independence）**。
>
> **最終答案**：(1) 實體資料獨立性；(2) 邏輯資料獨立性。

<a id="q-sec-1"></a>
#### ✏️ 練習題

**Q1.** 某跨國電商資料庫將訂單表依地區水平分片（Sharding）置於東京與法蘭克福節點，並於兩地互備副本。當工程師執行 `SELECT * FROM Orders WHERE order_id = 9001` 時，無需指定伺服器位址，也無需得知東京節點是否剛斷線切換至法蘭克福副本。此情境依序體現了哪兩項透通性，且最不符合下列哪一敘述？ `[Medium]`
(A) 位置透通性（Location Transparency）與重複／錯誤透通性（Replication / Failure Transparency）
(B) 實體資料獨立性確保應用程式可直接略過 Conceptual Schema 存取 Data Dictionary
(C) 將日常訂單表透過 ETL 定期彙整至全公司歷史分析庫，該目標庫屬於 Data Warehouse
(D) 若分析團隊僅針對行銷部門建立獨立主題子集以加速報表，該子集屬於 Data Mart

**Q2.** 判斷下列敘述何者**正確**？ `[Medium]`
(A) 邏輯資料獨立性比實體資料獨立性更容易在實務中實作，因為修改概念層不會影響任何 View 映射
(B) 一個資料庫系統可同時有多份 External Schema 與多份 Conceptual Schema，以配合不同使用者角色
(C) Data Dictionary 儲存表格欄位型態、限制條件與索引統計資訊等中繼資料（Metadata），支援 DBMS 查詢最佳化
(D) OLTP 系統為了加速跨年度多維度統計報表，通常會把所有資料表反正規化為星狀綱目（Star Schema）

**Q3.** （簡答）比較 **ANSI/SPARC 外部層（External Schema）** 與 **內部層（Internal Schema）** 的核心職責差異，並說明為何在概念層新增一個「必填（`NOT NULL` 且無預設值）」欄位，往往難以維持完全的邏輯資料獨立性？ `[Hard]`

👉 [查看本節練習題答案與詳細解析](#ans-sec-1)

---

<a id="sec-2"></a>
### 2. 關聯式模型、鍵值階層、完整性與 ERD/EER (RDB Keys, Integrity & ERD)

#### 📌 核心概念
> - **關聯式資料庫（Relational Database, RDB）術語**：
>   - **Relation / Table（關聯／表格）**：由列與欄構成的二維集合。
>   - **Tuple / Row / Record（元組／列／記錄）**：單筆資料，集合語意下不允許完全重複列，列數稱為 **Cardinality（基數）**。
>   - **Attribute / Column / Field（屬性／欄／欄位）**：資料特徵，欄數稱為 **Degree（度／元數）**。
> - **鍵值階層（Key Hierarchy）**：
>   - **Super Key（超級鍵）**：能唯一識別每一筆 Tuple 的屬性集合（可含多餘冗餘屬性）。
>   - **Candidate Key（候選鍵）**：**最小性（Minimal）**的 Super Key，移除其中任一屬性即喪失唯一性。
>   - **Primary Key（主鍵, PK）**：從所有 Candidate Keys 中依設計規則選出的**唯一代表鍵**（慣例畫實底線）。
>   - **Alternate Key（替代鍵, AK）**：未被選為 PK 的其餘 Candidate Keys。
>   - **Foreign Key（外來鍵, FK）**：表格中用來參照另一表格（或自身表格，Self-referencing）之 Candidate Key（通常為 PK）的屬性或屬性組合。
>   - **Composite Key（複合鍵）**：由兩個以上屬性共同組成的鍵（如 M:N 關聯表 `Enroll(sid, cid)`）。
> - **三大完整性限制（Integrity Constraints）**：
>   1. **實體完整性（Entity Integrity）**：PK 的任何組成屬性都**不可為 `NULL`**（`NOT NULL`）且須具唯一性。
>   2. **參考完整性（Referential Integrity）**：FK 的值必須**存在於被參照表格的 PK 值域中**，或者為 **`NULL`**（若該欄位允許空值）。
>   3. **定義域完整性（Domain Integrity）**：屬性值必須符合資料型態與合法範圍（如 `score BETWEEN 0 AND 100`、`gender IN ('M','F','O')`）。
> - **陳氏實體關係圖（Chen's ERD）與屬性四分類**：
>   - 基本圖形：**實體（Entity）＝方框**、**屬性（Attribute）＝橢圓**、**關係（Relationship）＝菱形**、**弱實體（Weak Entity）＝雙線方框**（搭配雙線菱形辨識關係）。
>   - 四類屬性：(1) **簡單屬性（Simple）**：不可再分（如 `age`）；(2) **複合屬性（Composite）**：可細分子屬性（如 `Name` → `First, Last`）；(3) **多值屬性（Multi-valued）**：同一實體可有多值，繪製為**雙橢圓**（如電話號碼）；(4) **衍生屬性（Derived）**：可由其他屬性計算得出，繪製為**虛線橢圓**（如 `total_price = unit_price × qty`）。
>   - **關係屬性（Relationship Attribute）**：當屬性取決於兩實體配對（如 M:N 關係「修課」中的 `score`、或「完成」中的 `完成月`），**必須掛在關係菱形上**，不能放任一單側實體。
> - **基數比（Cardinality Ratio）與雞爪圖（Crow's Foot）**：
>   - `1:1`（住戶—車位）：兩端皆單槓/雙槓（`||`）。
>   - `1:N`（產線—產品）：`1` 側為單/雙槓，`N` 側為三叉雞爪（`<`）。
>   - `M:N`（學生—課程）：兩端皆為雞爪（標準陳氏 ERD 應標記 `M:N` 而非兩端皆 `M`）。
> - **設計陷阱：扇形陷阱（Fan Trap）與斷層陷阱（Chasm Trap）**：
>   - **Fan Trap**：一實體 `A` 分別以 `1:M` 連向 `B` 與 `C`（即 `B ←(M:1)— A —(1:M)→ C`），導致透過 `A` 無法明確得知特定 `B` 對應哪個 `C`；解法通常為重構關聯路徑或補建直接關聯。
>   - **Chasm Trap**：路徑上存在可選（Optional / `0..*`）參與，導致某些實體無法順著路徑連到另一端（需補建直接關係）。
> - **增強型 ERD（Enhanced ER, EER）特殊化（Specialization）**：
>   - 將父類別（Superclass）依差異切分為子類別（Subclass，如 `Employee` → `HourlyEmp`, `SalariedEmp`）。兩個獨立維度：
>     - **不相交限制**：**Disjoint（`d`）** 互斥，個體最多屬一子類別（如卡車 vs 機車）；**Overlap（`o`）** 可重疊，個體可同時屬多子類別（如大學中某人同時為教師與職員）。
>     - **參與限制**：**Total（雙線 `||`）** 每個父類別個體**必至少**屬一子類別；**Partial（單線 `|`）** 父類別個體**可不屬於**任何子類別。

#### 📐 關鍵公式 / 判斷規則
> - **候選鍵判定條件**：屬性集合 $K \subseteq R$ 為 Candidate Key $\iff$
>   1. 唯一性：$K$ 為 Super Key（實例中無重複組合，或綱目中 $K^+ = R$）。
>   2. 最小性：$\forall A \in K,\ (K \setminus \{A\})$ **不為** Super Key。
> - **超鍵總數（單一 $k$ 欄 Candidate Key 時）**：若表格共有 $m$ 個屬性，且僅有單一含 $k$ 個屬性的 Candidate Key，則 Super Key 總數 $= 2^{m-k}$。
> - **EER 四種組合**：`(Disjoint, Total)`、`(Disjoint, Partial)`、`(Overlap, Total)`、`(Overlap, Partial)`。

#### 💡 重要觀念提醒
> - **原筆記勘誤警示**：
>   - ⚠️ **`NB-CS-ERR-044`**：原筆記在實體完整性旁註記「`F.K 可為 0`」→ **錯誤！** FK 允許的是 **`NULL`（空值）**（代表「未知／不適用」），**絕非整數 `0`**。若被參照表 PK 並無 `0`，把 FK 設成 `0` 會直接違反**參考完整性**！
>   - ⚠️ **`NB-CS-ERR-045`**：原筆記 M:N 關係兩端皆標 `M` → 標準陳氏 ERD 應標 **`M : N`**，以表示兩端基數互相獨立。
>   - ⚠️ **`NB-CS-ERR-046`**：原筆記將 EER 重疊限制誤拼為 `Overlay` → 正確術語為 **`Overlap` (`o`)**。
>   - ℹ️ **`NB-CS-ERR-047`**：原筆記 `CH2 關聯式資料庫.pdf` p.7 頁頂混入一筆統計學樣本變異數算式且漏寫平方（應為 $s^2 = \frac{\sum x_i^2 - n\bar{x}^2}{n-1}$），此與資料庫考科無關，複習時請略過。
> - **Crow's Foot 端點符號速記**：`|`＝恰好 1、`o`＝0、`<`＝多（many）；因此 `||`＝恰好 1、`o|`＝0 或 1、`|<`＝1 或多、`o<`＝0 或多。
> - **考點直覺**：看到「同一員工可能有多支電話」→ **多值屬性（雙橢圓）**；轉關聯表時（1NF）須拉出獨立新表 `Emp_Phone(eid, phone)` 並以複合鍵為主鍵。

#### 📊 範例
> **題目**：某資料表實例 $R(A, B, C, D)$ 僅含以下 4 筆資料列：
> `(p1, d1, r1, 10)`、`(p1, d2, r2, 20)`、`(p2, d1, r2, 10)`、`(p3, d1, r1, 20)`。
> (1) 僅依據此實例，找出所有 **Candidate Keys** 與 **Super Keys** 總數。
> (2) 並判斷 `R` 若同時要記錄「患者（`P`）—預約—醫師（`D`）」，且醫師可跨科兼任「主治醫師」與「研究員」、所有醫師至少具其一身分，應使用哪一種 EER 特殊化限制組合？
>
> **逐步解答**（已由 Python 窮舉驗證）：
> 1. 檢查單屬性：`A` 有重複 `p1`、`B` 有重複 `d1`、`C` 有重複 `r1/r2`、`D` 有重複 `10/20` → 無單欄 Candidate Key。
> 2. 檢查雙屬性組合（共 $\binom{4}{2} = 6$ 組）：
>    - `AB`：`(p1,d1),(p1,d2),(p2,d1),(p3,d1)` 全相異 → **Candidate Key**。
>    - `AC`：`(p1,r1),(p1,r2),(p2,r2),(p3,r1)` 全相異 → **Candidate Key**。
>    - `AD`：`(p1,10),(p1,20),(p2,10),(p3,20)` 全相異 → **Candidate Key**。
>    - `BC`：`(d1,r1)` 在第 1 列與第 4 列重複 → 淘汰！
>    - `BD`：`(d1,10)` 在第 1、3 列重複 → 淘汰！
>    - `CD`：`(r1,10),(r2,20),(r2,10),(r1,20)` 全相異 → **Candidate Key**。
> 3. 所有 Super Keys＝至少包含 `{AB, AC, AD, CD}` 其中之一的子集：
>    - 2 屬性：4 組（`AB, AC, AD, CD`）
>    - 3 屬性：$\binom{4}{3} = 4$ 組（`ABC, ABD, ACD, BCD`）
>    - 4 屬性：1 組（`ABCD`）
>    - 合計 **$4 + 4 + 1 = 9$ 個 Super Keys**。
> 4. EER：「可跨科兼任兩者」→ **Overlap (`o`)**；「所有醫師至少具其一身分」→ **Total（雙線）**。
>
> **最終答案**：(1) Candidate Keys = `{AB, AC, AD, CD}`，Super Keys 共 9 個；(2) **Overlap + Total**。

<a id="q-sec-2"></a>
#### ✏️ 練習題

**Q4.** 下列關於關聯式資料庫鍵值與三大完整性限制的敘述，何者**正確**？ `[Medium]`
(A) 若訂單表 `Orders(oid, cid)` 中的 `cid` 為參照 `Customer(cid)` 的 Foreign Key，且某筆新訂單尚未指派客戶，依參考完整性可將 `cid` 設為 `0`
(B) Composite Primary Key 的其中一個欄位若單獨存在於其他列中不具唯一性，則違反 Entity Integrity
(C) 若 `Orders.cid` 為 `NULL`，且 `cid` 欄位未宣告 `NOT NULL`，則並未違反 Referential Integrity
(D) Alternate Key 是指無法當作 Candidate Key、但可用來加速查詢的額外索引欄位

**Q5.** 某公司設計 ERD：`Department` —(`1:M`)— `has` — `Division`，且 `Department` —(`1:M`)— `employs` — `Employee`。當主管想查詢「哪位員工屬於哪個 Division」時卻出現歧義。另外 `Employee` 需特化為 `Engineer` 與 `Manager`，規定每位員工不一定屬於這兩類，但一旦屬於就不可能同時兼任。請問此模型發生的陷阱與 `Employee` 的 EER 限制分別為何？ `[Hard]`
(A) Chasm Trap；`(Overlap, Total)`
(B) Fan Trap；`(Disjoint, Partial)`
(C) Fan Trap；`(Disjoint, Total)`
(D) Chasm Trap；`(Disjoint, Partial)`

**Q6.** （簡答）在醫療系統中，若「病患（`Patient`）」可接受多種「治療（`Treatment`）」，每種治療也可施作於多位病患，每次施作須記錄「施作日期」與「劑量」；此外病患年齡可由 `birth_date` 推算，電話可能有多支。請說明：(1)「施作日期」與「劑量」應置於何處？(2)「年齡」與「電話」在陳氏 ERD 中各屬哪類屬性與圖形？(3) 轉為關聯表時，上述 M:N 關係的主鍵應如何設計？ `[Medium]`

👉 [查看本節練習題答案與詳細解析](#ans-sec-2)

---

<a id="sec-3"></a>
### 3. 功能相依、Armstrong 公理與正規化 (Normalization: 1NF–BCNF)

#### 📌 核心概念
> - **為何需要正規化（Normalization）**：消除資料冗餘（Redundancy）及三大更新異常（Update Anomalies）：
>   1. **新增異常（Insertion Anomaly）**：還沒有某主體資料時（如新課程無人選修），因主鍵部分缺值而無法單獨新增。
>   2. **刪除異常（Deletion Anomaly）**：刪除唯一一筆關聯紀錄時，連帶把原本想保留的獨立資訊（如某科系主管資料）一併遺失。
>   3. **修改異常（Update Anomaly）**：同一事實重複存放於多列，修改其中一列卻漏改其他列導致資料不一致。
> - **功能相依（Functional Dependency, FD）**：$X \to Y$ 表示在關聯 $R$ 中，只要兩筆元組在屬性集 $X$ 上取值相同，它們在 $Y$ 上取值必相同（稱 $X$ 為**決定因子 Determinant**）。注意：若 $Y \subseteq X$，稱為**顯然相依（Trivial FD）**。
> - **Armstrong 公理（Armstrong's Axioms）**：完備（Complete）且健全（Sound）的功能相依推論核心（3 大基本公理 + 3 大衍生法則）。
> - **無損連接分割（Lossless-Join Decomposition）**：將 $R$ 拆解為 $R_1, R_2$ 後，透過自然連接必須恰好還原原表（$R_1 \bowtie R_2 = R$），不可多出「假元組（Spurious Tuples）」。
> - **相依保持（Dependency Preservation）**：所有原本的 FD 都能在分割後的各別子表內直接驗證，而不必做跨表 Join。
> - **正規形式層級（1NF → 2NF → 3NF → BCNF）**：
>   - **1NF（第一正規化）**：所有欄位值皆為不可分割的**原子值（Atomic）**，消除重複群組與多值/複合屬性。
>   - **2NF（第二正規化）**：符合 1NF，且**無部分相依（No Partial Dependency）**——所有**非主鍵屬性（Non-prime Attribute）**必須完全功能相依（Full FD）於每一個 Candidate Key，不可僅依賴複合 Candidate Key 的真子集。（若所有 Candidate Key 皆為單一屬性，1NF 自動滿足 2NF！）
>   - **3NF（第三正規化）**：符合 2NF，且**無遞移相依（No Transitive Dependency）**——所有非顯然 FD $X \to A$ 必須滿足「$X$ 是 Super Key」**或**「$A$ 是**主屬性（Prime Attribute，即屬任一 Candidate Key 之屬性）**」。
>   - **BCNF（Boyce-Codd Normal Form）**：更嚴格的 3NF，取消 3NF 允許「$A$ 是 Prime Attribute」的例外——要求**每一個非顯然 FD $X \to Y$ 的決定因子 $X$ 都必須是 Super Key**。

#### 📐 關鍵公式 / 定理
> - **Armstrong 三大基本公理**：
>   1. **反身律（Reflexivity）**：若 $Y \subseteq X$，則 $X \to Y$。
>   2. **擴充律（Augmentation）**：若 $X \to Y$，則 $\gamma X \to \gamma Y$（兩邊可同加屬性集合 $\gamma$）。
>   3. **遞移律（Transitivity）**：若 $X \to Y$ 且 $Y \to Z$，則 $X \to Z$。
> - **三大衍生法則**：
>   4. **聯集律（Union）**：若 $X \to Y$ 且 $X \to Z$，則 $X \to YZ$。
>   5. **分解律（Decomposition）**：若 $X \to YZ$，則 $X \to Y$ 且 $X \to Z$（**僅能拆右邊 RHS，嚴禁拆左邊 LHS！**）。
>   6. **偽遞移律（Pseudotransitivity）**：若 $X \to Y$ 且 $WY \to Z$，則 $WX \to Z$。
> - **二元分割無損充要條件**：$R$ 拆為 $(R_1, R_2)$ 具 Lossless-Join $\iff$
>   $$(R_1 \cap R_2) \to (R_1 \setminus R_2) \quad \text{或} \quad (R_1 \cap R_2) \to (R_2 \setminus R_1)$$
>   （白話：兩子表交集必須是至少一張子表的 Super Key！）
> - **屬性閉包演算法（$X^+$）**：初始化 `res = X`，重複掃描 FD 集合，只要某條 $L \to R$ 滿足 $L \subseteq \text{res}$，就把 $R$ 加入 `res`，直到不再增長。若 $X^+ = R$，則 $X$ 為 Super Key。

#### 💡 重要觀念提醒
> - **原筆記勘誤警示**：
>   - ⚠️ **`NB-CS-ERR-053`**：原筆記把擴充律誤寫為「若 $a \to b$，則 $ra = rb$」（箭頭寫成等號 `=`）。正確應為**「若 $a \to b$，則 $\gamma a \to \gamma b$」**。
> - **3NF vs BCNF 黃金對比**：
>
> | 性質 | 3NF | BCNF |
> | :--- | :--- | :--- |
> | 條件（對每個非顯然 $X \to A$） | $X$ 是 Super Key **或** $A$ 是 Prime Attribute | $X$ **必為** Super Key |
> | 消除更新異常 | 消除大部分（但仍有「非超鍵決定部分主鍵」例外） | **完全消除**所有由 FD 引起的冗餘 |
> | 無損分割（Lossless Join） | 保證一定存在 | 保證一定存在 |
> | 相依保持（Dependency Preservation） | **保證一定存在** | **不一定能同時保持**（經典反例：`{AB→C, C→B}`） |
>
> - **考場極速判斷「所有 Candidate Key」秘訣**（L/R/M 分類法）：
>   - **L（只在左邊出現 / 全沒出現）**：**必屬於**每一個 Candidate Key！
>   - **R（只在右邊出現）**：**必不屬於**任何 Candidate Key！
>   - **M（左右兩邊都出現）**：視閉包計算結果決定是否加入。

#### 📊 範例
> **題目**：給定關聯綱目 $R(A, B, C, D, E)$ 與功能相依集合 $F = \{AB \to C,\ B \to D,\ D \to E\}$。
> (1) 試以 Armstrong 公理證明 $AB \to DE$。
> (2) 找出所有 Candidate Keys，判斷 $R$ 目前最高符合第幾正規化。
> (3) 逐步將 $R$ 正規化至 **BCNF**，並驗證每一步均為無損分割（Lossless Join）。
>
> **逐步解答**（已由 Python 驗證）：
> 1. **Armstrong 證明 $AB \to DE$**：
>    - 由 $B \to D$ 與 $D \to E$，依**遞移律**得 $B \to E$。
>    - 由 $B \to D$ 與 $B \to E$，依**聯集律**得 $B \to DE$。
>    - 由 $B \to DE$，依**擴充律**兩邊同加 $A$ 得 $AB \to ADE$。
>    - 依**分解律**（取右側子集）得 $AB \to DE$。（另也可直接用反射律 $AB \to B$ 再遞移得 $AB \to DE$。）
> 2. **Candidate Key**：
>    - 僅出現在左側或未出現：`A, B`（必含）。計算閉包：$(AB)^+ = \{A,B\} \xrightarrow{AB\to C} \{A,B,C\} \xrightarrow{B\to D} \{A,B,C,D\} \xrightarrow{D\to E} \{A,B,C,D,E\} = R$。
>    - 故唯一 Candidate Key 為 **`AB`**；Prime attributes = `{A, B}`，Non-prime = `{C, D, E}`。
>    - 因 $B \to D$ 中 $B \subsetneq AB$（複合主鍵的真子集）且 $D$ 為非主屬性，存在**部分相依** → 最高僅符合 **1NF**（若假設屬性皆為原子值）。
> 3. **正規化至 2NF → 3NF → BCNF**：
>    - **去部分相依（達 2NF）**：將 $B$ 的閉包相依（$B \to D, D \to E$）抽出，拆為：
>      - $R_1(\underline{A, B}, C)$（FD: $AB \to C$，已達 BCNF）
>      - $R_2(\underline{B}, D, E)$（FD: $B \to D, D \to E$，交集 $R_1 \cap R_2 = \{B\}$ 是 $R_2$ 的 Super Key → **無損**！）
>    - **去遞移相依（達 3NF / BCNF）**：$R_2$ 仍有 $D \to E$（$D$ 非 Super Key），拆為：
>      - $R_{2a}(\underline{B}, D)$（FD: $B \to D$）
>      - $R_{2b}(\underline{D}, E)$（FD: $D \to E$，交集 $R_{2a} \cap R_{2b} = \{D\}$ 是 $R_{2b}$ 的 Super Key → **無損**！）
>
> **最終答案**：(1) 如上證明；(2) Candidate Key = `AB`，最高 1NF；(3) 分解為 $R_1(\underline{A,B},C)$、$R_{2a}(\underline{B},D)$、$R_{2b}(\underline{D},E)$，同時滿足無損分割、相依保持與 BCNF。

<a id="q-sec-3"></a>
#### ✏️ 練習題

**Q7.** 給定 $R(A, B, C, D, E, F)$ 及 $F = \{A \to B,\ BC \to D,\ D \to E,\ E \to CF\}$。試問下列哪一組集合**全部都是** $R$ 的 Candidate Keys？ `[Hard]`
(A) `{AC, AD, AE}`
(B) `{AB, AC, AD}`
(C) `{AC, AD, AE, AF}`
(D) `{A}`

**Q8.** 已知關聯 $R(A, B, C)$ 滿足功能相依 $F = \{AB \to C,\ C \to B\}$。下列敘述何者**正確**？ `[Hard]`
(A) $R$ 的唯一 Candidate Key 為 `AB`，因此 $R$ 連 2NF 都未達到
(B) $R$ 已滿足 **3NF**，但不滿足 **BCNF**，且若拆解至 BCNF 則無法保持 $AB \to C$ 這條相依
(C) $R$ 同時滿足 3NF 與 BCNF，因為 $C$ 可決定全部屬性
(D) 將 $R$ 拆為 $R_1(A, C)$ 與 $R_2(B, C)$ 會遺失資料（Lossy Join）

**Q9.** （計算與證明）給定 $R(A, B, C, D, E)$ 與 $F = \{A \to BC,\ CD \to E,\ B \to D,\ E \to A\}$。
(1) 列出 $R$ 的所有 Candidate Keys。
(2) 判斷 $R$ 是否符合 3NF？是否符合 BCNF？
(3) 違反 BCNF 時，請寫出一組**無損**的分解方式並說明驗證理由（利用交集閉包檢驗）。 `[Hard]`

👉 [查看本節練習題答案與詳細解析](#ans-sec-3)

---

<a id="sec-4"></a>
### 4. SQL 語言、群組聚合與關聯式代數 (SQL & Relational Algebra)

#### 📌 核心概念
> - **SQL（Structured Query Language，結構化查詢語言）子語言分類**：
>   - **DDL（Data Definition Language）**：定義/變更資料表結構（`CREATE`、`ALTER`、`DROP`、`TRUNCATE`）。
>   - **DML（Data Manipulation Language）**：對表內資料增、刪、改（`INSERT`、`UPDATE`、`DELETE`；傳統考題常將 `SELECT` 併歸 DML）。
>   - **DQL（Data Query Language）**：查詢資料（`SELECT`）。
>   - **DCL（Data Control Language）**：權限控管（`GRANT`、`REVOKE`）。
>   - **TCL（Transaction Control Language）**：交易控制（`COMMIT`、`ROLLBACK`、`SAVEPOINT`）。
> - **`SELECT` 語句書寫順序 vs 邏輯執行順序（極高頻考點！）**：
>   - 書寫順序：`SELECT` → `FROM` → `WHERE` → `GROUP BY` → `HAVING` → `ORDER BY [ASC|DESC]`（預設 `ASC`）。
>   - **邏輯執行順序**：`FROM` / `JOIN` → `WHERE`（**分組前**過濾單列）→ `GROUP BY`（分群）→ `HAVING`（**分組後**過濾群組，可含聚合函數）→ `SELECT`（計算與投影）→ `DISTINCT`（去重）→ `ORDER BY`（排序）→ `LIMIT`。
> - **聚合函數與 `NULL` 的三值邏輯（3-Valued Logic）**：
>   - `TRUE` / `FALSE` / `UNKNOWN`：任何值與 `NULL` 做 `=`, `<>`, `<`, `>` 比較結果皆為 **`UNKNOWN`**（`WHERE` 只保留 `TRUE`），故檢驗空值必須用 **`IS NULL` / `IS NOT NULL`**。
>   - `COUNT(*)` 計算**所有列數（含 `NULL`）**；`COUNT(col)`、`SUM(col)`、`AVG(col)`、`MIN(col)`、`MAX(col)` **皆會忽略 `NULL`**；`COUNT(DISTINCT col)` 計算非 `NULL` 的不重複個數。
> - **特殊運算子**：
>   - `BETWEEN a AND b`：**閉區間** `[a, b]`（含端點 `a` 與 `b`）。
>   - `LIKE` 萬用字元：`%` 代表 **0 個或多個**任意字元；`_` 代表**恰好 1 個**任意字元。
>   - **`EXISTS` vs `NOT EXISTS`**：僅檢查子查詢結果集是否**非空**！
>     - **非關聯子查詢（Uncorrelated）**：子查詢未引用外層欄位 → 只要結果非空，對外層**每一筆資料列皆回傳 `TRUE`**（全表輸出！）。
>     - **關聯子查詢（Correlated）**：子查詢引用外層別名欄位（如 `e.sid = s.sid`），逐列代入測試；雙層 `NOT EXISTS` 可實作**關聯式除法（Relational Division，「修過所有……」）**。
> - **M:N 關聯表設計**：將多對多關係轉成獨立關聯表（Junction Table），以兩端實體主鍵組成**複合主鍵（Composite PK）**（如 `Enroll(sid, cid, score)`）。
> - **關聯式代數（Relational Algebra）核心運算**：集合語意（**自動去重！**）：
>   - 限制/選擇 $\sigma_P(R)$（水平篩選列）、投影 $\pi_L(R)$（垂直挑欄並**去重**）。
>   - 聯集 $R \cup S$（須相容 Union-Compatible，**去重**）、交集 $R \cap S$、差集 $R - S$（**不具交換律**，$R - S \neq S - R$）。
>   - 卡氏積 $R \times S$：列數 $= |R| \times |S|$，欄數 $= \deg(R) + \deg(S)$。
>   - 等值連接 $R \bowtie_{R.B = S.B} S$（保留兩個 `B` 欄）vs **自然連接（Natural Join）** $R \bowtie S$（**自動依同名欄等值連接，並合併為單一 `B` 欄！**）。
>   - 外連接：`LEFT OUTER JOIN`、`RIGHT OUTER JOIN`、`FULL OUTER JOIN`（保留未匹配列，另一側補 `NULL`）。

#### 📐 關鍵語法 / 歷屆實戰直擊
> - **`SELECT` 標準骨架**：
>   ```sql
>   SELECT col, COUNT(*), SUM(amount)
>   FROM TableA JOIN TableB ON TableA.k = TableB.k
>   WHERE row_condition
>   GROUP BY col
>   HAVING COUNT(*) >= 2 AND SUM(amount) > 100
>   ORDER BY col DESC;
>   ```
> - **台聯大實戰 #1 — 115 Q16**（已以 Python `sqlite3` 實測）：
>   表 `Orders(customer, amount)`：`('Ann',60), ('Bob',120), ('Ann',50), ('Cara',70), ('Bob',10), ('Dora',200), ('Cara',40)`。
>   執行 `GROUP BY customer HAVING COUNT(*) >= 2 AND SUM(amount) > 100 ORDER BY customer`：
>   - `Ann`：`COUNT=2, SUM=110` ✓｜`Bob`：`COUNT=2, SUM=130` ✓｜`Cara`：`COUNT=2, SUM=110` ✓｜`Dora`：`COUNT=1, SUM=200` ✗（未滿 2 筆）→ 正解 **`(C) Ann, Bob, Cara`**。
> - **台聯大實戰 #2 — 108 Q7**（已以 Python `sqlite3` 實測）：
>   `X(A,B) = {(7,'s'), (2,'z')}`，`Y(C,D) = {('t',3), ('r',2)}`，執行 `SELECT Y.C FROM X, Y WHERE X.A < Y.D`。
>   卡氏積 4 筆中僅 `(2,'z','t',3)` 滿足 `2 < 3`（注意 `(2,'z','r',2)` 的 `2 < 2` 為 FALSE）→ 輸出 **`(C) t`**。

#### 💡 重要觀念提醒
> - **原筆記勘誤警示（全數已由 Python `sqlite3` 實測驗證！）**：
>   - ⚠️ **`NB-CS-ERR-072`**：SQL 全名為 **`Structured` Query Language**（非 Structure）。
>   - ⚠️ **`NB-CS-ERR-073`**：降冪關鍵字為 **`DESC`**（Descending），寫成 `DSC` 會語法錯誤！
>   - ⚠️ **`NB-CS-ERR-074`**：多表查詢若 `WHERE` 用到 `修課.學號`，**`FROM` 子句不可漏寫 `修課`**，否則 `sqlite3` 報錯 `no such column: 修課.學號`。
>   - ⚠️ **`NB-CS-ERR-075`**：`SELECT Sname FROM Supply WHERE EXISTS (SELECT * FROM Supply WHERE Sname = 'A')` 為**非關聯子查詢**，`EXISTS` 恆為 `TRUE` → 輸出**全部 4 筆 `A, B, C, D`**（絕非只輸出 `A`！）。
>   - ⚠️ **`NB-CS-ERR-076`**：關聯子查詢須精確寫明表別名與正確欄位 `PC.Cid = 'C1'`（標準 SQL 字串用**單引號**）；誤寫 `Sid = "C1"` 會被解析為 `PC.Sid = 'C1'`，結果變空集合 `[]`！
>   - ⚠️ **`NB-CS-ERR-077`**：關聯式代數 `R ∪ S`（與 SQL `UNION`）會**去除重複列**（只有 `UNION ALL` 才保留重複列！）。原筆記範例 `R ∪ S` 應僅 **4 筆**而非 5 筆（`UNION ALL` 才是 7 筆）。
>   - ⚠️ **`NB-CS-ERR-078`**：`SELECT * FROM R NATURAL JOIN S` 會把同名連接鍵 `B` **合併成 1 欄**，輸出 **`(A, B, C)` 共 3 欄**；`INNER JOIN ... ON R.B = S.B` 才會保留 **`(A, B, B, C)` 共 4 欄**！
> - **易混淆對比**：`SELECT`（投影）預設**保留重複**，須加 `DISTINCT` 才等價於關聯式代數的 $\pi$；`UNION` 預設**去重**，須加 `ALL` 才保留重複。

#### 📊 範例（以下全數經 Python `sqlite3` 實測）
> **題目**：給定 `Dept(did, dname) = {('D1','R&D'), ('D2','Sales'), ('D3','HR')}` 與 `Emp(eid, ename, did, salary, bonus) = {('E1','Alice','D1',80,10), ('E2','Bob','D1',70,NULL), ('E3','Carol','D2',90,20), ('E4','Dave','D2',60,NULL), ('E5','Eve',NULL,50,5)}`。求以下 5 個查詢結果：
> 1. `SELECT COUNT(*), COUNT(bonus), COUNT(DISTINCT bonus) FROM Emp;`
> 2. `SELECT * FROM Emp NATURAL JOIN Dept;` 的欄位清單與輸出列數
> 3. `SELECT did, COUNT(*), AVG(salary) FROM Emp GROUP BY did HAVING COUNT(*) >= 2 AND AVG(salary) >= 70 ORDER BY did DESC;`
> 4. `SELECT ename FROM Emp WHERE EXISTS (SELECT 1 FROM Dept WHERE dname='HR') ORDER BY ename;`
> 5. `SELECT dname FROM Dept d WHERE NOT EXISTS (SELECT 1 FROM Emp e WHERE e.did = d.did);`
>
> **逐步解答**（`sqlite3` 驗證輸出）：
> 1. `Emp` 共 5 列；`bonus` 非 NULL 為 `10, 20, 5` 共 3 筆且皆相異 → **`(5, 3, 3)`**。
> 2. 同名欄位為 `did`，`NATURAL JOIN` 合併 `did` 為單欄，共 6 欄 **`(eid, ename, did, salary, bonus, dname)`**；`E5` 的 `did` 為 `NULL` 無法等值匹配 → 輸出 **4 列**（`E1~E4`）。
> 3. `GROUP BY did` 分三組：`(NULL, 1, 50.0)`、`(D1, 2, 75.0)`、`(D2, 2, 75.0)`；`HAVING` 濾掉 `NULL` 組，`ORDER BY did DESC` 輸出 **`[('D2', 2, 75.0), ('D1', 2, 75.0)]`**。
> 4. 非關聯子查詢找到 `HR` → `EXISTS` 恆為 `TRUE` → 輸出全部 5 位員工：**`Alice, Bob, Carol, Dave, Eve`**。
> 5. 關聯子查詢檢查每個部門是否有員工 → 只有 `D3 (HR)` 無員工匹配 → 輸出 **`HR`**。

<a id="q-sec-4"></a>
#### ✏️ 練習題

*(以下 Q10–Q12 共用綱目與資料：`Student(sid, sname, dept) = {('S1','Amy','CS'), ('S2','Ben','CS'), ('S3','Cathy','EE'), ('S4','Dan','Math')}`、`Course(cid, title, credits) = {('C1','DB',3), ('C2','OS',3), ('C3','AI',4)}`、`Enroll(sid, cid, score) = {('S1','C1',86), ('S1','C2',90), ('S1','C3',64), ('S2','C1',90), ('S2','C2',NULL), ('S3','C1',92), ('S3','C2',88)}`；全數已以 `sqlite3` 驗證)*

**Q10.** 執行下列查詢的輸出結果為何？ `[Medium]`
```sql
SELECT s.sname
FROM Student s JOIN Enroll e ON s.sid = e.sid
GROUP BY s.sid, s.sname
HAVING COUNT(e.score) >= 2 AND AVG(e.score) >= 85
ORDER BY s.sname;
```
(A) `Amy, Cathy`
(B) `Ben, Cathy`
(C) `Cathy`
(D) `Amy, Ben, Cathy`

**Q11.** 分別執行下列兩條含 `EXISTS` / `NOT EXISTS` 的查詢，結果依序為何？ `[Hard]`
```sql
-- Query I
SELECT sname FROM Student
WHERE EXISTS (SELECT 1 FROM Enroll WHERE score >= 92)
ORDER BY sname;

-- Query II
SELECT sname FROM Student s
WHERE NOT EXISTS (
    SELECT 1 FROM Course c
    WHERE c.credits = 3
      AND NOT EXISTS (
          SELECT 1 FROM Enroll e WHERE e.sid = s.sid AND e.cid = c.cid
      )
)
ORDER BY sname;
```
(A) Query I: `Cathy`；Query II: `Amy, Ben, Cathy`
(B) Query I: `Amy, Ben, Cathy, Dan`；Query II: `Amy, Ben`
(C) Query I: `Amy, Ben, Cathy, Dan`；Query II: `Amy, Ben, Cathy`
(D) Query I: 空集合；Query II: `Amy, Cathy`

**Q12.** 給定 `R(A, B) = {(1,10), (2,20), (3,NULL)}`、`S(B, C) = {(20,200), (30,300), (NULL,999)}`。試寫出以下三項結果並解釋原因：`[Hard]`
1. `SELECT * FROM R NATURAL JOIN S;` 的欄位名稱與資料列
2. `SELECT * FROM R INNER JOIN S ON R.B = S.B;` 的欄位名稱與資料列
3. `SELECT R.A, R.B, S.C FROM R LEFT JOIN S ON R.B = S.B;` 的資料列（並說明為何 `(3, NULL)` 未配對到 `(NULL, 999)`）

👉 [查看本節練習題答案與詳細解析](#ans-sec-4)

---

<a id="sec-5"></a>
### 5. 資料庫索引、查詢最佳化與交易管理 (Indexing, ACID & Concurrency)

#### 📌 核心概念
> - **資料庫索引（Index）與查詢最佳化（Query Optimization）**：
>   - 沒有索引時，`WHERE price BETWEEN 100 AND 200` 必須對 1,000 萬筆資料執行**全表掃描（Full Table Scan）**，成本為 $O(N)$。
>   - **B-Tree / B+Tree 索引**（台聯大 **114 Q17** 核心考點）：維持鍵值**有序性**，B+Tree 的所有資料指標皆位於葉節點且以雙向鏈結串接，定位下界僅需 $O(\log_d N)$ 次磁碟 I/O，再沿葉節點循序掃描 $k$ 筆符合區間的記錄（總成本 $O(\log_d N + k)$），對**範圍查詢（`BETWEEN`, `<`, `>`, `ORDER BY`, 前綴 `LIKE 'abc%'`）**極具壓倒性優勢。
>   - **Hash 索引**：利用雜湊函數達均攤 $O(1)$ 的**等值查詢（`=`）**，但**完全打亂鍵值順序**，無法加速 `BETWEEN` 範圍查詢或排序。
>   - **代價取捨**：索引加速讀取，但會增加磁碟空間與 `INSERT / UPDATE / DELETE` 的維護成本（寫入放大）。
>   - > 🔗 **關聯**：Chapter 5 — B-Tree / B+Tree 結構、節點分支因子與搜尋複雜度。
> - **交易（Transaction）與 ACID 四大特性**（台聯大 **108 Q8** 核心考點）：
>   1. **單元性（Atomicity）**：交易是不可分割的最小工作單位，**「全做或全不做（All-or-Nothing）」** → 對應機制：**Undo Log（復原日誌）與 Rollback**。
>   2. **一致性（Consistency）**：交易執行**前後**，資料庫必須從一個合法狀態轉移至另一個合法狀態（滿足所有完整性限制與商業不變量，如轉帳前後總金額不變） → 對應機制：完整性限制檢查 + 應用邏輯 + 其他三特性協作。
>   3. **隔離性（Isolation）**：多個並行交易互不干擾，效果等價於某種序列執行（Serializability） → 對應機制：**Locking Protocol（如 2PL）** 或 **MVCC（多版本並行控制）**。
>   4. **永久性（Durability）**：交易一旦 `COMMIT`，其變更即永久留存，即使下一秒斷電當機亦不遺失 → 對應機制：**WAL（Write-Ahead Logging）Redo Log、Checkpoint、Commit Points**。
> - **並行異常（Concurrency Anomalies）**：
>   - **髒讀（Dirty Read）**：讀到另一尚未提交交易修改過的資料（對方稍後可能 Rollback）。
>   - **不可重複讀（Non-repeatable Read）**：同一交易兩次讀取**同一筆列**，因期間另一交易 `UPDATE` 並提交而數值不同。
>   - **幻讀（Phantom Read）**：同一交易兩次執行相同**範圍查詢**，因期間另一交易 `INSERT/DELETE` 並提交而出現新增或消失的列。
> - **兩階段鎖定（Two-Phase Locking, 2PL）**：保證衝突可序列化（Conflict Serializability）：
>   - **成長期（Growing Phase / Phase 1）**：**只能取得鎖定（Lock），不能釋放任何鎖定**（取得鎖定後**即可執行讀寫操作**！）。
>   - **收縮期（Shrinking Phase / Phase 2）**：**只能釋放鎖定（Unlock），不能再取得任何新鎖定**（一旦釋放第一把鎖即進入 Phase 2）。
>   - **嚴格 2PL（Strict 2PL）**：所有寫鎖（Exclusive Lock, X-lock）必須**保留至交易 `COMMIT` 或 `ABORT` 才釋放**，可額外防止串聯回復（Cascading Rollback）。
> - **死結（Deadlock）與活結（Livelock）**：
>   - **Deadlock**：交易間形成鎖定循環等待（如 $T_1$ 等 $T_2$、$T_2$ 等 $T_1$），誰也無法前進。偵測採 **Wait-for Graph（等待圖）偵測環（Cycle）**並挑選犧牲者（Victim）Rollback；預防則有 **Wait-Die**（老等幼、幼自盡）與 **Wound-Wait**（老搶幼、幼等老）。
>   - **Livelock**：交易沒有永久阻塞，反而持續重試／退避／回滾（例如不斷遇到衝突重開），CPU 空轉卻毫無實質進度。
>   - > 🔗 **關聯**：Chapter 3 — Deadlock 四大必要條件（Mutual Exclusion、Hold and Wait、No Preemption、Circular Wait）。

#### 📐 關鍵公式 / 成本與機制對應
> - **範圍查詢成本對比（$N = 10^7$ 筆，分支因子 $d = 500$，結果 $k = 100$ 筆）**：
>   - 全表掃描：$O(N)$（掃描全部資料頁）。
>   - B+Tree 索引：高度 $h \approx \lceil \log_{500}(10^7) \rceil = 3$ 次隨機 I/O + 少量連續葉頁掃描，效能提升數十至數百倍。
> - **WAL（Write-Ahead Logging）鐵則**：修改後的資料頁寫入磁碟**之前**，對應的 Log Record **必須先刷新（flush）至穩定儲存裝置**，以確保崩潰後可 Undo 未提交交易、Redo 已提交交易。
> - **台聯大 108 Q8 直擊**：題問「下列何者**不是** DBMS 為維持資料庫完整性而提供的機制？」→ **`(A) Concurrent transaction processing`**（並行交易處理是為了**提升吞吐量與效能**，若無控管反而破壞完整性！而 `Log`、`Locking protocol`、`Commit points` 才是維持完整性與復原的機制。）

#### 💡 重要觀念提醒
> - **原筆記勘誤警示**：
>   - ⚠️ **`NB-CS-ERR-123`**：原筆記把「交易不能執行到一半，只能做完或完全不做」誤貼在 **Consistency（一致性）** 旁 → 「全做或全不做」是 **Atomicity（單元性）**！**Consistency** 指的是交易前後滿足所有完整性限制。
>   - ⚠️ **`NB-CS-ERR-124`**：原筆記誤寫「2PL 到 Phase 2 才各交易開始執行」→ **錯誤！** 交易在 **Phase 1（Growing Phase）** 取得鎖定後就開始執行讀寫了；Phase 2 只是逐步釋放鎖定，不可再申請新鎖。
> - **台聯大 114 Q17 選項判別**：千萬別把「加 RAM、加 CPU、換 SSD、依 `category` 分區」誤當成 `WHERE price BETWEEN 100 AND 200` 的最佳解；唯有 **`Create an index on the price column`** 將複雜度從 $O(N)$ 降階為 $O(\log N + k)$，才是演算法級別的飛躍。
> - **鎖相容性記憶**：Shared Lock (`S`, 讀鎖) 與 `S` 相容；Exclusive Lock (`X`, 寫鎖) 與任何鎖（`S` 或 `X`）皆不相容。

#### 📊 範例
> **題目**：某銀行交易系統同時執行下列兩筆交易，判斷排程是否遵守 **Basic 2PL** 與 **Strict 2PL**，並檢查是否會發生 Deadlock 或 Dirty Read：
> - $T_1$: `Lock-X(A)`, `Read(A)`, `A=A-100`, `Write(A)`, `Unlock(A)`, `Lock-X(B)`, `Read(B)`, `Write(B)`, `Unlock(B)`
> - $T_2$: `Lock-S(A)`, `Read(A)`, `Lock-S(B)`, `Read(B)`, `Unlock(A)`, `Unlock(B)`
>
> **逐步解答**：
> 1. 檢查 $T_1$：在 `Unlock(A)`（進入 Shrinking Phase）**之後**又執行了 `Lock-X(B)` → **違反 Basic 2PL**（也當然違反 Strict 2PL）！
> 2. 風險分析：若 $T_1$ 剛釋放 `A` 後、$T_2$ 立刻取得 `Lock-S(A)` 讀到更新後的 `A`，接著 $T_1$ 若在修改 `B` 時失敗 Rollback，$T_2$ 就發生了 **Dirty Read**，且可能引發 **Cascading Rollback**！
> 3. 修正為 **Strict 2PL**：$T_1$ 應先完成 `Lock-X(A)`、`Write(A)`、`Lock-X(B)`、`Write(B)` 並 **`COMMIT`** 後，才一次釋放 `A` 與 `B` 的鎖。至於 $T_1$ 與 $T_2$ 同時皆按 `A → B` 順序加鎖（一致的鎖排序），可破壞 Circular Wait 而**不會發生 Deadlock**。

<a id="q-sec-5"></a>
#### ✏️ 練習題

**Q13.** 某電商訂單表 `Orders(oid, user_id, region, amount, created_at)` 有 5,000 萬筆資料，已知下列查詢執行非常緩慢：
```sql
SELECT oid, amount FROM Orders
WHERE created_at BETWEEN '2026-01-01' AND '2026-01-07'
ORDER BY created_at;
```
下列哪一項方案最能顯著加速此查詢，且說明原因？ `[Medium]`
(A) 在 `created_at` 欄位建立 **Hash Index**，以 $O(1)$ 直接定位整段日期範圍
(B) 在 `created_at` 欄位建立 **B+Tree Index**，利用有序葉節點進行 $O(\log N + k)$ 範圍掃描並省去額外排序
(C) 在 `region` 欄位建立 B+Tree Index，再搭配升級伺服器 CPU 核心數
(D) 將所有資料表從 B+Tree 改為無索引 Heap File 以消除寫入開銷

**Q14.** 關於 **ACID** 與 **2PL（Two-Phase Locking）**，下列敘述何者**正確**？ `[Medium]`
(A) 「交易執行到一半當機，必須完全復原回初始狀態（全做或全不做）」描述的是 Consistency（一致性）
(B) Basic 2PL 規定交易必須在進入 Shrinking Phase（釋放第一把鎖）之後，才開始對資料進行讀寫操作
(C) Basic 2PL 雖能保證 Conflict Serializability，但仍可能發生 Deadlock 與 Cascading Rollback；Strict 2PL 可避免 Cascading Rollback
(D) 若系統發生 Livelock，代表 Wait-for Graph 中必定存在一條靜態有向環且相關交易完全停止消耗 CPU

**Q15.** （分析判斷）某排程中交易 $T_1$ 持有資源 `X` 的排他鎖並請求資源 `Y` 的排他鎖，同時交易 $T_2$ 持有 `Y` 的排他鎖並請求 `X` 的共享鎖。假設系統採 timestamp 機制（$T_1$ 較老，$TS(T_1) < TS(T_2)$）。請回答：(1) 目前 Wait-for Graph 的拓樸狀態與現象？(2) 在 **Wait-Die** 與 **Wound-Wait** 兩種策略下，系統分別會如何處置 $T_1$ 與 $T_2$？ `[Hard]`

👉 [查看本節練習題答案與詳細解析](#ans-sec-5)

---

<a id="sec-6"></a>
### 6. NoSQL 四大類型與 CAP 理論 (NoSQL & CAP Theorem)

#### 📌 核心概念
> - **NoSQL（Not Only SQL，不僅限於 SQL）**：因應巨量資料、高並行寫入與雲端分散式架構而興起的非關聯式資料庫集合。與傳統 RDBMS 的核心差異：
>   - **水平擴充（Scale-out）** vs 垂直擴充（Scale-up）：透過增加平價伺服器節點擴容，而非無限升級單機 CPU/RAM。
>   - **彈性綱目（Flexible Schema / Schema-on-Read）**：不需預先固定死板的表格欄位，特別適合半結構化（JSON/XML）與非結構化資料。
>   - 通常弱化跨節點強一致性與複雜 JOIN，換取極致吞吐與高可用性。
> - **NoSQL 常見類型（嚴格區分 Key-Value 與 Wide-Column！）**：
>   1. **鍵值型（Key-Value Store）**：最簡單的 Hash 字典模型（`key → opaque value`），極高吞吐與低延遲。代表：**Amazon DynamoDB**（亦具文件/寬列特性）、**Riak**。
>   2. **寬列型（Wide-Column / Column-Family Store）**：以 Row Key 對應可動態增減的 Column Families，擅長超大規模分散式寫入與時間序列。代表：**Apache HBase**、**Google Bigtable**、**Apache Cassandra**。
>   3. **文件型（Document Store）**：以 JSON / BSON / XML 嵌套文件儲存，可針對內部欄位建立索引與查詢。代表：**MongoDB**、**CouchDB**。
>   4. **記憶體型（In-Memory Store）**：資料常駐 RAM，微秒級高速讀寫，常用於快取、Session、排行榜與 Pub/Sub。代表：**Redis**、**Memcached**。
>   5. **圖形型（Graph Database）**：直接以節點（Node）與邊（Edge）儲存高度互聯關係，多跳（Multi-hop）關聯查詢遠勝 RDB 多次 JOIN。代表：**Neo4j**、**InfoGrid**。
> - **CAP 定理（Brewer's Theorem）**：分散式資料儲存系統在以下三特性中，**最多只能同時保證其中兩項**：
>   - **C — Consistency（強一致性／線性一致性 Linearizability）**：所有節點在**同一時刻**讀到的都是最新寫入的相同資料（*絕非 Eventual Consistency！*）。
>   - **A — Availability（可用性）**：每個收到請求的**非故障節點**都必須回傳一個非錯誤的回應（不保證一定是最新資料）。
>   - **P — Partition Tolerance（分區容錯性）**：當節點間網路斷線分裂（Network Partition）造成訊息遺失或延遲時，系統仍能繼續運作。
> - **實務取捨（CP vs AP）**：分散式網路中故障不可避免（**P 必選**），因此只能在網路分區發生時二選一：
>   - **CP 系統**（放棄可用性 A）：寧可暫時拒絕部分寫入／讀取，也要確保不讀到舊資料（如金融餘額、分散式鎖：**HBase、ZooKeeper、MongoDB 預設主節點寫入**）。
>   - **AP 系統**（放棄強一致性 C）：分區期間持續接受讀寫，事後同步收斂（如社群按讚數、購物車：**Cassandra、DynamoDB、CouchDB**）。
> - **BASE 模型**（對應 ACID 的彈性妥協）：
>   - **BA**sically Available（基本可用）
>   - **S**oft state（軟狀態，允許副本狀態隨時間變動）
>   - **E**ventually consistent（最終一致性：不再有新寫入後，經過一段時間所有副本終將收斂一致）。

#### 📐 關鍵定理 / 架構對比
> - **CAP 限制**：
>   $$|\{C, A, P\} \text{ simultaneously guaranteed}| \le 2$$
> - **ACID vs BASE 快速比較**：
>
> | 維度 | ACID（傳統 RDBMS） | BASE（分散式 NoSQL / AP） |
> | :--- | :--- | :--- |
> | 一致性 | 強一致性（Strong / Immediate） | 最終一致性（Eventual Consistency） |
> | 可用性 | 分區時可能阻塞交易 | 優先維持高可用性（Basically Available） |
> | 擴充模式 | 偏向 Scale-up（垂直擴充） | 原生 Scale-out（水平擴充） |
> | 適用場景 | 銀行轉帳、庫存扣減、訂票 | 社群動態、按讚計數、日誌串流、快取 |

#### 💡 重要觀念提醒
> - **原筆記勘誤警示**：
>   - ⚠️ **`NB-CS-ERR-124`**：原筆記寫「NoSQL 運用 SQL + 自定義語句存取 Data」且「只要為分散性技術皆符合 CAP」→ **兩處皆錯！** NoSQL 意為 **Not Only SQL**，未必依賴標準 SQL；**CAP 定理是「不可能三角」**，最多同時滿足 **2 項**，不是 3 項全滿足！
>   - ⚠️ **`NB-CS-ERR-125`**：原筆記將 CAP 的 **C** 解釋為「最終一致性 Eventually Consistency」，並把 `HBase/Bigtable/Cassandra` 全歸為純 Key-Value，且誤拼 `Mango DB`、`Radis` → 正解：CAP 的 **C 是強一致性（Linearizability）**；`HBase/Bigtable/Cassandra` 嚴格屬 **Wide-Column（寬列型）**；正確拼寫為 **`MongoDB`** 與 **`Redis`**！
> - **CA 存在嗎？**：嚴格來說，分散式系統只要跨機器通訊就存在網路分區風險，因此單機 RDBMS 常被當作理論上的 CA 範例，但跨節點分散式環境主要討論 **CP vs AP**。

#### 📊 範例
> **題目**：為以下三項系統需求各自選擇最適合的 NoSQL 類型、代表資料庫與 CAP 取捨（CP 或 AP）：
> (1) 社群平台「貼文按讚數」全球分散式計數器，斷線期間寧可短暫顯示差幾票，絕不讓使用者按讚報錯。
> (2) 社群平台「三度好友推薦引擎」，需快速查詢「朋友的朋友的朋友」。
> (3) 跨機房登入 Session Token 查驗與熱點商品秒殺快取，要求微秒級延遲。
>
> **逐步解答**：
> 1. 全球高寫入且容忍短暫不一致 → **Wide-Column / Key-Value 型**（如 **Cassandra**），CAP 選 **AP**（採 **Eventual Consistency / BASE**）。
> 2. 多跳關聯關係遍歷 → **Graph 圖形資料庫**（如 **Neo4j**），免除傳統 SQL 的多次 Self-JOIN。
> 3. 超高速暫存與 TTL 到期控制 → **In-Memory 記憶體型**（如 **Redis**）。

<a id="q-sec-6"></a>
#### ✏️ 練習題

**Q16.** 下列關於 **CAP 定理**與 **NoSQL** 的敘述，何者**正確**？ `[Medium]`
(A) 在 CAP 定理中，只要採用分散式架構的 NoSQL 系統，就必定能同時保證 C、A、P 三大特性
(B) CAP 定理中的「C」代表最終一致性（Eventual Consistency），這正是 MongoDB 與 Cassandra 的共通保證
(C) 當跨機房光纖斷線導致網路分區（Partition）時，AP 系統選擇繼續回應請求並接受短暫讀到舊資料，CP 系統則寧可回傳錯誤或拒絕部分寫入
(D) Apache HBase 與 Google Bigtable 屬於 Graph 圖形資料庫，主要透過邊（Edge）指標加速社群好友推薦

**Q17.** （架構選型簡答）某平台同時包含「電商商品規格目錄（各類商品欄位差異極大，如衣服有尺寸、筆電有 CPU 型號）」與「分散式金融帳務系統（絕不允許雙重扣款或讀到過時餘額）」。請分別推薦合適的資料模型／系統代表，並說明在 CAP 與 Scale-up/Scale-out 面向上的設計取捨。 `[Hard]`

👉 [查看本節練習題答案與詳細解析](#ans-sec-6)

---

<a id="sec-7"></a>
### 7. 資安目標 (CIANA)、威脅與防禦架構 (Security Goals, Attacks & Defenses)

#### 📌 核心概念
> - **資訊安全五大目標（CIANA）**（台聯大 **105 Q21、111 Q15** 核心考點）：
>   1. **機密性（Confidentiality）**：未授權者無法窺視資料內容（對策：對稱/非對稱加密）。
>   2. **完整性（Integrity）**：資料在傳輸或儲存過程中未被未授權竄改（對策：雜湊函數 Hash、MAC、數位簽章）。
>   3. **可用性（Availability）**：授權使用者在需要時能穩定存取系統與資源（對策：RAID、備援、DDoS 防護、離線備份）。
>   4. **不可否認性（Non-Repudiation）**：發送者事後無法否認曾經傳送或簽署過該訊息（對策：數位簽章、稽核日誌、區塊鏈）。
>   5. **認證性（Authentication）**：驗證對方身分真偽（對策：密碼、MFA/2FA、Biometrics、CAPTCHA、PKI）。
> - **AAA 存取控制鐵三角**（台聯大 **111 Q15** 必辨！）：
>   - **Authentication（認證）**：你是誰？（Who are you? — 驗證身分是否獲准登入本機或 Web 伺服器，**111 Q15 正解 `(D)`**）。
>   - **Authorization（授權）**：你能做什麼？（What are you allowed to do? — RBAC/ACL 存取權限）。
>   - **Accounting（稽核／記帳）**：你做了什麼？（Logging、追蹤使用量與責任歸屬）。
> - **四大攻擊類型與資安目標對應**：
>   - **竊取／攔截（Interception，被動攻擊）** → 破壞 **Confidentiality**（如竊聽、封包側錄）。
>   - **竄改（Modification，主動攻擊）** → 破壞 **Integrity**（如途中修改交易金額）。
>   - **阻斷（Interruption，主動攻擊）** → 破壞 **Availability**（如切斷連線、DoS/DDoS）。
>   - **偽造（Fabrication，主動攻擊）** → 破壞 **Authentication / Integrity**（如假冒寄件人注入假封包）。
> - **惡意軟體（Malware）**：
>   - **電腦病毒（Virus）**：須依附宿主程式，**4 大生命週期**：**潛伏期（Dormant）→ 散佈期（Propagation）→ 觸發期（Triggering）→ 執行期（Execution）**。常見類型：開機磁區病毒（Boot Sector）、巨集病毒（Macro，藏於 Word/Excel）、多形病毒（Polymorphic，每次感染改變程式碼特徵碼以逃避特徵偵測）。
>   - **蠕蟲（Worm）**：不需依附宿主，透過網路漏洞自我複製散佈。
>   - **木馬（Trojan / Backdoor）**：偽裝成合法軟體誘使執行，開啟後門但不具自我複製性。
>   - **勒索軟體（Ransomware）**：加密使用者檔案索取加密貨幣贖金 → 主要破壞 **Availability**；最佳防禦為 **定期離線／異地備份（Off-site / Air-gapped Backup，3-2-1 原則）**。
> - **網路與 Web 常見攻擊**：
>   - **DoS / DDoS（分散式阻斷服務）**（台聯大 **113 Q9**）：控制大量受感染主機（**Botnet 殭屍網路**）同時灌爆目標頻寬或資源，破壞 **Availability**。
>   - **Phishing（網路釣魚）**（台聯大 **111 Q18**）：發送偽造訊息或建置假網站，**誘騙使用者主動輸入帳密**或安裝惡意軟體。
>   - **Pharming（網域欺騙／網址綁架）**：篡改 **DNS 伺服器快取或本機 hosts 檔**，即使使用者輸入正確網址仍被暗中導向假網站（無需點釣魚連結！）。
>   - **XSS（Cross-Site Scripting，跨網站腳本）**：在網頁注入惡意 JavaScript，於受害者瀏覽器執行以竊取 Cookie/Session（防禦：輸出編碼 Output Encoding、CSP）。
>   - **SQL Injection（SQL 注入）**：把輸入當成 SQL 語句執行（如 `' OR '1'='1` 繞過登入）→ 標準防禦為**參數化查詢（Parameterized Query / Prepared Statement）**，而非僅靠黑名單過濾關鍵字！
>   - **MITM（Man-In-The-Middle，中間人攻擊）**：對 A 冒充 B、對 B 冒充 A 攔截竄改通訊（如 **ARP Spoofing**、偽造 Wi-Fi AP）。
>   - **Zero-day / 1-day 攻擊（零時差攻擊）**：漏洞被發現或遭利用時，軟體廠商**尚有 0 天時間修補（尚未發布修補檔 patch file）**！
> - **密碼攻擊與防禦**：
>   - **暴力法（Brute-force）**（窮舉所有字元組合）、**字典法（Dictionary）**（常見詞彙庫）、**彩虹表（Rainbow Table）**（預先算好「明文→雜湊」對照表以反查雜湊密碼）。
>   - 彩虹表與相同密碼撞庫的標準防禦：**加鹽（Random Salt）+ 慢速金鑰衍生函數（bcrypt / scrypt / Argon2）**。
> - **防禦架構（Firewall, IDS/IPS, VPN）**：
>   - **區域劃分**：**Intranet**（企業內網）、**Extranet**（與合作夥伴互連之外網）、**Internet**（公網）、**DMZ**（非軍事區，放置對外 Web/Mail 伺服器）。
>   - **防火牆架構**：**雙介面主機（Dual-Homed Host）**（具兩張網卡負責過濾封包，無直接路由轉發）、**屏蔽式主機（Screened Host）**（篩選路由器 + 堡壘主機 Bastion Host）。
>   - **IDS（入侵偵測系統）**：只監控警示不阻擋（若具主動阻斷則稱 **IPS**）。偵測法分**規則／特徵碼偵測（Signature/Rule-based）**（已知攻擊準、抓不到 Zero-day）與**異常偵測（Anomaly-based）**（建立正常基線、可偵測未知攻擊但誤報率較高）。部署：**NIDS**（網路型：置防火牆外流量雜訊大、置防火牆內偵測穿透攻擊）vs **HIDS**（主機型：監控系統檔與 Log）。
>   - **VPN（IPSec）**：透過封裝建立加密通道，分 **Transport Mode（傳輸模式）**（僅加密 IP Payload、保留原 IP Header，用於**端點對端點**）與 **Tunnel Mode（通道模式）**（加密**整個原 IP 封包並加上新 IP Header**，用於**閘道器對閘道器**保護內網拓樸）。

#### 📐 必背協定與通訊埠（Well-Known Ports）
> | Port | 協定 | 傳輸層 | 核心用途 / 考試常錯點 |
> | :---: | :--- | :---: | :--- |
> | **21 / 20** | FTP | TCP | 檔案傳輸（21 控制、20 資料） |
> | **23** | Telnet | TCP | 明文遠端登入（不安全，宜改用 SSH 22） |
> | **25** | SMTP | TCP | **寄信**（非收信！） |
> | **53** | DNS | UDP/TCP | 網域名稱解析（查詢預設 UDP，區域傳輸用 TCP） |
> | **67 / 68** | DHCP | UDP | 動態 IP 配置 |
> | **80 / 443** | HTTP / HTTPS | TCP | 網頁明文 / TLS 加密傳輸 |
> | **110** | POP3 | TCP | **收信**（通常下載後刪伺服器副本） |
> | **143** | **IMAP** | TCP | **收信**（雙向同步伺服器郵件；非 `IMTP`！） |
>
> > 🔗 **關聯**：Chapter 7 — 網路原理（Port Numbers、ARP Spoofing、DNS、防火牆層級與 IPSec）。

#### 💡 重要觀念提醒
> - **原筆記勘誤警示**：
>   - ⚠️ **`NB-CS-ERR-145`**：原筆記把資安五大目標縮寫誤寫為 `LIANA` → 正確應為 **`CIANA`**（**C**onfidentiality, **I**ntegrity, **A**vailability, **N**on-repudiation, **A**uthentication）。
>   - ⚠️ **`NB-CS-ERR-146`**：原筆記把 Pharming 寫成「網址傳嫁」→ 正確譯名為**「網址綁架／網域欺騙」**。
>   - ⚠️ **`NB-CS-ERR-147`**：原筆記嚴重誤解 Zero-day 為「不同地理地區因**時差**來不及更新 **`batch file`**」→ **完全錯誤！**「零日」指漏洞剛曝光時廠商有 **0 天**準備修補（與時區毫無關係），修補檔英文是 **`patch file`**（`batch file` 是 Windows 批次腳本 `.bat`）！
>   - ⚠️ **`NB-CS-ERR-149`**：雙介面防火牆英文為 **`Dual-Homed Host`（Dual Host）**，不是 `Duel Host`（決鬥主機）。
> - **Phishing vs Pharming 一秒分辨**：需要你「**點假信/假訊息**」被騙 → **Phishing**；你**自己打對網址**卻被 DNS/hosts 偷轉假站 → **Pharming**。

#### 📊 範例
> **題目**：某公司一週內遇到 4 起資安事件，請依序辨識「攻擊名稱」、「主要破壞的 CIANA 目標」與「最有效根本防禦措施」：
> (1) 某工程師在登入表單輸入 `admin' OR '1'='1' --`，成功免密碼進入管理後台。
> (2) 攻擊者利用一款從未公開、廠商尚未發布更新檔的瀏覽器漏洞植入惡意程式。
> (3) 駭客透過 10 萬台被控物聯網攝影機同時向公司官網發送大量 UDP/HTTP 請求導致癱瘓。
> (4) 員工電腦所有專案檔被加上 `.locked` 副檔名並跳出勒索比特幣視窗。
>
> **逐步解答**：
> 1. **SQL Injection** → 破壞 **Confidentiality / Integrity / Authentication** → **參數化查詢（Prepared Statement）**。
> 2. **Zero-day Attack（零時差攻擊）** → 破壞 C/I/A（視載荷）→ 縱深防禦、**異常偵測（Anomaly-based IDS/EDR）**、最小權限隔離與漏洞公開後立刻套用 **patch**。
> 3. **DDoS 攻擊（Botnet）** → 破壞 **Availability** → 流量清洗（Scrubbing）、CDN/Rate Limiting、Anycast 分流。
> 4. **Ransomware（勒索軟體）** → 破壞 **Availability**（及可能之機密性雙重勒索）→ **定期離線／異地不可變備份（Off-site Immutable Backup）**。

<a id="q-sec-7"></a>
#### ✏️ 練習題

**Q18.** 下列關於資訊安全攻擊與防禦機制的敘述，何者**正確**？ `[Medium]`
(A) Zero-day 攻擊專指跨時區企業因地理時差尚未部署 `batch file` 所引發的漏洞攻擊
(B) 使用者手動輸入正確的銀行網址後，因區網 DNS 快取遭毒化而被導向外觀逼真的假網站，此攻擊屬於 Phishing
(C) Signature-based（規則式）NIDS 對於偵測全新未知的 Zero-day 攻擊遠比 Anomaly-based（異常偵測）有效
(D) 密碼資料庫中存放加鹽（Salt）後的慢速雜湊（如 Argon2/bcrypt），能有效使預先計算好的彩虹表（Rainbow Table）失效

**Q19.** 某醫院內部系統規定：「使用者刷識別證與臉部辨識確認身分後，護理師只能讀取自己病房的病歷、不能修改處方箋，且系統會完整記錄每次開檔時間。」依序對應的機制為？ `[Medium]`
(A) Authorization → Authentication → Accounting
(B) Authentication → Authorization → Accounting
(C) Accounting → Authorization → Non-repudiation
(D) Authentication → Non-repudiation → Confidentiality

**Q20.** （簡答）比較 **IPSec VPN** 的 **Transport Mode** 與 **Tunnel Mode** 在「加密範圍」、「新 IP 標頭封裝」與「典型部署位置」上的差異，並說明為何公司兩間分部之間的內網互連通常選用 Tunnel Mode。 `[Hard]`

👉 [查看本節練習題答案與詳細解析](#ans-sec-7)

---

<a id="sec-8"></a>
### 8. 對稱加密、非對稱加密、RSA 與混合加密 (Symmetric, Asymmetric, RSA & Hybrid)

#### 📌 核心概念
> - **古典替換式密碼（Substitution Cipher）與凱撒密碼（Caesar Cipher）**（台聯大 **112 Q16**）：
>   - 將每個字母依固定位移量 $k$ 模 26 置換。台聯大 **112 Q16**：`A→C, B→D, ..., Y→A, Z→B`（位移 $k=+2$），將密文 **`EJCVIRV`** 往回位移 2 格（`E→C, J→H, C→A, V→T, I→G, R→P, V→T`）解密得明文 **`CHATGPT`**（已由 Python 驗證！）。
> - **一次一密／一次性密碼本（One-Time Pad, OTP）**：
>   - 使用與明文**等長、真正隨機且絕不重複使用**的金鑰 $K$ 逐位元 XOR：$C = M \oplus K$，解密 $M = C \oplus K$。Shannon 證明其具**資訊理論完美機密性（Perfect Secrecy）**；一旦重複使用同一金鑰，$C_1 \oplus C_2 = M_1 \oplus M_2$ 即洩漏資訊！
>   - *務必區分*：**One-Time Pad**（加密演算法）≠ **One-Time Password**（動態一次性登入驗證碼，如 TOTP/SMS）。
> - **對稱式加密 vs 非對稱式加密**（台聯大 **105 Q21、106 Q18**）：
>   - **對稱式（Symmetric / Secret-Key Cryptography）**：加解密使用**同一把秘密金鑰**；代表演算法 **`AES`、`DES`、`3DES`、`IDEA`、`ChaCha20`**。優點：運算極快、適合大量資料；缺點：金鑰數 $O(N^2)$ 難配送、**無法達成不可否認性**（雙方持相同金鑰）。實務配送機構為 **KDC（Key Distribution Center，如 Kerberos）**，而非 CA。
>   - **非對稱式（Asymmetric / Public-Key Cryptography / PKI）**：每人擁有成對的**公鑰（Public Key，公開）**與**私鑰（Private Key，保密）**；代表演算法 **`RSA`、`DSA`、`ECC`、`Diffie-Hellman`**。金鑰數 $O(N)$，由 **CA（Certificate Authority）** 簽發數位憑證綁定公鑰與身分。
>   - **兩大配對模式（以 A 傳送給 B 為例）**：
>     - **機密性（Confidentiality，預設）**：用 **B 的公鑰加密** → 只有 **B 的私鑰**能解開（106 Q18 (C)）。
>     - **認證／不可否認性（Authentication / Non-repudiation）**：用 **A 的私鑰加密（簽署）** → 任何人皆可用 **A 的公鑰**解開驗證來源（106 Q18 (B)）。
> - **混合加密（Hybrid Encryption / Digital Envelope，數位信封）**（台聯大 **115 Q17** 必考！）：
>   - RSA 等非對稱加密因大數模冪運算太慢，**絕不直接加密整份大型檔案**！標準 HTTPS/PGP 流程：
>     1. 隨機產生一把一次性的對稱 **Session Key（$K_s$）**。
>     2. 使用對稱加密（如 AES-256）以 $K_s$ 加密**整份大型機密檔案**（兼顧高速）。
>     3. 使用收件者 **Bob 的公鑰**以非對稱加密（如 RSA）加密 **$K_s$**（兼顧安全金鑰配送）。
>     4. 一併傳送 `(Enc_AES(File, K_s), Enc_RSA(K_s, PK_Bob))`；Bob 用私鑰解開 $K_s$，再用 $K_s$ 解開檔案（**115 Q17 正解 `(A)`**）。

#### 📐 關鍵公式 / RSA 演算法與 114 Q19 吞吐批判分析
> - **凱撒密碼公式**（字母對應 `A=0, B=1, ..., Z=25`）：
>   $$C = (P + k) \bmod 26, \qquad P = (C - k) \bmod 26$$
> - **金鑰總數比較（$N$ 位通訊者兩兩互通）**：
>   - 對稱式：$\binom{N}{2} = \frac{N(N-1)}{2} = O(N^2)$ 把｜非對稱式：$2N = O(N)$ 把。
> - **RSA 演算法五步驟**（安全性仰賴**大整數質因數分解**之困難度）：
>   1. 選兩相異質數 $p, q$，計算模數 $n = p \times q$。
>   2. 計算歐拉函數 $\phi(n) = (p-1)(q-1)$。
>   3. 選公鑰指數 $e$，滿足 $1 < e < \phi(n)$ 且 $\gcd(e, \phi(n)) = 1$。
>   4. 求私鑰指數 $d$，滿足 $e \cdot d \equiv 1 \pmod{\phi(n)}$（以擴展歐幾里得演算法求模反元素）。
>   5. 加密：$C = M^e \bmod n$；解密：$M = C^d \bmod n$（其中 $0 \le M < n$）。
> - **台聯大 107 Q15 手算驗證**（已由 Python 驗算）：
>   已知 $p=11, q=5, e=7, M=12$：
>   $n = 55,\ \phi(55) = 10 \times 4 = 40$（驗證 $d = 23$ 因 $7 \times 23 = 161 \equiv 1 \pmod{40}$）。
>   使用平方乘演算法（Square-and-Multiply）求 $12^7 \bmod 55$：
>   $12^1 \equiv 12,\ 12^2 = 144 \equiv 34 \equiv -21,\ 12^4 \equiv (-21)^2 = 441 \equiv 1 \pmod{55}$。
>   故 $C = 12^{4+2+1} \equiv 1 \times 34 \times 12 = 408 \equiv \mathbf{23} \pmod{55}$ → 正解 **`(A) 23`**！（且 $23^{23} \bmod 55 = 12$ 驗證無誤！）
> - **台聯大 114 Q19（AES-256 多執行緒吞吐估算 — 審慎批判拆解！）**：
>   - 原題：「每次加密操作耗時 $0.1\text{ ms}$，需在 $1\text{ hour}$（$3600\text{ s}$）內加密 $100\text{ GB}$ 資料，最少需多少執行緒？」選項：`(A) 100  (B) 200  (C) 400  (D) 1000  (E) 2778`。
>   - **嚴謹物理批判：原題幹未明寫「單次加密操作的區塊大小（Block / Chunk Size）」，導致嚴格意義上條件不足！** 透過 Python 反推所有合理假設如下：
>     - 必要吞吐量（採 SI 十進位 $100\text{ GB} = 10^{11}\text{ B}$）：$\frac{10^{11}\text{ B}}{3600\text{ s}} = 27{,}777{,}777.78\text{ B/s} \approx 27.78\text{ MB/s}$；單一執行緒速率 $= \frac{1}{0.0001\text{ s}} = 10{,}000\text{ ops/s}$（每小時 $3.6 \times 10^7\text{ ops}$）。
>     - **假設 A（標準 AES 128-bit = 16 Bytes 區塊）**：單執行緒吞吐 $= 16\text{ B} \times 10^4 = 160\text{ KB/s}$ → $\lceil \frac{27.78\text{ MB/s}}{0.16\text{ MB/s}} \rceil = \lceil 173.61 \rceil = \mathbf{174\text{ 執行緒}}$（若採二進位 $100\text{ GiB} = 100 \times 1024^3\text{ B}$，則為 $\lceil 186.41 \rceil = \mathbf{187\text{ 執行緒}}$，選項 B=`200` 為最小可覆蓋值）。
>     - **假設 B（反推選項 E = `2778` 的隱含假設）**：
>       $$\left\lceil \frac{100 \times 10^9\text{ B}}{3600\text{ s} \times 10^4\text{ ops/s} \times \mathbf{1\text{ B/op}}} \right\rceil = \left\lceil \frac{27{,}777.78\text{ KB/s}}{10\text{ KB/s}} \right\rceil = \lceil 2777.78 \rceil = \mathbf{2778\text{ 執行緒}}$$
>       **真相**：只有當命題者隱含假設 **`1 operation = 1 Byte`（等價單執行緒僅 $10\text{ KB/s}$）**時，才會精確得出 `2778`！（若是 `1 KB/op`，單執行緒即 $10\text{ MB/s}$，僅需 `3` 執行緒；若是 `10 KB/op`，單執行緒即 $100\text{ MB/s}$，`1` 執行緒即足！）
>     - **考場提醒**：真實現代 CPU 搭配 AES-NI 硬體加速，單核 AES 吞吐可達數 GB/s；但面對此類「漏寫 chunk 大小」的選擇題，考生應檢查目標吞吐 `27.78 MB/s` 與 `10^4 ops/s` 的比值（`2777.78 → 2778`）及 16 B AES 區塊值（`174/187`），才能看破出題者究竟採何種隱含假設，而非盲目硬背數字。

#### 💡 重要觀念提醒
> - **原筆記勘誤警示**：
>   - ⚠️ **`NB-CS-ERR-148`**：兩處致命錯誤！(1) 以隨機金鑰逐位元 XOR 加密稱為 **`One-Time Pad`**，**絕非 `One Time Password`**；(2) **`CA`（Certificate Authority）屬於非對稱式 PKI**，原筆記卻將「對稱式加密」用紅線連向 CA！對稱式加密搭配的是 **KDC**（台聯大 **105 Q21** 正是直接考這個對比！）。
> - **對稱 vs 非對稱速記表**：
>
> | 比較項目 | 對稱式加密（Symmetric） | 非對稱式加密（Asymmetric / PKI） |
> | :--- | :--- | :--- |
> | 金鑰結構 | 1 把共用 Secret Key | 成對 Public + Private Key |
> | $N$ 人金鑰總數 | $N(N-1)/2 = O(N^2)$ | $2N = O(N)$ |
> | 運算速度 | **極快**（適合加密大檔） | 慢（大數運算，適合加密小金鑰/雜湊） |
> | 金鑰配送/信任機構 | **KDC**（如 Kerberos） | **CA**（簽發 X.509 數位憑證） |
> | 不可否認性 | ❌ 無法提供 | ✅ 可提供（私鑰簽署） |
> | 常見演算法 | AES, DES, 3DES, IDEA, ChaCha20 | RSA, DSA, ECC, Diffie-Hellman |
>
> - **快速檢查 105 Q21（多選）**：(A) CIA 三目標 ✓；(B) 非對稱只用一把公鑰 ✗；(C) 對稱用 CA 憑證 ✗；(D) Confidentiality 用 Hash 產生 "message digit" ✗（錯在 Confidentiality 應為 Integrity、message digit 應為 message digest）；(E) 對稱實務解為 KDC ✓ → 正解 **`(A)(E)`**！
> - **快速檢查 106 Q18（多選）**：**(A)(B)(C) 正確**；(D) 私鑰絕不能公開 ✗；(E) 對稱才稱 Secret Key ✗。

#### 📊 範例（以下全數經 Python 驗算）
> **題目**：在 RSA 系統中，取質數 $p = 13,\ q = 7$，選公鑰指數 $e = 5$。
> (1) 求模數 $n$、$\phi(n)$ 與私鑰指數 $d$。
> (2) 明文 $M = 19$，以平方乘演算法計算密文 $C = M^e \bmod n$，並驗證解密 $C^d \bmod n = 19$。
>
> **逐步解答**：
> 1. $n = 13 \times 7 = 91$；$\phi(91) = (13-1)(7-1) = 12 \times 6 = 72$。
>    檢查 $\gcd(5, 72) = 1$ ✓。求 $5d \equiv 1 \pmod{72}$：因 $5 \times 29 = 145 = 2 \times 72 + 1$，故 **$d = 29$**。
> 2. **加密 $19^5 \bmod 91$**（$5 = 4 + 1$）：
>    - $19^1 \equiv 19 \pmod{91}$
>    - $19^2 = 361 = 3 \times 91 + 88 \equiv 88 \equiv -3 \pmod{91}$
>    - $19^4 \equiv (-3)^2 = 9 \pmod{91}$
>    - $C \equiv 19^4 \cdot 19^1 \equiv 9 \times 19 = 171 = 1 \times 91 + 80 \equiv \mathbf{80} \pmod{91}$。
> 3. **解密驗證 $80^{29} \bmod 91$**（$29 = 16 + 8 + 4 + 1$）：
>    - $80 \equiv -11 \pmod{91}$
>    - $80^2 \equiv (-11)^2 = 121 \equiv 30 \pmod{91}$
>    - $80^4 \equiv 30^2 = 900 \equiv 81 \equiv -10 \pmod{91}$
>    - $80^8 \equiv (-10)^2 = 100 \equiv 9 \pmod{91}$
>    - $80^{16} \equiv 9^2 = 81 \equiv -10 \pmod{91}$
>    - $M \equiv 80^{16} \cdot 80^8 \cdot 80^4 \cdot 80^1 \equiv (-10) \cdot 9 \cdot (-10) \cdot (-11) = -9900$；因 $109 \times 91 = 9919$，$-9900 \equiv \mathbf{19} \pmod{91}$ ✓！
>
> **最終答案**：(1) $n=91, \phi(n)=72, d=29$；(2) 密文 $C = 80$，解密驗證得 $19$。

<a id="q-sec-8"></a>
#### ✏️ 練習題

**Q21.** 在 RSA 演算法中，選擇 $p = 17,\ q = 3,\ e = 5$。若欲加密明文 $M = 6$，請問私鑰指數 $d$ 與加密後密文 $C$ 分別為何？ `[Medium]`
(A) $d = 41,\ C = 24$
(B) $d = 13,\ C = 24$
(C) $d = 13,\ C = 36$
(D) $d = 32,\ C = 45$

**Q22.** （綜合計算）
1. 某凱撒加密法規定 `A→D, B→E, ..., Z→C`，收到的密文為 `VHFXULWB`，請解密出原始明文。
2. 在 One-Time Pad 中，明文 $M = 101101_2$，金鑰 $K = 011010_2$，求密文 $C$；並簡述若攻擊者發現兩則密文 $C_1, C_2$ 共用同一把金鑰 $K$，會發生什麼資安風險？
3. 某公司有 100 位員工須兩兩建立加密通訊，若改採非對稱式加密相較對稱式加密，總金鑰數量減少幾把？ `[Medium]`

**Q23.** 假設某資料中心明確規定：使用 **AES-256**（標準區塊大小 **128 bits = 16 Bytes**），**每加密 1 個 16-Byte 區塊耗時 $0.05\text{ ms}$**。若須在 **2 小時（$7200\text{ s}$）**內完成 **$360\text{ GB}$（採十進位 $10^9\text{ B/GB}$）** 的批次加密，不考慮額外 I/O 與排程開銷，最少需要幾條並行執行緒？ `[Hard]`
(A) 156
(B) 157
(C) 2500
(D) 5000

👉 [查看本節練習題答案與詳細解析](#ans-sec-8)

---

<a id="sec-9"></a>
### 9. 雜湊、數位簽章、MAC、隱寫術與區塊鏈 (Hash, Digital Signature, MAC & Blockchain)

#### 📌 核心概念
> - **密碼學雜湊函數（Cryptographic Hash Function）**（如 `SHA-256`、`SHA-3`；**`MD5` 與 `SHA-1` 已被證實可產生碰撞而遭淘汰**）：
>   - 將任意長度輸入壓縮為固定長度摘要（Message Digest），具**單向不可逆性（One-way）**與**雪崩效應（Avalanche Effect：改 1 bit 導致約半數輸出 bit 翻轉）**。
>   - 三大安全性質：(1) **原像抗性（Pre-image Resistance）**：已知 $h$ 難找 $x$ 使 $H(x)=h$；(2) **第二原像抗性（2nd Pre-image Resistance）**：已知 $x_1$ 難找 $x_2 \neq x_1$ 使 $H(x_1)=H(x_2)$；(3) **碰撞抗性（Collision Resistance）**：難找任意兩不同 $(x_1, x_2)$ 使 $H(x_1)=H(x_2)$。
>   - 因**生日悖論（Birthday Paradox）**，對 $n$-bit 雜湊找碰撞僅需約 $O(2^{n/2})$ 次嘗試（而非 $O(2^n)$），故 `SHA-256` 的碰撞安全強度約為 **128 bits**。
> - **數位簽章（Digital Signature）**（台聯大 **112 Q15** 必考鐵則！）：
>   - **簽署（發送方 Alice）**：對訊息 $M$ 做 Hash 得摘要 $H(M)$ → 用 **Alice 的私鑰（Private Key）** 進行**非對稱加密（簽署）**得簽章 $S = \text{Sign}_{SK_A}(H(M))$ → 將 **$(M,\ S)$ 連同明文**傳給 Bob。
>   - **驗證（接收方 Bob）**：一方面對收到的 $M$ 重算 $h_1 = H(M)$；另一方面用 **Alice 的公鑰（Public Key）** 解密（驗證）簽章得 $h_2 = \text{Verify}_{PK_A}(S)$。若 $h_1 = h_2$ 則驗證通過！
>   - **提供之服務**：✅ 完整性（Integrity）、✅ 來源認證（Authentication）、✅ **不可否認性（Non-Repudiation）**。
>   - **🚨 必考鐵則：數位簽章本身「不提供機密性（Confidentiality）」！（112 Q15 正解 `(D)`）** 因訊息 $M$ 仍為明文傳輸，且所有人都能取得 Alice 公鑰！若需同時保密，必須再搭配接收方 **Bob 的公鑰 / Hybrid Encryption** 加密封裝。
> - **訊息鑑別碼（Message Authentication Code, MAC / HMAC）**（台聯大 **114 Q7** 必考！）：
>   - 將訊息 $M$ 與雙方共享的**秘密金鑰 $K$** 共同輸入雜湊/加密函數（如 `HMAC-SHA256`）產生固定長度認證標籤 $T = \text{MAC}_K(M)$，將 $(M, T)$ 傳給對方。
>   - **提供之服務**：✅ **完整性（Integrity）+ ✅ 認證性（Authenticity）**（**114 Q7 正解 `(A)`**）。
>   - **不提供之服務**：❌ **機密性**（$M$ 仍是明文）、❌ **不可否認性**（因為**收發雙方共用同一把 $K$**，Bob 也能自行偽造一份有效 MAC 並聲稱是 Alice 寄的！）。
> - **CA 數位憑證（Digital Certificate, X.509）與 PKI**：
>   - 由受信任的**憑證機構（Certificate Authority, CA）**驗證身分後，將「擁有者身分 + 公鑰 + 有效期限 + 簽發者」以 **CA 的私鑰簽署**成憑證，解決「公鑰是否真屬於 Bob」的 MITM 問題；憑證作廢查詢透過 **CRL** 或 **OCSP**。
> - **隱寫術（Steganography）**（台聯大 **109 Q25** 正解 `(B)`！）：
>   - 加密法（Cryptography）是**「隱藏訊息的意義（使看不懂）」**；隱寫術是**「隱藏訊息的存在（使不知道有秘密訊息）」**——將機密藏進無害載體媒體中（如影像檔最低有效位元 LSB、影片、音訊）。
> - **區塊鏈（Blockchain）與共識機制**：
>   - 以雜湊指標（Previous Block Hash）與 **Merkle Tree** 串接不可竄改分散式帳本，天然強化 **Integrity 與 Non-Repudiation**。
>   - **PoW（Proof of Work，工作量證明）**：礦工競爭算力解雜湊難題取得出塊權（如早期 Bitcoin；高耗能）。
>   - **PoS（Proof of Stake，權益證明）**：依質押幣量與幣齡等機率抽選出塊驗證者（如現代 Ethereum；低耗能）。

#### 📐 關鍵協定流程 / 四大密碼學工具必背比較矩陣
> - **Hash vs MAC vs Digital Signature vs Encryption 總對照表**：
>
> | 技術 | 金鑰種類 | 可逆還原明文？ | Confidentiality<br>機密性 | Integrity<br>完整性 | Authentication<br>認證性 | Non-Repudiation<br>不可否認性 |
> | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
> | **Hash**（SHA-256） | 無金鑰 | ❌ 單向 | ❌ | △（需另傳可信雜湊值） | ❌ | ❌ |
> | **MAC / HMAC**（114 Q7） | 共用**對稱**金鑰 | ❌ 單向 | ❌ | ✅ | ✅ | ❌（雙方同金鑰） |
> | **Digital Signature**（112 Q15） | 發方**私鑰簽/公鑰驗** | ❌（僅解開摘要） | **❌** | ✅ | ✅ | **✅** |
> | **Symmetric / Asymmetric Enc.** | 共用 / 收方公鑰 | ✅ 可解密 | **✅** | ❌（需另加 MAC/AEAD） | △（單純加密無） | ❌ |
> | **Sign + Hybrid Encrypt** | 雙組齊備 | ✅ | **✅** | **✅** | **✅** | **✅** |
>
> *(註：現代 TLS 1.3 使用 **AEAD** 模式如 `AES-GCM` / `ChaCha20-Poly1305`，在單一對稱原語內同時提供 Confidentiality + Integrity/Authenticity。)*

#### 💡 重要觀念提醒
> - **原筆記勘誤警示**：
>   - ⚠️ **`NB-CS-ERR-149`**：原筆記在數位簽章流程圖「用 A 的公鑰解密」上方誤標為 **`對稱 Symmetric Encryption`** → **極度嚴重錯誤！** 數位簽章使用 A 的私鑰簽署、A 的公鑰驗證，是**百分百的非對稱式密碼學（Asymmetric Cryptography）**！
> - **109 Q25 逐項驗證**：(A) 把 Confidentiality 的定義誤給 Authentication ✗；**(B) Steganography 把機密藏入影像/影片等載體 ✓**；(C) 公鑰密碼學用「共用金鑰」溝通 ✗（那是對稱式）；(D) DoS 攻擊 Confidentiality ✗（攻擊 Availability）。
> - **簽章 vs 加密先後順序進階觀念**：一般建議 **Sign-then-Encrypt**（先以發方私鑰簽署、再用收方公鑰/Session Key 加密，避免簽章本身暴露發方身分或遭第三方重新包裝），或實務於簽章中明確包含**收件者身分資訊**以防轉發攻擊（Surreptitious Forwarding）。

#### 📊 範例
> **題目**：Alice 欲傳送一份機密商業合約 $M$ 給 Bob，要求同時滿足 **CIANA 中的 C、I、A(認證)、N 四項特性**。請評估下列三種設計方案各自的缺陷，並寫出正確完整方案：
> - 方案一：只傳送 `(M, HMAC_K(M))`，其中 $K$ 為雙方共享秘密。
> - 方案二：只傳送 `(M, Sign_{SK_A}(H(M)))`。
> - 方案三：隨機產生 `K_s`，傳送 `(Enc_{K_s}(M), Enc_{PK_B}(K_s))`。
>
> **逐步解答**：
> - **方案一缺陷**：缺乏 **Confidentiality**（$M$ 明文），且缺乏 **Non-Repudiation**（Bob 亦持有 $K$，可自行偽造簽署）。
> - **方案二缺陷**：缺乏 **Confidentiality**（任何竊聽者皆可直接讀出 $M$）。
> - **方案三缺陷**：僅有 Confidentiality；由於 `PK_B` 是公開的，攻擊者 Oscar 也能冒充 Alice 寄一份假合約給 Bob（缺乏 **Authentication / Non-Repudiation**，且無 Integrity 檢驗）。
> - **正確方案（Sign + Hybrid Encryption / 數位信封）**：
>   1. Alice 產生簽章 $S = \text{Sign}_{SK_A}(H(M))$。
>   2. 隨機產生一次性對稱 Session Key $K_s$。
>   3. 用 $K_s$ 對稱加密 `(M, S)`（含收件者 Bob 身分）得密文 $C = \text{Enc}_{K_s}(M \parallel S)$，並用 Bob 的公鑰加密 $K_s$ 得 $E_K = \text{Enc}_{PK_B}(K_s)$。
>   4. 傳送 `(C, E_K)`：Bob 用 $SK_B$ 解出 $K_s$ → 解出 $(M, S)$ → 用 $PK_A$ 驗證 $S$ 等於 $H(M)$ → **C、I、Auth、Non-Repudiation 四項全達！**

<a id="q-sec-9"></a>
#### ✏️ 練習題

**Q24.** 關於 **MAC（Message Authentication Code）** 與 **Digital Signature（數位簽章）** 的比較，下列敘述何者**正確**？ `[Medium]`
(A) MAC 同時提供機密性（Confidentiality）與不可否認性（Non-repudiation）
(B) Digital Signature 採對稱式演算法簽署訊息摘要，因此運算效率比 HMAC 快數百倍
(C) Digital Signature 無法直接提供機密性，但能提供不可否認性；MAC 能提供完整性與認證性，卻無法提供不可否認性
(D) 只要對方附帶單純未加金鑰的 `SHA-256(M)` 與明文 `M` 一同傳輸，就能保證防範中間人竄改（Integrity）

**Q25.** 下列關於雜湊函數、數位憑證、隱寫術與區塊鏈的敘述，何者**正確**？ `[Medium]`
(A) 由於 `SHA-256` 輸出為 256 bits，要找到任意兩個不同訊息產生相同雜湊值（Collision），攻擊者平均需要約 $2^{256}$ 次運算
(B) X.509 數位憑證由憑證機構（CA）以**申請者自己的私鑰**簽署，以確保申請者不會偽造憑證
(C) 隱寫術（Steganography）的目標在於隱藏「秘密訊息的存在」，常將資料嵌入圖片或影音載體中；而密碼學加密則旨在隱藏「訊息的內容意義」
(D) PoS（Proof of Stake）共識機制透過大量消耗算力解開雜湊難題取得記帳權，而 PoW（Proof of Work）則依持幣質押量決定驗證權

**Q26.** （整合除錯）工程師小陳設計一個機密投票提交協定：將選票 $M$ 以 **Bob（計票中心）的公鑰**加密後再做 `SHA-256` 雜湊，將 `(Enc_{PK_B}(M), SHA-256(Enc_{PK_B}(M)))` 送出，並宣稱：「已滿足機密性、完整性與不可否認性！」請指出該宣稱中的 **至少兩項安全漏洞**，並提出最小修改方案。 `[Hard]`

👉 [查看本節練習題答案與詳細解析](#ans-sec-9)

---

## 📋 本章重點速記表

| # | 觀念 | 一句話定義 | 核心公式 / 記憶錨點 |
|:--|:-----|:----------|:-------------------|
| 1 | **ANSI/SPARC 三層架構** | 外部 View / 概念 Logical / 內部 Physical 解耦 | 改內不改概＝實體獨立；改概不改外＝邏輯獨立 |
| 2 | **三大完整性限制** | Entity / Referential / Domain | PK 不可 `NULL`；**FK 可為 `NULL` 非 `0`** |
| 3 | **EER 特殊化** | 父類別→子類別兩維度限制 | Disjoint(`d`) vs Overlap(`o`)；Partial(單線) vs Total(雙線) |
| 4 | **正規化 1NF→BCNF** | 消除冗餘與新增/刪除/修改異常 | 1NF 原子；2NF 去部分；3NF 去遞移；BCNF 決定因子必 Super Key |
| 5 | **Armstrong 公理** | FD 推論完備系統（分解僅拆右側） | 反身、擴充（$\gamma X \to \gamma Y$）、遞移、聯集、分解 |
| 6 | **SQL 邏輯執行序** | 與書寫順序不同，決定 `WHERE`/`HAVING` | `FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY` |
| 7 | **EXISTS / JOIN / 集合** | 語意陷阱高發區 | 非關聯 `EXISTS` 全表輸出；`NATURAL JOIN` 合併同名欄；`UNION` 去重 |
| 8 | **B+Tree 索引（114 Q17）** | 維持鍵值有序以加速範圍查詢 | $O(\log_d N + k)$ vs 全表 $O(N)$；Hash 索引不支援 `BETWEEN` |
| 9 | **ACID 與 2PL** | 交易正確性與可序列化保證 | A=全做全不做(Undo)；D=WAL/Redo；2PL Phase 1 加鎖兼讀寫 |
| 10 | **CAP 與 NoSQL** | 網路分區時 C 與 A 二選一 | `|C,A,P| ≤ 2`；Wide-Column(`HBase/Cassandra`)、Doc(`MongoDB`)、Mem(`Redis`) |
| 11 | **CIANA 與 AAA** | 資安目標與存取控制 | Auth(你是誰) vs Authz(權限) vs Acct(紀錄)；Zero-day=0天修補 |
| 12 | **對稱 vs 非對稱** | 速度 vs 金鑰管理與不可否認性 | 對稱 $N(N-1)/2$ + **KDC**；非對稱 $2N$ + **CA** |
| 13 | **RSA 加解密（107 Q15）** | 大質數分解困難度之非對稱演算法 | $ed \equiv 1 \pmod{\phi(n)}$；$C=M^e\bmod n$；$M=C^d\bmod n$ |
| 14 | **Hybrid（115 Q17）** | 兼顧速度與安全配送之標準架構 | 隨機 Session Key 加密大檔 + 收方公鑰加密 Session Key |
| 15 | **簽章 vs MAC vs 隱寫** | 認證/完整/不可否認/隱蔽之邊界 | 簽章**無保密**(112 Q15)；MAC **無不可否認**(114 Q7)；隱寫藏存在(109 Q25) |

---

## 🃏 考前速查卡片

| 正面 (問題) | 背面 (答案) |
|:-----------|:-----------|
| 外來鍵（Foreign Key）在參考找不到對象時可填 `0` 嗎？ | **不行！** 必須填 **`NULL`**（或被參照表 PK 確實存在的值），除非 `0` 本來就是合法 PK（`ERR-044`）。 |
| SQL 中 `WHERE` 和 `HAVING` 差在哪？`ORDER BY` 降冪怎麼拼？ | `WHERE` 分組**前**過濾單列；`HAVING` 分組**後**過濾群組（可含聚合函數）。降冪是 **`DESC`**（非 `DSC`，`ERR-073`）。 |
| 非關聯 `EXISTS (SELECT * FROM T WHERE x='A')` 若成立，輸出幾筆？ | 輸出外層查詢的**全部資料列**（因為 `EXISTS` 僅判斷子查詢是否非空，`ERR-075`）。 |
| `NATURAL JOIN` 與 `INNER JOIN ... ON R.B = S.B` 輸出欄數差在哪？ | `NATURAL JOIN` **自動合併同名欄 `B`**（少 1 欄）；`INNER JOIN ON` **保留兩個 `B` 欄**（`ERR-078`）。 |
| 1,000 萬筆表查 `WHERE price BETWEEN 100 AND 200` 慢 45 秒，最佳解？ | 在 `price` 欄位建立 **B-Tree / B+Tree Index**（114 Q17；**勿選 Hash Index**）。 |
| ACID 中「全做或全不做」是哪一項？ | **Atomicity（單元性）**，非 Consistency（一致性，`ERR-123`）。 |
| CAP 定理的 `C` 是 Eventual Consistency 嗎？能三全其美嗎？ | **否！** `C` 是**強一致性（Linearizability）**；分散式系統**最多同時保證 2 項**（`ERR-124, 125`）。 |
| Zero-day 攻擊是「地理時差」導致沒裝 `batch file` 嗎？ | **錯！** 指漏洞公開/遭利用時廠商僅有 **0 天時間修補**（修補檔叫 **`patch file`**，`ERR-147`）。 |
| 對稱式與非對稱式加密各自對應 KDC 還是 CA？ | 對稱式 → **KDC**；非對稱式（PKI）→ **CA**（105 Q21、`ERR-148`）。 |
| One-Time Pad 與 One-Time Password 差在哪？ | **Pad**＝等長隨機金鑰 XOR 完美加密；**Password**＝登入用一次性動態驗證碼（`ERR-148`）。 |
| Digital Signature 使用哪種加密？缺哪項資安目標？ | **非對稱加密**（絕非對稱，`ERR-149`）；**不提供機密性（Confidentiality）**（112 Q15）。 |
| MAC（如 HMAC）提供哪兩項特性？缺哪兩項？ | 提供 **Integrity + Authenticity**（114 Q7）；**缺 Confidentiality 與 Non-Repudiation**。 |
| 隱寫術（Steganography）與加密（Cryptography）的核心差異？ | 隱寫術隱藏訊息的**存在**（109 Q25）；加密隱藏訊息的**內容意義**。 |

---

## ⚠️ 本章常見考試陷阱（含原筆記 20 處勘誤總整理）

1. **FK 誤填 `0`（`NB-CS-ERR-044`）**：實體完整性要求 PK `NOT NULL`，FK 可為 `NULL`（絕非整數 `0`）。
2. **M:N 基數比與 EER 術語誤拼（`NB-CS-ERR-045`、`046`、`047`）**：M:N 應標 `M:N`（非兩側皆 `M`）；EER 重疊限制為 **`Overlap`**（非 `Overlay`）；另原筆記 DB 章頁頂混入的統計變異數算式漏寫 $\bar{x}^2$（`ERR-047`），與計概無關。
3. **Armstrong 擴充律筆誤與拆左側（`NB-CS-ERR-053`）**：擴充律是 $\gamma a \to \gamma b$（箭頭非等號 `=`）；分解律只能拆右側 RHS。
4. **SQL 拼字與漏表（`NB-CS-ERR-072`、`073`、`074`）**：`Structured`（非 Structure）；`DESC`（非 `DSC`）；`WHERE` 引用的每一張表都必須出現在 `FROM` 子句中。
5. **EXISTS / 子查詢別名 / 引號陷阱（`NB-CS-ERR-075`、`076`）**：非關聯 `EXISTS` 非空時回傳全表；關聯子查詢別名與欄位需精確對應（`PC.Cid = 'C1'`，字串用單引號）。
6. **集合去重與 Natural Join 欄數（`NB-CS-ERR-077`、`078`）**：關聯式代數 `∪` 與 `π` 皆自動去重（`UNION` 去重、`UNION ALL` 保留）；`NATURAL JOIN` 合併同名欄位（少 1 欄）。
7. **ACID / 2PL 執行階段錯置（`NB-CS-ERR-123`、`124`）**：Atomicity 才是「全做全不做」；2PL 在 Phase 1（Growing）即可讀寫，Phase 2 只釋放鎖。
8. **NoSQL 與 CAP 誤解（`NB-CS-ERR-124`、`125`）**：NoSQL＝Not Only SQL；CAP 最多滿足 **2 項**；C＝**強一致性**（非最終一致性）；HBase/Bigtable/Cassandra 屬 **Wide-Column**；拼寫為 **MongoDB / Redis**。
9. **CIANA 與 Pharming 誤字（`NB-CS-ERR-145`、`146`）**：縮寫是 **CIANA**（非 LIANA）；Pharming＝網址綁架/網域欺騙（非「傳嫁」）。
10. **Zero-day 誤解為「地理時差 + batch file」（`NB-CS-ERR-147`）**：零時差與時區無關，修補檔是 **`patch file`**。
11. **OTP / CA / 數位簽章加密法錯配（`NB-CS-ERR-148`、`149`）**：XOR 加密是 **One-Time Pad**；**CA** 屬非對稱 PKI（對稱用 **KDC**）；數位簽章屬**非對稱加密**（且不提供 Confidentiality）；雙介面主機為 **Dual-Homed Host**（非 Duel）。
12. **114 Q19 條件缺失陷阱**：未明寫每操作區塊大小（Block/Chunk Size）即問 AES-256 執行緒數——`16 B/op` 給 `174`（SI）/ `187`（GiB），`1 B/op`（$10\text{ KB/s/thread}$）才剛好給選項 (E) `2778`；做計算題必先標明單位與區塊假設！

---

## 🔑 本章練習題答案與詳細解析 (Answer Key)

<a id="ans-sec-1"></a>
### Section 1 解答｜[↩ 返回題目](#q-sec-1)｜[🗺️ 返回知識樹](#tree-diagram)

- **Q1.** **答案：`(B)`**
  - **解析**：題目要求選出「最不符合」的敘述。**(B) 錯誤**，實體資料獨立性是指內部層變更不影響概念層，並非讓應用程式「略過概念層」直接存取資料字典。
  - **誘答辨析**：**(A)** 正確，不需指定伺服器＝Location Transparency，隱藏副本與容錯切換＝Replication/Failure Transparency；**(C)**、**(D)** 對 Data Warehouse 與 Data Mart 定義皆正確。
- **Q2.** **答案：`(C)`**
  - **解析**：Data Dictionary 存放綱目、限制與統計資訊（Metadata），供查詢最佳化器選擇執行計畫。
  - **誘答辨析**：**(A)** 邏輯獨立性比實體獨立性**更難**達成（概念層改動往往需要重寫 View 映射）；**(B)** 一個 DB 可有多份 External Schema，但**只有一份** Conceptual Schema；**(D)** 星狀綱目用於 **OLAP / Data Warehouse**，OLTP 著重高度正規化減少寫入異常。
- **Q3.** **參考解答**：
  - **External vs Internal 職責**：External Schema 面向**不同使用者角色**，負責安全性欄位隱藏、命名調整與視表呈現；Internal Schema 面向**儲存引擎與效能**，負責索引（B+Tree/Hash）、實體頁面配置、壓縮與檔案組織。
  - **為何新增必填無預設值欄位破壞邏輯獨立性**：既有的外部應用程式透過舊 View 執行 `INSERT` 時不會提供該新欄位，由於該欄位要求 `NOT NULL` 且無預設值，DBMS 無法自動填入合法值而必須拒絕寫入，迫使修改舊應用程式或補上預設值／允許 NULL。

<a id="ans-sec-2"></a>
### Section 2 解答｜[↩ 返回題目](#q-sec-2)｜[🗺️ 返回知識樹](#tree-diagram)

- **Q4.** **答案：`(C)`**
  - **解析**：Foreign Key 允許 `NULL`（除非加上 `NOT NULL`），且 `NULL` 不違反 Referential Integrity。
  - **誘答辨析**：**(A)** 經典 `NB-CS-ERR-044` 陷阱！FK 填 `0` 若 `Customer` 無 `cid=0` 會直接違反參考完整性；**(B)** 實體完整性要求 PK 組合**整體唯一**且任一組成欄不可為 `NULL`，個別欄位本來就可以重複；**(D)** Alternate Key 是**未被選為 PK 的 Candidate Key**。
- **Q5.** **答案：`(B)`**
  - **解析**：`Division ←(M:1)— Department —(1:M)→ Employee` 形成典型的 **Fan Trap（扇形陷阱）**，導致無法判斷哪位員工屬哪個 Division；`Employee` 特化為 `Engineer` / `Manager`：「不可兼任」＝ **Disjoint (`d`)**、「不一定屬於任一類」＝ **Partial（單線）**。
  - **誘答辨析**：**(A)/(D)** Chasm Trap 是因可選參與（`0..*`）造成路徑斷裂，非雙 `1:M` 扇形展開；**(C)** Total 代表所有員工必屬 Engineer 或 Manager 其一，與題意相反。
- **Q6.** **參考解答**：
  1. 「施作日期」與「劑量」取決於特定病患與特定治療的配對，必須掛在 M:N **關係菱形**「接受治療」上（Relationship Attribute），不可置於單側實體。
  2. 「年齡」＝**衍生屬性（Derived Attribute）**，畫**虛線橢圓**；「電話」＝**多值屬性（Multi-valued Attribute）**，畫**雙橢圓**。
  3. M:N 關係轉關聯表時，須建立關聯表 `Patient_Treatment(pid, tid, date, dosage)`（若同一病患同一日可接受多次同治療，可加入 `date` 或流水號作為複合 PK，如 `(pid, tid, date)`）；另外多值屬性 `phone` 須拆為獨立表 `Patient_Phone(pid, phone)` 達 1NF。

<a id="ans-sec-3"></a>
### Section 3 解答｜[↩ 返回題目](#q-sec-3)｜[🗺️ 返回知識樹](#tree-diagram)

- **Q7.** **答案：`(A)`**（已由 Python 驗證）
  - **解析**：`A` 只出現於左側（必屬所有 CK），驗證屬性閉包：
    - `A`：$A^+ = \{A, B\}$ ≠ 全集（排除 D 與 B 的 `AB`）。
    - `AC`：$\{A,C\} \xrightarrow{A\to B} \{A,B,C\} \xrightarrow{BC\to D} \{A,B,C,D\} \xrightarrow{D\to E} \{A,B,C,D,E\} \xrightarrow{E\to CF} \{A,B,C,D,E,F\}$ ✓。
    - `AD`：$\{A,D\} \to \{A,B,D,E,C,F\}$ ✓。
    - `AE`：$\{A,E\} \to \{A,B,C,E,F,D\}$ ✓。
    - `AF`：`{A,B,F}` 無法觸發 `BC→D`、`D→E` 或 `E→CF`，故 $AF^+ = \{A,B,F\}$ ≠ 全集（排除 C）！
  - **誘答辨析**：**(C)** 的 `AF` 看似有 `F`（跟 `C` 一起出現在 `E→CF` 右側）很對稱，但 `F` 不出現在任何 FD 左側，完全無法幫助推導。
- **Q8.** **答案：`(B)`**（已由 Python 驗證）
  - **解析**：本題為經典「**3NF 但非 BCNF 且無法兼得相依保持**」教科書反例！
    - Candidate Keys：$(AB)^+ = \{A,B,C\}$ 且 $(AC)^+ = \{A,B,C\}$，故 Candidate Keys 為 **`{AB, AC}`**（所有屬性 `A, B, C` 皆為 **Prime Attribute**！）。
    - 檢查 **3NF**：`AB→C`（`AB` 是 Super Key ✓）；`C→B`（`B` 是 Prime Attribute ✓）→ **滿足 3NF**！
    - 檢查 **BCNF**：`C→B` 的決定因子 `C` 閉包為 `{C, B} ≠ {A,B,C}`，非 Super Key → **不滿足 BCNF**！
    - 拆解至 BCNF：$R_1(B, C)$ 與 $R_2(A, C)$（交集 `{C}` 決定 `B`，故為 **Lossless Join**），但原 FD $AB \to C$ 跨兩表，**無法在單一子表內檢查（失去 Dependency Preservation）**。
  - **誘答辨析**：**(A)** 漏找 `AC`；**(C)** `C` 無法決定 `A`；**(D)** $R_1 \cap R_2 = \{C\}$ 且 $C \to B$ 決定 $R_1$，是無損分割。
- **Q9.** **參考解答**（已由 Python 驗證）：
  1. **Candidate Keys**：
     - `A`：$\{A\} \to \{A,B,C\} \to \{A,B,C,D\} \to \{A,B,C,D,E\}$ ✓
     - `E`：$\{E\} \to \{E,A\} \to$ 全集 ✓
     - `BC`：$\{B,C\} \xrightarrow{B\to D} \{B,C,D\} \xrightarrow{CD\to E} \{B,C,D,E\} \xrightarrow{E\to A} \{A,B,C,D,E\}$ ✓
     - `CD`：$\{C,D\} \xrightarrow{CD\to E} \{C,D,E\} \xrightarrow{E\to A} \{A,B,C,D,E\}$ ✓
     - 完整 Candidate Keys = **`{A, BC, CD, E}`**。
  2. **正規化判定**：所有屬性 `A, B, C, D, E` 皆出現於某個 Candidate Key 中（全為 **Prime Attribute**），故**符合 3NF**；但 $B \to D$ 的決定因子 `B` 閉包僅為 `{B, D}`，並非 Super Key → **不符合 BCNF**！
  3. **無損分解**：針對違規的 $B \to D$，拆為 **$R_1(\underline{B}, D)$** 與 **$R_2(A, B, C, E)$**。
     - **無損驗證**：$R_1 \cap R_2 = \{B\}$，且在 $R_1$ 上 $B^+ \supseteq \{B, D\} = R_1$（交集為 $R_1$ 的 Super Key）→ 保證 **Lossless Join**！

<a id="ans-sec-4"></a>
### Section 4 解答｜[↩ 返回題目](#q-sec-4)｜[🗺️ 返回知識樹](#tree-diagram)

- **Q10.** **答案：`(C)`**（已由 `sqlite3` 驗證）
  - **解析**：先 JOIN 再依學生分群：
    - `Amy`：`scores = [86, 90, 64]` → `COUNT(*) = 3`, `COUNT(score) = 3`, `AVG = 80.0`（`< 85`，剔除）。
    - `Ben`：`scores = [90, NULL]` → `COUNT(*) = 2`, **`COUNT(score) = 1`**（忽略 NULL！未達 `>= 2`，剔除），`AVG = 90.0`。
    - `Cathy`：`scores = [92, 88]` → `COUNT(*) = 2`, `COUNT(score) = 2`, `AVG = 90.0`（**同時滿足** ✓）。
  - **誘答辨析**：**(B)** 是誤把 `COUNT(e.score)` 當成 `COUNT(*)` 的經典錯誤（多算 `Ben`）；**(A)** 是誤加 `WHERE e.score >= 70` 把 `Amy` 的 `64` 先剔除，使她平均升為 `88.0` 而誤選。
- **Q11.** **答案：`(B)`**（已由 `sqlite3` 驗證）
  - **解析**：
    - **Query I** 為**非關聯子查詢**：`Enroll` 中存在 `S3` 的 `score=92`，子查詢非空 → `EXISTS` 對外層每一列皆為 `TRUE` → 輸出全部 4 位學生 **`Amy, Ben, Cathy, Dan`**（`NB-CS-ERR-075` 陷阱！）。
    - **Query II** 為雙層 `NOT EXISTS` 的**關聯式除法（Division）**，語意為「不存在一門 3 學分課程（`C1, C2`）是該學生沒修過的」＝「**修完所有 3 學分課程的學生**」：`Amy` 修了 `C1, C2, C3` ✓；`Ben` 修了 `C1, C2`（即便 `C2` 分數為 `NULL`，仍算有修課紀錄！）✓；`Cathy` 缺 `C2` ✗；`Dan` 缺 `C1, C2` ✗ → **`Amy, Ben`**。
  - **誘答辨析**：**(C)** 誤把 `Cathy`（修 `C1, C3`，以為有 2 門）算入；**(A)** 誤解非關聯 `EXISTS` 只輸出最高分者。
- **Q12.** **參考解答**（已由 `sqlite3` 驗證）：
  1. `NATURAL JOIN`：**欄位 `('A', 'B', 'C')`（共 3 欄，合併同名欄 `B`）**，資料列 **`[(2, 20, 200)]`**。
  2. `INNER JOIN ON R.B = S.B`：**欄位 `('A', 'B', 'B', 'C')`（共 4 欄，保留兩張表的 `B`）**，資料列 **`[(2, 20, 20, 200)]`**。
  3. `LEFT JOIN`：資料列 **`[(1, 10, NULL), (2, 20, 200), (3, NULL, NULL)]`**。`(3, NULL)` 未配對到 `(NULL, 999)`，因為在 SQL 三值邏輯中 **`NULL = NULL` 的評估結果為 `UNKNOWN`（而非 `TRUE`）**，所以 ON 等值條件不成立。

<a id="ans-sec-5"></a>
### Section 5 解答｜[↩ 返回題目](#q-sec-5)｜[🗺️ 返回知識樹](#tree-diagram)

- **Q13.** **答案：`(B)`**
  - **解析**：與台聯大 **114 Q17** 完全同脈絡！`BETWEEN` 為範圍查詢且加上 `ORDER BY created_at`，B+Tree 維持葉節點有序串接，搜尋下界僅需 $O(\log N)$ 後循序掃描區間 $k$ 筆，且天然有序免去昂貴排序。
  - **誘答辨析**：**(A)** Hash Index 打亂順序，**不支援範圍查詢與排序**（看似 $O(1)$ 很誘人但屬致命誤區）；**(C)** 索引建在錯誤欄位 `region` 仍須掃全表；**(D)** 無索引 Heap File 依然是 $O(N)$。
- **Q14.** **答案：`(C)`**
  - **解析**：Basic 2PL 在交易釋放鎖之前若有其他交易介入或循環等待，仍會產生 Deadlock；且若早先釋放修改過的鎖後發生 Rollback 會引發 Cascading Rollback；**Strict 2PL** 將 X-lock 延後至 Commit/Abort 才釋放，消除了髒讀與串聯回復。
  - **誘答辨析**：**(A)** 經典 `NB-CS-ERR-123`（「全做全不做」＝ **Atomicity**，非 Consistency）；**(B)** 經典 `NB-CS-ERR-124`（Phase 1 取得鎖後就開始讀寫）；**(D)** Livelock 反而是交易**持續消耗 CPU 重試卻無實質進度**，靜態阻塞停住的是 Deadlock。
- **Q15.** **參考解答**：
  1. **Wait-for Graph**：有向邊為 $T_1 \to T_2$（$T_1$ 等 `Y`）與 $T_2 \to T_1$（$T_2$ 等 `X`），形成長度為 2 的**環（Cycle）**，單實例鎖下代表發生 **Deadlock**。
  2. **Wait-Die（非搶奪式，老等幼、幼自盡）**：當 $T_1$（老）請求 $T_2$（幼）持有的 `Y` 時，**$T_1$ 等待**；當 $T_2$（幼）請求 $T_1$（老）持有的 `X` 時，**$T_2$ 立刻 Abort/Rollback（Die）**並釋放 `Y`，稍後以**原 timestamp** 重試。
  3. **Wound-Wait（搶奪式，老搶幼、幼等老）**：當 $T_1$（老）請求 $T_2$（幼）持有的 `Y` 時，**強制將 $T_2$ Rollback（Wound）**並搶走 `Y`；當 $T_2$（幼）請求 $T_1$（老）持有的 `X` 時，**$T_2$ 等待**。

<a id="ans-sec-6"></a>
### Section 6 解答｜[↩ 返回題目](#q-sec-6)｜[🗺️ 返回知識樹](#tree-diagram)

- **Q16.** **答案：`(C)`**
  - **解析**：在網路分區（P）發生時，AP 選擇可用性（A）而暫時犧牲強一致性（C），CP 選擇強一致性（C）而犧牲可用性（A）。
  - **誘答辨析**：**(A)** `NB-CS-ERR-124` 陷阱（最多只能保證 2 項）；**(B)** `NB-CS-ERR-125` 陷阱（CAP 的 C 是 **Linearizability / 強一致性**，最終一致性屬於 BASE/AP）；**(D)** `HBase` 與 `Bigtable` 屬於 **Wide-Column（寬列型）**，Neo4j 才是 Graph 圖形資料庫。
- **Q17.** **參考解答**：
  - **電商商品規格目錄**：採用 **Document 文件型 NoSQL（如 MongoDB）**，利用彈性 JSON/BSON Schema 儲存異質商品屬性，不需產生大量稀疏 NULL 欄位或頻繁 `ALTER TABLE`，易於 **Scale-out**。
  - **分散式金融帳務系統**：採用 **關聯式資料庫（RDBMS，如 PostgreSQL/Oracle）或 CP 型強一致分散式資料庫（如 Spanner）**，CAP 取向為 **CP（寧可暫停交易拒絕服務，絕不允許讀寫不一致）**，保證 **ACID** 與強一致性，擴充上需較高同步協定成本（傳統偏 Scale-up 或透過共識協定 Raft/Paxos 實現分散式 CP）。

<a id="ans-sec-7"></a>
### Section 7 解答｜[↩ 返回題目](#q-sec-7)｜[🗺️ 返回知識樹](#tree-diagram)

- **Q18.** **答案：`(D)`**
  - **解析**：每個使用者配置獨立隨機 Salt 並使用慢速 KDF，即使兩位使用者密碼相同其雜湊值也截然不同，使預先計算單一對照表的 Rainbow Table 徹底失效。
  - **誘答辨析**：**(A)** `NB-CS-ERR-147` 陷阱（Zero-day 與時區無關，修補檔為 `patch file` 非 `batch file`）；**(B)** 手輸正確網址遭 DNS 毒化轉向為 **Pharming**（非 Phishing）；**(C)** 偵測未知 Zero-day 攻擊須靠 **Anomaly-based（異常偵測）**，Signature-based 只能匹配已知特徵。
- **Q19.** **答案：`(B)`**
  - **解析**：驗證身分＝**Authentication**（台聯大 111 Q15）→ 控管存取權限（只讀不可寫）＝**Authorization** → 記錄稽核軌跡＝**Accounting**。
  - **誘答辨析**：**(A)** 把 Authentication 與 Authorization 順序顛倒，為最常見考場失誤。
- **Q20.** **參考解答**：
  - **Transport Mode**：僅加密 IP 封包的 **Payload（傳輸層以上）**，**保留原本的 IP Header**，不新增外層 IP Header；用於**主機端點對端點（Host-to-Host）**，兩端設備皆須安裝 IPSec 軟體。
  - **Tunnel Mode**：加密**整個原始 IP 封包（含原 IP Header + Payload）**，並加上**全新的外層 IP Header**（兩端 VPN Gateway 位址）；用於**閘道器對閘道器（Site-to-Site）**。
  - **分部互連選 Tunnel Mode 原因**：(1) 內部員工電腦無需逐台安裝 IPSec 軟體，由邊界 Gateway 統一加解密；(2) **隱藏內網私有 IP 拓樸**（原 IP 標頭已加密），外部竊聽者只能看到兩地 Gateway 公網 IP，安全性與部署便利性俱佳。

<a id="ans-sec-8"></a>
### Section 8 解答｜[↩ 返回題目](#q-sec-8)｜[🗺️ 返回知識樹](#tree-diagram)

- **Q21.** **答案：`(B)`**（已由 Python 驗證）
  - **解析**：$n = 17 \times 3 = 51$，$\phi(51) = (17-1)(3-1) = 32$。
    - 求 $d$：$5d \equiv 1 \pmod{32}$ → $5 \times 13 = 65 = 2 \times 32 + 1$，故 **$d = 13$**。
    - 加密 $M = 6$：$6^1 = 6$，$6^2 = 36$，$6^4 = 1296 = 25 \times 51 + 21 \equiv 21 \pmod{51}$，故 $C = 6^5 \equiv 21 \times 6 = 126 = 2 \times 51 + 24 \equiv \mathbf{24} \pmod{51}$。（驗證解密：$24^{13} \bmod 51 = 6$ ✓。）
  - **誘答辨析**：**(A)** `d=41` 是誤用 $n=51$（而非 $\phi(n)=32$）求逆元所得（$5 \times 41 = 205 \equiv 1 \pmod{51}$）；**(C)** `36` 停在 $6^2$；**(D)** 混淆 $\phi(n)=32$ 當私鑰，且 `45` 是錯拿公鑰指數 $e$ 解密之值。
- **Q22.** **答案與解析**（已由 Python 驗證）：
  1. 凱撒加密位移 $+3$，解密往回 $-3$：`V→S, H→E, F→C, X→U, U→R, L→I, W→T, B→Y` → **`SECURITY`**。
  2. 密文 $C = 101101_2 \oplus 011010_2 = \mathbf{110111_2}$。若兩訊息共用 $K$，攻擊者將密文相 XOR：$C_1 \oplus C_2 = (M_1 \oplus K) \oplus (M_2 \oplus K) = M_1 \oplus M_2$，徹底消去金鑰，利用自然語言冗餘性即可還原兩則明文（Many-time pad 攻擊）。
  3. 對稱式需 $\frac{100 \times 99}{2} = 4{,}950$ 把；非對稱式需 $2 \times 100 = 200$ 把 → **減少 `4,750` 把**。
- **Q23.** **答案：`(B)`**（已由 Python 驗證）
  - **解析**：
    - 需求吞吐量 $= \frac{360 \times 10^9\text{ B}}{7200\text{ s}} = 50{,}000{,}000\text{ B/s} = \mathbf{50\text{ MB/s}}$。
    - 單執行緒吞吐量 $= \frac{16\text{ B}}{0.05 \times 10^{-3}\text{ s}} = 320{,}000\text{ B/s} = \mathbf{320\text{ KB/s}}$。
    - 所需執行緒數 $= \left\lceil \frac{50{,}000{,}000}{320{,}000} \right\rceil = \lceil 156.25 \rceil = \mathbf{157}$。
  - **誘答辨析**：**(A)** `156` 為**無條件捨去**，無法在 2 小時死線前完成（差了 $0.25$ 執行緒的資料量！）；**(C)/(D)** 為漏乘區塊大小 `16 B`（誤當 `1 B/op`）所得之錯誤數量級，恰呼應 114 Q19 的關鍵單位陷阱。

<a id="ans-sec-9"></a>
### Section 9 解答｜[↩ 返回題目](#q-sec-9)｜[🗺️ 返回知識樹](#tree-diagram)

- **Q24.** **答案：`(C)`**
  - **解析**：數位簽章傳送明文加簽章，**無保密性**（112 Q15），但私鑰專屬發方故具**不可否認性**；MAC 採共用密鑰，具**完整性與認證性**（114 Q7），但無法證明是哪一方產生的（**無不可否認性**）。
  - **誘答辨析**：**(A)** MAC 兩者皆不提供；**(B)** `NB-CS-ERR-149` 陷阱（數位簽章是**非對稱**加密，比 HMAC 慢得多）；**(D)** 無金鑰雜湊可被中間人連同竄改訊息 $M'$ 一併重算 `SHA-256(M')` 替換。
- **Q25.** **答案：`(C)`**
  - **解析**：隱寫術隱藏訊息存在（109 Q25），加密隱藏訊息內容意義。
  - **誘答辨析**：**(A)** 依**生日悖論**，`SHA-256` 碰撞攻擊約僅需 **$O(2^{128})$** 次運算（$2^{256}$ 為原像攻擊複雜度）；**(B)** X.509 憑證必須由受信任的 **CA 私鑰**簽署（非申請者私鑰）；**(D)** PoW 與 PoS 定義剛好寫反。
- **Q26.** **參考解答**：
  - **安全漏洞（至少兩項）**：
    1. **缺乏完整性保護（Integrity 可被偽造）**：`SHA-256` 未加任何金鑰，攻擊者攔截後可將整個密文替換成自己用 `PK_B` 加密的假選票 `Enc_{PK_B}(M')` 並重算 `SHA-256(Enc_{PK_B}(M'))`，計票中心無法察覺。
    2. **缺乏不可否認性與來源認證（Non-Repudiation & Authentication）**：`PK_B` 為公開資訊，任何人都可產生有效密文，完全沒有用到投票者的私鑰簽署。
    3. **（進階實務漏洞）效能問題**：直接用公鑰非對稱加密整個選票 $M$ 效能差（若 $M$ 大於模數將失敗）。
  - **最小修改方案**：將單純 `SHA-256` 改為以**投票者私鑰 `SK_A` 簽署**（Digital Signature，或 Sign-then-Encrypt），並建議將大訊息改採 **Hybrid Encryption**（`Enc_{K_s}(M || Sign_{SK_A}(H(M)))` + `Enc_{PK_B}(K_s)`），如此同時達成保密性、完整性、認證性與不可否認性（註：實務電子投票若還須「匿名性」，則需額外引入盲簽章 Blind Signature）。

---

## 📊 本章練習題統計

| 節次 | 主題 | Easy | Medium | Hard | 小計 |
|:----:|:-----|:----:|:------:|:----:|:----:|
| Sec 1 | DBMS、ANSI/SPARC 三層架構與資料透通性 | 0 | 2 | 1 | 3 |
| Sec 2 | 關聯式模型、鍵值階層、完整性與 ERD/EER | 0 | 2 | 1 | 3 |
| Sec 3 | 功能相依、Armstrong 公理與正規化 | 0 | 0 | 3 | 3 |
| Sec 4 | SQL 語言、群組聚合與關聯式代數 | 0 | 1 | 2 | 3 |
| Sec 5 | 資料庫索引、ACID 與交易並行 | 0 | 2 | 1 | 3 |
| Sec 6 | NoSQL 四大類型與 CAP 理論 | 0 | 1 | 1 | 2 |
| Sec 7 | 資安目標 (CIANA)、威脅與防禦架構 | 0 | 2 | 1 | 3 |
| Sec 8 | 對稱、非對稱、RSA 與混合加密 | 0 | 2 | 1 | 3 |
| Sec 9 | 雜湊、數位簽章、MAC、隱寫術與區塊鏈 | 0 | 2 | 1 | 3 |
| **合計** | **全章 9 節（含 20 處原筆記勘誤與 16 題台聯大 105–115 考古題）** | **0** | **14** | **12** | **26** |
