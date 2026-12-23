# 計算機概論 (Computer Science) 116 備戰學習狀態追蹤 (Memory Decay Edition)

> **目標**：116 台聯大 A4 清大資工（權重 $\times 2$，115 實考 `80` → 116 目標 `90–95`）
> **初始化依據**：歸檔 2026-06 舊表，整合 **115 實考逐題錯題** 與 **短期半衰期記憶衰減模型（計概預設半衰期 5–7 天，專治高遺忘率）**。
> **狀態說明**：🟢 穩固｜🟡 待喚醒（半年未複習）｜🔴 優先修補（115 實考失分或深水弱點）｜⚪ 未測驗

| 章節 (Chapter) | 狀態 | 上次複習日 | 半衰期(天) | 下次抽考日 | 信心穩定度 | 易錯盲點與 115 實戰紀錄 |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| 1. 資料表示與數位邏輯 (Data Rep & Logic) | 🟡 | 2026-06-27 | 7 | 2026-11-26 | 待喚醒 | 115 Q1 IEEE 754、Q2 布林化簡皆答對；易忘 IEEE 754 特殊值 (Inf/NaN)、2's complement 溢位旗標與 RCL 位元旋轉 |
| 2. 計組與記憶體階層 (COA, Cache & Addressing) | 🟡 | 2026-06-27 | 7 | 2026-11-26 | 待喚醒 | 115 Q3 Cache Hit/Miss、Q4 Address Bits、Q12 Page Table Size 全對；需防 114 級 2D Array Column-major Miss 與 Tag/Index/Offset 遺忘 |
| 3. 作業系統 (OS: Process, Deadlock, VM) | 🟡 | 2026-06-27 | 7 | 2026-11-26 | 待喚醒 | 115 Q5 Process State、Q6 Deadlock、Q14 Banker's 全對；久未練易忘 Belady's Anomaly、`fork()` 進程公式與 RMS CPU 利用率 |
| 4. C/C++ 程式追蹤與 OOP (Pointers, Static, Virtual) | 🔴 | 2026-06-27 | 5 | 2026-11-25 | 波動 | 115 Q13 C 指標答對；但 C++ `virtual` 靜動態綁定、建構/解構順序、`volatile`、`const T&` 重載、`std::move`/RVO 半年極易忘記 |
| 5. 資料結構 (Linked List, BST, Heap, Hash) | 🔴 | 2026-06-27 | 5 | 2026-11-25 | 脆化 | **115 Q8 失分**：Linked List 誤看 `newNode = p->next` 漏掉 `->next`；**115 Q11 失分**：BST 刪除誤把 **Inorder Successor (右子樹最小 25)** 當成 Predecessor (10)！ |
| 6. 演算法與複雜度 (Sorting, Master Thm, P vs NP) | 🔴 | 2026-06-27 | 3 | 2026-11-25 | 脆化 | **115 Q19 致命反覆失分**：考前 10 天標 🟢，實考仍誤選 `NP = non-polynomial`！（正解：$P \subseteq NP$，NP = Nondeterministic Polynomial）；另需複習 Prim/Kruskal/Dijkstra/Bellman-Ford/Floyd 差異 |
| 7. 網路原理 (TCP/UDP, NAT, CIDR, Ethernet) | 🔴 | 2026-06-27 | 3 | 2026-11-25 | 脆化 | **115 Q7 失分**：忘記 Ethernet Preamble 用途（時鐘同步）；**115 Q18 失分**：忘記 NAT 出網封包 Source 須改為 Public IP:Port；舊盲點含 TCP 3-way Handshake (`SYN+ACK`) 與 IPv6 淘汰 NAT/ARP |
| 8. 資安與資料庫 (Crypto, SQL, SE) | 🟡 | 2026-06-27 | 7 | 2026-11-26 | 待喚醒 | 115 Q16 SQL GROUP BY/HAVING、Q17 Hybrid Encryption 答對；易忘 Digital Signature 不提供機密性、MAC vs Hash 差異、DB Index 與 Design Pattern |
