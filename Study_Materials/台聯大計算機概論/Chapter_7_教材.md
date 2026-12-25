# Chapter 7: 計算機網路原理 (Computer Networks)

> 📅 生成日期：2026-12-24
> 🎯 目標考試：116 台聯大 A4 清大資工（90–95+ 頂標）
> 🔥 個人弱點警示：**115 實考本章失分 2 題（-10 原始分 / -20 加權分！）**——`115 Q7`（Ethernet Preamble 時鐘同步）與 `115 Q18`（NAT 出網封包 Source IP:Port 轉換）；另須嚴防原筆記 `NB-CS-ERR-093` 內外網標示顛倒與 `NB-CS-ERR-090 / 092` 運算筆誤。
> 📄 來源檔案：
> - [Notability_CS_Question_Bank.md](./../../Reference/Transfer/Notability_PDF_計概/Notability_CS_Question_Bank.md)（`NB-CS-CON-198` ~ `NB-CS-CON-237`、`NB-CS-CON-274`、`NB-CS-274` ~ `NB-CS-284` 及勘誤 `ERR-019, 020, 021, 040, 041, 059, 060, 061, 062, 090, 091, 092, 093, 105, 106, 132, 133, 150, 166`）
> - [歷屆計算機概論_OCR_cache.md](./../../Reference/Transfer/台聯大考古題/計算機概論/歷屆計算機概論_OCR_cache.md)（UST A4 105 Q8,9,11｜106 Q8,9,10,11,12,19｜107 Q21,23,29｜108 Q3,4,21｜109 Q22,24｜111 Q8,9,11｜112 Q6,7,12,18｜114 Q4,5,6,14｜115 Q7,18,20）
> - [116_台聯大A4_清大資工_近六年考情評估與個人診斷報告.md](./../../Reference/Transfer/台聯大考古題/116_台聯大A4_清大資工_近六年考情評估與個人診斷報告.md)
> - [Learning_Status.md](./../../Test_Bank/Exam_paper/Transfer/計算機概論/Learning_Status.md)

---

## 🗺️ 知識架構總覽 (Tree Diagram)

```mermaid
flowchart LR
    Root(["Chapter 7: 計算機網路原理"])

    Root --> Sec1["1. 網路規模、架構、拓樸與設備分層"]
    Sec1 --> S1A["PAN / LAN / CAN / MAN / WAN 與 Intranet / Extranet"]
    Sec1 --> S1B["P2P vs Client/Server vs Terminal 與 Tier-1/2/3 ISP"]
    Sec1 --> S1C["Bus / Star / Ring / Mesh 與 Collision vs Broadcast Domain"]

    Root --> Sec2["2. OSI 7 層 vs TCP/IP 5 層參考模型"]
    Sec2 --> S2A["由下而上 1-7 層、PDU 與交付範圍"]
    Sec2 --> S2B["IPX (L3) vs SPX (L4) 與各層協定對照"]

    Root --> Sec3["3. 實體層、傳輸媒體與無線演進"]
    Sec3 --> S3A["雙絞線 / 同軸 / 單模多模光纖"]
    Sec3 --> S3B["Wi-Fi 802.11 / BLE / DSSS & FHSS / RFID / NFC / 5G"]
    Sec3 --> S3C["Baud vs Bit Rate、平行序列、同步非同步"]

    Root --> Sec4["4. 資料鏈結層：Ethernet、CSMA/CD 與 CSMA/CA"]
    Sec4 --> S4A["115 Q7 急救：Preamble/SFD 時鐘同步與 64B-1518B Frame"]
    Sec4 --> S4B["CSMA/CD & BEB vs 802.11 CSMA/CA & Hidden Terminal"]
    Sec4 --> S4C["CAM 表、CRC 餘數演算與三種 ARQ"]

    Root --> Sec5["5. IPv4、Classful/CIDR 子網路切割與運算"]
    Sec5 --> S5A["IP vs MAC、Class A-E 前導位元與私有 IP"]
    Sec5 --> S5B["CIDR 遮罩、可用主機數與非連續遮罩 AND 運算"]

    Root --> Sec6["6. NAT 轉換專節與 IPv6 核心技術"]
    Sec6 --> S6A["115 Q18 急救：NAT 出網改 Source、回程改 Destination"]
    Sec6 --> S6B["IPv6 128-bit、縮寫規則、延伸表頭與淘汰 NAT/ARP"]
    Sec6 --> S6C["IPv6 Nibble-aligned 子網切割 (114 Q14)"]

    Root --> Sec7["7. 網路層協定與常用排錯指令"]
    Sec7 --> S7A["ARP / RARP / ICMP 與 Spoofing / Smurf"]
    Sec7 --> S7B["ping / tracert / netstat / ipconfig / nslookup"]

    Root --> Sec8["8. 傳輸層：TCP、UDP、SCTP 與 Checksum"]
    Sec8 --> S8A["Circuit vs Packet Switching 與 TCP vs UDP"]
    Sec8 --> S8B["三方交握、Flow vs Congestion Control、SYN Flooding 與 SCTP"]
    Sec8 --> S8C["16-bit Checksum 層級判讀 (114 Q4)"]

    Root --> Sec9["9. 應用層協定、Port 總表、串流媒體與 SDN"]
    Sec9 --> S9A["DNS / DHCP / FTP / HTTP / HTTPS / Telnet / SNMP"]
    Sec9 --> S9B["SMTP / POP3 / IMAP 與 Web-based Mail 用 HTTP 陷阱"]
    Sec9 --> S9C["Proxy Cache vs Cookie、Streaming Media、BBS 與 SDN"]

    click Sec1 href "#sec-1" "👉 點擊前往 1. 網路規模、架構、拓樸與設備分層"
    click Sec2 href "#sec-2" "👉 點擊前往 2. OSI 7 層 vs TCP/IP 5 層參考模型"
    click Sec3 href "#sec-3" "👉 點擊前往 3. 實體層、傳輸媒體與無線演進"
    click Sec4 href "#sec-4" "👉 點擊前往 4. 資料鏈結層：Ethernet、CSMA/CD 與 CSMA/CA"
    click Sec5 href "#sec-5" "👉 點擊前往 5. IPv4、Classful/CIDR 子網路切割與運算"
    click Sec6 href "#sec-6" "👉 點擊前往 6. NAT 轉換專節與 IPv6 核心技術"
    click Sec7 href "#sec-7" "👉 點擊前往 7. 網路層協定與常用排錯指令"
    click Sec8 href "#sec-8" "👉 點擊前往 8. 傳輸層：TCP、UDP、SCTP 與 Checksum"
    click Sec9 href "#sec-9" "👉 點擊前往 9. 應用層協定、Port 總表、串流媒體與 SDN"
```

<a id="tree-diagram"></a>

### 🎯 本章學習進度檢核 (完成後打勾，建立成就反饋)

- [ ] [1. 網路規模、架構、拓樸與設備分層 (Topologies, Intranet/Extranet & Devices)](#sec-1)
- [ ] [2. OSI 7 層 vs TCP/IP 5 層參考模型 (Layered Architecture & PDUs)](#sec-2)
- [ ] [3. 實體層、傳輸媒體與無線演進 (Physical Layer, Fiber, Wi-Fi & 5G)](#sec-3)
- [ ] [4. 資料鏈結層：Ethernet Frame、CSMA/CD 與 802.11 CSMA/CA](#sec-4)
- [ ] [5. IPv4、Classful/CIDR 子網路切割與網路位址運算 (IPv4 & CIDR Subnetting)](#sec-5)
- [ ] [6. 🔥 NAT 轉換專節與 IPv6 核心技術 (NAT Packet Rewrite & IPv6)](#sec-6)
- [ ] [7. 網路層協定與常用排錯指令 (ARP, RARP, ICMP & CLI Tools)](#sec-7)
- [ ] [8. 傳輸層：TCP、UDP、SCTP 與 Checksum (Transport Layer)](#sec-8)
- [ ] [9. 應用層協定、Port 總表、串流媒體與 SDN (Application Layer & Ports)](#sec-9)

---

## 📖 知識點教材

<a id="sec-1"></a>

### 1. 網路規模、架構、拓樸與設備分層 (Topologies, Intranet/Extranet & Devices)

#### 📌 核心概念

> 理解計算機網路的第一步，是從「**涵蓋範圍**」、「**權限邊界**」、「**運算分工模式**」、「**連線拓樸**」以及「**網路設備能看到哪一層、切開哪種區域**」五個維度定位系統結構：
>
> 1. **依地理規模分類（Geographic Scale）**：
>    - **PAN（Personal Area Network，個人區域網路）**：個人隨身距離（約 10 m 內），代表技術為 Bluetooth（藍牙）、NFC。
>    - **LAN（Local Area Network，區域網路）**：單一建築物或辦公室（筆記基準約 2 km 內），延遲低、速率高，由單一機構自主管理（Ethernet / Wi-Fi）。
>    - **CAN（Campus Area Network，校園網路）**：串連鄰近多棟建築的 LAN（如大學校園），規模介於 LAN 與 MAN 之間。
>    - **MAN（Metropolitan Area Network，都會網路）**：涵蓋整座城市（筆記基準約 2–10 km，實務可達數十公里）。
>    - **WAN（Wide Area Network，廣域網路）**：跨越城市、國家乃至全球（筆記基準 10 km 以上），透過 ISP（Internet Service Provider，網際網路服務供應商）骨幹互連多個 LAN。
>
> 2. **依存取權限邊界分類（`111 Q8` 考點）**：
>    - **Intranet（企業內部網路）**：僅限**組織內部員工**使用 TCP/IP 協定存取的私有網路。
>    - **Extranet（企業外部網路 / 商務外網）**：在 Intranet 基礎上，透過認證／VPN **有條件開放給特定第三方（供應商 Vendors、合作夥伴 Partners、客戶 Customers）存取受限資訊**。
>    - **Internet（網際網路）**：全球公開互連的網路集合，無單一機構擁有所有權。
>
> 3. **依運算與管理架構分類（Network Architecture，`106 Q8` 考點）**：
>    - **P2P（Peer-to-Peer，點對點）**：每個節點地位平等，同時扮演 Client 與 Server，**無統一中央控管**，直接交換資源、建置成本低，但資料一致性與安全性較難管控（如早期 eMule、BitTorrent）。
>    - **Client/Server（主從式）**：集中由專用 Server 管理權限與資料，控管性與安全性佳，但伺服器易成單點效能瓶頸、建置維護成本較高。
>    - **Terminal / Mainframe（終端機 / 大型主機）**：所有運算與權限皆在中央 Mainframe 執行，終端機（Monitor/Keyboard）僅負責輸入與畫面呈現。
>
> 4. **網際網路階層結構（ISP Hierarchy，`108 Q21` 考點）**：
>    - **Tier-1 ISP**：全球骨幹網路（Global Backbone），彼此透過 Peering 免付費交換流量，不向更高層購買頻寬。
>    - **Tier-2 ISP**：區域性／國家級 ISP（Regional ISP），向 Tier-1 購買轉送服務並服務企業與下層 ISP。
>    - **Tier-3 / Access ISP（接取 ISP）**：直接向**一般個人終端用戶（Individual Users）**提供寬頻／行動上網接入服務（依 Brookshear 教材分層）。
>
> 5. **網路拓樸（Topology）與實體／邏輯差異**：
>    - **Physical Topology（實體拓樸）**：實體線材與設備的實際擺放幾何形狀。
>    - **Logical Topology（邏輯拓樸）**：訊號或封包在網路上的邏輯傳遞與存取關係。例如傳統 10BASE-T Ethernet 使用 Hub 接線時，**實體為 Star，邏輯上卻是共享匯流排的 Bus**！
>    - **Bus（匯流排）**：共用單一骨幹電纜，佈線成本低且擴充容易，但骨幹斷裂導致全網癱瘓、易碰撞。
>    - **Star（星狀）**：所有節點各自拉線至中央設備（Hub 或 Switch）；單條支線故障不影響其他節點，但佈線成本較高且中央節點為單點故障（Single Point of Failure）。
>    - **Ring（環狀）**：節點首尾相連成環，搭配 **Token（權杖）**控制傳送權，因此**無碰撞（No Collision）**；傳統單環任一斷線即失效。
>    - **Mesh（網狀）**：節點間具多條冗餘路徑，容錯性（Fault Tolerance）與負載分散最佳，但佈線與維護成本最高。

#### 📐 關鍵公式 / 定理（Full Mesh 連線數與 Domain 邊界原則）

> - **完全網狀拓樸（Full Mesh）所需雙向鏈路數**：
>   $$L = \frac{n(n - 1)}{2}$$
>   - $n$：節點總數（Nodes / Hosts）
>   - $L$：點對點專用實體連線數；每台裝置須配置 $n - 1$ 個 I/O 連接埠（Ports）。
> - **碰撞域（Collision Domain）與廣播域（Broadcast Domain）切割定理**：
>   - **Layer 1 設備（Repeater、Hub）**：只放大或轉發電氣位元，**不切割** Collision Domain，也**不切割** Broadcast Domain（接在同一台 Hub 的所有 Port 同屬 1 個碰撞域與 1 個廣播域）。
>   - **Layer 2 設備（Bridge、L2 Switch）**：讀取 MAC 位址轉發 Frame，**切割 Collision Domain（Switch 每個 Port 獨立成 1 個碰撞域）**，但遇到廣播 `FF:FF:FF:FF:FF:FF` 仍會轉發至同 VLAN 其他 Port，故**不切割 Broadcast Domain**（除非切分 VLAN）。
>   - **Layer 3 設備（Router、L3 Switch）**：讀取 IP 位址做路由且預設**不轉送 L2 廣播封包**，因此**同時切割 Collision Domain 與 Broadcast Domain**（每個 Router 介面各成獨立廣播域）。

#### 💡 重要觀念提醒

> **常見網路設備與分層／域切割對照表（`111 Q9`、`108 Q21` 必背）**
>
> | 設備 | 運作最高層級 | 核心功能 | 切割 Collision Domain？ | 切割 Broadcast Domain？ |
> | :--- | :---: | :--- | :---: | :---: |
> | **Modem（數據機）** | L1 | 調變（Modulation：數位→類比）與解調變（Demodulation：類比→數位） | ✗（點對點） | ✗ |
> | **Repeater（中繼器）** | L1 | 再生放大衰減訊號，延長傳輸距離 | ✗ | ✗ |
> | **Hub（集線器）** | L1 | 多埠中繼器，將訊號廣播至所有其他 Port（Star 實體、Bus 邏輯） | ✗ | ✗ |
> | **Bridge（橋接器）** | L2 | 連結同類型 LAN，依 MAC 位址過濾/轉發 Frame（通常 2 埠） | ✓ | ✗ |
> | **L2 Switch（交換器）** | L2 | 多埠硬體化 Bridge，維護 CAM 表並支援全雙工 | ✓（每埠獨立） | ✗（同 VLAN 內） |
> | **Router（路由器）** | L3 | 依 IP 查詢路由表轉發 Packet，連接不同網段/WAN | ✓ | ✓ |
> | **L3 Switch（三層交換器）** | L3 | 以硬體 ASIC 高速執行 L2 交換與 L3 跨 VLAN 路由 | ✓ | ✓ |
> | **Gateway（閘道器）** | L3–L7（視語境） | 連結**不同協定架構**的異質網路或轉換應用層協定；**註**：Forouzan / `111 Q9` 經典考題將「連接不同 WAN 並提供路由」之設備答為 **Gateway**（現代實務多稱 IP 路由為 Router、協定轉譯為 Gateway） | ✓ | ✓ |
>
> **原筆記勘誤提醒**：
> - **`NB-CS-ERR-019`**（`CH1 網路概論.pdf` p.3）：原筆記 Star 拓樸範例標題寫 `Ex: A -> B`，但步驟 3° 誤寫成「`C` 接收，其它設備捨棄」。正確應為「**`B` 接收**，其餘設備（C、D 等）捨棄」。
> - **歷屆考題細微辨析（`106 Q8`、`108 Q21`）**：
>   - `106 Q8`：問 P2P 何者錯誤 → 正解為 **`It is a client/server network`**（P2P 非主從架構；另當年選項將 KKBOX 列為 P2P 說法，作答時須鎖定最核心定義衝突）。
>   - `108 Q21`（源自 Brookshear 教材）：(A) Bridge 只連同類 LAN、形成 internet 須靠 Router；(B) P2P 是應用架構而非 IPC 基本機制；(C) 給個人用戶接取應為 **Tier-3 / Access ISP**（非 Tier-2）；(E) 傳統 Ethernet 邏輯為 Bus（雖以 Hub/Switch 可成實體 Star）；故最嚴謹正確者為 **(D) Port number identifies the application**。
>
> **記憶口訣**：「**L1 啥都不切、L2 切碰撞不切廣播、L3 碰撞廣播全切！**」
>
> 🔗 **關聯**：Chapter 7 — §2 OSI 模型、§4 CAM 表與 Hub vs Switch；Chapter 8 — 防火牆與 VPN 隔離 Intranet / Extranet / Internet。

#### 📊 範例

> **題目（全新原創）**：某公司辦公室網路拓樸如下：
> - Router `R1` 的介面 `G0/0` 接上 L2 Switch `S1`；
> - `S1` 的 Port 1~4 分別接上 `PC1`、`PC2`、`PC3` 與一台 4 埠 Hub `H1`（`H1` 下接 `PC4`、`PC5`）；
> - `R1` 的介面 `G0/1` 接上 L2 Switch `S2`（下接 `PC6`、`PC7`）；
> - 所有 Switch 皆採預設單一 VLAN。
> 請計算此網路共有幾個 **Collision Domain** 與幾個 **Broadcast Domain**？若將 `S1` 與 `S2` 改以 Full Mesh 方式再加入 `S3`、`S4`、`S5` 共 5 台交換器互連，總計需要多少條交換器間的實體鏈路？
>
> **逐步解題**：
> 1. **計算 Broadcast Domain**：只有 Router `R1` 的不同介面能隔離廣播域。`R1` 有 `G0/0` 與 `G0/1` 兩個介面（且 `S1`、`S2` 未切 VLAN），故共有 **2 個 Broadcast Domain**。
> 2. **計算 Collision Domain**（每個獨立點對點/交換式區段各算 1 個）：
>    - `G0/0` ↔ `S1`：1 個
>    - `S1` ↔ `PC1`：1 個
>    - `S1` ↔ `PC2`：1 個
>    - `S1` ↔ `PC3`：1 個
>    - `S1` ↔ `H1`（含 `PC4`、`PC5`）：因為 Hub **不切割**碰撞域，這整個共享群組只算 **1 個**！
>    - `G0/1` ↔ `S2`：1 個
>    - `S2` ↔ `PC6`：1 個
>    - `S2` ↔ `PC7`：1 個
>    - 合計：`5 + 3 = 8` 個 **Collision Domain**。
> 3. **計算 5 台交換器 Full Mesh 鏈路數**：
>    $$L = \frac{5(5 - 1)}{2} = \frac{20}{2} = 10 \text{ 條}$$
>
> **最終答案**：**8 個 Collision Domain、2 個 Broadcast Domain；Full Mesh 需 10 條鏈路。**

<a id="q-sec-1"></a>

#### ✏️ 練習題

**Q1-1.** 某半導體廠建立一套僅限內部員工與**簽約晶圓代工供應商**透過帳號驗證查詢良率報表的網路平台；若同時檢視該平台中連結各棟廠房的骨幹交換器（Switch）與負責跨國分流至台北總部 WAN 的邊界路由器，下列敘述何者**最正確**？ `[Medium]`
(A) 該平台屬於 Intranet，因非一般社會大眾可存取；且兩台以 Hub 串連的 Switch 會合併成 1 個 Collision Domain
(B) 該平台屬於 Extranet；若兩台 Switch 直接互連且下接 6 台 PC（各占 1 埠），則共有 7 個 Collision Domain 與 1 個 Broadcast Domain
(C) 該平台屬於 Internet；邊界路由器預設會將區域網路的 ARP Broadcast 封包完整轉送到總部
(D) 該平台屬於 Extranet；將所有 Switch 換成 Hub 可縮減 Collision Domain 並消除碰撞

**Q1-2.** **判斷題（True / False，須簡述理由）**：請逐項判斷下列三項敘述的真偽並說明理由。 `[Hard]`
(a) 在乙太網路（10BASE-T）中使用 Hub 連接 8 台電腦時，該網路的實體拓樸（Physical Topology）與邏輯拓樸（Logical Topology）皆為 Star。
(b) 依據經典網際網路分層架構（如 Brookshear），直接提供一般家庭用戶寬頻接入的機構主要定義為 Tier-1 ISP，而區域性骨幹則為 Tier-2 ISP。
(c) 連接兩段相同協定 LAN 的 Bridge 與連接兩個不同協定/異質 WAN 的 Gateway，在 OSI 分層上都只檢查 L2 MAC 位址。

👉 [查看本節練習題答案與詳細解析](#ans-sec-1)

---

<a id="sec-2"></a>

### 2. OSI 7 層 vs TCP/IP 5 層參考模型 (Layered Architecture & PDUs)

#### 📌 核心概念

> 網路分層（Layering）的核心哲學是**關注點分離（Separation of Concerns）**：每一層僅向上層提供服務、向下層請求服務，透過**封裝（Encapsulation）**在資料外加上本層標頭（Header，L2 另有表尾 Trailer/FCS），接收端再逐層**解封裝（Decapsulation）**。
>
> **必考三大交付範圍（Delivery Scope，`109 Q24`、`112 Q6` 考點）**：
> - **L2 Data Link — Node-to-Node（Hop-to-Hop，相鄰節點間）**：只負責「這一台主機/路由器 → 下一跳鄰近路由器/交換器」單一鏈路的 Frame 傳遞。
> - **L3 Network — Host-to-Host（Source-to-Destination Host，來源主機到目的主機）**：負責跨多個網路將 Packet 從來源主機一路路由到目的主機，但**不保證可靠**（Best-effort，無重傳保證）。
> - **L4 Transport — Process-to-Process（End-to-End，應用程式行程對行程）**：透過 **Port Number** 將訊息交給主機內正確的應用程式行程（如瀏覽器 vs 郵件程式）。
>
> **L1 Physical** 則負責在實體介質上傳輸**位元流（Bit Stream）**（`105 Q9`），絕對**不是** Process-to-Process（`112 Q6` 經典錯誤選項！）。

#### 📐 關鍵公式 / 定理（OSI 7 層 vs TCP/IP 5 層完整對照表）

> **注意編號方向：嚴格「由下而上」1 → 7！**
>
> | 層號 | OSI 7 層模型 | TCP/IP 5 層（4 層） | PDU 名稱 | 交付範圍 / 核心職責 | 代表協定 / 技術 |
> | :---: | :--- | :--- | :---: | :--- | :--- |
> | **7** | **Application（應用層）** | **Application（應用層，5–7 層合併）** | **Data / Message** | 直接提供使用者網路服務 | HTTP, HTTPS, FTP, SMTP, POP3, IMAP, DNS, DHCP, Telnet, SNMP |
> | **6** | **Presentation（表達層）** | *(併入 Application)* | Data | 字元編碼（UTF-8/ASCII）、資料壓縮（JPEG）、加解密（TLS/SSL） | UTF-8, JPEG, TLS/SSL |
> | **5** | **Session（交談層）** | *(併入 Application)* | Data | 建立、維持、同步與終止會話通道（Checkpoints） | NetBIOS, RPC |
> | **4** | **Transport（傳輸層）** | **Transport（傳輸層）** | **Segment** (TCP) / **Datagram** (UDP) | **Process-to-Process**；分段（Segmentation）、流量與錯誤控制、Port 識別 | **TCP, UDP, SCTP, SPX** |
> | **3** | **Network（網路層）** | **Network / Internet（網路層）** | **Packet（封包）** | **Host-to-Host**；邏輯定址（IP）與路由（Routing） | **IPv4, IPv6, ARP, RARP, ICMP, IPX** |
> | **2** | **Data Link（資料鏈結層）** | **Data Link（資料鏈結層）** *(4 層併為 Link)* | **Frame（訊框）** | **Node-to-Node**；MAC 定址、介質存取（CSMA/CD, CA）、FCS 偵錯 | Ethernet (802.3), Wi-Fi (802.11 MAC), PPP |
> | **1** | **Physical（實體層）** | **Physical（實體層）** *(4 層併為 Link)* | **Bit（位元）** | 電/光/無線訊號與位元流傳輸、接頭規格與調變 | RJ-45, Fiber, Hub, Repeater, 802.11 PHY |
>
> **封裝總長度估算式**：
> $$\text{Frame 總大小} = H_{\text{L2}} + H_{\text{L3}} + H_{\text{L4}} + \text{Payload}_{\text{App}} + T_{\text{L2 (FCS)}}$$
> （其中常見預設標頭：Ethernet Header `14 B` + FCS `4 B`；IPv4 無選項 `20 B`；TCP 無選項 `20 B`、UDP `8 B`。）

#### 💡 重要觀念提醒

> **歷屆必考層級陷阱與原筆記勘誤**
> 1. **`NB-CS-ERR-020`（🔴 高嚴重度勘誤，`CH1 網路概論.pdf` p.6）**：
>    - **IPX vs SPX**：原筆記印刷表寫反！正確為 **IPX（Internetwork Packet Exchange）屬 L3 Network 層**、**SPX（Sequenced Packet Exchange）屬 L4 Transport 層**（Novell NetWare 經典組合，對應 IP/TCP）。
>    - **實體層訊號轉換**：原筆記誤植「類位 → 類比」，正確為**數位（Digital）與類比（Analog）**訊號轉換。
>    - **HTTP 錯誤控制**：HTTP 是 **L7 Application** 層協定；可靠的錯誤控制與流量控制是由底層 **L4（TCP / SCTP）** 負責，不是 HTTP 本身放在 Session/Transport。
>    - **IEEE 802.11 無線標準層級**：802.11 不只屬於 L2，它同時規範 **L1（PHY，展頻/調變/頻段）** 與 **L2（MAC，CSMA/CA / Frame 格式）**。
>    - **L1–L3 vs L4–L7 分類**：原筆記誤標「內網 / 外網」；正確是 **L1–L3 為網路相關／逐跳支援層（Network Support Layers）**、**L4–L7 為主機端對端／使用者支援層（User Support Layers）**。
> 2. **`NB-CS-ERR-021`（🟡 中嚴重度勘誤，`CH1 網路概論.pdf` p.7）**：原默寫表由上而下編號 `1 ~ 7` 且底層拼錯為 `Psysical`！**正確編號是由下而上：`1 = Physical` → `7 = Application`**。考題 `105 Q8` 就考過故意把 `Transport (layer 3)` 與 `Network (layer 4)` 對調的陷阱！
> 3. **訊息切塊層級（`108 Q4` 細微語意）**：Brookshear 原文問「哪一層將訊息切成與網際網路相容的小單元？」答案為 **Transport（傳輸層）**（執行 Segmentation 形成 Segment）；若考 IP 層在跨越較小 MTU 鏈路時進一步拆分，則稱 **Fragmentation（IP 分片，屬 L3）**。
> 4. **記憶口訣（由上而下 7 → 1）**：**A**ll **P**eople **S**eem **T**o **N**eed **D**ata **P**rocessing（或由下而上 **P**lease **D**o **N**ot **T**hrow **S**ausage **P**izza **A**way）；PDU 由下而上：**B**it → **F**rame → **P**acket → **S**egment → **D**ata（記憶：**「B 付 P 錢買 S 蛋」**）。
>
> **歷屆連動**：`105 Q8`（層號對調 + Telnet 不可傳檔）、`105 Q9`（Physical 傳 bit stream）、`106 Q12`（TCP 非應用層）、`106 Q19`（FTP/DNS/SMTP/Telnet/HTTP 屬應用層非網路層）、`108 Q4`（Transport 切訊息）、`109 Q24`（四層職責全對）、`112 Q6`（Physical 非 process-to-process）。

#### 📊 範例

> **題目（全新原創）**：某瀏覽器欲送出一段 `1,000 Bytes` 的 HTTP GET 請求訊息，底層採 **TCP（無選項）**、**IPv4（無選項）** 與 **標準 Ethernet II（無 VLAN Tag，含 14 B 標頭與 4 B FCS，不含 Preamble/SFD）** 封裝。請問：(1) 此資料在 L4、L3、L2 的 PDU 名稱與長度各為何？(2) 若該請求改用 TLS 加密並先經過 gzip 壓縮，壓縮與加密功能分別對應 OSI 哪一層？
>
> **逐步解題**：
> 1. **逐層封裝長度計算**：
>    - **L7（Data / Message）**：`1,000 Bytes`
>    - **L4（Segment）**：加上 TCP Header `20 B` → $1000 + 20 =$ **`1,020 Bytes`**
>    - **L3（Packet）**：加上 IPv4 Header `20 B` → $1020 + 20 =$ **`1,040 Bytes`**
>    - **L2（Frame）**：加上 Ethernet Header `14 B`（6B Dest MAC + 6B Src MAC + 2B EtherType）與 Trailer FCS `4 B` → $1040 + 14 + 4 =$ **`1,058 Bytes`**（介於 64 B 與 1,518 B 之間，無需 Padding 或分片）。
> 2. **OSI 對應層級**：gzip 壓縮與 TLS/SSL 加解密皆屬 **L6 Presentation Layer（表達層）**。
>
> **最終答案**：(1) L4 Segment = `1,020 B`、L3 Packet = `1,040 B`、L2 Frame = `1,058 B`；(2) **L6 Presentation Layer**。

<a id="q-sec-2"></a>

#### ✏️ 練習題

**Q2-1.** 下列關於 TCP/IP 5 層參考模型與 OSI 7 層模型之「層號、PDU 與交付範圍」的敘述，何者**完全正確**？ `[Medium]`
(A) TCP/IP 第 3 層為 Transport Layer，負責 Process-to-Process 遞送，其 PDU 稱為 Packet
(B) Network Layer 提供可靠的（Reliable）Host-to-Host 封包遞送，當路由器發現封包遺失時會自動重傳
(C) Data Link Layer 屬於 OSI 第 2 層，負責 Node-to-Node 的 Frame 遞送，並以實體 MAC 位址識別相鄰介面的送收雙方
(D) Physical Layer 屬於 OSI 第 7 層，負責透過 Port Number 區分同一主機上的不同應用程式行程

**Q2-2.** 下列關於協定分層與通訊架構的組合敘述，選出**全部正確**的選項（單選，僅一項組合完全無誤）： `[Hard]`
① IPX 屬 L3 Network 層，SPX 屬 L4 Transport 層
② IEEE 802.11 僅規範 L2 Data Link 層，不涉及實體層調變
③ OSI 的 L1–L3 為網路相關支援層，L4–L7 為使用者端對端支援層，而非「內網／外網」之分
④ HTTP 屬於 L4 Transport 層協定，故自身實作滑動視窗與錯誤重傳
⑤ 將文字編碼為 UTF-8 與以 TLS 加密資料，在 OSI 中歸類於 L6 Presentation 層
(A) ①②③
(B) ①③⑤
(C) ①②④⑤
(D) ②③④
(E) ③④⑤

**Q2-3.** **簡答題**：請以 **Encapsulation（封裝）** 的角度，說明當你用瀏覽器向遠端伺服器發出請求時，從 `Application` 到 `Physical` 依序會加上哪些關鍵資訊（至少列出各層代表的位址／識別元，如 Port、IP、MAC），並指出若將 UDP（8 B Header）取代 TCP（20 B Header），相同 `500 B` 應用資料進入 Ethernet II（14 B 標頭 + 4 B FCS）後的 L2 Frame 總長度為多少 Bytes？ `[Medium]`

👉 [查看本節練習題答案與詳細解析](#ans-sec-2)

---

<a id="sec-3"></a>

### 3. 實體層、傳輸媒體與無線演進 (Physical Layer, Fiber, Wi-Fi & 5G)

#### 📌 核心概念

> 實體層關注的是「位元如何變成電脈衝、光波或無線電磁波在介質上高速且低失真地傳送」。
>
> 1. **有線傳輸媒體（Guided Media）**：
>    - **雙絞線（Twisted Pair, TP）**：兩兩對絞以抵銷外部電磁干擾（EMI）與串音（Crosstalk）；**RJ-11** 為傳統電話接頭（常見 1–2 對，筆記記 1 對）、**RJ-45** 為乙太網路接頭（4 對 = 8 芯）。
>    - **同軸電纜（Coaxial Cable）**：中心銅導體外覆絕緣層、金屬遮蔽網與護套，抗干擾優於早期雙絞線，常用於有線電視（Cable TV）與早期 10BASE2/10BASE5 乙太網路。
>    - **光纖（Optical Fiber）**：利用玻璃或塑膠核心內的光全反射傳送訊號。**「為何選擇光纖（Why Fiber?）」問答三寶**：① **頻寬大、速度快**（有線媒體中最快）② **抗電磁干擾（EMI Immunity）** ③ **安全性高、不易竊聽**（光波不易外洩擷取，且衰減極低適合長距離）。
>      - **單模光纖（Single-mode Fiber）**：纖芯細、使用**雷射光（Laser）**、光線單路徑前進、**色散／散射率小**、傳輸距離極遠，但**成本高**。
>      - **多模光纖（Multi-mode Fiber）**：纖芯較粗、使用**發光二極體（LED）**、多路徑反射前進、**散射／模態色散大**、距離較短，但**成本低**。
>
> 2. **無線傳輸技術與 IoT 三層架構**：
>    - **展頻技術（Spread Spectrum）**（防干擾、防竊聽）：
>      - **DSSS（Direct Sequence Spread Spectrum，直接序列展頻）**：將原訊號乘上高速偽隨機碼展開數倍頻寬，能量密度壓低甚至低於背景雜訊，不易被偵測擷取。
>      - **FHSS（Frequency Hopping Spread Spectrum，跳頻式展頻）**：依預設序列在多個頻段間高速跳躍（如 `1 → 3 → 2 → 4`），避開單一頻段干擾與攔截。
>    - **WPAN — Bluetooth（IEEE 802.15.1）**：BLE（Bluetooth Low Energy）主打低功耗短距；**標準實體速率**：BLE 4.0 為 `1 Mbps`、BLE 5.0 為 `2 Mbps`（傳輸距離可大幅拉長，課堂筆記常比對 100 m vs 300 m 與 IoT 應用）。
>    - **WLAN — Wi-Fi（IEEE 802.11）演進**：`802.11`（1–2 Mbps）→ `b`（1–11 Mbps）→ `a / g`（6–54 Mbps）→ **Wi-Fi 4: `n`**（6.5–600 Mbps）→ **Wi-Fi 5: `ac`**（6.5–6933 Mbps）→ **Wi-Fi 6: `ax`**（最高約 9.6 Gbps）→ **Wi-Fi 7: `be`**（筆記記 ~23 Gbps；理論 PHY 峰值可達 ~46 Gbps）→ **Wi-Fi 8: `bn`**（草案演進中，尚在標準化）。
>    - **RFID（Radio Frequency Identification，無線射頻辨識）**：由 **Tag（電子標籤／晶片）+ Reader（讀取機）+ 中介軟體系統** 組成。
>      - **主動式（Active RFID）**：**內建電池**、主動發射訊號、讀取距離**長**、儲存容量**大**、成本高。
>      - **被動式（Passive RFID）**：**無電池**、由 Reader 電磁波感應供電、讀取距離**短**、容量**小**、成本低（如悠遊卡、倉儲標籤）。
>    - **NFC（Near Field Communication，近場通訊）**：極短距離（約 10 cm 內）點對點非接觸通訊（如行動支付 Apple Pay）。
>    - **IoT 三層架構（由下而上）**：**感知層（Perception）** → **網路層（Network）** → **應用層（Application）**。
>
> 3. **行動通訊 1G–5G 演進與 5G 特性／挑戰**：
>    - 1G（類比語音）→ 2G（數位語音 + 簡訊）→ 3G（行動網際網路）→ 4G LTE（Long-Term Evolution，全 IP 高速寬頻）。
>    - **5G 四大特色**：① **High Speed**（理論峰值 20 Gbps）② **Low Latency**（低延遲，結合 **Edge Computing 邊緣運算** 在近端運算回傳）③ **Low Power Consumption**（eMTC / NB-IoT）④ **Ubiquitous Network（泛在網）**（廣度與深度涵蓋）。
>    - **5G 兩大挑戰**：① **高頻頻譜穿透力差，需密集廣建小型基地台（Small Cells）** ② **異質網路拓撲複雜，跨代與跨系統相容協調不易**。
>
> 4. **資料傳輸方式：平行 vs 序列、同步 vs 非同步**：
>    - **平行傳輸（Parallel Transmission）**：同時以多條訊號線一次傳送多個 bits（短距易有時脈偏移 Skew），例：**Data Bus、ATA、LPT、IDE、SCSI**。
>    - **序列傳輸（Serial Transmission）**：單一通道一次傳送 1 bit（抗干擾、適合長距高速），例：**HDMI、IEEE 1394 (FireWire)、SATA、USB、RS-232**。
>    - **同步傳輸（Synchronous Transmission）**：資料區塊內嵌入同步訊號／共享連續 Clock，開銷低、適合**高速大量**資料。
>    - **非同步傳輸（Asynchronous Transmission）**：不共享連續 Clock，每個字元前後加上 **Start bit** 與 **Stop bit**（可加 Parity bit）逐字元重新同步；與序列傳輸逐位元送出的特性高度契合（`NB-CS-282`）。

#### 📐 關鍵公式 / 定理（Baud Rate vs Bit Rate）

> $$\text{Bit Rate (bps)} = \text{Baud Rate (symbols/s)} \times \log_2 M = \text{Baud Rate} \times k$$
>
> - **Baud Rate（鮑率 / 符元率）**：單位時間（每秒）內**訊號狀態（Signal Elements / Symbols）改變的次數**，單位 `baud`。
> - **Bit Rate（位元率）**：單位時間內傳輸的**二進位位元數**，單位 `bps`（bits per second）。
> - **$M$**：每種訊號狀態代表的可能層級數（例如 8-level 或 8-PSK 時 $M = 8$）；$k = \log_2 M$ 為單一符元（Signal Element）承載的位元數。
> - **使用情境**：只有在二元訊號（$M = 2, k = 1$）時，`Bit Rate = Baud Rate`；高階調變（如 QPSK $M=4$、16-QAM $M=16$）時，**Bit Rate 必大於 Baud Rate**！

#### 💡 重要觀念提醒

> **單模 vs 多模光纖 / 主動 vs 被動 RFID 速查表**
>
> | 比較項目 | 單模光纖 (Single-mode) | 多模光纖 (Multi-mode) | ｜ | 主動式 RFID | 被動式 RFID |
> | :--- | :---: | :---: | :---: | :---: | :---: |
> | 光源 / 供電 | **雷射光 (Laser)** | **LED** | ｜ | **有電池** | **無電池**（感應供電） |
> | 散射 / 距離 | 散射**小**、距離**長** | 散射**大**、距離**短** | ｜ | 距離**長**、容量**大** | 距離**短**、容量**小** |
> | 建置成本 | **高** | **低** | ｜ | **高** | **低** |
>
> **原筆記勘誤提醒**：
> - **`NB-CS-ERR-040`（🟡 中嚴重度，`CH2 實體層.pdf` p.1）**：原筆記將光纖標註 `"IEEE 802.8"`；**`IEEE 802.8` 原為光纖技術諮詢小組（FOTAG），已於 2002 年解散！** 現代光纖乙太網路標準屬於 **`IEEE 802.3`** 系列（如 `802.3z`、`802.3ae`）。
> - **`NB-CS-ERR-041`（🟡 中嚴重度，`CH2 實體層.pdf` p.3–4）**：原筆記將 Bluetooth 4.0 / 5.0 速率誤標為 `1.5 MB/s` 與 `3.0 MB/s`（`3.0 MB/s = 24 Mbps` 實為 Classic BT 3.0+HS 速率）；**BLE 4.0 最大實體速率為 `1 Mbps`、BLE 5.0 為 `2 Mbps`**！另英文正確拼寫為 Direct Sequence **Spread Spectrum** 與 Frequency **Hopping** Spread Spectrum。
> - **`NB-CS-ERR-150`（🟢 低嚴重度，`CH7 資訊安全.pdf` p.11）**：平行傳輸範例誤拼 `SLSI`，正確應為 **`SCSI`（Small Computer System Interface）**。

#### 📊 範例

> **題目（全新原創）**：某調變系統使用 **16-QAM**（每個訊號符元可表示 $M = 16$ 種不同振幅與相位組合），若線路上的符元變更率（Baud Rate）為 `1,200 baud`，請問其位元率（Bit Rate）為多少 `bps`？若改為傳送長達 20 公里的跨區骨幹光纖，應優先採用單模或多模光纖？
>
> **逐步解題**：
> 1. 每個符元攜帶位元數：$k = \log_2 16 = 4\text{ bits/baud}$。
> 2. 位元率：$\text{Bit Rate} = 1,200 \times 4 =$ **`4,800 bps`**（若採 QPSK $M=4$ 則需 $2,400\text{ baud}$ 才能達到同樣 $4,800\text{ bps}$）。
> 3. 20 公里屬長距離骨幹傳輸，須壓低模態色散／散射率與衰減，故應選用**單模光纖（Single-mode Fiber，雷射光源）**。
>
> **最終答案**：Bit Rate = **`4,800 bps`**；應選用**單模光纖**。

<a id="q-sec-3"></a>

#### ✏️ 練習題

**Q3-1.** 某通訊通道採用 8 階訊號調變（$M = 8$），若鮑率為 `2,400 baud`，則其位元率為何？且下列關於光纖與有線傳輸標準的敘述，何者**正確**？ `[Medium]`
(A) `2,400 bps`；現代光纖乙太網路的正式標準為 `IEEE 802.8`
(B) `7,200 bps`；單模光纖採用雷射光源、散射率小、適合長距離骨幹，且標準歸屬 `IEEE 802.3` 系列
(C) `7,200 bps`；多模光纖採用雷射光源、成本高，常取代單模光纖用於跨海電纜
(D) `19,200 bps`；`RJ-11` 為 4 對乙太網路線、`SCSI` 屬於序列傳輸介面

**Q3-2.** 關於無線通訊與感測技術，下列敘述何者**錯誤**？ `[Medium]`
(A) **DSSS（直接序列展頻）** 會將訊號展開至數倍頻寬、降低能量密度以防止被輕易擷取
(B) **FHSS（跳頻展頻）** 依特定序列在不同頻率頻道間跳躍，以閃避干擾或竊聽
(C) **被動式 RFID Tag** 不含電池、依賴 Reader 電磁波感應供電，通常比主動式體積小、讀取距離短
(D) **BLE 5.0** 最大實體傳輸速率高達 `3.0 MB/s`（`24 Mbps`），而 **5G** 可結合邊緣運算（Edge Computing）將運算推至近端以降低延遲

👉 [查看本節練習題答案與詳細解析](#ans-sec-3)

---

<a id="sec-4"></a>

### 4. 資料鏈結層：Ethernet Frame、CSMA/CD 與 802.11 CSMA/CA

> [!IMPORTANT]
> **🔥 `115 Q7` 個人失誤急救卡（失分 -5 原始分 / -10 加權分！）**
> - **115 實考錯誤**：誤以為 Ethernet Frame 最前方的 **Preamble** 載有「目的 MAC 位址」供 Switch 提前轉發（錯選 B）。
> - **正確記憶（一秒反射）**：Ethernet 開頭 **`7-byte Preamble (10101010...)` + `1-byte SFD (10101011)`** 的唯一核心任務是讓接收端網卡**「時鐘同步（Clock Synchronization）」**並標示正式訊框起始！**Preamble 完全不含 MAC、不做加密、不做錯誤偵測、也不算進 64–1,518 Bytes 的訊框長度！**

#### 📌 核心概念

> 1. **Ethernet Frame（IEEE 802.3）結構與長度邊界**：
>    - `Preamble (7 B)` + `SFD (1 B)` → 位於 L1/L2 邊界的前導同步訊號（`10101010` × 7，接著 `10101011`），告訴接收端「抓準 Clock 節奏，下一個 bit 就是 Dest MAC！」
>    - **Destination MAC（6 B）** → **Layer 2 放的是 MAC 位址，絕非 IP 位址！**
>    - **Source MAC（6 B）** → **必須是 Unicast（單播）位址**，不能是廣播 `FF:FF:FF:FF:FF:FF` 或群播位址！
>    - **Length / Type（2 B）** → Ethernet II 用作上層協定型態（如 `0x0800` = IPv4、`0x0806` = ARP、`0x86DD` = IPv6）。
>    - **Data / Payload（46–1,500 B）** → 裝載上層 IP Packet；不足 46 B 時必須 **Pad（補零）** 至 46 B。
>    - **FCS（Frame Check Sequence，4 B）** → 使用 **CRC-32** 偵錯。
>    - **總長度限制（不含 Preamble/SFD）**：最小 **`64 Bytes`**（`6+6+2+46+4`；小於 64 B 視為碰撞碎片/殘幀 **Runt Frame** 直接丟棄）；傳統最大 **`1,518 Bytes`**（`6+6+2+1500+4`；加上 4 B VLAN Tag 為 `1,522 B`；Jumbo Frame 可更大）。
>
> 2. **傳統乙太網路 5-4-3 原則、雙工模式與多工技術**：
>    - **5-4-3 原則**（傳統共享同軸乙太網）：最多 **5** 個區段（Segments）、以 **4** 個中繼器（Repeaters）串接、其中最多僅 **3** 個區段可接主機（Populated Segments，其餘 2 段僅作延伸距離）。
>    - **三種傳輸方向**：① **Simplex（單工）**：單向（廣播、電視）② **Half Duplex（半雙工）**：雙向但同時間僅單方（對講機、傳統共享乙太網、Wi-Fi）③ **Full Duplex（全雙工）**：同時雙向、**無碰撞**（電話、現代交換式 Ethernet）。
>    - **多工技術（Multiplexing，嚴防寫成 Multitasking！）**：**TDMA**（分時）、**FDMA**（分頻）、**CDMA**（分碼，以正交碼區隔使用者）。
>
> 3. **共享介質存取控制：CSMA/CD vs IEEE 802.11 CSMA/CA（`108 Q3`、`112 Q12` 必考）**：
>    - **有線半雙工 802.3 — CSMA/CD（Collision Detection，碰撞偵測）**：先聽再傳（偵測閒置並等待 **96 bit-time** 的 IFS）；傳送中持續監聽是否碰撞；若碰撞則立即發送 **Jam Signal** 通知全網，執行 **Binary Exponential Backoff（二元指數後退）** 等待隨機時間後重試，**連續碰撞達 16 次則放棄並回報錯誤**。（**現代全雙工交換式乙太網不會碰撞，不需 CSMA/CD！**）
>    - **無線 802.11 — CSMA/CA（Collision Avoidance，碰撞避免）**：無線電台無法邊傳邊精準偵測遠端碰撞（發射訊號能量遠強於接收反射，且存在 **Hidden Terminal 隱藏終端問題**），因此**IEEE 802.11 絕對沒有 CD（Collision Detection）機制！**（`112 Q12` 正解！）而是整合：
>      1. **不同長度的 IFS（Inter-Frame Space）**（如 SIFS < PIFS < DIFS，控制高優先 ACK/CTS 先搶頻道）
>      2. **Random Backoff（隨機後退錯開）**
>      3. **RTS / CTS 預約交握**（解決 **Hidden Terminal Problem**：A 傳 RTS 給 B → B 廣播 CTS → 聽得到 B 卻聽不到 A 的 C 收到 CTS 後安靜迴避！）
>      4. **NAV（Network Allocation Vector，網路配置向量）**：記錄他台預計佔用通道的虛擬載波偵測計時器（Virtual Carrier Sensing）。
>
> 4. **Hub vs Switch 轉發與 CAM 表**：Hub 收到訊框無腦往所有其他 Port 廣播；L2 Switch 維護 **CAM 表（Content Addressable Memory）** 記錄 `MAC ↔ Port` 對應：學習來源 MAC（Source MAC Learning）→ 查目的 MAC 單播轉發；若未知目的 MAC（Unknown Unicast）或廣播 `FF:FF:FF:FF:FF:FF` 則 **Flood（泛洪）**至除來源埠外的所有埠。
>
> 5. **資料鏈結層錯誤控制：CRC 與三種 ARQ**：
>    - **CRC（Cyclic Redundancy Check，循環冗餘碼）**：將資料位元串後補 $r$ 個 `0`（$r$ 為生成多項式 $G(x)$ 最高次方），以 **Modulo-2（無進借位 XOR）長除法** 除以 $G(x)$ 係數串，所得 $r$ 位元餘數即 CRC 附於資料後方；接收端同樣除以 $G(x)$，**餘數為全 0 則判定無誤**（注意：多項式缺項係數必補 `0`！）。
>    - **Stop-and-Wait ARQ**：一次只傳 1 個 Frame，收到 ACK 才傳下一個（頻道利用率低）。
>    - **Go-Back-N（GBN）ARQ**：可連續傳多個（視窗 $N$），**若 Frame $i$ 出錯，必須從 Frame $i$ 開始「含 $i$ 及之後所有」Frame 全部重傳！**
>    - **Selective Repeat（SR）ARQ**：**只針對出錯的個別 Frame $i$ 重傳**，接收端須有較大緩衝區重排順序。

#### 📐 關鍵公式 / 定理（Ethernet Frame / BEB / CRC）

> **Ethernet II Frame 欄位結構**
> ```text
> [ Preamble 7B | SFD 1B ] || [ Dest MAC 6B | Src MAC 6B | Type/Len 2B | Data 46~1500B | FCS 4B ]
>   ↑ 時鐘同步 (不計入64B)      <-------------- 64 Bytes ~ 1518 Bytes -------------->
> ```
>
> - **CSMA/CD 二元指數後退（Binary Exponential Backoff）**：第 $n$ 次碰撞（$1 \le n \le 15$）後，令 $k = \min(n, 10)$，從整數集合 $\{0, 1, 2, \dots, 2^k - 1\}$ 中隨機抽一值 $R$，等待時間為 $R \times \text{Slot Time}$（10 Mbps 下 1 Slot Time = `512 bit-times` = `51.2 µs`）。若 $n = 16$ 仍碰撞則捨棄訊框。
> - **最小訊框長度物理意義**：$\text{Tx Time} \ge 2 \times \text{Propagation Delay (RTT)}$，確保送方在傳完最後 1 個 bit 之前能偵測到最遠端的碰撞！
> - **CRC 補零與除數長度**：若 $G(x)$ 最高次方為 $r$ → 除數為 **$r + 1$ bits**、資料後方補 **$r$ 個 `0`**、產出 CRC 餘數長度為 **$r$ bits**。

#### 💡 重要觀念提醒

> **CSMA/CD vs CSMA/CA 終極對照表**
>
> | 比較項目 | CSMA/CD（IEEE 802.3 傳統有線） | CSMA/CA（IEEE 802.11 無線） |
> | :--- | :--- | :--- |
> | 核心哲學 | **碰撞後偵測並重試**（Detect） | **碰撞前盡量迴避**（Avoid） |
> | 碰撞偵測（CD） | ✓（Jam Signal + BEB，上限 16 次） | **✗（完全無 CD！`112 Q12`）** |
> | 隱藏終端解法 | 無此問題（共享導線皆可聽見） | **RTS / CTS + NAV 虛擬載波偵測** |
> | IFS 間隔 | 固定 96 bit-time | **多級優先權**（SIFS < PIFS < DIFS） |
> | L2 確認機制 | 無逐框 ACK | **需要 L2 ACK**（未收到視同碰撞重傳） |
>
> **原筆記勘誤提醒（4 條一次封死！）**：
> - **`NB-CS-ERR-059`（🟡 中嚴重度）**：多工是 **`Multiplexing`**（非 OS 的 `Multitasking`）；拼字為 `Collision Detection`（非 `Dectection`）。
> - **`NB-CS-ERR-060`（🟡 中嚴重度）**：Go-Back-N 範例若 `frame 2` 打叉出錯，重傳範圍必須是 **`frame 2, 3, 4`（含出錯的第 2 框！）**，不可只標「3, 4 重傳」。
> - **`NB-CS-ERR-061`（🔴 高嚴重度）**：Ethernet Frame 格式標頭第 2、3 欄位是 **`Destination MAC` 與 `Source MAC`**，絕非「目的 IP / 來源 IP」！（IP 位址屬 L3，被包在 Data 欄位裡面。）
> - **`NB-CS-ERR-062`（🟡 中嚴重度）**：來源 **MAC** 位址必須是 Unicast（原筆記誤寫「來源 IP 如果是 MAC 位址」）；CAM 全名為 **Content Addressable Memory**（非 `Address`）。

#### 📊 範例

> **題目（全新原創）**：(1) 已知原始資料 `11010011`，生成多項式 $G(x) = x^3 + x + 1$，請用 Modulo-2 長除法求 CRC 餘數與完整傳送位元串，並驗證接收端餘數。(2) 在傳統 10 Mbps 共享乙太網路中，某站台連續發生第 `4` 次與第 `12` 次碰撞時，依 BEB 演算法分別最多需等待幾個 Slot Time？
>
> **逐步解題**：
> 1. **CRC 計算**：
>    - $G(x) = 1\cdot x^3 + 0\cdot x^2 + 1\cdot x^1 + 1\cdot x^0 \Rightarrow$ 除數為 **`1011`**（4 bits），最高次方 $r = 3$。
>    - 資料補 3 個 `0` 得 `11010011000`，執行逐位 XOR 長除法：
>      ```text
>        11010011000
>        1011
>        ----
>        01100011000
>         1011
>         ----
>        00111011000
>          1011
>          ----
>        00010111000
>           1011
>           ----
>        00000001000
>               1011
>               ----
>        00000000011
>      ```
>    - 取得 3-bit 餘數 **`011`** → 完整傳送訊框為 **`11010011011`**。接收端以 `11010011011` 除以 `1011`，最後 3 位元必整除得 **`000`**（驗證無誤）。
> 2. **BEB 最大等待 Slot Time**：
>    - 第 `4` 次碰撞：$k = \min(4, 10) = 4 \Rightarrow R \in \{0, \dots, 2^4 - 1 = 15\}$ → 最多等待 **`15` Slot Times**（$15 \times 51.2 = 768\ \mu\text{s}$）。
>    - 第 `12` 次碰撞：**陷阱！$k$ 上限封頂於 `10`！** $k = \min(12, 10) = 10 \Rightarrow R \in \{0, \dots, 2^{10}-1 = 1023\}$ → 最多等待 **`1,023` Slot Times**。
>
> **最終答案**：(1) CRC = **`011`**，傳送串 = **`11010011011`**；(2) 第 4 次最多 **`15`**、第 12 次最多 **`1,023`** Slot Times。

<a id="q-sec-4"></a>

#### ✏️ 練習題

**Q4-1.** 檢視一個正在實體網路線路上傳送的標準 IEEE 802.3 Ethernet II 訊框，下列敘述何者**完全正確**？ `[Medium]`
(A) 開頭的 7-byte Preamble 與 1-byte SFD 載有目的地 MAC 位址，使交換器能提前查閱 CAM 表並開始硬體轉發
(B) 訊框標頭緊接在 SFD 之後的兩個 6-byte 欄位分別為目的地 IP 位址與來源 IP 位址，以利路由器直接轉送
(C) 若上層封裝後的 IP 封包僅有 `28 Bytes`，傳送端必須補零（Padding）使 Data 欄達 `46 Bytes`，確保整張訊框（不含 Preamble/SFD）不小於 `64 Bytes`
(D) 為了同時廣播告知全區網是誰發出請求，網卡應將 Source MAC 位址設為 `FF:FF:FF:FF:FF:FF`

**Q4-2.** 無線基地台 AP 與站台 A、C 構成拓樸 `A — AP — C`（A 與 C 彼此距離過遠聽不見對方，但皆可與 AP 雙向通訊）。下列關於 **IEEE 802.11 CSMA/CA** 與 **有線 802.3 CSMA/CD** 機制的敘述，何者**錯誤**？ `[Hard]`
(A) 若 A 欲傳送資料給 AP，先送出 RTS；AP 回覆 CTS 後，即使 C 聽不到 A 的 RTS，也能因收到 CTS 並更新 NAV 計時器而保持靜默，藉此緩解 Hidden Terminal 問題
(B) IEEE 802.11 透過短於 DIFS 的 SIFS 間隔，讓接收端的 ACK 與 CTS 擁有比一般新資料訊框更高的頻道搶佔優先權
(C) 在 IEEE 802.11 CSMA/CA 中，送方在傳送期間同步監聽空中電波，一旦發現與其他站台發生碰撞便立即發出 Jam Signal 並啟動 CD（Collision Detection）機制中止傳送
(D) 傳統共享式 10 Mbps 乙太網路在連續發生第 12 次碰撞後，BEB 的隨機等待區間上限為 $2^{10}-1 = 1,023$ 個 Slot Times；若連續 16 次皆碰撞則放棄該訊框

**Q4-3.** **計算與簡答題**： `[Hard]`
(a) 已知資料位元串為 `1101101`，生成多項式為 $G(x) = x^4 + x^2 + 1$。請列出除數二進位碼、補零後長度、CRC 餘數與最終傳送位元串。
(b) 傳送端依序送出 Frame `1, 2, 3, 4, 5`（視窗足夠大），途中僅 Frame `2` 損毀而 Frame `3, 4, 5` 皆正常到達接收端。請分別寫出 **Go-Back-N** 與 **Selective Repeat** 協定必須重傳的訊框編號。

👉 [查看本節練習題答案與詳細解析](#ans-sec-4)

---

<a id="sec-5"></a>

### 5. IPv4、Classful/CIDR 子網路切割與網路位址運算 (IPv4 & CIDR Subnetting)

#### 📌 核心概念

> 1. **IP 位址（L3）vs MAC 位址（L2）本質差異**：
>    - **IP 位址**：**邏輯位址**、可隨所在網路變更、由 **ICANN** 統籌授權區域機構配發（台灣為 **TWNIC**）；IPv4 為 `32-bit`（點分十進制，Dotted-Decimal），IPv6 為 `128-bit`（冒號分隔十六進制）。
>    - **MAC 位址**：**實體位址**、燒錄於網卡 NIC 上理論全球唯一、`48-bit`（12 個十六進制字元）；**前 24 bits 為 IEEE 核發的 OUI（Organizationally Unique Identifier，廠商代碼）**，後 24 bits 為廠商自編序號。
>    - **三種基礎傳輸型態**：**Unicast（單播，1-to-1）**、**Multicast（群播，1-to-many）**、**Broadcast（廣播，1-to-all）**（**IPv6 無 Broadcast，改以 Anycast 任播 1-to-nearest 取代部分需求**）。
>
> 2. **Classful IPv4 分類、前導位元與私有 IP 範圍（RFC 1918）**：
>    | Class | 第一段前導位元 | 第一段範圍 | 預設遮罩 | 私有 IP（Private IP）範圍 | 用途 |
>    | :---: | :---: | :---: | :---: | :--- | :--- |
>    | **A** | `0` | `0`–`127` *(127 保留 Loopback)* | `255.0.0.0` (`/8`) | `10.0.0.0` – `10.255.255.255` | 超大型網路 |
>    | **B** | `10` | `128`–`191` | `255.255.0.0` (`/16`) | `172.16.0.0` – `172.31.255.255` | 中大型網路 |
>    | **C** | `110` | `192`–`223` | `255.255.255.0` (`/24`) | `192.168.0.0` – `192.168.255.255` | 小型網路 |
>    | **D** | `1110` | `224`–`239` | — | — | **Multicast（群播）** |
>    | **E** | `1111` | `240`–`255` | — | — | 實驗保留 |
>
> 3. **Classful 切割 vs CIDR（無階級定址）子網路判斷**：
>    - **判別重點**：`CIDR /n` 表示遮罩從最高位起連續 $n$ 個 `1`、其餘 $32-n$ 個 `0`。**不要看到 `195.x.x.x` 就以為預設是 `/24`！只要題目給 `/20` 就必須照 `/20` 計算（`NB-CS-277`）！**
>    - **同一子網判定**：將兩個 IP **分別與同一 Subnet Mask 做位元 AND**，若得出的 Network Address 完全相同，兩者就在同一子網內（`112 Q7` 考點）！
>    - **非連續遮罩（Non-contiguous Netmask，`NB-CS-281`）**：遮罩中 `1` 與 `0` 交錯出現（如 `255.255.24.192`），**禁止使用 CIDR 區塊大小速算法，必須將第 3、4 段攤平為 8-bit 二進位逐位 AND！**
>    - **Class C 切割陷阱（`105 Q11`）**：要切割一個 Class C（預設 `255.255.255.0`）必須向右「借位」產生連續 `1` 的遮罩（例如借 2 bit → `11000000 = 192` → `255.255.255.192`），`255.255.255.0` 根本沒切，`255.255.255.64`（`01000000`）為不連續非法 CIDR 遮罩！（註：`105 Q11` OCR 文本將 `(B)`、`(D)` 誤植題號黏貼成 `2.255.255.255.0` 與 `4.255.255.255.192`，實題即 `255.255.255.0` 與 `255.255.255.192`。）

#### 📐 關鍵公式 / 定理（Subnetting 四大公式）

> 設 IPv4 CIDR 前綴長度為 $/n$（$n$ 個網路位元，主機位元 $h = 32 - n$）：
> 1. **網路位址（Network Address）**：$\text{Net} = \text{IP} \mathbin{\&} \text{Mask}$（主機位元全填 `0`）
> 2. **廣播位址（Broadcast Address）**：$\text{Bcast} = \text{Net} \mid (\neg \text{Mask})$（主機位元全填 `1`）
> 3. **區塊大小（Block Size / Increment）**：在最後一個非 `255` 且非 `0` 的遮罩位組中，區塊大小 $= 256 - \text{MaskOctet}$
> 4. **總位址數 vs 可用主機數（Usable Hosts，`114 Q5`！）**：
>    - 總 IP 數 $= 2^{32-n}$
>    - **可用主機數 $= 2^{32-n} - 2$**（扣除全 `0` 網路位址與全 `1` 廣播位址；例如 **`/26`** → $2^{6} - 2 = 64 - 2 =$ **`62`**）
> 5. **借 $s$ bit 切割子網數量（必看題意用詞！）**：
>    - **傳統 RFC 950（題目明寫「可用 Subnet / 去頭尾全 0 全 1 子網」）**：$2^s - 2 \ge \text{需求數}$
>    - **現代 CIDR / RFC 1878（預設全 0 與全 1 子網皆可用）**：$2^s \ge \text{需求數}$
>
> **常見尾段速查（記死節省 30 秒！）**
> `/24`→`.0` (254)｜`/25`→`.128` (126)｜`/26`→`.192` (62)｜`/27`→`.224` (30)｜`/28`→`.240` (14)｜`/29`→`.248` (6)｜`/30`→`.252` (2，點對點專用)

#### 💡 重要觀念提醒

> **二進位轉十進位權重尺（嚴防 `NB-CS-ERR-090` 重演！）**
> ```text
> bit 位置：  7     6    5    4    3   2   1   0
> 對應權重： 128   64   32   16    8   4   2   1
> ```
> - **`NB-CS-ERR-090`（🔴 高嚴重度勘誤，`CH4 網路層.pdf` p.5–6）**：原筆記把 `24` 寫成 `00011111`（那是 31！正確是 **`00011000`**）、把 `128` 轉成 `01000000`（那是 64！正確是 **`10000000`**）、把 `192` 寫成 `01100000`（那是 96！正確是 **`11000000`**），算出錯誤的 `.2.192`！正確計算：`128 & 192 = 10000000 & 11000000 = 10000000 = 128`，故 `192.168.2.128/26` 的網路位址為 **`192.168.2.128`**（與 `192.168.2.24/26` 的 `.2.0` 不同網段）。
> - **歷屆驗算提醒**：
>   - `106 Q11`：`00100110.01100001.10000110.00001000` = `38.97.134.8`（切記每 8 bit 劃一條線再轉十進位！）。
>   - `112 Q7`：`157.177.187.135/30` → 區塊大小 $256 - 252 = 4$，`135 = 33×4 + 3`，該 `/30` 網段涵蓋 `132`（Net）～ `135`（Bcast），所以同網段選項為 **`157.177.187.132`**（不是 `.128`！）。
> - **常見錯誤**：把「可用主機數」誤答成 $2^h$（例如 `/26` 誤選 `64`），或在 `/30` 忘記 `135` 是廣播位址但**仍與同組網路位址 `132` 屬於同一子網**。

#### 📊 範例

> **題目（全新原創）**：已知某區域主機位址為 **`172.16.45.200/22`**。請計算：(1) 子網路遮罩（點分十進制）；(2) 網路位址；(3) 廣播位址；(4) 可用主機範圍與可用主機總數。
>
> **逐步解題**：
> 1. **子網路遮罩**：`/22` = 前 2 段各 8 個 `1`（`255.255`）+ 第 3 段 6 個 `1`（`11111100_2 = 252`）+ 第 4 段 `0` → **`255.255.252.0`**。
> 2. **區塊大小**：第 3 段區塊大小 $= 256 - 252 = 4$（`44, 48, 52, ...`）。
> 3. **網路位址**：第 3 段 `45 = 00101101_2`，`45 & 252 = 00101100_2 = 44`；第 4 段 `200 & 0 = 0` → **`172.16.44.0`**。
> 4. **廣播位址**：主機位元（第 3 段末 2 bit 與第 4 段全 8 bit）全填 `1` → 第 3 段 `44 + 3 = 47`，第 4 段 `255` → **`172.16.47.255`**。
> 5. **可用主機**：範圍 **`172.16.44.1` – `172.16.47.254`**；主機位元 $h = 32 - 22 = 10 \Rightarrow$ 可用主機數 $= 2^{10} - 2 = 1024 - 2 =$ **`1,022` 台**。
>
> **最終答案**：(1) `255.255.252.0`；(2) `172.16.44.0`；(3) `172.16.47.255`；(4) `172.16.44.1` ~ `172.16.47.254`，共 **`1,022`** 台可用主機。

<a id="q-sec-5"></a>

#### ✏️ 練習題

**Q5-1.** 某封包目的 IP 的 32-bit 二進位為 `11000110001100110110010010000010`，且該網段前綴長度為 `/27`。下列敘述何者**完全正確**？ `[Medium]`
(A) 轉為點分十進制為 `198.51.100.130`，原屬 Class C；網路位址為 `198.51.100.128`、廣播位址為 `198.51.100.159`、可用主機數為 `30` 台
(B) 轉為點分十進制為 `198.51.100.66`，網路位址為 `198.51.100.64`、可用主機數為 `30` 台
(C) 轉為點分十進制為 `198.51.100.130`，原屬 Class B；廣播位址為 `198.51.100.160`、可用主機數為 `32` 台
(D) 轉為點分十進制為 `198.51.100.130`，其與 `198.51.100.127` 位於同一個 `/27` 子網路內

**Q5-2.** 某機構分得一個 Class C 網路 `203.0.113.0`，依**傳統考題「可用子網路需排除全 0 與全 1 子網路（$2^s - 2$）」**規則，欲切割出**至少 `7` 個可用子網路**。請問：(1) 應設定的子網路遮罩與第一個可用子網路位址為何？(2) 若改依**現代 CIDR（RFC 1878，允許全 0 與全 1 子網路）**規則，最小需借幾位元、每子網路可用主機數又是多少？ `[Hard]`
(A) 傳統：`255.255.255.224`、第一個可用 `203.0.113.32`；現代 CIDR：借 3 bit、30 台
(B) 傳統：`255.255.255.240`、第一個可用 `203.0.113.16`；現代 CIDR：借 3 bit、30 台
(C) 傳統：`255.255.255.240`、第一個可用 `203.0.113.0`；現代 CIDR：借 4 bit、14 台
(D) 傳統：`255.255.255.248`、第一個可用 `203.0.113.8`；現代 CIDR：借 3 bit、6 台

**Q5-3.** 已知某特殊測試網路使用 `130.40.0.0`，並套用**非連續子網路遮罩（Non-contiguous Netmask）`255.255.44.224`**。請問下列哪一個 IP 位址與其他三個**屬於不同的子網路**？ `[Hard]`
(A) `130.40.46.100`
(B) `130.40.14.120`
(C) `130.40.76.105`
(D) `130.40.140.127`
(E) `130.40.12.97`

👉 [查看本節練習題答案與詳細解析](#ans-sec-5)

---

<a id="sec-6"></a>

### 6. 🔥 NAT 轉換專節與 IPv6 核心技術 (NAT Packet Rewrite & IPv6)

> [!IMPORTANT]
> **🔥 `115 Q18` 個人失誤急救卡（失分 -5 原始分 / -10 加權分！）**
> - **115 實考題目回顧**：內網主機 `192.168.1.10:5000` 透過 NAT 連線至外網伺服器 `198.51.100.20:443`，NAT 將此連線映射為公開位址與埠號 `203.0.113.8:40001`。問**「往伺服器方向在網際網路上傳輸的封包」**的 Source / Destination 為何？
> - **115 實考錯誤**：誤選 `(A)`（維持私有 IP `source = 192.168.1.10:5000`）！私有 IP 無法在公網路由回送，NAT 必須改寫它！
> - **正確記憶（一秒口訣：「去改源，回改目，外服永不動！」）**：
>   - **去程（Outbound, NAT → Server）**：**Source 改為 NAT Public IP:Port**（`203.0.113.8:40001`），**Destination 維持外部伺服器**（`198.51.100.20:443`）→ **`115 Q18` 正解 `(E)`**！
>   - **回程（Inbound, NAT → Host）**：Source 維持外部伺服器（`198.51.100.20:443`），**Destination 查 NAT 表改回內網私有 IP:Port**（`192.168.1.10:5000`）！

#### 📌 核心概念

> 1. **解決 IPv4 位址不足的三大方案（`112 Q18` 必考）**：
>    - **可緩解 / 解決方案**：① **IPv6**（根本擴大位址至 128-bit）② **NAT / IP 分享器（NAPT / PAT）**（多台私有 IP 主機共用少數公開 IP）③ **DHCP**（動態租賃回收閒置 IP）。
>    - **不能解決 IPv4 不足的經典干擾項**：**VPN（Virtual Private Network）**！VPN 是建立加密通道以保護傳輸機密與存取內網，**無法增加或節省可用 IP 數量**（`112 Q18` 正解 `(A) VPN`！）。
>
> 2. **NAT（Network Address Translation，嚴格上是 NAPT / PAT）雙向轉換原則**：
>    - **私有 IP（RFC 1918：`10.x.x.x`、`172.16–31.x.x`、`192.168.x.x`）** 只能在區域內網（LAN）使用，**嚴禁直接暴露於公網路由器（WAN / Internet）轉送**。
>    - NAT 設備維護一張 **NAT 轉換表（Translation Table）**，記錄 `(Private IP:Port) ↔ (Public IP:Port)` 映射，只改寫**內網主機那一端**的 IP 與 Port，**外部伺服器 IP:Port 在四段封包中全程不變**！
>
> 3. **IPv6 核心演進與對比 IPv4（`106 Q19`、`107 Q23`、`114 Q6` 必考）**：
>    - **位址長度與表示法**：**`128 bits`**（非 64 bits！`106 Q19` 陷阱），分 **8 組** 16-bit 區塊，以**冒號分隔十六進制**表示（位址空間約 $3.4 \times 10^{38}$ 個）。
>    - **傳輸型態**：**Unicast、Multicast、Anycast（任播，1-to-nearest）**——**IPv6 完全廢除 Broadcast（廣播）！**（`107 Q23`）。
>    - **IPv6 淘汰的 IPv4 機制（`114 Q6` 必考！）**：
>      - **淘汰 `ARP`** → 因為 IPv6 沒有 Broadcast，改由 **NDP（Neighbor Discovery Protocol，鄰居探索協定，基於 ICMPv6 Multicast）** 取代！（註：`114 Q6` 官方選項同時出現 `ARP` 與 `NAT`；原題設計背景常強調 IPv6 **原生不依賴 `NAT`** 解決位址短缺，同時也以 NDP **取代了 `ARP`**——請務必記清：**IPv6「沒有 Broadcast → 不用 ARP（改 NDP）」，且「位址極充足 → 不需靠 NAT 省 IP」！** 實務中 `DHCPv6`、`DNS (AAAA)`、`ICMPv6` 仍然存在。）
>    - **IPv6 固定基本標頭與延伸表頭（Extension Headers）**：固定基本標頭 **`40 Bytes`**（移除 IPv4 的 Header Checksum 以加速路由器轉發！）；進階功能改採串列式延伸表頭：
>      - `Hop-by-Hop Options`（沿途每個路由器皆須檢視）
>      - `Destination Options`（目的節點處理）
>      - `Routing`（指定拜訪路徑）
>      - `Fragmentation`（僅由來源端執行分段，中途路由器不分片）
>      - `Authentication Header (AH)`（來源驗證與完整性）
>      - **`Encapsulating Security Payload (ESP)`**（機密性加密 + 驗證；原生整合 **IPsec**）

#### 📐 關鍵公式 / 定理（NAT 四段轉換模板、IPv6 壓縮與 Nibble 子網切割）

> **NAT 雙向封包改寫標準表（以 `115 Q18` 為範本）**
>
> | 封包階段 | 方向 | Source IP:Port | Destination IP:Port | 哪一欄被 NAT 改寫？ |
> | :---: | :--- | :--- | :--- | :--- |
> | ① | Host → NAT（LAN 去程） | `192.168.1.10:5000` | `198.51.100.20:443` | 尚未經過 NAT |
> | ② | **NAT → Server（WAN 去程）** | **`203.0.113.8:40001`** | `198.51.100.20:443` | **Source 被改寫！（`115 Q18`）** |
> | ③ | Server → NAT（WAN 回程） | `198.51.100.20:443` | `203.0.113.8:40001` | 尚未進 NAT（回送公開埠） |
> | ④ | **NAT → Host（LAN 回程）** | `198.51.100.20:443` | **`192.168.1.10:5000`** | **Destination 被改寫！** |
>
> **IPv6 位址壓縮兩大鐵律（RFC 5952）**：
> 1. **去前導零（Leading Zero Suppression）**：每組 16-bit 區塊去掉**開頭**多餘的 `0`（若整組全為 `0000` 則保留單一 `0`）。
> 2. **連續全零壓縮（Zero Compression, `::`）**：將**最長一段連續全 `0` 群組**（≥ 2 組）替換為 **`::`**；**整個位址中 `::` 最多只能出現一次！** 若有兩段等長的最長全零區間，RFC 5952 規範壓縮**最左側（First / Leftmost）**那一段（單獨一組 `:0:` 不可省略成 `::`）。
>
> **IPv6 Nibble-aligned 子網路切割公式（`114 Q14`！）**：
> - 每個十六進制字元稱為 **1 個 Nibble = `4 bits`**（對齊 4 的倍數便於人類讀寫前綴）。
> - 若原前綴為 $/P$，需要至少 $K$ 個子網路：
>   1. 計算最小需借位元數：$s = \lceil \log_2 K \rceil$
>   2. **向上取整到 4 的倍數（Nibble 邊界）**：$s_{\text{nibble}} = 4 \times \lceil s / 4 \rceil$
>   3. 新前綴長度：$$P_{\text{new}} = P + s_{\text{nibble}}$$
> - **驗算 `114 Q14`**：`2001:0db8:acad::/48` 需 $K = 400$ 子網 → $\lceil \log_2 400 \rceil = 9$ bits（$2^8 = 256 < 400 \le 512 = 2^9$）→ 原始最小為 `/57` → **對齊 Nibble（4 的倍數）向上取整得 `s_nibble = 12`** → `/48 + 12 =` **`/60`**（提供 $2^{12} = 4,096$ 個子網路；`/56` 只有 $2^8 = 256 < 400$ 不夠用！）。

#### 💡 重要觀念提醒

> **原筆記勘誤提醒（`NB-CS-ERR-091, 092, 093` 必看！）**
> - **`NB-CS-ERR-093`（🟡 中嚴重度，`CH4 網路層.pdf` p.7）**：**原筆記 NAT 示意圖把「內部」與「外部」文字標籤完全寫反！** 它將 `168.33.25.5` 標示為「內部」、`192.168.99.25` 標示為「外部」。**正確方向**：**`192.168.x.x`（RFC 1918 私有 IP）一定是內網（LAN / Inside）**，**`168.33.25.5`（公開 IP）一定是外網（WAN / Outside）**！切勿被舊筆記圖示誤導而再次掉進 `115 Q18` 的陷阱！
> - **`NB-CS-ERR-092`（🔴 高嚴重度，`CH4 網路層.pdf` p.7）**：原筆記將 `2002:0DB8:0000:0000:00C6:0000:49AB:0009` 錯誤壓縮為 `2002:D88::C6:49AB:9`（兩錯：`DB8` 抄錯成 `D88`，且漏寫第 6 組單獨的 `:0:`）。經 Python `ipaddress` 驗證，唯一正確最簡式為 **`2002:db8::c6:0:49ab:9`**（大寫寫法 `2002:DB8::C6:0:49AB:9` 亦可）。
> - **`NB-CS-ERR-091`（🟢 低嚴重度，`CH4 網路層.pdf` p.6）**：ESP 正式全名為 **`Encapsulating` Security Payload**（非 `Encrypted` Security Payload）。
>
> **記憶口訣**：NAT「**去改源，回改目，外服不動**」；IPv6 縮寫「**去頭零、雙冒號一次最長靠左留單零**」；Nibble 切割「**16 倍數跳一格，4 bit 一跳算 $\log_2$**」。

#### 📊 範例

> **題目（全新原創）**：
> 1. **NAT 追蹤**：內網主機 `10.0.1.25:51234` 經 NAT（WAN 公開位址 `203.0.113.10:42001`）存取外部伺服器 `198.51.100.55:443`。請寫出 **(a) NAT → Server** 與 **(b) NAT → Host** 兩段封包的 `Source` 與 `Destination`。
> 2. **IPv6 壓縮與 Nibble 切割**：將 `2001:0db8:0000:0001:0000:0000:0000:0001` 化簡至最簡形式；另若 ISP 配給 `2001:0db8:ab00::/44` 需切出 `200` 個 Nibble-aligned 子網路，最小可用前綴長度為何？
>
> **逐步解題**：
> 1. **NAT 追蹤**：
>    - **(a) NAT → Server（WAN 去程）**：內網 `10.0.1.25:51234` 改寫為 `203.0.113.10:42001`，目的不變 → **`Source = 203.0.113.10:42001`, `Destination = 198.51.100.55:443`**。
>    - **(b) NAT → Host（LAN 回程）**：外部伺服器來源不變，目的 `203.0.113.10:42001` 查表還原為內網 → **`Source = 198.51.100.55:443`, `Destination = 10.0.1.25:51234`**。
> 2. **IPv6 壓縮**：先去前導零得 `2001:db8:0:1:0:0:0:1`。有兩段全零：`0`（1 組）與 `0:0:0`（3 組）；將最長的 3 組壓縮為 `::`，單組 `:0:` 保留 → **`2001:db8:0:1::1`**。
> 3. **Nibble 切割**：$K = 200 \Rightarrow 2^7 = 128 < 200 \le 256 = 2^8 \Rightarrow s = 8$ bits。`8` 已經是 `4` 的倍數（$s_{\text{nibble}} = 8$）→ 新前綴 $= /44 + 8 =$ **`/52`**（共 $2^8 = 256$ 個子網路）。
>
> **最終答案**：1.(a) `203.0.113.10:42001 → 198.51.100.55:443`；(b) `198.51.100.55:443 → 10.0.1.25:51234`；2. **`2001:db8:0:1::1`**；3. **`/52`**。

<a id="q-sec-6"></a>

#### ✏️ 練習題

**Q6-1.** 企業內網電腦 `172.16.8.15:60123` 透過 NAT 裝置連往外部 API 伺服器 `198.51.100.88:8443`，NAT 轉換表配給的映射為 `172.16.8.15:60123 ↔ 203.0.113.50:49005`。當 API 伺服器回應封包**經 NAT 轉譯完畢、送回企業內網區段（NAT → 電腦）**時，封包的 Source 與 Destination 應為何？ `[Hard]`
(A) `source = 203.0.113.50:49005, destination = 172.16.8.15:60123`
(B) `source = 198.51.100.88:8443, destination = 203.0.113.50:49005`
(C) `source = 198.51.100.88:8443, destination = 172.16.8.15:60123`
(D) `source = 172.16.8.15:60123, destination = 198.51.100.88:8443`
(E) `source = 198.51.100.88:49005, destination = 172.16.8.15:8443`

**Q6-2.** 關於 IPv6 位址壓縮（RFC 5952）與 IPv6 技術特性，將位址 `2001:0db8:0000:0000:0a00:0000:0000:0001` 化簡至最簡標準形式為何？且下列關於 IPv4 vs IPv6 的敘述何者**正確**？ `[Medium]`
(A) `2001:db8::a00::1`；IPv6 以 Anycast 取代所有 Multicast 與 Unicast
(B) `2001:db8:0:0:a00::1`；IPv6 仍保留 16-bit IP Header Checksum 以提升路由轉發效率
(C) `2001:db8::a00:0:0:1`；IPv6 沒有 Broadcast 位址，並改用 NDP（基於 ICMPv6）取代 IPv4 的 ARP，同時原生不需依靠 NAT 解決位址不足
(D) `2001:db8::a:0:0:1`；為解決公司內網 IPv4 不夠用的問題，VPN 是與 NAT、DHCP 並列的三大主力方案

**Q6-3.** 某雲端中心取得 IPv6 前綴 `2001:0db8:face::/48`，計劃切割出至少 **`5,000` 個**子網路，且要求前綴邊界**對齊 Nibble（4-bit 邊界）**。請問符合需求的最小子網路前綴長度為何？又 IPv6 中負責對資料內容進行**加密與驗證**的延伸表頭正式全名為？ `[Hard]`
(A) `/60`；`Encrypted Security Payload (ESP)`
(B) `/61`；`Encapsulating Security Payload (ESP)`
(C) `/64`；`Encapsulating Security Payload (ESP)`
(D) `/64`；`Authentication Header (AH)`
(E) `/56`；`Hop-by-Hop Options`

👉 [查看本節練習題答案與詳細解析](#ans-sec-6)

---

<a id="sec-7"></a>

### 7. 網路層協定與常用排錯指令 (ARP, RARP, ICMP & CLI Tools)

#### 📌 核心概念

> 1. **ARP / RARP / ICMP 核心協定**：
>    - **ARP（Address Resolution Protocol，位址解析協定）**：**僅用於 IPv4**（IPv6 無廣播，改用 **NDP**）。功能為**「已知目的 IP（同網段主機或預設閘道 Default Gateway）→ 查詢對應的 L2 MAC 位址」**，並快取於 **ARP Table（ARP Cache）**。
>      - **ARP Request**：以 L2 **廣播（Broadcast）**送出 → **Dest MAC = `FF:FF:FF:FF:FF:FF`**、**Src MAC = 發送端自身網卡 MAC**！
>      - **ARP Reply**：目標主機以 L2 **單播（Unicast）**直接回傳自身 MAC。
>      - **風險與攻擊**：大量 ARP 廣播會造成效能下降（廣播風暴）；攻擊者可偽造 Gratuitous/Fake ARP Reply 污染他人 ARP Table，發動 **ARP Spoofing（ARP 欺騙）→ MITM 中間人攻擊**（企業級 Switch 以 DAI / 動態 ARP 檢查緩解）。
>    - **RARP（Reverse ARP，反向位址解析協定）**：與 ARP 相反，已知自身 **MAC 位址 → 反查對應 IP**（早期無碟工作站使用，現代已被 BOOTP / DHCP 取代）。
>    - **ICMP（Internet Control Message Protocol，網際網路控制訊息協定）**：在 IP 層回報錯誤與控制診斷訊息（直接封裝於 IP 封包內，**無 TCP/UDP Port**）。必背 Type 代碼：
>      - **Type `0` / `8`**：Echo Reply / Echo Request（`ping` 使用）
>      - **Type `3`**：**Destination Unreachable**（路由／網路／主機／連接埠不可達）
>      - **Type `5`**：**Redirect**（重設／建議更佳路徑）
>      - **Type `11`**：Time Exceeded（TTL 歸零；`traceroute` 探測跳點核心機制！）
>      - **Type `17`**：**Address Mask Request**（查詢 Subnet Mask）
>      - **安全風險**：ICMPv4 常被防火牆阻擋或限流，以防 **DDoS / Smurf 攻擊**（偽造受害者為來源 IP，向網路廣播位址發送大量 ICMP Echo Request 導致反射放大攻擊）。
>
> 2. **常用網路管理與排錯 CLI 指令**：
>    | 指令（Linux / Windows） | 底層協定 | 核心用途與常用參數 |
>    | :--- | :---: | :--- |
>    | **`ping`** | ICMP Echo (Type 8/0) | 測試目標主機是否連通與 RTT 延遲（Windows `-t` 持續送出、`-a` 反查主機名稱） |
>    | **`traceroute` / `tracert`** | ICMP / UDP + TTL 遞增 | 追蹤封包經過的每一跳路由器（Hop），定位斷點或繞路 |
>    | **`netstat`** | 本機 TCP/IP 堆疊 | 查看目前 **TCP / UDP 連線狀態**、Listening Ports、封包統計 |
>    | **`ifconfig` / `ipconfig`** | 本機網卡組態 | 查看或設定網卡 **IP、Subnet Mask、Default Gateway、MAC**（現代 Linux 亦用 `ip addr`） |
>    | **`nslookup`** | DNS (Port 53) | 查詢 DNS 伺服器，進行 **Domain Name ↔ IP** 轉換測試 |

#### 📐 關鍵公式 / 定理（ARP 跨網段查詢鐵律）

> - **同網段通訊**（`(SrcIP & Mask) == (DstIP & Mask)`）：主機對 **`DstIP`** 發送 ARP Request，Ethernet Frame `Dest MAC` = 目標主機 MAC。
> - **跨網段通訊**（`(SrcIP & Mask) != (DstIP & Mask)`）：主機**不會**對遠端伺服器 IP 發 ARP（廣播過不了 Router！），而是對 **Default Gateway（預設閘道）IP** 發送 ARP Request → L2 `Dest MAC` = **Default Gateway 介面 MAC**、L3 `Dest IP` = **遠端伺服器 IP**（每經一跳 Router，L2 MAC 重寫、L3 IP 原則上不變，除非經過 NAT！）。

#### 💡 重要觀念提醒

> **原筆記勘誤提醒**：
> - **`NB-CS-ERR-093`（ARP 部分，`CH4 網路層.pdf` p.9）**：原筆記紅框將 ARP Request 的 L2 **目的地**寫為 `MAC`、**來源**寫為 `FF.FF.FF.FF`，**方向完全顛倒！**
>   - **正確 ARP Request L2 標頭**：**`Dest MAC = FF:FF:FF:FF:FF:FF`（廣播）**，**`Src MAC = 發問主機自己的網卡 MAC`（必須是 Unicast，呼應 `ERR-062`！）**。
> - **容易混淆的指令**：問「哪一跳路由器掉封包」→ `traceroute`/`tracert`（不是 `ping`）；問「本機有哪些 Port 正在 Listen / ESTABLISHED」→ `netstat`；問「網域名稱解析成哪個 IP」→ `nslookup`。
>
> 🔗 **關聯**：Chapter 7 — §4 Source MAC 必須 Unicast、§6 IPv6 用 NDP 取代 ARP；Chapter 8 — MITM 與 DDoS（Smurf 攻擊屬 Availability 破壞）。

#### 📊 範例

> **題目（全新原創）**：主機 `A`（`192.168.10.5/24`，MAC `AA:AA`）首次欲連線至外部網站 `203.0.113.20`（預設閘道 Router `R1` LAN 介面為 `192.168.10.1`，MAC `11:11`；網站真實 MAC 為 `99:99`）。請問 `A` 在清空 ARP Table 後送出的 **ARP Request 訊框**中，`Src MAC`、`Dest MAC` 與「欲查詢的目標 IP」各是什麼？當取得回應並送出 HTTP 封包時，剛離開 `A` 的訊框之 `Dest MAC` 與 `Dest IP` 各為何？
>
> **逐步解題**：
> 1. 先檢查是否同網段：`192.168.10.5 & /24 = 192.168.10.0` ≠ `203.0.113.0` → **跨網段**！因此 `A` 必須把封包交給 Default Gateway `192.168.10.1`。
> 2. **ARP Request**：`Src MAC = AA:AA`（自己）、`Dest MAC = FF:FF:FF:FF:FF:FF`（廣播）、查詢目標 IP = **`192.168.10.1`**（絕非 `203.0.113.20`！）。
> 3. **HTTP 封包離開 `A` 時**：L2 `Dest MAC` = **`11:11`**（Router `R1` 介面）、L3 `Dest IP` = **`203.0.113.20`**（遠端網站）。
>
> **最終答案**：ARP Request：`Src MAC = AA:AA`、`Dest MAC = FF:FF:FF:FF:FF:FF`、查詢 IP = `192.168.10.1`；HTTP 封包：`Dest MAC = 11:11`、`Dest IP = 203.0.113.20`。

<a id="q-sec-7"></a>

#### ✏️ 練習題

**Q7-1.** 下列關於 ARP、RARP 與 IPv6 鄰居探索（NDP）的敘述，何者**完全正確**？ `[Medium]`
(A) 在 IPv4 中發送 ARP Request 時，Ethernet Frame 的 Source MAC 為 `FF:FF:FF:FF:FF:FF`，Destination MAC 為欲查詢主機的預測 MAC
(B) 攻擊者若不斷偽造 ARP Reply 覆寫區域主機的 ARP Table，可誘騙流量經過攻擊者主機並發動 MITM 中間人攻擊
(C) IPv6 因取消了廣播機制，無法取得鄰居 MAC，故全面改回使用 RARP 廣播向伺服器索取 IP 與 MAC
(D) 跨網段連線時，來源主機可透過 ARP 廣播穿越多台路由器，直接查出遠端 Web Server 的實體 MAC 位址

**Q7-2.** 系統管理員發現公司員工**無法開啟** `https://portal.example.edu`，但執行 `ping 198.51.100.10`（該網站已知 IP）會通，且於測試期間某路由器曾回傳 `ICMP Type 3`。下列排錯工具與 ICMP 訊息的配對解釋，何者**正確**？ `[Medium]`
(A) 應使用 `netstat` 將 `portal.example.edu` 解析成 IP 位址，確認是否 DNS 故障
(B) 應使用 `nslookup portal.example.edu` 測試 DNS 解析；而若收到 `ICMP Type 5` 代表「目的不可達（Destination Unreachable）」
(C) `ICMP Type 3` 代表 **Destination Unreachable**、`Type 5` 代表 **Redirect**、`Type 17` 代表 **Address Mask Request**；若要追蹤封包在哪一跳路由器被擋下，應使用 `traceroute` / `tracert`
(D) 防火牆關閉 ICMPv4 主要是為了防禦 SQL Injection 與 Cross-Site Scripting (XSS) 攻擊

👉 [查看本節練習題答案與詳細解析](#ans-sec-7)

---

<a id="sec-8"></a>

### 8. 傳輸層：TCP、UDP、SCTP 與 Checksum (Transport Layer)

#### 📌 核心概念

> 1. **網路交換技術分類**：
>    - **Circuit Switching（電路交換，如傳統 PSTN 電話）**：通話前先建立專用路徑、**獨佔頻寬**、延遲穩定但閒置時浪費資源。
>    - **Packet Switching（分封交換）**：資料切成封包動態共用頻寬，資源利用率高。分為兩種：
>      - **Datagram（資料報，Connectionless）**：各封包獨立路由、路徑不固定、可能亂序 → 對應 **UDP**。
>      - **Virtual Circuit（虛電路，Connection-oriented）**：預先建立邏輯連線編號、維持順序 → 概念對應 **TCP** 的連線導向保證。
>
> 2. **TCP vs UDP 完整對照（`107 Q21`、`115 Q20` 必考）**：
>    | 比較項目 | TCP (Transmission Control Protocol) | UDP (User Datagram Protocol) |
>    | :--- | :--- | :--- |
>    | **PDU 名稱** | **Segment**（區段） | **Datagram**（資料報） |
>    | **連線導向** | **Connection-oriented**（須 3-way handshake） | **Connectionless**（無交握直接送） |
>    | **可靠性 / 順序** | 可靠、**Byte Stream（位元組串流）**有序交付（`107 Q21`） | 不可靠、不保證順序與不重複（Best-effort） |
>    | **錯誤 / 流量 / 擁塞控制** | ✓（Checksum + ACK/ARQ 重傳 + Sliding Window） | 僅有可選 Checksum（IPv6 強制），無重傳與流控 |
>    | **標頭大小 / 速度** | `20–60 Bytes`（開銷大、延遲較高） | 固定 **`8 Bytes`**（極輕量、低延遲） |
>    | **適用情境** | 網頁 HTTP/HTTPS、FTP 傳檔、Email (SMTP/POP3/IMAP)、軟體更新、**線上銀行交易** | **即時影音串流 Live Streaming（`115 Q20`）**、VoIP、線上遊戲、DNS 查詢、DHCP、SNMP |
>
> 3. **TCP 三方交握、流量控制 vs 擁塞控制、SYN Flooding**：
>    - **Three-way Handshake（三方交握建立連線）**：
>      1. Client → Server：**`SYN`**（要求同步初始序號 `seq = x`）
>      2. Server → Client：**`SYN + ACK`**（同意並同步 `seq = y`, `ack = x + 1`）
>      3. Client → Server：**`ACK`**（確認 `ack = y + 1`，連線進入 `ESTABLISHED`）
>    - **Flow Control（流量控制）** vs **Congestion Control（擁塞控制）**：
>      - **Flow Control（保護「接收端」！）**：防止送方傳太快塞爆**接收端緩衝區（Receiver Buffer）**。接收端在 TCP 標頭回報 **`win`（Advertised Window Size）**；當 **`win = 0`** 時送方立即暫停送資料（直到收到 Window Update）。
>      - **Congestion Control（保護「整體網路」！）**：防止大量流量同時湧入導致**中間路由器排隊癱瘓與丟包**（透過 Slow Start / Congestion Avoidance 調整 `cwnd`）。
>    - **SYN Flooding 攻擊**：攻擊者大量偽造來源 IP 送出 `SYN` 卻不回最後的 `ACK`，迫使 Server 維護大量半開連線（`SYN_RCVD`）耗盡記憶體資源（DoS 攻擊）。
>
> 4. **SCTP（Stream Control Transmission Protocol）兩大殺手鐧**：
>    - **① 四方交握（4-way Handshake）防範 SYN Flooding**：
>      `INIT` → `INIT-ACK`（附帶加密狀態 Cookie，**Server 立刻釋放資源、不保留連線狀態！**）→ `COOKIE-ECHO` → `COOKIE-ACK`（驗證 Cookie 無誤才正式分配資源！）。
>    - **② Multi-streaming（多串流）解決 HoL Blocking（Head-of-Line Blocking，隊頭阻塞）**：TCP 把所有資料塞進單一 Byte Stream，只要前面一個 Segment 遺失，後方已抵達的資料全得卡住等待重傳；**SCTP 內建多條獨立 Stream（$S_1, S_2, S_3$），單一串流掉包不會阻塞其他串流向上層遞交！**
>
> 5. **16-bit Checksum 層級精確判讀（`114 Q4` 深度剖析！）**：
>    - `114 Q4` 原題：*"The IP, TCP, and UDP headers all carry a 16-bit field named 'checksum.' Which ISO/OSI layer primarily uses that field?"* 選項：`(A) Transport (B) Data-link (C) Network (D) Physical (E) None of the above`。
>    - **精確技術事實（不可混淆！）**：
>      - **IPv4 Header Checksum（L3 Network）**：**僅保護 20–60 B 的 IPv4 標頭**（不含 Payload），而且因為每一跳路由器都會將 TTL 減 1，故**每跳都必須重算**；**IPv6 已直接移除 Header Checksum！**
>      - **TCP / UDP Checksum（L4 Transport）**：保護 **12 B Pseudo-header（虛擬標頭，含來源/目的 IP）+ L4 標頭 + Payload**，執行端到端（End-to-End）完整性驗證（TCP 強制；UDP 在 IPv4 可選、IPv6 強制）。
>      - **為何 `114 Q4` 正解判為 `(E) None of the above`？** 因為 **IP（L3 Network）與 TCP/UDP（L4 Transport）各自在自己的層級使用專屬的 16-bit checksum 欄位**，沒有「單一某一層」獨佔或主要使用該欄位（單選 A 或 C 皆遺漏另一層），因此標準答案討論歸為 **`(E) None of the above`**！（若考場遇到類似改編題強調「端到端 Payload 保護」才選 Transport；若強調「每跳重算、IPv6 刪除」則為 Network。）

#### 📐 關鍵公式 / 定理（16-bit One's Complement Checksum 演算法）

> 1. **傳送端計算**：將涵蓋範圍切為連續 `16-bit` 字組，全部相加；若最高位產生進位（Overflow 超過 16 bits），將**進位端回捲加回最低位（End-around Carry）**，重複直到結果 ≤ `0xFFFF`，最後執行**位元反相（One's Complement, `~sum`）**得出 Checksum。
> 2. **接收端驗證**：將全部字組連同收到的 Checksum 相加並回捲進位；若結果為 **`0xFFFF`**（反相後為 **`0x0000`**），代表偵測不到錯誤。
>
> $$\text{Checksum} = \neg_{16}\!\left(\text{fold}_{16}\!\left(\sum_{i} w_i\right)\right)$$

#### 💡 重要觀念提醒

> **原筆記勘誤提醒**：
> - **`NB-CS-ERR-105`（🟢 低嚴重度，`CH5 傳輸層.pdf` p.2）**：標題誤寫 `TLP` → 正確 **`TCP`**；三方交握誤寫 `syn / sync / act` → 正確 **`SYN → SYN+ACK → ACK`**。
> - **`NB-CS-ERR-106`（🟡 中嚴重度，`CH5 傳輸層.pdf` p.3）**：協定誤寫 `SLTP` → 正確 **`SCTP`**；四方交握誤拼 `init/act/cookie, cookie eaco, cookie act` → 正確 **`INIT → INIT-ACK (含 Cookie) → COOKIE-ECHO → COOKIE-ACK`**。
> - **`107 Q21` 細節提醒**：選項說 TCP "sending and receiving data is done as sequence of characters"——標準術語為 **stream of bytes（位元組串流）**而非僅限字元（但在早期考題中文翻譯中常寬鬆對照；答題須同時記牢 `Connection-oriented`、`Process-to-process`、`Segment`）。
> - **記憶口訣**：Flow Control 看 **Window（救接收端）**、Congestion Control 看 **Network（救路由器）**；SCTP「**四方交握丟 Cookie 防淹水，多串流拆開防塞車（HoL）**」。

#### 📊 範例

> **題目（全新原創）**：假設某傳輸層標頭僅需計算三個 16-bit 字組 `0xE34F`、`0x2396`、`0x4427` 的網際網路 **16-bit One's Complement Checksum**。請計算最終填入欄位的 Checksum 值，並驗證接收端檢驗結果。
>
> **逐步解題**：
> 1. 累加三個 16-bit 字組：
>    `0xE34F + 0x2396 = 0x106E5`；`0x106E5 + 0x4427 = 0x14B0C`。
> 2. 回捲進位（End-around Carry）：高位進位為 `0x1`，低 16 位為 `0x4B0C` → `0x4B0C + 0x1 = 0x4B0D`。
> 3. 取一補數（逐位反相 `0xFFFF - 0x4B0D`）：`0xFFFF - 0x4B0D =` **`0xB4F2`**。
> 4. **接收端驗證**：`0x4B0D + 0xB4F2 = 0xFFFF` → 取反相得 **`0x0000`**（無誤！）。
>
> **最終答案**：Checksum = **`0xB4F2`**（接收端驗證相加為 `0xFFFF` / 反相為 `0x0000`）。

<a id="q-sec-8"></a>

#### ✏️ 練習題

**Q8-1.** 下列關於網路交換方式與 TCP / UDP 適用情境的配對，何者**最正確**？ `[Medium]`
(A) **Datagram 分封交換**採預先建立固定專用路徑且獨佔頻寬，最符合 **UDP** 的運作模式
(B) **線上銀行轉帳**與 **FTP 檔案下載**因重視低延遲且容許少量遺失，應優先採用 **UDP**
(C) **即時視訊直播（Live Video Streaming）**對延遲極為敏感且可容忍偶爾掉包，一般較適合採用無連線且標頭僅 `8 Bytes` 的 **UDP**
(D) **Circuit Switching（電路交換）**在無資料傳送期間會自動將頻寬動態讓給其他連線共用

**Q8-2.** 關於 **TCP** 與 **SCTP** 的連線控制與防護機制，下列敘述何者**正確**？ `[Hard]`
(A) TCP 的 Flow Control 旨在避免送方流量灌爆中間路由器；當接收端回傳 `win = 0` 時代表網路發生嚴重擁塞
(B) TCP 遭遇 SYN Flooding 時，接收端之所以耗盡資源，是因為在等待第三次交握 `ACK` 期間必須保留半開連線狀態；SCTP 透過 **`INIT → INIT-ACK (含 Cookie) → COOKIE-ECHO → COOKIE-ACK`** 的四方交握延後配置狀態資源來防禦
(C) TCP 透過原生的 Multi-streaming 機制讓單一封包遺失時不會阻礙後方其他訊息遞交，完全避免了 Head-of-Line (HoL) Blocking
(D) TCP 三方交握封包順序依序為 `INIT → SYN/ACK → ACK`，而 SCTP 屬於 L3 網路層協定

**Q8-3.** **計算與簡答題**： `[Hard]`
(a) 已知三個 16-bit 字組為 `0xB21C`、`0x74E5`、`0x1002`，請計算標準網際網路 **16-bit One's Complement Checksum**（請列出進位回捲步驟，切勿誤用二補數！）。
(b) 請說明為何 **IPv4 Header Checksum** 與 **TCP/UDP Checksum** 分屬不同的 OSI 層級且保護範圍不同？並據此解釋 `114 Q4`（"The IP, TCP, and UDP headers all carry a 16-bit field named 'checksum.' Which ISO/OSI layer primarily uses that field?"）為何應判讀為 `(E) None of the above`。

👉 [查看本節練習題答案與詳細解析](#ans-sec-8)

---

<a id="sec-9"></a>

### 9. 應用層協定、Port 總表、串流媒體與 SDN (Application Layer & Ports)

#### 📌 核心概念

> 1. **必背應用層協定 Port Number 與底層傳輸協定總表（`NB-CS-CON-234, 274`、`109 Q22`、`107 Q23, 29`）**：
>    | 協定 | Well-known Port | 傳輸層協定 | 核心用途與高頻考點 |
>    | :--- | :---: | :---: | :--- |
>    | **FTP** | **`21` (控制) / `20` (資料)** | **TCP** *(非 UDP！)* | 檔案傳輸；**Port 21** 連線全程開啟（指令），**Port 20** 僅實際上傳/下載時建立、完畢即關 |
>    | **Telnet** | **`23`** | **TCP** | 明文遠端登入終端機；**陷阱：不能用來傳檔（`105 Q8`、`107 Q23`）** |
>    | **SMTP** | **`25`** *(SMTPS 465 / 587)* | **TCP** | **寄信（發送郵件）與 MTA 伺服器間轉送**；預設**明文無加密**，須搭配 **SSL/TLS（SMTPS）** 加密（`107 Q29`） |
>    | **DNS** | **`53`** | **預設 UDP** *(區域傳輸 AXFR / 大回應改 TCP)* | 樹狀階層式架構（Root → TLD 如 `.com/.edu/.org/.mil` → 次網域），解析 **Domain Name ↔ IP**（**非定位 Hyperlink！`106 Q19`**） |
>    | **DHCP** | **`67` (Server) / `68` (Client)** | **UDP** | 動態分配暫時 IP、Mask、Gateway、DNS；緩解 IPv4 不足、簡化網管 |
>    | **HTTP** | **`80`** | **TCP** | 全球資訊網超文字傳輸（無狀態明文）；**Web-based Mail 用 HTTP！** |
>    | **POP3** | **`110`** | **TCP** | **收信**；預設將郵件下載至本機（佔用本機空間，可刪遠端副本） |
>    | **IMAP** | **`143`** | **TCP** | **收信**；郵件保留在伺服器並支援多裝置資料夾同步 |
>    | **SNMP** | **`161` (查詢) / `162` (Trap 告警)** | **UDP** | 簡易網路管理協定（Manager + Agent，Router/Switch 可當 Agent） |
>    | **HTTPS** | **`443`** | **TCP** | HTTP + **TLS/SSL** 加密安全傳輸 |
>
> 2. **電子郵件協定與 `106 Q9` 必殺陷阱（Web-based Mail）**：
>    - 傳統郵件軟體（Outlook / Thunderbird）：**寄信 = `SMTP (25)`**、**收信 = `POP3 (110)` 或 `IMAP (143)`**；郵件伺服器（MTA）之間轉送一律用 **`SMTP`**。
>    - **Web-based Mail（如瀏覽器開 Gmail / Yahoo Mail）**：**使用者瀏覽器與 Web Mail 伺服器之間無論寄信或收信，使用的都是 `HTTP (80)` / `HTTPS (443)`！**（後端郵件伺服器轉寄到別家伺服器時才用 SMTP。）
>    - 客戶端連 SMTP 伺服器時需要透過 DNS 查的是伺服器的 **IP**（而非 MAC！`107 Q29` 陷阱）。
>
> 3. **Proxy Server（代理伺服器）Cache vs Cookie**：
>    - **Proxy Server（快取代理）**：位於 Client 與 Web Server 之間，透過暫存空間 **`Cache`（快取）** 將熱門網頁資源直接回傳給 Client，**加速存取並降低對外頻寬負載**。
>    - **Cookie**：由 **Web Server 傳給瀏覽器保存**的小型文字資料，用以維持無狀態 HTTP 的使用者登入/購物車狀態（**不是 Proxy Server 的快取功能！**）。
>
> 4. **BBS、串流媒體與 SDN**：
>    - **BBS（Bulletin Board System，電子佈告欄，`111 Q11`）**：設計來促進網路使用者間**訊息與檔案交換（Exchange of messages and files）**的系統（區別於純即時聊天 Chat Room、社群網站 Social Network、WWW）。
>    - **Streaming Media（串流媒體，`106 Q10`）**：**邊下載邊即時播放（無須等待整檔下載完成！）**，支援單播（Unicast）、群播（Multicast）、廣播（Broadcast）。
>    - **SDN（Software-Defined Networking，軟體定義網路）**：**將 Control Plane（控制平面：路由決策、頻寬管理）與 Data Plane（資料平面：硬體高速轉發）解耦分離**——Control Plane 集中至軟體 **SDN Controller** 統籌管理，Data Plane 留在交換器／路由器硬體執行轉發！

#### 📐 關鍵公式 / 定理（Well-known Port 範圍與雙平面架構）

> - **Port Number 位元數與分類**：`16 bits`（`0` – `65,535`）
>   - **Well-known Ports**：`0` – `1,023`（系統與標準服務，如 20/21/23/25/53/67/68/80/110/143/161/162/443）
>   - **Registered Ports**：`1,024` – `49,151`
>   - **Dynamic / Ephemeral Ports**：`49,152` – `65,535`（如 `115 Q18` 範例中 NAT 動態配給的 `40001`、用戶端隨機源埠 `5000`）
>
> **SDN 雙平面分離示意**
> ```text
> [ Control Plane (軟體集中) ]  ── SDN Controller (路由運算、流表策略、頻寬調度)
>               │   (南向介面如 OpenFlow 下發轉發規則)
>               ▼
> [ Data Plane (硬體分散)   ]  ── Switches / Routers (依流表高速轉發封包)
> ```

#### 💡 重要觀念提醒

> **原筆記勘誤提醒（3 條一次清除！）**：
> - **`NB-CS-ERR-132`（🟡 中嚴重度，`CH6 應用層.pdf` p.2）**：原筆記將 Proxy Server 寫為「具備 Cookie 功能，把常用網路資源直接給 Client」。**正解**：暫存常用資源並回傳給 Client 的是 **`Cache`（快取）**，不是 `Cookie`！
> - **`NB-CS-ERR-133`（🟡 中嚴重度，`CH6 應用層.pdf` p.3）**：原筆記把 SMTP (25) 和 POP3 (110) 一起框起來旁註「IMAP 收信」。**正解**：**`SMTP (25)` 是寄信**，只有 **`POP3 (110)` 與 `IMAP (143)` 是收信**！
> - **`NB-CS-ERR-166`（🟢 低嚴重度，`考前看.pdf` p.2, p.8）**：收信協定拼錯 `IMTP` → 正確 **`IMAP (143)`**；快取拼錯 `Lache` → 正確 **`Cache`**。
>
> **記憶口訣**：
> - 寄信 `SMTP 25`（「**送**出 25 號」）；收信 `POP3 110`（「**拉**下來報警 110」）、`IMAP 143`（「我愛你 143 信留雲端」）；FTP「**21 聊指令，20 搬資料**」。
> - **UDP 四小福**：`DNS(53)`、`DHCP(67/68)`、`SNMP(161/162)`（＋即時串流/VoIP；記憶：「**D-D-S** 輕量查詢配 UDP！」）。
> - Web-based Mail 問「Client ↔ Web Server」永遠答 **`HTTP / HTTPS`**！

#### 📊 範例

> **題目（全新原創）**：某工程師在筆電瀏覽器開啟公司內部 **Webmail** 網頁，輸入帳密並寄出一封含附件的電子郵件給外部客戶 `client@partner.com`；過程中筆電先前尚未取得 IP，且公司出口部署了 Proxy Server 加速存取外部常見技術文件。請依發生順序標註下列五個階段各使用哪一個應用層協定與 Port（含 TCP/UDP）：
> 1. 筆電開機自動取得私有 IP；
> 2. 瀏覽器查詢 `webmail.corp.local` 的 IP；
> 3. 筆電瀏覽器將加密的寄信請求提交給 Webmail 伺服器；
> 4. 公司郵件伺服器（MTA）將該信轉送給客戶的郵件伺服器；
> 5. 客戶用手機 App 將信件保留在伺服器端並同步已讀狀態。
>
> **逐步解題**：
> 1. 自動取得 IP → **`DHCP`（UDP 67 Server / 68 Client）**。
> 2. 網域名稱解析 IP → **`DNS`（預設 UDP 53）**。
> 3. 瀏覽器對加密 Webmail 網頁寄信 → **`HTTPS`（TCP 443）**（絕非直接用 SMTP！）。
> 4. MTA 對 MTA 轉送信件 → **`SMTP`（TCP 25；若啟用加密則為 SMTPS / STARTTLS）**。
> 5. 手機端保留雲端並同步狀態 → **`IMAP`（TCP 143；加密版 IMAPS 993）**（POP3 則傾向下載至本機）。
>
> **最終答案**：`1. DHCP (UDP 67/68)` → `2. DNS (UDP 53)` → `3. HTTPS (TCP 443)` → `4. SMTP (TCP 25)` → `5. IMAP (TCP 143)`。

<a id="q-sec-9"></a>

#### ✏️ 練習題

**Q9-1.** 下列關於應用層協定、預設 Well-known Port 與底層傳輸協定的配對表，何者**完全無誤**？ `[Medium]`
(A) `FTP`: Port 21 (控制) / Port 20 (資料)，底層使用 **UDP**
(B) `Telnet`: Port 23 (TCP)，可用於遠端登入並內建加密檔案傳輸命令
(C) `DNS`: Port 53 (預設 **UDP**，大型回應/區域傳輸 TCP)；`DHCP`: Port 67/68 (**UDP**)；`SNMP`: Port 161/162 (**UDP**)
(D) `SMTP`: Port 25 (TCP)，用於從伺服器**收取**信件；`POP3`: Port 110 (TCP)，用於**發送**信件
(E) `IMAP`: Port 143 (UDP)，主要將伺服器信件全部刪除並下載至本機

**Q9-2.** 關於電子郵件協定、Web-based Mail 與 Proxy Server 的敘述，下列何者**正確**？ `[Hard]`
(A) 當使用者以瀏覽器開啟 Web-based Mail 寄信時，使用者電腦與 Web Mail 伺服器之間是透過 `SMTP (Port 25)` 直接通訊
(B) `SMTP` 協定本身原生地內建了端到端訊息內容加密，因此不需搭配 SSL/TLS 即可安全傳送機密信件
(C) 郵件用戶端欲透過 `SMTP` 寄信前，必須先得知初始 SMTP 伺服器的實體 MAC 位址（若伺服器在遠端網段亦同），而非 IP 位址
(D) `Proxy Server` 位於 Client 與 Web Server 之間，利用 **`Cache`（快取）**暫存熱門網頁資源直接回傳給 Client 以節省頻寬，而 **`Cookie`** 則是由 Web Server 傳給瀏覽器保存狀態的機制

**Q9-3.** **判斷題（True / False，須簡述理由）**：請逐項判斷下列三項敘述的真偽並說明理由。 `[Medium]`
(a) 在 **Streaming Media（串流媒體）** 應用中，使用者端必須等待整個影音檔案 100% 下載完成後才能開始播放。
(b) **BBS（Bulletin Board System）** 是一種專為使用者交換訊息與檔案（Exchange of messages and files）而設計的網路應用系統。
(c) 在 **SDN（Software-Defined Networking）** 架構下，系統會將負責高速轉發封包的 **Data Plane** 集中到軟體控制器，並將決定路由的 **Control Plane** 下放給每台路由器硬體各自獨立維護。

👉 [查看本節練習題答案與詳細解析](#ans-sec-9)

---

## 📋 本章重點速記表

| # | 觀念 | 一句話定義 | 核心公式 / 關鍵數值 |
|:--|:-----|:----------|:-------------------|
| 1 | Intranet vs Extranet | 內部員工專用 vs 有條件開放特定第三方（供應商/客戶） | `111 Q8` Extranet |
| 2 | 設備切割域 | L1 不切、L2 切碰撞不切廣播、L3 全切 | Full Mesh：$L = n(n-1)/2$ |
| 3 | OSI 層級與 PDU | 由下而上 `1 Physical → 7 Application`；交付範圍由近到遠 | `Bit / Frame / Packet / Segment / Data` |
| 4 | Baud vs Bit Rate | 符元變更率 vs 每秒位元數 | $\text{Bit Rate} = \text{Baud} \times \log_2 M$ |
| 5 | Ethernet Preamble (`115 Q7`) | 開頭前導訊號僅用於**時鐘同步** | `7B Preamble + 1B SFD`；訊框 `64–1518 B` |
| 6 | CSMA/CD vs CSMA/CA | 有線偵測碰撞 (BEB 上限 16) vs 無線避免碰撞 (**無 CD！**) | BEB：$R \in [0, 2^{\min(n,10)}-1]$ |
| 7 | CRC / ARQ | Modulo-2 餘數偵錯；GBN 全重傳含錯框、SR 僅重傳錯框 | $G(x)$ 最高次 $r$ → 補 $r$ 個 `0` |
| 8 | CIDR 子網與可用主機 | 網路位址 `IP & Mask`；扣除全 0/全 1 主機位元 | 可用 $= 2^{32-n}-2$（`/26 → 62`） |
| 9 | NAT 雙向改寫 (`115 Q18`) | **去改源、回改目，外服永不動** | LAN 私有 ↔ WAN 公開 `IP:Port` |
| 10 | IPv6 核心 (`114 Q6, Q14`) | 128-bit、無 Broadcast、淘汰 ARP (改 NDP) 與 NAT | `::` 僅一次；Nibble $P + 4\lceil\frac{\lceil\log_2 K\rceil}{4}\rceil$ |
| 11 | ARP / ICMP / CLI | IPv4 查 MAC 用廣播；ICMP 回報控制訊息 | `Type 3/5/17`；`ping/tracert/netstat/nslookup` |
| 12 | TCP / UDP / SCTP | TCP 可靠流控擁塞；UDP 低延遲 (`115 Q20`)；SCTP 防 Flooding+HoL | `SYN→SYN+ACK→ACK`；SCTP 4-way |
| 13 | 16-bit Checksum (`114 Q4`) | IPv4 僅護 L3 標頭 (IPv6 刪)；TCP/UDP 護虛擬標頭+L4+資料 | 進位回捲相加後取 `1's complement` |
| 14 | 應用層 Ports & Webmail | FTP `21/20`, SMTP `25`, DNS `53`, DHCP `67/68`, POP3 `110`, IMAP `143` | Web-based Mail：`HTTP(80)/HTTPS(443)` |

---

## 🃏 考前速查卡片

| 正面 (問題) | 背面 (答案) |
|:-----------|:-----------|
| **115 Q7**：Ethernet Frame 最前方的 7B Preamble + 1B SFD 功用為何？ | 讓接收端網卡**時鐘同步（Clock Synchronization）**並標記訊框開始（不含 MAC、不計入 64 B） |
| **115 Q18**：內網 `192.168.1.10:5000` 連外網 `198.51.100.20:443`，NAT 映射 `203.0.113.8:40001`，出網封包長怎樣？ | `Source = 203.0.113.8:40001`、`Destination = 198.51.100.20:443`（回程改 Dest 回內網） |
| 哪種技術「不能」解決機構 IPv4 不足？ | **VPN**（只做加密通道，不省 IP；NAT / IPv6 / DHCP 才能緩解） |
| IPv6 取消了哪種傳輸型態，因此淘汰了哪個 IPv4 協定？ | 取消 **Broadcast** → 淘汰 **ARP**（改用基於 ICMPv6 的 **NDP**）；位址充足故原生不需 **NAT** |
| **114 Q14**：`/48` 切 `400` 個 Nibble-aligned 子網，前綴為何？ | $\lceil \log_2 400 \rceil = 9 \rightarrow$ 對齊 4 倍數借 `12` bits $\rightarrow$ **`/60`**（4,096 子網） |
| **112 Q12**：IEEE 802.11 CSMA/CA 絕對沒有哪項機制？ | **CD（Collision Detection）**（有 IFS、Random Backoff、RTS/CTS、NAV） |
| 哪個層級負責 Node-to-Node / Host-to-Host / Process-to-Process？ | L2 Data Link = **Node-to-Node**；L3 Network = **Host-to-Host**；L4 Transport = **Process-to-Process** |
| IPX 與 SPX 分屬 OSI 哪一層？ | **IPX = L3 (Network)**、**SPX = L4 (Transport)** |
| Ethernet Frame 標頭放 IP 還是 MAC？Source MAC 可否廣播？ | 放 **MAC**（IP 包在 Data 內）；Source MAC **必須為 Unicast** |
| **114 Q4**：IP/TCP/UDP 都有 16-bit Checksum，主要歸屬哪單一層？ | **(E) None of the above**（IPv4 在 L3、TCP/UDP 在 L4 各自獨立使用） |
| SCTP 靠哪兩個設計打贏 TCP？ | **四方交握（Cookie 防 SYN Flooding）** + **Multi-streaming（解決 HoL Blocking）** |
| 用瀏覽器開 Gmail 寄信，Client 到 Webmail 用 SMTP 還是 HTTP？ | **`HTTP (80)` / `HTTPS (443)`**（MTA 伺服器間才用 SMTP 25） |
| Proxy Server 暫存熱門資源靠 Cookie 還是 Cache？ | **`Cache`（快取）**；Cookie 是 Web Server 給瀏覽器存狀態用的 |
| SDN 把哪個 Plane 集中到軟體控制器？ | **Control Plane（控制平面）**集中軟體控管；**Data Plane** 留硬體轉發 |

---

## ⚠️ 本章常見考試陷阱（含原筆記勘誤）

1. **🔥 `115 Q7` 實考失誤（Preamble ≠ 目的 MAC）**：誤以為 Preamble 帶目的地 MAC 供加速轉發 → 正解為**接收端時鐘同步**。
2. **🔥 `115 Q18` 實考失誤 & `NB-CS-ERR-093`（NAT 內外網標示顛倒）**：實考忘記把出網 `Source` 改成公網 `IP:Port`；原筆記示意圖又把 `168.33.25.5` 標成「內部」、`192.168.99.25` 標成「外部」 → 嚴記 **`192.168/10/172.16-31` 才是內網私有 IP**，「**去改源，回改目，外服不動**」。同條勘誤另提醒 **ARP Request** 的 L2 **Dest MAC = `FF:FF:FF:FF:FF:FF`**、**Src MAC = 自身網卡 MAC**（原筆記標反）。
3. **`NB-CS-ERR-019`（Star 範例誤寫接收端）**：`A → B` 範例步驟誤寫 `C 接收` → 應為 **`B 接收`**，其餘捨棄。
4. **`NB-CS-ERR-020`（🔴 高，IPX/SPX 對調與多處誤標）**：原筆記將 IPX 寫在 L4、SPX 寫在 L3、實體層寫「類位」、HTTP 錯誤控制放錯層、無線 802.11 僅放 L2、L1–3/L4–7 標「內網/外網」 → 正解：**IPX=L3、SPX=L4**；數位↔類比；錯誤/流控屬 L4；802.11 涵蓋 L1+L2；L1–3 為網路支援層、L4–7 為使用者端對端層。
5. **`NB-CS-ERR-021`（OSI 編號倒置）**：原表由上而下編 `1–7` 且拼錯 `Psysical` → **由下而上 `1 Physical → 7 Application`**（`105 Q8` 專門調換層號考！）。
6. **`NB-CS-ERR-040`（光纖標準過時）**：光纖寫 `IEEE 802.8` → 802.8 FOTAG 已於 2002 年解散，現代光纖乙太網為 **`IEEE 802.3`** 系列。
7. **`NB-CS-ERR-041`（藍牙速率與展頻拼字）**：BLE 4.0/5.0 誤寫 `1.5/3.0 MB/s` → 正確最大實體速率為 **`1 Mbps` / `2 Mbps`**；`Spread Spectrum`、`Frequency Hopping`。
8. **`NB-CS-ERR-059`（Multiplexing 拼錯）**：多工是 **`Multiplexing`**（非 OS 的 `Multitasking`）；`Collision Detection`。
9. **`NB-CS-ERR-060`（Go-Back-N 漏重傳錯框）**：`frame 2` 出錯卻只標 `3, 4 重傳` → **必須連出錯的 `frame 2` 一起重傳（`2, 3, 4`）**！
10. **`NB-CS-ERR-061`（🔴 高，Ethernet Frame 誤寫 IP）**：標頭誤標「目的 IP / 來源 IP」 → L2 標頭放的是 **`Dest MAC` / `Src MAC`**，IP 包在 Data 欄位內。
11. **`NB-CS-ERR-062`（Source MAC 與 CAM 全名）**：**來源 MAC 必須 Unicast**（非「來源 IP」）；CAM = **Content Addressable Memory**。
12. **`NB-CS-ERR-090`（🔴 高，二進位轉換嚴重筆誤）**：原筆記將 `24` 寫 `00011111`、`128` 寫 `01000000`、`192` 寫 `01100000` → 正確為 **`24 = 00011000`、`128 = 10000000`、`192 = 11000000`**，`192.168.2.128/26` 網段為 **`192.168.2.128`**（非 `.2.192`）。
13. **`NB-CS-ERR-091`（ESP 名稱）**：ESP = **`Encapsulating` Security Payload**（非 `Encrypted`）。
14. **`NB-CS-ERR-092`（🔴 高，IPv6 化簡兩錯）**：`2002:0DB8:0000:0000:00C6:0000:49AB:0009` 誤寫 `2002:D88::C6:49AB:9` → 正確 **`2002:db8::c6:0:49ab:9`**（`DB8` 非 `D88`，且用過一次 `::` 後單獨的 `:0:` 不可刪除）。
15. **`NB-CS-ERR-105` & `NB-CS-ERR-106`（TCP/SCTP 拼寫與交握）**：`TCP`（非 TLP）：`SYN → SYN+ACK → ACK`；`SCTP`（非 SLTP）：`INIT → INIT-ACK (含 Cookie) → COOKIE-ECHO → COOKIE-ACK`。
16. **`NB-CS-ERR-132`（Proxy 用 Cookie？）**：將資源暫存回傳給 Client 的是 **`Cache`（快取）**，非 `Cookie`。
17. **`NB-CS-ERR-133` & `NB-CS-ERR-166`（SMTP/IMAP 混淆與拼字）**：**SMTP (25) 是寄信**，`POP3 (110)` 與 **`IMAP (143)`**（非 `IMTP`）才是收信；快取拼為 **`Cache`**（非 `Lache`）。
18. **`NB-CS-ERR-150`（平行介面拼字）**：`SCSI`（非 `SLSI`）。
19. **經典歷屆高頻陷阱**：`105 Q8 / 107 Q23` Telnet **不能傳檔**；`106 Q9` Web-based Mail 用 **HTTP**；`106 Q19` IPv6 為 **128 bits**（非 64）、DNS **非定位 Hyperlink**；`107 Q23` FTP 用 **TCP**（非 UDP）；`112 Q12` 802.11 **無 CD**；`112 Q18` **VPN** 不能解決 IP 不足；`114 Q5` `/26` 可用主機 **62**（不是 64）；`114 Q4` Checksum 跨 L3/L4 → **(E) None of the above**。

---

## 🔑 本章練習題答案與詳細解析 (Answer Key)

<a id="ans-sec-1"></a>

### 1. 網路規模、架構、拓樸與設備分層 — 解答

↩️ [返回本節練習題](#q-sec-1) ｜ 🗺️ [返回知識架構圖](#tree-diagram)

- **Q1-1：`(B)`** `[Medium]`
  - **正解解析**：開放給特定第三方（簽約供應商）存取受限資訊的網路為 **Extranet**（`111 Q8`）。兩台 Switch 直接互連且下接 6 台 PC，共有 **7 條獨立鏈路**（`S1–S2` 1 條 + `Switch–PC` 6 條），因 Switch 每埠獨立切割 Collision Domain → **7 個 Collision Domain**；又未經 Router 或 VLAN 隔離 → **1 個 Broadcast Domain**。
  - **誘答選項分析**：
    - `(A)` 錯在「Intranet」（僅內部員工）且 Switch 接上 Hub 不會把**兩台 Switch 所有埠**合併成 1 個碰撞域（只有 Hub 本身所在的單一埠區段共享碰撞域）。
    - `(C)` 錯在「Internet」（公開）且 Router 預設**阻擋** ARP 廣播不跨網段轉送。
    - `(D)` 換成 Hub 反而會**擴大** Collision Domain、增加碰撞。

- **Q1-2：`(a) False`、`(b) False`、`(c) False`** `[Hard]`
  - **正解解析**：
    - **(a) False**：10BASE-T 以 Hub 接線時，線材幾何位置為 **Physical Star**，但 Hub 會把收到的訊號廣播至所有埠且共享同一碰撞域，故 **Logical Topology 為 Bus**！
    - **(b) False**：在 Brookshear 經典分層（`108 Q21`），**Tier-1 ISP** 為全球骨幹、**Tier-2 ISP** 為區域性 ISP、直接提供個人終端用戶接入的是 **Tier-3 / Access ISP**。
    - **(c) False**：**Bridge** 屬於 L2 檢查 MAC；但 **Gateway** 用於連結異質協定網路／不同 WAN（`111 Q9`），須運作於 **L3（路由）甚至高達 L7（協定轉譯）**，不可能只看 L2 MAC。

---

<a id="ans-sec-2"></a>

### 2. OSI 7 層 vs TCP/IP 5 層參考模型 — 解答

↩️ [返回本節練習題](#q-sec-2) ｜ 🗺️ [返回知識架構圖](#tree-diagram)

- **Q2-1：`(C)`** `[Medium]`
  - **正解解析**：Data Link Layer 為 OSI 第 2 層，負責 **Node-to-Node（相鄰節點間）**的 Frame 遞送，以 48-bit MAC 位址識別相鄰送收介面（`109 Q24`、`112 Q6`）。
  - **誘答選項分析**：
    - `(A)` TCP/IP 第 3 層是 Network（Transport 為**第 4 層**），且 Transport PDU 為 Segment/Datagram（非 Packet）。
    - `(B)` Network Layer（IP）是 **Best-effort 不可靠**遞送，丟包不重傳（`112 Q6`）。
    - `(D)` Physical Layer 是 **OSI 第 1 層**（非第 7 層），負責 Bit Stream 傳輸，區分行程是 L4 Transport 的 Port。

- **Q2-2：`(B)`（①③⑤）** `[Hard]`
  - **正解解析**：① IPX = L3、SPX = L4（修正 `NB-CS-ERR-020`）；③ L1–L3 為網路支援層、L4–L7 為使用者端對端層（修正 `ERR-020`）；⑤ UTF-8 字元編碼與 TLS/SSL 加解密歸 L6 Presentation。
  - **誘答選項分析**：
    - ② **錯誤**：IEEE 802.11 **同時規範 L1（PHY）與 L2（MAC）**，許多考生以為「無線 = 第二層」而誤選。
    - ④ **錯誤**：HTTP 屬於 **L7 Application**，流量/錯誤控制是由底層 L4（TCP/SCTP）實作。

- **Q2-3：參考解答** `[Medium]`
  - **封裝流程與識別元**：
    1. `Application`：產生 HTTP 請求資料（Data）。
    2. `Transport`：加上 **Port Number**（Src Ephemeral Port / Dst 80 或 443）、序號/檢驗碼等 → Segment/Datagram。
    3. `Network`：加上 **來源與目的 IP 位址**（TTL、Protocol） → Packet。
    4. `Data Link`：加上 **來源與目的 MAC 位址**、EtherType（L2 Header）與 FCS 檢驗碼（Trailer） → Frame。
    5. `Physical`：將 Frame 轉成電/光/無線 **Bit Stream** 送出。
  - **UDP 版總長度計算**：`500 (Data) + 8 (UDP Header) + 20 (IPv4 Header) + 14 (Ethernet Header) + 4 (FCS) =` **`546 Bytes`**（不含 Preamble/SFD 8 B）。*(若誤用 TCP 20 B 則得 `558 B`。）*

---

<a id="ans-sec-3"></a>

### 3. 實體層、傳輸媒體與無線演進 — 解答

↩️ [返回本節練習題](#q-sec-3) ｜ 🗺️ [返回知識架構圖](#tree-diagram)

- **Q3-1：`(B)`** `[Medium]`
  - **正解解析**：$M = 8 \Rightarrow k = \log_2 8 = 3\text{ bits/baud}$，$\text{Bit Rate} = 2,400 \times 3 =$ **`7,200 bps`**。單模光纖用雷射光源、散射小、長距佳，現代光纖乙太網標準屬 **`IEEE 802.3`**（`NB-CS-ERR-040`）。
  - **誘答選項分析**：
    - `(A)` 錯把 `Baud Rate` 等於 `Bit Rate`（僅 $M=2$ 才成立），且 `802.8` 已於 2002 解散。
    - `(C)` 把單模與多模特性對調（多模用 LED、散射大、成本低）。
    - `(D)` 誤算成 $2400 \times 8 = 19,200$；`RJ-11` 是電話線（非 4 對網路線 `RJ-45`）、`SCSI`（非 `SLSI`，`ERR-150`）是**平行傳輸**。

- **Q3-2：`(D)`** `[Medium]`
  - **正解解析**：依 `NB-CS-ERR-041`，**BLE 5.0 的最大實體層速率為 `2 Mbps`**（BLE 4.0 為 `1 Mbps`），`3.0 MB/s = 24 Mbps` 實為早期 Classic BT 3.0+HS 的速率，而非 BLE 5.0！（`5G` 搭配 Edge Computing 降延遲的後半句正確，故意用半對半錯誘答。）
  - **誘答選項分析**：`(A)`、`(B)`、`(C)` 對 DSSS、FHSS、被動式 RFID 的定義皆正確無誤。

---

<a id="ans-sec-4"></a>

### 4. 資料鏈結層：Ethernet Frame、CSMA/CD 與 802.11 CSMA/CA — 解答

↩️ [返回本節練習題](#q-sec-4) ｜ 🗺️ [返回知識架構圖](#tree-diagram)

- **Q4-1：`(C)`** `[Medium]`
  - **正解解析**：Ethernet II 固定開銷為 `6 (Dst MAC) + 6 (Src MAC) + 2 (Type) + 4 (FCS) = 18 Bytes`。因最小訊框為 `64 Bytes`，故 Data 欄最少需 `64 - 18 = 46 Bytes`；當 IP 封包僅 `28 B` 時，必須補零（Padding）`18 B` 至 `46 B`，總長 `64 B`。
  - **誘答選項分析**：
    - `(A)` **這正是 `115 Q7` 的錯誤選項！** Preamble（7B）與 SFD（1B）**只做接收端時鐘同步**與訊框起始標示，不含任何 MAC。
    - `(B)` **這正是 `NB-CS-ERR-061` 勘誤陷阱！** Ethernet 標頭放的是 **MAC 位址**，不是 IP。
    - `(D)` **違反 `NB-CS-ERR-062`**：**Source MAC 必須是 Unicast**，廣播位址 `FF:FF:FF:FF:FF:FF` 只能放在 Destination MAC。

- **Q4-2：`(C)`** `[Hard]`
  - **正解解析**：**IEEE 802.11 CSMA/CA 絕對沒有 CD（Collision Detection）機制！**（`112 Q12` 核心考點）無線介面無法同時高功率發射又精準聽取微弱碰撞訊號，且無 Jam Signal 流程。
  - **誘答選項分析**：
    - `(A)` 正確說明 RTS/CTS + NAV 如何解決 Hidden Terminal Problem。
    - `(B)` 正確說明多級 IFS（SIFS < DIFS）賦予控制訊框高優先權。
    - `(D)` 正確反映 BEB 上限指數封頂於 $k = \min(12, 10) = 10 \Rightarrow 1,023$ Slot Times 及 16 次捨棄規則。

- **Q4-3：計算與簡答解答** `[Hard]`
  - **(a) CRC 計算**：
    - $G(x) = x^4 + x^2 + 1 = 1x^4 + 0x^3 + 1x^2 + 0x^1 + 1x^0 \Rightarrow$ **除數 = `10101`**（5 bits；切勿漏補 $x^3, x^1$ 的 `0`！）。
    - 最高次 $r = 4 \Rightarrow$ 資料 `1101101`（7 bits）後補 4 個 `0`，總長 **`11 bits`**（`11011010000`）。
    - Modulo-2 長除法逐步 XOR：
      `11011010000 ⊕ 10101 = 01110010000` → `⊕ 10101 = 00100110000` → `⊕ 10101 = 00001100000` → `⊕ 10101 = 00000110100` → `⊕ 10101 = 00000011110` → `⊕ 10101 = 00000001011`。
    - **CRC 餘數 = `1011`**；**最終傳送位元串 = `11011011011`**（驗證：除以 `10101` 餘數為 `0000`）。
  - **(b) ARQ 重傳比較（修正 `NB-CS-ERR-060`）**：
    - **Go-Back-N**：必須重傳 Frame **`2, 3, 4, 5`**（**絕不可漏掉出錯的 Frame `2`！**）。
    - **Selective Repeat**：只需重傳 Frame **`2`**。

---

<a id="ans-sec-5"></a>

### 5. IPv4、Classful/CIDR 子網路切割與網路位址運算 — 解答

↩️ [返回本節練習題](#q-sec-5) ｜ 🗺️ [返回知識架構圖](#tree-diagram)

- **Q5-1：`(A)`** `[Medium]`
  - **正解解析**：每 8 bit 拆開：`11000110` = `128+64+4+2` = **`198`**（前導 `110` → Class C）；`00110011` = `32+16+2+1` = **`51`**；`01100100` = `64+32+4` = **`100`**；`10000010` = `128+2` = **`130`** → **`198.51.100.130`**。`/27` 遮罩尾段 `11100000 = 224`，區塊大小 $256-224=32$，故 `130` 落在 `128–159` 網段：Net = **`198.51.100.128`**、Bcast = **`198.51.100.159`**、可用主機 = $2^5 - 2 =$ **`30`**（`129–158`）。
  - **誘答選項分析**：
    - `(B)` 把最後一段 `10000010`（130）誤看成 `01000010`（66）——正是 `NB-CS-ERR-090` 類型的高頻二進位錯位陷阱！
    - `(C)` `198` 前導 `110` 屬 Class C 非 Class B；廣播是 `.159` 非 `.160`；可用主機未減 2。
    - `(D)` `.127` 是前一網段（`96–127`）的廣播位址，與 `.130` **不同**子網。

- **Q5-2：`(B)`** `[Hard]`
  - **正解解析**：
    - **傳統 $2^s - 2 \ge 7$**：借 `3` bit 僅得 $2^3 - 2 = 6 < 7$（不夠！），故必須借 **`4` bits**（$2^4 - 2 = 14 \ge 7$）→ `/28`，遮罩 `255.255.255.240`，區塊大小 `16`。跳過全 0 子網 `.0`，**第一個可用子網路位址為 `203.0.113.16`**（廣播 `.31`，可用主機 `.17–.30` 共 14 台）。
    - **現代 CIDR $2^s \ge 7$**：借 **`3` bits** 即可（$2^3 = 8 \ge 7$）→ `/27`（`255.255.255.224`），每子網剩 5 host bits → 可用主機 $2^5 - 2 =$ **`30` 台**。
  - **誘答選項分析**：
    - `(A)` 誤把傳統規則忘記減 2，直接借 3 bit。
    - `(C)` 第一個可用子網路忘了跳過全 0 子網 `.0`，且把現代 CIDR 寫成 4 bit。
    - `(D)` 借 5 bit（`/29`）過度切割，浪費主機空間。

- **Q5-3：`(A)`** `[Hard]`
  - **正解解析**：非連續遮罩後兩段 `44.224` 二進位為 **`00101100.11100000`**，不可套用 CIDR 區塊速算！逐一做位元 AND：
    - `(A)` `46.100` (`00101110.01100100`) & Mask = `00101100.01100000` → **`130.40.44.96`**（第 3 段 bit 5 為 `1`！）
    - `(B)` `14.120` (`00001110.01111000`) & Mask = `00001100.01100000` → `130.40.12.96`
    - `(C)` `76.105` (`01001100.01101001`) & Mask = `00001100.01100000` → `130.40.12.96`
    - `(D)` `140.127` (`10001100.01111111`) & Mask = `00001100.01100000` → `130.40.12.96`
    - `(E)` `12.97` (`00001100.01100001`) & Mask = `00001100.01100000` → `130.40.12.96`
    唯獨 **`(A)`** 為 `130.40.44.96`，其餘皆屬 `130.40.12.96`。
  - **誘答選項分析**：若偷懶把 `12, 14, 46, 76, 140` 用十進位距離估算，容易誤以為 `140` 或 `76` 最遠而選錯；實際上遮罩 `44` 根本沒把 bit 6 (`64`) 與 bit 7 (`128`) 納入網路位元！

---

<a id="ans-sec-6"></a>

### 6. NAT 轉換專節與 IPv6 核心技術 — 解答

↩️ [返回本節練習題](#q-sec-6) ｜ 🗺️ [返回知識架構圖](#tree-diagram)

- **Q6-1：`(C)`** `[Hard]`
  - **正解解析**：題目問的是**「回程：NAT 轉譯後 → 企業內網電腦」**！依口訣「**去改源，回改目，外服不動**」：外部 API 伺服器 `198.51.100.88:8443` 是 Source（全程不變）；NAT 查表把 Destination `203.0.113.50:49005` 改寫回私有 `172.16.8.15:60123` → **`source = 198.51.100.88:8443, destination = 172.16.8.15:60123`**。
  - **誘答選項分析**：
    - `(A)` 把去程改完後的 NAT 來源與回程內網目的拼在一起（忽略外部 API 才是回程來源）。
    - `(B)` 是**尚未進 NAT** 的 WAN 回程段（Server → NAT），題目問的是**轉譯完畢送回內網後**。
    - `(D)` 是電腦最初發出的 LAN 去程段（Host → NAT）。
    - `(E)` 把兩邊的 Port 亂拼湊錯置。

- **Q6-2：`(C)`** `[Medium]`
  - **正解解析**：`2001:0db8:0000:0000:0a00:0000:0000:0001` 去前導零為 `2001:db8:0:0:a00:0:0:1`。有**兩段等長（各 2 組）**的連續全零區間，依 RFC 5952 規則壓縮**最左側**那段且 `::` **只能使用一次** → **`2001:db8::a00:0:0:1`**（經 Python `ipaddress` 驗證）。IPv6 無 Broadcast、改用 NDP 取代 ARP、原生不需依靠 NAT（`114 Q6`）。
  - **誘答選項分析**：
    - `(A)` 使用兩次 `::` 為**致命語法錯誤**（無法推算兩側各補幾組 0！）；且 IPv6 保留 Unicast 與 Multicast，僅無 Broadcast。
    - `(B)` 壓縮了右側而非最左側等長段（違反 RFC 5952），且 IPv6 **移除了** IP Header Checksum。
    - `(D)` 把 `0a00` 誤刪尾端零變成 `a`（只能去**前導**零，去尾零會改變數值 `0x0a00 ≠ 0x000a`！），且 `VPN` 無法解決 IP 不足（`112 Q18`）。

- **Q6-3：`(C)`** `[Hard]`
  - **正解解析**：$K = 5,000$ 子網路 → $2^{12} = 4,096 < 5,000 \le 8,192 = 2^{13} \Rightarrow s = 13$ bits → 原始最小前綴為 `/48 + 13 = /61`。要求 **Nibble-aligned（4 的倍數）**，向上取整得借 `16` bits → **`/64`**（共 $2^{16} = 65,536$ 個子網路，且恰好對齊標準 SLAAC 子網界線！）。提供加密與驗證的延伸表頭正式全名為 **`Encapsulating Security Payload (ESP)`**（修正 `NB-CS-ERR-091`）。
  - **誘答選項分析**：
    - `(A)` `/60` 僅提供 $2^{12} = 4,096 < 5,000$ 不夠用，且 `Encrypted` 為 `ERR-091` 錯字。
    - `(B)` `/61` 雖夠 5,000 個子網，但 **61 不是 4 的倍數**，違反 Nibble 邊界要求！
    - `(D)` `AH` 僅提供驗證與完整性，**不提供加密**。
    - `(E)` `/56` 僅 `256` 個子網；`Hop-by-Hop` 與加密無關。

---

<a id="ans-sec-7"></a>

### 7. 網路層協定與常用排錯指令 — 解答

↩️ [返回本節練習題](#q-sec-7) ｜ 🗺️ [返回知識架構圖](#tree-diagram)

- **Q7-1：`(B)`** `[Medium]`
  - **正解解析**：ARP 為無狀態信任協定，攻擊者偽造 ARP Reply 覆寫 ARP Table 即為 ARP Spoofing，可導流封包發動 MITM 中間人攻擊。
  - **誘答選項分析**：
    - `(A)` **這正是 `NB-CS-ERR-093` 顛倒錯誤！** ARP Request 的 **`Dest MAC` 才是 `FF:FF:FF:FF:FF:FF`**，Source MAC 是發問端自己（`ERR-062`）。
    - `(C)` IPv6 改採基於 ICMPv6 Multicast 的 **NDP**，而非回退使用已淘汰的 RARP。
    - `(D)` L2 廣播**無法穿越路由器**；跨網段主機只對 **Default Gateway** 發 ARP。

- **Q7-2：`(C)`** `[Medium]`
  - **正解解析**：`ICMP Type 3` = Destination Unreachable、`Type 5` = Redirect、`Type 17` = Address Mask Request；定位斷點路由器須使用 `traceroute` / `tracert`。
  - **誘答選項分析**：
    - `(A)` `netstat` 看本機 TCP/UDP 連線狀態與 Port，網域名稱解析要用 `nslookup`。
    - `(B)` `Type 5` 是 Redirect，不是 Destination Unreachable（`Type 3`）。
    - `(D)` 防火牆封鎖 ICMPv4 是防 **Smurf / DDoS** 攻擊，與 SQLi / XSS（L7 Web 應用層攻擊）無關。

---

<a id="ans-sec-8"></a>

### 8. 傳輸層：TCP、UDP、SCTP 與 Checksum — 解答

↩️ [返回本節練習題](#q-sec-8) ｜ 🗺️ [返回知識架構圖](#tree-diagram)

- **Q8-1：`(C)`** `[Medium]`
  - **正解解析**：即時直播講求低延遲且容許少量掉包，無連線交握與重傳開銷、標頭僅 `8 B` 的 **UDP** 最適合（`115 Q20` 正解觀念）。
  - **誘答選項分析**：
    - `(A)` 描述的是 **Circuit Switching**（電路交換）的固定專用路徑，Datagram 分封交換路徑不固定、不獨佔頻寬。
    - `(B)` 銀行轉帳與 FTP 要求 **100% 完整可靠**，必須使用 **TCP**（`107 Q23`）。
    - `(D)` Circuit Switching 會**獨佔頻寬**即使靜音閒置也不讓出；動態共用是 Packet Switching。

- **Q8-2：`(B)`** `[Hard]`
  - **正解解析**：TCP 在等待最後一次 `ACK` 時須保留連線狀態資源而易遭 SYN Flooding；SCTP 改以四方交握（`INIT → INIT-ACK + Cookie → COOKIE-ECHO → COOKIE-ACK`）先發送加密 Cookie 並釋放狀態，等驗證成功才建立連線（修正 `NB-CS-ERR-106`）。
  - **誘答選項分析**：
    - `(A)` 把 Flow Control 與 Congestion Control 顛倒！`win = 0` 是**接收端緩衝區滿**（Flow Control），保護網路路由器是 Congestion Control。
    - `(C)` 支援 Multi-streaming 解決 HoL Blocking 的是 **SCTP**，**TCP 是單一 Byte Stream** 故仍有 HoL 問題。
    - `(D)` TCP 順序是 `SYN → SYN+ACK → ACK`（`INIT` 屬 SCTP，修正 `ERR-105`），且 SCTP 屬 **L4 傳輸層**（非 L3）。

- **Q8-3：計算與簡答解答** `[Hard]`
  - **(a) 16-bit One's Complement Checksum**：
    1. `0xB21C + 0x74E5 = 0x12701`
    2. `0x12701 + 0x1002 = 0x13703`
    3. 進位回捲（高位 `0x1` 加回低 16 位）：`0x3703 + 0x1 = 0x3704`
    4. 取**一補數**（`0xFFFF - 0x3704`）：**`0xC8FB`** *(陷阱：若誤用二補數 `-x` 會算錯成 `0xC8FC`！)*
    5. 驗證：`0x3704 + 0xC8FB = 0xFFFF`（反相 `0x0000`）。
  - **(b) `114 Q4` Checksum 層級判讀**：
    - **IPv4 Header Checksum（L3 Network）**：僅涵蓋 IPv4 標頭（20–60 B），且每經過一跳路由器因 TTL 遞減須重算；IPv6 已直接移除此欄。
    - **TCP / UDP Checksum（L4 Transport）**：涵蓋 `12 B Pseudo-header + L4 Header + Payload`，提供端到端完整性檢驗（TCP 強制；UDP 在 IPv4 可選、IPv6 強制）。
    - 因此 `114 Q4` 問「**哪一個** OSI 層主要使用該欄位？」時，因 **Network (L3) 與 Transport (L4) 各自獨立使用該欄位**，沒有單一層能獨佔回答，故嚴謹正解為 **`(E) None of the above`**。

---

<a id="ans-sec-9"></a>

### 9. 應用層協定、Port 總表、串流媒體與 SDN — 解答

↩️ [返回本節練習題](#q-sec-9) ｜ 🗺️ [返回知識架構圖](#tree-diagram)

- **Q9-1：`(C)`** `[Medium]`
  - **正解解析**：DNS `53`（預設 UDP，大型回應/區域傳輸 TCP）、DHCP `67/68`（UDP）、SNMP `161/162`（UDP）完全正確。
  - **誘答選項分析**：
    - `(A)` FTP 雙埠 `21/20` 正確，但底層使用 **TCP**（絕非 UDP，`107 Q23`）。
    - `(B)` Telnet 為明文無加密，且**不能用於檔案傳輸**（`105 Q8`、`107 Q23` 雙雙考過）。
    - `(D)` 把寄收對調！**SMTP (25) 寄信、POP3 (110) 收信**（修正 `NB-CS-ERR-133`）。
    - `(E)` IMAP (143) 使用 **TCP** 且預設**保留信件於伺服器**同步多端；會下載至本機的是 POP3。

- **Q9-2：`(D)`** `[Hard]`
  - **正解解析**：Proxy Server 透過 **`Cache`（快取）**暫存熱門資源直接回傳給 Client 加速存取；`Cookie` 則是 Web Server 交給瀏覽器維持狀態的機制（修正 `NB-CS-ERR-132`）。
  - **誘答選項分析**：
    - `(A)` **經典 `106 Q9` 陷阱！** 使用瀏覽器開 Web-based Mail，Client ↔ Webmail 伺服器使用的是 **`HTTP (80)` / `HTTPS (443)`**，非 SMTP。
    - `(B)` SMTP 預設明文無加密（`107 Q29`），須透過 SSL/TLS（SMTPS / STARTTLS）才能加密。
    - `(C)` Client 寄信須知伺服器的 **IP 位址**（透過 DNS），絕不直接知道遠端 SMTP 伺服器的 MAC 位址（`107 Q29`）。

- **Q9-3：`(a) False`、`(b) True`、`(c) False`** `[Medium]`
  - **正解解析**：
    - **(a) False**：**Streaming Media** 的核心優勢就是**邊下載邊即時播放**，無需等整檔下載完成（`106 Q10`）。
    - **(b) True**：**BBS（電子佈告欄）** 正是設計來促進網路上**訊息與檔案交換**的應用系統（`111 Q11`）。
    - **(c) False**：**角色完全寫反！** SDN 是將 **`Control Plane`（控制平面：路由、頻寬管理）集中至軟體控制器**，而將高速轉發封包的 **`Data Plane`（資料平面）留在硬體交換器/路由器**。

---

## 📊 本章練習題統計

| 節次 | 主題 | Easy | Medium | Hard | 小計 |
|:---:|:-----|:----:|:------:|:----:|:----:|
| §1 | 網路規模、架構、拓樸與設備分層 | 0 | 1 | 1 | 2 |
| §2 | OSI 7 層 vs TCP/IP 5 層參考模型 | 0 | 2 | 1 | 3 |
| §3 | 實體層、傳輸媒體與無線演進 | 0 | 2 | 0 | 2 |
| §4 | 資料鏈結層：Ethernet、CSMA/CD 與 CSMA/CA | 0 | 1 | 2 | 3 |
| §5 | IPv4、Classful/CIDR 子網路切割與運算 | 0 | 1 | 2 | 3 |
| §6 | NAT 轉換專節與 IPv6 核心技術 | 0 | 1 | 2 | 3 |
| §7 | 網路層協定與常用排錯指令 | 0 | 2 | 0 | 2 |
| §8 | 傳輸層：TCP、UDP、SCTP 與 Checksum | 0 | 1 | 2 | 3 |
| §9 | 應用層協定、Port 總表、串流媒體與 SDN | 0 | 2 | 1 | 3 |
| **合計** | **全章 9 節完整覆蓋（含 19 條勘誤與 115 兩大失分急救卡）** | **0** | **13** | **11** | **24** |
