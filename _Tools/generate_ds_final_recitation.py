import json
import os
import re

items = [
    # ============================================================
    # 第一優先：高頻必考大題、核心演算法、指標陷阱與手算推演 (P1: 21 題)
    # ============================================================
    {
        "id": "q1",
        "priority": 1,
        "ch": "Ch3",
        "q": "雙向鏈結串列插入四部曲為何？蘇教授對 Algorithm 3-22 的兩處講義勘誤與 3 種回傳值規定？",
        "source": "DS_Ch3.pdf Slide 98~104 (PDF P.49~52) [Doubly Linked Insert / Figure 3-23 / Algorithm 3-22]",
        "a": """<strong>【雙向鏈結串列插入四部曲（前驅 <code>pPre</code>、後繼 <code>pSucc</code> 間插入 <code>pNew</code>）】</strong>
<pre><code>// 1. 新節點向右連後繼
pNew-&gt;next = pSucc;
// 2. 新節點向左連前驅
pNew-&gt;prev = pPre;
// 3. 前驅向右連新節點（含首端邊界判斷）
if (pPre != NULL)
    pPre-&gt;next = pNew;
else
    list-&gt;head = pNew;   // 插入空串列或首節點前
// 4. 後繼向左連新節點（含尾端邊界判斷）
if (pSucc != NULL)
    pSucc-&gt;prev = pNew;
else
    list-&gt;rear = pNew;   // 插入尾端特例</code></pre>
<strong>【蘇教授講義特別勘誤 (Slide 103)】</strong>
<ul>
  <li>原 Algorithm 3-22 第 <strong>4.9 行調至 4.4.3 行</strong>。</li>
  <li>第 <strong>4.6 行改為 <code>if (pSucc null)</code></strong>（修正尾端插入分支）。</li>
</ul>
<strong>【Algorithm 3-22 三種回傳狀態 (Slide 104)】</strong>
<ul>
  <li><code>0</code>：動態記憶體已滿（<strong>Memory Overflow</strong>）。</li>
  <li><code>1</code>：插入成功（<strong>Success</strong>）。</li>
  <li><code>2</code>：欲插入資料已存在（<strong>Duplicate Key</strong>）。</li>
</ul>"""
    },
    {
        "id": "q2",
        "priority": 1,
        "ch": "Ch3",
        "q": "雙向鏈結串列刪除節點 pCur 的指標重接步驟？若未做空指標防禦會引發什麼崩潰？",
        "source": "DS_Ch3.pdf Slide 105~109 (PDF P.53~55) [Doubly Linked Delete / Figure 3-24 / Algorithm 3-23]",
        "a": """<strong>【雙向鏈結串列刪除三部曲】</strong>
<pre><code>// 防禦檢查：絕不可傳入 NULL 刪除指標，偵測到立即中止 (Slide 109)
if (pCur == NULL) abort();

// 1. 前驅跨過 pCur 向右指（處理刪除首節點特例）
if (pCur-&gt;prev != NULL)
    pCur-&gt;prev-&gt;next = pCur-&gt;next;
else
    list-&gt;head = pCur-&gt;next;

// 2. 後繼跨過 pCur 向左指（處理刪除尾節點特例）
if (pCur-&gt;next != NULL)
    pCur-&gt;next-&gt;prev = pCur-&gt;prev;
else
    list-&gt;rear = pCur-&gt;prev;

// 3. 減少計數並釋放記憶體
list-&gt;count--;
delete pCur;</code></pre>
⚠️ <strong>常見致命陷阱</strong>：若被刪節點為<strong>最後一個節點</strong>（<code>pCur-&gt;next == NULL</code>）卻直接執行 <code>pCur-&gt;next-&gt;prev = pCur-&gt;prev</code>，會觸發 <strong>Null Pointer Dereference (Segmentation Fault)</strong>！"""
    },
    {
        "id": "q3",
        "priority": 1,
        "ch": "Ch3",
        "q": "單向環狀鏈結串列從「中間開始搜尋」會遇到的兩大問題與解法？為何實務常只保留 rear 指標？",
        "source": "DS_Ch3.pdf Slide 93~94 (PDF P.47) [Circularly Linked Lists / Figure 3-21]",
        "a": """<strong>【從串列中間開始搜尋的兩大特殊問題 (Slide 94)】</strong>
<ol>
  <li><strong>目標位在目前節點之前</strong>：搜尋必須繞過尾端，自動<strong>從串列開頭繼續往下搜</strong>（Continue from the beginning）。</li>
  <li><strong>目標根本不存在於串列中</strong>：因環狀串列沒有 <code>NULL</code>，出發前必須<strong>先記住起始節點的位址</strong>，當指標繞一圈回到起點時立即停止搜尋，避免陷入無限死迴圈！</li>
</ol>
<strong>【只保留尾指標 <code>rear</code> 的 O(1) 雙端優勢】</strong>
<ul>
  <li>存取尾節點：<code>rear</code> → <strong>O(1)</strong>。</li>
  <li>存取首節點：<code>rear-&gt;next</code> → <strong>O(1)</strong>。</li>
  <li>首端插入與尾端插入皆為 <strong>O(1)</strong>（插入或刪除尾節點時，記得同步更新 <code>rear</code> 與尾節點指回首節點的指標）。</li>
</ul>"""
    },
    {
        "id": "q4",
        "priority": 1,
        "ch": "Ch3",
        "q": "驗證鏈結串列演算法正確性的「4 + 4 標準測試案例 (Testing Insert and Delete Logic)」為何？",
        "source": "DS_Ch3.pdf Slide 80~81 (PDF P.40~41) [3-4 Testing Insert and Delete Logic]",
        "a": """驗證鏈結串列指標邏輯是否零漏洞，必須系統化測試以下 <strong>4 種 Insert + 4 種 Delete</strong> 情境：
<br><br>
<strong>【Insert 4 大測試情境 (Slide 80)】</strong>
<ol>
  <li>插入至<strong>空串列</strong>（Insert into a <code>null list</code>）。</li>
  <li>插入於<strong>第一個資料節點之前</strong>（Insert before the first node）。</li>
  <li>插入於<strong>兩個資料節點之間</strong>（Insert between two nodes）。</li>
  <li>插入於<strong>最後一個資料節點之後</strong>（Insert after the last node）。</li>
</ol>
<strong>【Delete 4 大測試情境 (Slide 81)】</strong>
<ol>
  <li>對<strong>空串列</strong>執行刪除（Delete from a <code>null list</code>）。</li>
  <li>刪除<strong>第一個資料節點</strong>（Delete the first node）。</li>
  <li>刪除<strong>兩個資料節點之間的節點</strong>（Delete a node between two nodes）。</li>
  <li>刪除<strong>最後一個資料節點</strong>（Delete the last node）。</li>
</ol>"""
    },
    {
        "id": "q5",
        "priority": 1,
        "ch": "Ch4",
        "q": "中序轉後序 (Infix to Postfix, Alg 4-12) 的演算法完整規則、括號處理與優先權比較 (ICP / ISP)？",
        "source": "DS_Ch4.pdf Slide 53~62 (PDF P.27~31) [Algorithm 4-12 Convert Infix to Postfix & Table 4-1]",
        "a": """<strong>【掃描每個 Token 的 4 大規則（使用運算子堆疊 Operator Stack）】</strong>
<ol>
  <li><strong>遇運算元 (Operand)</strong>：<strong>直接輸出</strong>至後序結果字串。</li>
  <li><strong>遇左括號 <code>(</code></strong>：<strong>直接 Push</strong> 入堆疊（進入優先權 ICP 最高，入棧後優先權 ISP 最低為 0，讓後續運算子壓在上方）。</li>
  <li><strong>遇右括號 <code>)</code></strong>：不斷 Pop 並輸出堆疊頂端運算子，<strong>直到遇見左括號 <code>(</code> 為止</strong>；將左括號 Pop 丟棄（<strong>左右括號皆絕不輸出！</strong>）。</li>
  <li><strong>遇運算子 (Operator)</strong>：
    <ul>
      <li>若堆疊為空，或新運算子優先權<strong>嚴格大於 (&gt;)</strong> 棧頂運算子：直接 Push 入堆疊。</li>
      <li>若新運算子優先權<strong>小於或等於 (≤)</strong> 棧頂運算子：不斷 Pop 棧頂運算子輸出，直到棧頂優先權低於新運算子（或堆疊為空），再將新運算子 Push 入堆疊。</li>
    </ul>
  </li>
  <li><strong>掃描結束</strong>：將堆疊中剩餘的所有運算子依序 Pop 輸出。</li>
</ol>
<strong>【優先權與結合律速查】</strong>
<ul>
  <li><code>+</code>, <code>-</code>：優先權 1（左結合，ICP = ISP = 1）。</li>
  <li><code>*</code>, <code>/</code>：優先權 2（左結合，ICP = ISP = 2）。</li>
  <li><code>^</code>（次方）：<strong>右結合</strong>（<code>ICP = 4 &gt; ISP = 3</code>，連續次方時先不 Pop）。</li>
</ul>"""
    },
    {
        "id": "q6",
        "priority": 1,
        "ch": "Ch4",
        "q": "後序算式求值 (Postfix Evaluation, Alg 4-13) 的演算法步驟？遇減法/除法順序與 Slide 64 關鍵註記？",
        "source": "DS_Ch4.pdf Slide 63~66 (PDF P.32~33) [Evaluating Postfix Expressions / Figure 4-13 / Algorithm 4-13]",
        "a": """<strong>【核心觀念】</strong>後序求值延後處理的是<strong>運算元 (Operands)</strong>（與中序轉後序延後運算子相反）。
<br><br>
<strong>【演算法步驟】</strong>
<ol>
  <li>由左至右掃描後序運算式的每個 Token：</li>
  <li>若為<strong>運算元</strong>：將其<strong>數值 (Value)</strong> Push 入數值堆疊。</li>
  <li>若為<strong>運算子 <code>θ</code></strong>：
    <ul>
      <li>第 1 次 Pop 出的數為<strong>右運算元 <code>B</code></strong>（<code>operand2</code>）。</li>
      <li>第 2 次 Pop 出的數為<strong>左運算元 <code>A</code></strong>（<code>operand1</code>）。</li>
      <li>計算 <code>R = A θ B</code>，再將結果 <code>R</code> <strong>Push 回堆疊</strong>。</li>
    </ul>
  </li>
  <li>掃描完畢後，堆疊中僅剩的單一數值即為最終答案。</li>
</ol>
⚠️ <strong>兩大必考重點</strong>：
<ul>
  <li><strong>減/除法順序陷阱</strong>：先 Pop 出的是<strong>減數/除數（右運算元）</strong>！例：<code>6 3 /</code> 先 Pop <code>3</code>、後 Pop <code>6</code>，算 <code>6 / 3 = 2</code>。</li>
  <li><strong>Slide 64 紅字註記</strong>：壓入堆疊的是<strong>運算元的數值（operand values）</strong>，不是變數名稱（operand names）！</li>
</ul>"""
    },
    {
        "id": "q7",
        "priority": 1,
        "ch": "Ch4",
        "q": "Linked Stack 的 Push (Alg 4-2) 與 Pop (Alg 4-3) 指標步驟？為何必須以鏈首 (Head) 當 Top？",
        "source": "DS_Ch4.pdf Slide 14~31 (PDF P.7~16) [4-2 Stack Linked List Implementation / Alg 4-2 & Alg 4-3]",
        "a": """<strong>【Push Stack 三大分析情境 (Slide 21) 與程式碼】</strong>
需考慮：(1) 插入空堆疊、(2) 插入已有資料的堆疊、(3) 系統動態記憶體耗盡（Overflow）。
<pre><code>// Push (首端插入，O(1))
Node* newPtr = allocate(Node);
if (newPtr == NULL) return false; // Overflow
newPtr-&gt;data = dataIn;
newPtr-&gt;next = stack-&gt;top;   // 1. 先連原頂端（空堆疊時自然接 NULL）
stack-&gt;top   = newPtr;       // 2. 更新 top 指向新節點
stack-&gt;count++;
return true;</code></pre>
<strong>【Pop Stack 防禦程式碼 (O(1))】</strong>
<pre><code>if (stack-&gt;count == 0) return false; // Underflow
Node* dltPtr = stack-&gt;top;   // 1. 暫存頂端節點
dataOut = dltPtr-&gt;data;      // 2. 取出資料
stack-&gt;top = dltPtr-&gt;next;   // 3. top 往下移至次頂端
stack-&gt;count--;
recycle(dltPtr);             // 4. 釋放記憶體防 Memory Leak
return true;</code></pre>
<strong>【為何一定要把 Head 當 Top、不能把 Tail 當 Top？】</strong><br>
單向鏈結串列在 Head 插入與刪除皆為 <strong>O(1)</strong>；若以 Tail 當 Top，<code>Pop</code> 時無法直接取得倒數第二個節點，必須重頭走訪，複雜度暴跌至 <strong>O(n)</strong>！"""
    },
    {
        "id": "q8",
        "priority": 1,
        "ch": "Ch4",
        "q": "括號對稱檢查 (Parse Parentheses, Alg 4-11) 的兩種不匹配錯誤情境與完整演算法判定邏輯？",
        "source": "DS_Ch4.pdf Slide 45~48 (PDF P.23~24) [4-3 Parsing / Figure 4-11 / Algorithm 4-11]",
        "a": """<strong>【Unmatched Parentheses 兩大錯誤型態 (Slide 45~46)】</strong>
<ol>
  <li><strong>Missing opening parenthesis（缺少左括號／右括號多出）</strong>：掃描到右括號 <code>)</code> 時，堆疊已經是空的。</li>
  <li><strong>Missing closing parenthesis（缺少右括號／左括號未閉合）</strong>：整個算式掃描完畢到達結尾 (EOF) 時，堆疊內仍有殘留的左括號 <code>(</code>。</li>
</ol>
<strong>【演算法判定邏輯】</strong>
<ul>
  <li>由左至右掃描字元：
    <ul>
      <li>遇<strong>左括號</strong> <code>(</code> / <code>[</code> / <code>{</code> → Push 入堆疊。</li>
      <li>遇<strong>右括號</strong> <code>)</code> / <code>]</code> / <code>}</code> → 若堆疊為空，報錯「缺少左括號」；否則 Pop 棧頂檢查是否為同類配對，不符即報錯。</li>
    </ul>
  </li>
  <li>掃描結束時：若 <code>emptyStack()</code> 為 <strong>true</strong> 則合法對稱；若非空則報錯「缺少右括號」。</li>
</ul>"""
    },
    {
        "id": "q9",
        "priority": 1,
        "ch": "Ch4",
        "q": "Backtracking 回溯搜尋：Goal Seeking 與八皇后問題 (Eight Queens, Alg 4-15) 的通用 4 步驟？",
        "source": "DS_Ch4.pdf Slide 67~77 (PDF P.34~39) [Backtracking / Goal Seeking Alg 4-14 / Eight Queens Alg 4-15]",
        "a": """<strong>【Goal Seeking (迷宮／路徑尋徑，Slide 68~71)】</strong>
<ul>
  <li>每次抵達一個<strong>決策點（Decision Point / 分岔路口）</strong>時，將其座標/狀態 <strong>Push</strong> 入堆疊記住。</li>
  <li>若當前路徑走入死胡同（Dead End），執行 <strong>Pop</strong> 退回上一個決策點，嘗試另一分支；抵達目標時，堆疊內保留的即是從起點到終點的有效路徑。</li>
</ul>
<strong>【Eight Queens Problem 通用 4 步驟 (Slide 77 必背)】</strong><br>
目標：在 8×8 棋盤放 8 個皇后，使任兩皇后不在同行、同列、同對角線（互不攻擊）：
<ol>
  <li>在目前這一列（Row）的合法位置放置一個皇后，並將位置壓入堆疊。</li>
  <li>檢查下一列（Next Row）的所有位置，尋找可安全放置皇后的欄位。</li>
  <li>若下一列<strong>找不到任何合法位置</strong>：從堆疊 <strong>Backtrack（回溯）</strong>到上一個已放置的皇后，嘗試將她移動到該列的下一個欄位（Next Column）。</li>
  <li>重複回到 Step 2 繼續推進，直到 8 列全部成功放滿為止。</li>
</ol>"""
    },
    {
        "id": "q10",
        "priority": 1,
        "ch": "Ch5",
        "q": "Linked Queue 的 Enqueue 演算法 (Alg 5-2) 必須區分哪三種情境？漏寫哪一行會造成整條鏈斷裂？",
        "source": "DS_Ch5.pdf Slide 23~28 (PDF P.12~14) [Algorithm 5-2 Enqueue / Figure 5-10]",
        "a": """<strong>【Enqueue 三大情境 (Slide 23~28)】</strong>
<ol>
  <li><strong>記憶體已滿 (Full)</strong>：無法 <code>allocate(newPtr)</code>，直接回傳 <code>false</code>。</li>
  <li><strong>插入空佇列 (<code>queue.count == 0</code>)</strong>：新節點同時成為前端與尾端，<strong>必須設定 <code>queue.front = newPtr</code></strong>！</li>
  <li><strong>插入非空佇列 (<code>queue.count &gt; 0</code>)</strong>：必須先將舊尾端的 <code>next</code> 接上新節點 <code>queue.rear-&gt;next = newPtr</code>。</li>
</ol>
<pre><code>// Algorithm 5-2 Enqueue (O(1))
if (fullQueue(queue)) return false;
allocate(newPtr);
newPtr-&gt;data = dataIn;
newPtr-&gt;next = null;

if (queue.count == 0)
    queue.front = newPtr;       // 空佇列特例（0 變 1）
else
    queue.rear-&gt;next = newPtr;  // ⚠️ 關鍵連線！漏寫則新舊鏈斷裂

queue.rear = newPtr;            // 共通：更新尾指標
queue.count = queue.count + 1;
return true;</code></pre>
⚠️ <strong>斷鏈陷阱</strong>：若非空佇列漏寫 <code>queue.rear-&gt;next = newPtr</code> 而只寫 <code>queue.rear = newPtr</code>，舊串列尾端永遠指向 <code>null</code>，新節點會與前方脫鉤並造成資料遺失！"""
    },
    {
        "id": "q11",
        "priority": 1,
        "ch": "Ch5",
        "q": "Linked Queue 的 Dequeue 演算法 (Alg 5-3) 指標步驟？刪除唯一節點時若漏寫 rear = null 會發生什麼致命問題？",
        "source": "DS_Ch5.pdf Slide 29~31 (PDF P.15~16) [Algorithm 5-3 Dequeue / Figure 5-11]",
        "a": """<strong>【Algorithm 5-3 Dequeue 完整步驟 (O(1))】</strong>
<pre><code>if (queue.count == 0)
    return false;               // Underflow
itemOut   = queue.front-&gt;data;
deleteLoc = queue.front;        // 1. 暫存即將刪除的前端節點

if (queue.count == 1)           // ⚠️ 生死關鍵邊界（1 變 0）！
    queue.rear = null;          //    同步將 rear 歸 null

queue.front = queue.front-&gt;next;// 2. front 後移（單節點時自然變 null）
queue.count = queue.count - 1;
recycle(deleteLoc);             // 3. 安全釋放節點記憶體
return true;</code></pre>
⚠️ <strong>致命後果（懸空指標 Dangling Pointer）</strong>：<br>
當佇列原本只有 1 個節點時，<code>front</code> 與 <code>rear</code> 指向同一塊記憶體。執行 <code>front = front-&gt;next</code> 會使 <code>front</code> 自動變 <code>null</code>，但若漏寫 <code>if (queue.count == 1) queue.rear = null</code>，該節點被 <code>recycle</code> 釋放後，<strong><code>queue.rear</code> 將成為指向已回收垃圾記憶體的懸空指標（Dangling Pointer）</strong>！<br>
💡 <strong>口訣</strong>：<strong>從 0 變 1 雙指標同指新節點；從 1 變 0 雙指標同步歸 <code>null</code></strong>。"""
    },
    {
        "id": "q12",
        "priority": 1,
        "ch": "Ch5",
        "q": "單向 Linked Queue 的節點 next 指標為何必須從 front 指向 rear（不可倒指）？DestroyQueue (Alg 5-8) 正確寫法？",
        "source": "DS_Ch5.pdf Slide 14~18, 37 (PDF P.7~9, P.19) [Linked Queue Direction & Algorithm 5-8 Destroy Queue]",
        "a": """<strong>【節點連結方向不可逆原則：<code>front ──▶ ... ──▶ rear ──▶ NULL</code>】</strong>
<ul>
  <li><strong>正確方向（<code>front → rear</code>）</strong>：<code>enqueue</code> 接在 <code>rear-&gt;next</code> 為 <strong>O(1)</strong>；<code>dequeue</code> 直接 <code>front = front-&gt;next</code> 也為 <strong>O(1)</strong>。</li>
  <li><strong>若倒過來指（<code>rear → front</code>）</strong>：<code>dequeue</code> 刪掉 <code>front</code> 後，無法直接得知前一個節點是誰，必須從 <code>rear</code> 一路走訪到底才能更新新 <code>front</code>，複雜度直接退化成 <strong>O(n)</strong>！</li>
</ul>
<strong>【Algorithm 5-8 Destroy Queue (O(n))】</strong>
<pre><code>pWalker = queue.front;
loop (pWalker not null)
    deletePtr = pWalker;
    pWalker   = pWalker-&gt;next;  // 必須先存下一個節點，防 Use-After-Free
    recycle(deletePtr);
end loop
queue.front = null;
queue.rear  = null;
queue.count = 0;</code></pre>"""
    },
    {
        "id": "q13",
        "priority": 1,
        "ch": "Ch5",
        "q": "單伺服器離散模擬 (taffySimulation, Alg 5-11 & 5-12) 的服務完成時刻、伺服器閒置條件與等待時間三大必考公式？",
        "source": "DS_Ch5.pdf Slide 69~72 (PDF P.35~36) [Algorithm 5-11 serverFree & Algorithm 5-12 svcComplete]",
        "a": """<strong>【三大離散分鐘模擬黃金公式（必防 Off-by-One 陷阱！）】</strong>
<ol>
  <li><strong>服務完成判定（<code>svcComplete</code>, Alg 5-12）</strong>：<br>
    <code>clock == status.startTime + status.svcTime - 1</code><br>
    <em>原理</em>：服務佔用包含起始分鐘在內的整數格子。例如第 10 分鐘開始、服務 4 分鐘 → 佔用第 10, 11, 12, 13 分鐘，故於<strong>第 <code>10 + 4 - 1 = 13</code> 分鐘完成</strong>！
  </li>
  <li><strong>伺服器閒置可接新客判定（<code>serverFree</code>, Alg 5-11）</strong>：<br>
    <code>clock &gt; status.startTime + status.svcTime - 1</code><br>
    <em>注意</em>：必須是嚴格大於 <strong><code>&gt;</code></strong>（不可寫 <code>&gt;=</code>），上述例子的下一位顧客最快於<strong>第 14 分鐘</strong>開始服務。
  </li>
  <li><strong>顧客等待時間（Wait Time）</strong>：<br>
    <code>waitTime = status.startTime - status.arriveTime</code><br>
    ⚠️ 絕不可誤寫成 <code>clock - arriveTime</code>（那會把服務時間也算進去變成 Response Time）。
  </li>
</ol>"""
    },
    {
        "id": "q14",
        "priority": 1,
        "ch": "Ch5",
        "q": "單伺服器模擬主迴圈 (Alg 5-9) 條件為何必須寫成 clock <= endTime OR moreCusts？關店後如何確保所有排隊顧客都服務完畢？",
        "source": "DS_Ch5.pdf Slide 60~64 (PDF P.30~32) [Algorithm 5-9 Taffy Store Simulation Driver]",
        "a": """<strong>【主迴圈結構 (Alg 5-9)】</strong>
<pre><code>loop (clock &lt;= endTime OR moreCusts)
    newCustomer (queue, clock, custNum)              // 1. 營業內亂數決定新客入隊
    serverFree  (queue, clock, custStatus, moreCusts)// 2. 閒置且隊非空→出隊服務，設 moreCusts=true
    svcComplete (queue, clock, custStatus, runStats, moreCusts) // 3. 完成服務→統計並設 moreCusts=false
    if (not emptyQueue(queue)) moreCusts = true      // 4. 關鍵補設！
    clock = clock + 1
end loop</code></pre>
<strong>【兩大設計理由 (Slide 63~64)】</strong>
<ul>
  <li><strong>為何要有 <code>OR moreCusts</code></strong>：商店營業 8 小時（<code>endTime = 480</code> 分鐘）。若只寫 <code>clock &lt;= endTime</code>，第 480 分鐘閉店瞬間仍在接受服務或仍在排隊的顧客會直接被強制砍斷遺棄。</li>
  <li><strong>為何第 4 步要補 <code>if (not emptyQueue(queue)) moreCusts = true</code></strong>：當一位顧客服務結束時，<code>svcComplete</code> 會把 <code>moreCusts</code> 設為 <code>false</code>；此時若關店後佇列裡還有其他等待中的客人，必須立刻將 <code>moreCusts</code> 補回 <code>true</code>，迴圈才會繼續執行直到最後一位客人也服務完畢！</li>
</ul>"""
    },
    {
        "id": "q15",
        "priority": 1,
        "ch": "Ch7",
        "q": "二元樹的高度上下界公式 (給定 N 個節點) 與節點數上下界公式 (給定高度 H)？",
        "source": "DS_Ch7.pdf Slide 21~22 (PDF P.11) [7-2 Binary Trees: Properties / Height & Node Bounds]",
        "a": """（依蘇教授講義定義：單一節點樹的高度 <code>H = 1</code>）<br><br>
<strong>【給定節點總數 N，求二元樹高度 H 範圍】</strong>
<ul>
  <li><strong>最大高度（偏斜樹 Skewed Tree，退化成鏈結串列）</strong>：<code>H_max = N</code></li>
  <li><strong>最小高度（每層盡量填滿）</strong>：<code>H_min = ⌊log₂ N⌋ + 1</code></li>
</ul>
<strong>【給定高度 H，求二元樹節點數 N 範圍】</strong>
<ul>
  <li><strong>最少節點數</strong>：<code>N_min = H</code></li>
  <li><strong>最多節點數（Complete / 滿二元樹）</strong>：<code>N_max = 2^H - 1</code></li>
</ul>
<strong>【考場速算範例】</strong><br>
若 <code>N = 100</code>：因 <code>2⁶ = 64 ≤ 100 &lt; 128 = 2⁷</code>，故 <code>H_min = 6 + 1 = 7</code>，<code>H_max = 100</code>。"""
    },
    {
        "id": "q16",
        "priority": 1,
        "ch": "Ch7",
        "q": "平衡因子 (Balance Factor) 公式與平衡二元樹定義？Slide 24 教授特別提問「What is \"it\"?」的答案為何？",
        "source": "DS_Ch7.pdf Slide 23~24 (PDF P.12) [7-2 Balance Factor & Balanced Binary Trees]",
        "a": """<strong>【平衡因子公式 (Slide 23)】</strong><br>
<div style="text-align:center;margin:6px 0;font-weight:bold;color:#2563eb;">
B = H_L - H_R （左子樹高度 − 右子樹高度）
</div>
<strong>【平衡二元樹兩套定義 (Slide 24)】</strong>
<ul>
  <li><strong>嚴格定義 (Definition 1)</strong>：<code>B = 0</code> 且所有子樹亦平衡。</li>
  <li><strong>通用定義 (Definition 2 / AVL 標準)</strong>：<strong><code>B ∈ {-1, 0, +1}</code></strong>，且<strong>樹中的每一個子樹也都必須平衡</strong>！</li>
</ul>
⚠️ <strong>Slide 24 教授必考問答：<code>Question: What is "it"?</code></strong><br>
講義定義句中「if <strong>it</strong> is balanced and its subtrees are balanced」的 <strong>"it"</strong> 指的是<strong>樹中的每一個節點（每一棵子樹）</strong>！<br>
<strong>陷阱</strong>：僅檢查根節點的 <code>B = 0</code> 絕不足以判定整棵樹平衡（例：根節點 <code>H_L=3, H_R=3</code>，但左子樹本身是一條歪斜鏈 <code>B=+2</code>，整棵樹仍為<strong>不平衡</strong>）。"""
    },
    {
        "id": "q17",
        "priority": 1,
        "ch": "Ch7",
        "q": "【講義超高頻名詞陷阱】蘇教授講義的 Complete Tree 與 Nearly Complete Tree 定義各為何？與其他教科書有何不同？",
        "source": "DS_Ch7.pdf Slide 25~26 (PDF P.13) [7-2 Complete vs. Nearly Complete Binary Trees]",
        "a": """<strong>【Forouzan / 蘇教授講義體系 vs. 一般教科書體系對照表】</strong>
<ul>
  <li><strong>Complete Tree（蘇教授講義版）</strong>：
    <ul>
      <li><strong>定義</strong>：在給定高度 <code>H</code> 下擁有<strong>最大節點數 <code>N = 2^H - 1</code></strong>，最後一層（Leaf level）完全填滿無空缺。</li>
      <li><em>對應其他教科書（Horowitz / CLRS）名詞</em>：<strong>Full / Perfect Binary Tree（滿二元樹）</strong>。</li>
    </ul>
  </li>
  <li><strong>Nearly Complete Tree（蘇教授講義版）</strong>：
    <ul>
      <li><strong>定義</strong>：擁有給定節點數 <code>N</code> 的<strong>最小高度</strong>，且最後一層的所有節點必須<strong>由左至右連續靠左排列</strong>（中間不得跳空）。</li>
      <li><em>對應其他教科書名詞</em>：<strong>Complete Binary Tree（完全二元樹）</strong>。</li>
    </ul>
  </li>
</ul>
💡 <strong>必考關係</strong>：每一棵 <code>Complete Tree</code> 同時也必然符合 <code>Nearly Complete Tree</code> 的條件；反之不成立。"""
    },
    {
        "id": "q18",
        "priority": 1,
        "ch": "Ch7",
        "q": "二元樹四大走訪 (Preorder, Inorder, Postorder, Breadth-First) 的順序、底層資料結構與「唯一還原二元樹定理」？",
        "source": "DS_Ch7.pdf Slide 28~48 (PDF P.14~24) [7-3 Binary Tree Traversals / Alg 7-2 ~ Alg 7-5]",
        "a": """<strong>【四大走訪速查（每個節點恰好拜訪一次，時間皆為 O(N)）】</strong>
<ul>
  <li><strong>DFS 深度優先走訪（底層使用 Stack / 系統遞迴 Call Stack）</strong>：
    <ol>
      <li><strong>Preorder 前序 (<code>NLR</code>)</strong>：根 → 左 → 右（根在序列<strong>最前面</strong>；用途：複製樹、產生 Prefix）。</li>
      <li><strong>Inorder 中序 (<code>LNR</code>)</strong>：左 → 根 → 右（根在左右<strong>正中間</strong>；用途：BST 排序輸出、產生 Infix）。</li>
      <li><strong>Postorder 後序 (<code>LRN</code>)</strong>：左 → 右 → 根（根在序列<strong>最後面</strong>；用途：釋放/刪除整棵樹、產生 Postfix）。</li>
    </ol>
  </li>
  <li><strong>BFS 廣度優先走訪（Breadth-First / Level-Order，底層必須使用 Queue FIFO，Alg 7-5）</strong>：
    <ul>
      <li>逐層由上而下、同層由左而右：每 <code>dequeue</code> 一個節點，即依序將其非空的<strong>左子節點</strong>、<strong>右子節點</strong> <code>enqueue</code> 入佇列，直到佇列為空。</li>
    </ul>
  </li>
</ul>
<strong>【唯一還原二元樹定理】</strong><br>
給定「<strong>Inorder + Preorder</strong>」或「<strong>Inorder + Postorder</strong>」皆可<strong>唯一還原</strong>原二元樹；但僅給「Preorder + Postorder」無法唯一決定（缺中序無法區分單一子節點在左還是在右）。"""
    },
    {
        "id": "q19",
        "priority": 1,
        "ch": "Ch7",
        "q": "運算式樹 (Expression Tree) 四大性質為何？三種走訪對應哪三種算式？為何中序輸出 (Alg 7-6) 必須補括號？",
        "source": "DS_Ch7.pdf Slide 49~59 (PDF P.25~30) [7-4 Expression Trees / Alg 7-6 ~ Alg 7-8]",
        "a": """<strong>【Expression Tree 四大核心性質 (Slide 49~50)】</strong>
<ol>
  <li>必為<strong>二元樹</strong>（二元算術運算子）。</li>
  <li>每個<strong>葉節點 (Leaf)</strong> 都是<strong>運算元 (Operand)</strong>。</li>
  <li><strong>根節點與所有內部節點</strong>都是<strong>運算子 (Operator)</strong>。</li>
  <li>每棵子樹代表一個子運算式；<strong>越先計算（優先權越高）的在越底層，最後計算的運算子位於根節點</strong>！</li>
</ol>
<strong>【三種走訪對應算式】</strong>
<ul>
  <li><strong>Inorder (<code>LNR</code>) → Infix (中序式)</strong>：<strong>必須補括號！</strong>（否則 <code>(a+b)*c</code> 會失真變成 <code>a+b*c</code>）。</li>
  <li><strong>Postorder (<code>LRN</code>) → Postfix (後序式)</strong>：不需括號。</li>
  <li><strong>Preorder (<code>NLR</code>) → Prefix (前序式)</strong>：不需括號。</li>
</ul>
<strong>【Algorithm 7-6 中序補括號核心邏輯 (Slide 53~55)】</strong>
<pre><code>algorithm infix(val tree)
  if (tree not null)
    if (tree-&gt;token is operator) print('(')
    infix(tree-&gt;left)
    print(tree-&gt;token)
    infix(tree-&gt;right)
    if (tree-&gt;token is operator) print(')')
end infix</code></pre>"""
    },
    {
        "id": "q20",
        "priority": 1,
        "ch": "Ch7",
        "q": "一般樹轉二元樹「左長子右兄弟法 (LCRS)」的三步驟為何？必考哪兩大結構特徵／陷阱？",
        "source": "DS_Ch7.pdf Slide 60~61 (PDF P.30~31) [7-5 General Trees: Changing General Tree to Binary Tree]",
        "a": """<strong>【Left-Child Right-Sibling (LCRS) 指標定義】</strong>
<ul>
  <li><strong>左指標 (<code>left</code>)</strong>：指向該節點的<strong>第一個子節點（Parent-to-First-Child）</strong>。</li>
  <li><strong>右指標 (<code>right</code>)</strong>：指向該節點的<strong>下一個右兄弟（Sibling-to-Next-Sibling）</strong>。</li>
</ul>
<strong>【手繪轉換三步驟口訣】</strong>
<ol>
  <li><strong>兄弟相連</strong>：同一父節點的所有子節點之間畫水平連線。</li>
  <li><strong>只留長子</strong>：每個父節點僅保留指向「最左邊長子」的連線，剪斷指向其餘子節點的舊父子線。</li>
  <li><strong>順轉 45°</strong>：將圖形順時針旋轉 45 度，原父子線成左斜邊、原兄弟線成右斜邊。</li>
</ol>
⚠️ <strong>兩大必考特徵與陷阱</strong>：
<ol>
  <li><strong>根節點必無右子樹 (<code>root-&gt;right == null</code>)</strong>：因為單一一般樹的根沒有兄弟（若有右子樹則代表原結構為「森林 Forest」）。</li>
  <li><strong>原葉節點轉完未必仍是葉節點</strong>：若原葉節點有右兄弟，轉換後它的 <code>right</code> 指標會指向右兄弟，在二元樹中就不再是葉節點！</li>
</ol>"""
    },
    {
        "id": "q21",
        "priority": 1,
        "ch": "Ch7",
        "q": "霍夫曼編碼 (Huffman Code) 貪婪建樹三步驟、0/1 編碼指派規則、總節點數公式與最小 WPL 速算法？",
        "source": "DS_Ch7.pdf Slide 68~76 (PDF P.34~38) [7-6 Huffman Code]",
        "a": """<strong>【霍夫曼樹貪婪建樹三步驟 (Slide 71~74)】</strong>
<ol>
  <li>將所有字元依權重（出現頻率/次數）排成一列。</li>
  <li>從尚未合併的節點集合中，選出<strong>權重最小的兩個節點</strong>合併成一個新父節點，其權重 ＝ 兩子節點權重和。</li>
  <li>將新節點放回集合中，重複 Step 2，直到合併成唯一一棵樹為止。</li>
</ol>
<strong>【0 / 1 編碼規則 (Slide 75~76)】</strong>
<ul>
  <li><strong>左分支標記 <code>0</code></strong>、<strong>右分支標記 <code>1</code></strong>；由根走到各字元（必位於<strong>葉節點</strong>）的 0/1 路徑即為該字元霍夫曼碼。</li>
  <li>高頻字元距根近（碼長短）；低頻字元距根遠（碼長長）。</li>
</ul>
<strong>【必背公式與考場 5 秒驗算技巧】</strong>
<ul>
  <li><strong>總節點數</strong>：有 <code>k</code> 個不同字元（葉節點），合併出 <code>k - 1</code> 個內部節點，總節點數必為 <strong><code>2k - 1</code></strong>。</li>
  <li><strong>最小加權路徑長度 (WPL)</strong>：<code>WPL = Σ (w_i × l_i)</code> ＝ <strong>所有內部（合併產生的非葉）節點之權重總和</strong>！</li>
</ul>"""
    },

    # ============================================================
    # 第二優先：簡答定義題、必背英文關鍵詞、架構與規格 (P2: 20 題)
    # ============================================================
    {
        "id": "q22",
        "priority": 2,
        "ch": "Ch3",
        "q": "3-4 整合式串列處理系統新增的 6 個應用程式演算法為何？Add Node (Alg 3-13) 的兩大關鍵設計決策？",
        "source": "DS_Ch3.pdf Slide 68~74 (PDF P.34~37) [3-4 Processing a Linked List / Figure 3-18 / Alg 3-13]",
        "a": """<strong>【6 個整合應用程式演算法 (Slide 68~71)】</strong>（結合 3 個高階模組與 10 個低階演算法）：
<ol>
  <li><strong>Main Line Logic</strong>（主控流程）</li>
  <li><strong>Menu Module</strong>（互動選單）</li>
  <li><strong>Get Data</strong>（讀取使用者輸入資料）</li>
  <li><strong>Add Node</strong>（呼叫 <code>searchList</code> + <code>insertNode</code> 新增節點）</li>
  <li><strong>Remove Node</strong>（呼叫 <code>searchList</code> + <code>deleteNode</code> 移除節點）</li>
  <li><strong>Print List</strong>（列印整條串列內容）</li>
</ol>
<strong>【Add Node (Alg 3-13) 兩大設計決策 (Slide 74)】</strong>
<ul>
  <li><strong>是否允許重複鍵值 (Duplicate Key)</strong>：若新鍵值與既有節點相等即判定重複。</li>
  <li><strong>記憶體溢位 (Memory Overflow) 處理</strong>：當無法再配置節點時，中止程式並印出錯誤訊息。</li>
</ul>"""
    },
    {
        "id": "q23",
        "priority": 2,
        "ch": "Ch3",
        "q": "3-4 Print List (Alg 3-15) 第一次呼叫 traverse (getNext) 時 fromWhere 旗標必須設為多少？其餘安全與輸出設計？",
        "source": "DS_Ch3.pdf Slide 77~79 (PDF P.39~40) [Algorithm 3-15 Print List]",
        "a": """<strong>【Print List (Alg 3-15) 三大重點 (Slide 77~79)】</strong>
<ol>
  <li><strong><code>fromWhere</code> 旗標必須設為 <code>0</code></strong>（Slide 79）：代表第一次呼叫 <code>traverse (getNext)</code> 時要<strong>從串列最開頭開始走訪</strong>（後續呼叫設非 0 則接續下一個節點）。</li>
  <li><strong>前置空串列檢查</strong>：進入走訪迴圈前，必須先檢查是否為空串列（Empty List）。</li>
  <li><strong>使用者友善輸出</strong>：列印開始與結束訊息讓使用者確認輸出完整，並為每筆資料加上流水編號顯示總數。</li>
</ol>"""
    },
    {
        "id": "q24",
        "priority": 2,
        "ch": "Ch3",
        "q": "3-5 串列附加 (Append Lists, Alg 3-18) 的演算法 5 步驟、時間複雜度與為何最後要將 L2->head 設為 NULL？",
        "source": "DS_Ch3.pdf Slide 82~88 (PDF P.41~44) [3-5 List Applications: Append Lists / Alg 3-18]",
        "a": """<strong>【將串列 L2 附加至 L1 尾端的 5 步驟 (Alg 3-18)】</strong>
<ol>
  <li>若 <code>L1</code> 為空（<code>null</code>），直接將 <code>L1-&gt;head = L2-&gt;head</code>。</li>
  <li>若 <code>L1</code> 非空，巡訪 <code>L1</code> 至最後一個節點（其 <code>next == NULL</code>）。</li>
  <li>將該尾節點的指標改指向 <code>L2</code> 的首節點（<code>pLast-&gt;next = L2-&gt;head</code>）。</li>
  <li>更新總計數：<code>L1-&gt;count = L1-&gt;count + L2-&gt;count</code>。</li>
  <li>將 <strong><code>L2-&gt;head = NULL</code></strong>（並歸零 <code>L2-&gt;count</code>），防止未來銷毀 <code>L1</code> 與 <code>L2</code> 時對同一批節點<strong>重複釋放 (Double Free)</strong>！</li>
</ol>
<strong>【時間複雜度】</strong>：無尾指標為 <strong><code>O(length(L1))</code></strong>；有維護尾指標 <code>rear</code> 僅需 <strong><code>O(1)</code></strong>。"""
    },
    {
        "id": "q25",
        "priority": 2,
        "ch": "Ch3",
        "q": "3-6 多重鏈結串列 (Multilinked Lists) 的設計哲學、兩大優勢與插入時的兩大核心原則？",
        "source": "DS_Ch3.pdf Slide 110~115 (PDF P.55~58) [3-6 Multilinked Lists / Figure 3-25 & Figure 3-26]",
        "a": """<strong>【設計哲學】</strong><br>
<strong>單一資料實體在記憶體中只存放一份，但節點內包含多組獨立的指標欄位</strong>（如美國總統依任期鏈 + 配偶姓名鏈，或學生依學號鏈 + GPA 鏈）。<br><br>
<strong>【兩大核心優勢】</strong>
<ol>
  <li><strong>大幅節省記憶體</strong>：不必為多種排序方式複製多份龐大資料。</li>
  <li><strong>維持資料一致性 (Data Consistency)</strong>：修改單一實體即同步反映於所有排序鏈。</li>
</ol>
<strong>【插入一筆新資料的兩大關鍵原則 (Slide 113~115)】</strong>
<ol>
  <li><strong>記憶體配置與指標串接分離</strong>：新節點在 <code>buildNode</code> 只<strong>配置一次記憶體</strong>（Allocate once），再依序接上各條邏輯排序鏈。</li>
  <li><strong><code>count</code> 只加 1 次</strong>：雖然串接在多條鏈中，實體只新增一個節點，故計數只加 1。</li>
</ol>"""
    },
    {
        "id": "q26",
        "priority": 2,
        "ch": "Ch4",
        "q": "堆疊 (Stack) 的定義、LIFO 原理、3 大基本操作 (Basic Stack Operations) 與兩種異常狀態？",
        "source": "DS_Ch4.pdf Slide 3~13 (PDF P.2~7) [4-1 Basic Stack Operations / Figure 4-1 ~ 4-5]",
        "a": """<strong>【核心定義】</strong><br>
堆疊是一種<strong>受限型線性串列 (Restricted Linear List)</strong>，所有的插入與刪除都限制在同一端（<strong>Top 頂端</strong>）進行，遵循<strong>後進先出 (LIFO, Last-In First-Out)</strong> 原則。<br><br>
<strong>【三大基本操作 (Slide 5~11)】</strong>
<ol>
  <li><strong>Push</strong>：將新資料插入堆疊頂端（<code>O(1)</code>）。</li>
  <li><strong>Pop</strong>：移除並回傳堆疊頂端資料（<code>O(1)</code>）。</li>
  <li><strong>Stack Top</strong>：<strong>複製並回傳</strong>頂端資料，但<strong>不刪除</strong>堆疊內容（<code>O(1)</code>）。</li>
</ol>
<strong>【兩種異常狀態】</strong>
<ul>
  <li><strong>Stack Overflow</strong>：堆疊已滿（或記憶體耗盡）時呼叫 <code>Push</code>。</li>
  <li><strong>Stack Underflow</strong>：堆疊為空時呼叫 <code>Pop</code> 或 <code>Stack Top</code>。</li>
</ul>"""
    },
    {
        "id": "q27",
        "priority": 2,
        "ch": "Ch4",
        "q": "Linked Stack 的 Stack Head 包含哪 2 個屬性 (Metadata)？完整的 8 大 Stack ADT 操作名稱為何？",
        "source": "DS_Ch4.pdf Slide 15~18, 80 (PDF P.8~9, P.40) [Figure 4-7 Stack Head & 4-4 Stack ADT Operations]",
        "a": """<strong>【Stack Head 兩大屬性 (Slide 16 / Figure 4-7)】</strong>
<ol>
  <li><code>top</code>：指向堆疊頂端資料節點的指標（Pointer to top of stack）。</li>
  <li><code>count</code>：紀錄堆疊中目前元素總數的計數器（使求長度為 <code>O(1)</code>）。</li>
</ol>
<strong>【8 大 Stack ADT 完整操作 (Slide 17 & Slide 80)】</strong>
<ol>
  <li><code>Create stack</code>（初始化 metadata：<code>top = null, count = 0</code>）</li>
  <li><code>Push stack</code>（頂端插入）</li>
  <li><code>Pop stack</code>（頂端移除並回傳）</li>
  <li><code>Stack top</code>（唯讀檢視頂端）</li>
  <li><code>Empty stack</code>（判斷是否為空）</li>
  <li><code>Full stack</code>（鏈結版：試配置記憶體探測是否滿）</li>
  <li><code>Stack count</code>（回傳 <code>count</code>）</li>
  <li><code>Destroy stack</code>（逐節點回收並清空 head，<code>O(n)</code>）</li>
</ol>"""
    },
    {
        "id": "q28",
        "priority": 2,
        "ch": "Ch4",
        "q": "講義 4-3 列舉的「4 大類 Stack Applications」名稱及其對應的代表實例為何？",
        "source": "DS_Ch4.pdf Slide 38~77 (PDF P.19~39) [4-3 Stack Applications]",
        "a": """講義 4-3 將堆疊經典應用歸納為四大類別（Slide 38 必背列舉題）：
<ol>
  <li><strong>Reversing data（資料反轉）</strong>：
    <ul><li>Reverse a list (Alg 4-9)、Convert decimal to binary (Alg 4-10)。</li></ul>
  </li>
  <li><strong>Parsing data（語法解析）</strong>：
    <ul><li>Unmatched parentheses 括號對稱性檢查 (Alg 4-11)。</li></ul>
  </li>
  <li><strong>Postponing data usage（延後使用資料）</strong>：
    <ul><li>Infix to Postfix transformation (Alg 4-12)、Evaluating postfix expressions (Alg 4-13)。</li></ul>
  </li>
  <li><strong>Backtracking steps（回溯搜尋）</strong>：
    <ul><li>Goal seeking 尋徑 (Alg 4-14)、Eight queens problem 八皇后問題 (Alg 4-15)。</li></ul>
  </li>
</ol>"""
    },
    {
        "id": "q29",
        "priority": 2,
        "ch": "Ch4",
        "q": "十進位轉二進位 (Convert Decimal to Binary, Alg 4-10) 產生位元時有什麼問題？為何用 Stack 可完美解決？",
        "source": "DS_Ch4.pdf Slide 42~44 (PDF P.21~22) [Convert Decimal to Binary / Algorithm 4-10]",
        "a": """<ul>
  <li><strong>問題成因 (Slide 42)</strong>：使用「連除法（不斷除以 2 取餘數）」轉換十進位為二進位時，最先算出來的餘數其實是最低有效位元（LSB），<strong>產生的二進位數字順序是反過來的（backward）</strong>。</li>
  <li><strong>Stack 解法 (Slide 43~44)</strong>：
    <ol>
      <li>迴圈中每次將 <code>num % 2</code> 的餘數 <strong>Push</strong> 入堆疊，並令 <code>num = num / 2</code> 直到 <code>num == 0</code>。</li>
      <li>迴圈結束後，利用堆疊 <strong>LIFO</strong> 特性將所有位元依序 <strong>Pop</strong> 印出，即自動還原為由高位到低位的正確二進位數！</li>
    </ol>
  </li>
</ul>"""
    },
    {
        "id": "q30",
        "priority": 2,
        "ch": "Ch4",
        "q": "算術運算式三種格式 (Infix / Postfix / Prefix)：中序的缺點為何？前序與後序有哪兩大優點？",
        "source": "DS_Ch4.pdf Slide 49~50 (PDF P.25) [Infix to Postfix Transformation]",
        "a": """<strong>【三種格式範例】</strong>
<ul>
  <li><strong>Infix (中序)</strong>：運算子在兩運算元中間（如 <code>(A + B) * C</code>）。</li>
  <li><strong>Prefix (前序 / Polish)</strong>：運算子在運算元前（如 <code>* + A B C</code>）。</li>
  <li><strong>Postfix (後序 / RPN)</strong>：運算子在運算元後（如 <code>A B + C *</code>）。</li>
</ul>
<strong>【中序的缺點 (Slide 50)】</strong><br>
必須依賴<strong>括號 (Parentheses)</strong> 與繁雜的優先權規則來控制運算子的求值順序。<br><br>
<strong>【前序與後序的兩大優點 (Slide 50)】</strong>
<ol>
  <li><strong>不需要任何括號</strong>（Do not need parentheses）。</li>
  <li><strong>各自只需單一求值規則</strong>（Each provides only one evaluation rule），極適合電腦編譯器與堆疊機器直接線性掃描計算。</li>
</ol>"""
    },
    {
        "id": "q31",
        "priority": 2,
        "ch": "Ch4",
        "q": "何時應該使用 Array 來實作 Stack？Array Implementation 與 Linked List 在資料結構上有哪 3 大差異？",
        "source": "DS_Ch4.pdf Slide 81~84 (PDF P.41~42) [4-5 Stack ADT ─ Array Implementation / Figure 4-20 / Alg 4-16]",
        "a": """<strong>【使用時機 (Slide 81 必背條件)】</strong><br>
如果在程式撰寫之前，<strong>堆疊的最大容量 (maximum size) 可以事先計算確定</strong>，則使用陣列實作（Array Implementation）會更有效率！<br><br>
<strong>【Array Data Structure 與 Linked List 的三大結構差異 (Slide 81 & 83)】</strong>
<ol>
  <li><strong><code>top</code> 是陣列索引 (index)</strong>，而非記憶體指標（pointer）。</li>
  <li>Head 必須額外儲存一個 Metadata 欄位：<strong>陣列最大容量（<code>stackMax</code> / maximum number of elements）</strong>以檢查 Overflow。</li>
  <li>資料元素<strong>不需要 <code>next</code> 指標欄位</strong>（節省每筆資料的指標空間）。</li>
</ol>"""
    },
    {
        "id": "q32",
        "priority": 2,
        "ch": "Ch5",
        "q": "佇列 (Queue) 的核心定義、FIFO 原理以及講義定義的「4 大基本操作」為何？",
        "source": "DS_Ch5.pdf Slide 3~12 (PDF P.2~6) [5-1 Queue Operations / Figure 5-1 ~ 5-5]",
        "a": """<strong>【定義與原則】</strong><br>
佇列是一種<strong>受限型線性串列</strong>，插入限制在尾端（<strong>Rear</strong>），刪除限制在前端（<strong>Front</strong>），遵循<strong>先進先出 (FIFO, First-In First-Out)</strong> 原則。<br><br>
<strong>【四大基本操作 (Slide 4~10)】</strong>
<ol>
  <li><strong><code>enqueue</code> (入隊)</strong>：於 <code>rear</code> 端插入新元素（滿時觸發 Queue Overflow）。</li>
  <li><strong><code>dequeue</code> (出隊)</strong>：自 <code>front</code> 端移除並回傳元素（空時觸發 Queue Underflow）。</li>
  <li><strong><code>queueFront</code> (檢視前端)</strong>：讀取並回傳 <code>front</code> 元素值，<strong>不刪除亦不修改佇列</strong>。</li>
  <li><strong><code>queueRear</code> (檢視尾端)</strong>：讀取並回傳 <code>rear</code> 元素值，<strong>不刪除亦不修改佇列</strong>。</li>
</ol>
💡 注意：Stack 只有 1 個檢視操作（<code>stackTop</code>），Queue 則有 <strong>2 個</strong>（<code>queueFront</code> 與 <code>queueRear</code>）！"""
    },
    {
        "id": "q33",
        "priority": 2,
        "ch": "Ch5",
        "q": "Linked Queue 的頭節點 (Queue Head) 必備哪 3 個元數據欄位？八大操作的時間複雜度為何？",
        "source": "DS_Ch5.pdf Slide 14~22, 32~37 (PDF P.7~11, P.16~19) [5-2 Queue Linked List Design / Figure 5-7 ~ 5-8]",
        "a": """<strong>【Queue Head 三大必備 Metadata 欄位 (Slide 14~18)】</strong>
<ol>
  <li><code>front</code>：指向佇列最前端（下一個出隊）資料節點的指標。</li>
  <li><code>rear</code>：指向佇列最後端（剛入隊）資料節點的指標（讓尾端插入達 <code>O(1)</code>）。</li>
  <li><code>count</code>：紀錄目前佇列節點總數的整數（讓查詢長度達 <code>O(1)</code>；另有時可附加統計欄位如最大長度）。</li>
</ol>
<strong>【Linked Queue 核心操作時間複雜度】</strong>
<ul>
  <li><strong><code>O(1)</code>（共 8 個）</strong>：<code>createQueue</code>、<code>enqueue</code>、<code>dequeue</code>、<code>queueFront</code>、<code>queueRear</code>、<code>emptyQueue</code>、<code>fullQueue</code>、<code>queueCount</code>。</li>
  <li><strong><code>O(n)</code>（共 1 個）</strong>：<strong><code>destroyQueue</code></strong>（必須走訪釋放全部 <code>n</code> 個節點）。</li>
</ul>"""
    },
    {
        "id": "q34",
        "priority": 2,
        "ch": "Ch5",
        "q": "Linked Queue 沒有固定容量上限，那麼 fullQueue (Alg 5-6) 是如何實作檢查「佇列已滿」的？",
        "source": "DS_Ch5.pdf Slide 35 (PDF P.18) [Algorithm 5-6 Full Queue]",
        "a": """<strong>【Linked Implementation 獨特探測寫法 (Alg 5-6)】</strong><br>
鏈結串列受限於作業系統剩餘的動態記憶體（Heap），因此 <code>fullQueue</code> 採「<strong>試配置探測法</strong>」：
<pre><code>if (allocate(tempPtr))          // 嘗試向系統動態配置一個節點
    recycle(tempPtr)            // ⚠️ 配置成功立刻回收！防止 Memory Leak
    return false                // 還有記憶體 → 佇列「未滿」
else
    return true                 // 配置失敗 → 記憶體耗盡，佇列「已滿」</code></pre>
⚠️ <strong>必考細節</strong>：試配置成功後<strong>務必立刻 <code>recycle(tempPtr)</code></strong> 且回傳 <strong><code>false</code></strong>（未滿），切勿把 <code>true/false</code> 寫反或忘記釋放！"""
    },
    {
        "id": "q35",
        "priority": 2,
        "ch": "Ch5",
        "q": "排隊理論 (Queuing Theory) 的核心目標、2 大輸入因子與 3 項預測指標（含 Response Time 公式）？",
        "source": "DS_Ch5.pdf Slide 38~44 (PDF P.19~22) [5-3 Queuing Theory / Figure 5-12]",
        "a": """<strong>【核心目標 (Slide 38 & 42)】</strong><br>
預測排隊系統效能的應用數學領域，目標是在「<strong>伺服器閒置浪費 (Idle Servers)</strong>」與「<strong>顧客漫長等待成本 (Waiting Customers)</strong>」間取得平衡。<br><br>
<strong>【2 大輸入因子 (Slide 40~41)】</strong>
<ol>
  <li><strong>到達率 (Arrival Rate)</strong>：顧客進入佇列的頻率（規律或隨機）。</li>
  <li><strong>平均服務時間 (Average Service Time)</strong>：伺服器處理單一顧客的平均耗時。</li>
</ol>
<strong>【3 項核心預測指標 (Slide 42~43)】</strong>
<ol>
  <li><strong>排隊等待時間 (Queue Time / Wait Time)</strong>：進入佇列到開始服務的時間。</li>
  <li><strong>平均與最大佇列長度 (Average / Maximum Queue Size)</strong>。</li>
  <li><strong>回應時間 (Response Time)</strong>：從踏入佇列到完成服務離開的總時間：
    <div style="text-align:center;margin:6px 0;font-weight:bold;color:#2563eb;">
    Response Time = Queue Time (Wait Time) + Service Time
    </div>
  </li>
</ol>"""
    },
    {
        "id": "q36",
        "priority": 2,
        "ch": "Ch5",
        "q": "在排隊理論中，如果「平均到達率」剛好等於「平均服務率」，為什麼系統仍會時而閒置、時而大排長龍？",
        "source": "DS_Ch5.pdf Slide 41 (PDF P.21) [5-3 Queuing Theory: Random Arrival & Service Time]",
        "a": """<strong>【隨機到達與隨機服務變動的直覺陷阱 (Slide 41)】</strong>
<ul>
  <li>現實世界中的顧客到達時間與服務耗時通常是<strong>隨機變動 (Random)</strong>，而非像工廠輸送帶般完美等距對齊。</li>
  <li>因此即使長期平均值相等，短時間內仍會出現「連續幾分鐘沒客人 → <strong>伺服器閒置</strong>」以及「多位客人同時連續湧入 → <strong>瞬間累積長隊伍</strong>」的波動現象。</li>
  <li>此外，只要<strong>到達率上升</strong>或<strong>平均服務時間拉長</strong>，排隊長度與等待時間皆會單調惡化。</li>
</ul>"""
    },
    {
        "id": "q37",
        "priority": 2,
        "ch": "Ch5",
        "q": "多佇列資料分類 (Categorizing Data, Alg 5-14~5-15) 的核心特性為何？它會把同組資料排序嗎？記憶體釋放有何注意？",
        "source": "DS_Ch5.pdf Slide 74~80 (PDF P.37~40) [5-4 Queue Applications: Categorizing Data]",
        "a": """<strong>【核心特性：保留原始相對順序（穩定分類，非排序！）】</strong>
<ul>
  <li>範例建立 4 條獨立佇列（<code>&lt;10</code>、<code>10~19</code>、<code>20~29</code>、<code>≥30</code>），透過 <code>if / elseif / else</code> 將資料 <code>enqueue</code> 進對應佇列。</li>
  <li><strong>⚠️ 考試陷阱 (Slide 75)</strong>：它<strong>絕不會</strong>將同一組內的數字由小到大排序！而是利用佇列的 <strong>FIFO</strong> 特性，<strong>完整保留同組資料原本在輸入序列中的先後順序</strong>（例如輸入 <code>3, 6, 9, 4, 5</code>，印出仍為 <code>3, 6, 9, 4, 5</code>，也是 Radix Sort 的基石）。</li>
  <li><strong>記憶體釋放原則 (Slide 77)</strong>：若分類印完程式即終止，可由 OS 回收；但若該程式是大型系統的子函式（之後仍須運行），<strong>必須呼叫 <code>destroyQueue</code> 釋放四條佇列</strong>以防 Memory Leak。</li>
</ul>"""
    },
    {
        "id": "q38",
        "priority": 2,
        "ch": "Ch7",
        "q": "非空樹的節點入度 (Indegree)、分支總數 E 與節點數 N 關係？以及「蘇教授講義版」節點度數 (Degree) 公式？",
        "source": "DS_Ch7.pdf Slide 3~6, 10 (PDF P.2~3, P.5) [7-1 Basic Tree Concepts: Degree, Indegree, Outdegree]",
        "a": """<strong>【入度與分支總數定律】</strong>
<ul>
  <li><strong>根節點 (Root)</strong>：<code>Indegree = 0</code>。</li>
  <li><strong>其餘每一個非根節點</strong>：<code>Indegree = 1</code>（保證從根到任意節點皆存在<strong>唯一路徑 Unique Path</strong>）。</li>
  <li><strong>分支（邊）數公式</strong>：因除根外每個節點各對應 1 條入邊，故任一非空樹必滿足 <strong><code>E = N - 1</code></strong>。</li>
</ul>
<strong>【⚠️ 蘇教授講義專用度數公式 (Slide 4)】</strong><br>
<div style="text-align:center;margin:6px 0;font-weight:bold;color:#dc2626;">
Degree(v) = Indegree(v) + Outdegree(v)
</div>
<strong>考場防坑</strong>：一般多數教材只算 <code>Outdegree</code>，但蘇教授 Slide 4 明寫 <code>Degree = Indegree + Outdegree</code>！因此非根葉節點依講義 <code>Outdegree = 0</code>，但總 <code>Degree = 1 + 0 = 1</code>（作答前看清題目問的是 Degree 還是 Outdegree）。"""
    },
    {
        "id": "q39",
        "priority": 2,
        "ch": "Ch7",
        "q": "7-1 樹術語精準定義：Leaf、Internal Node (講義版)、Level (起算值) 與 Height (高度公式)？",
        "source": "DS_Ch7.pdf Slide 7~11 (PDF P.4~6) [7-1 Leaf, Internal Node, Level, Height]",
        "a": """<ul>
  <li><strong>Leaf (葉節點)</strong>：<code>Outdegree = 0</code> 的節點（沒有任何子節點）。</li>
  <li><strong>Internal Node (內部節點，Slide 7 特別定義)</strong>：<strong>既非根節點 (Root) 也非葉節點 (Leaf)</strong> 的中間節點！</li>
  <li><strong>Level (層級，Slide 10)</strong>：節點距離根節點的邊數；<strong>根節點規定在 <code>Level 0</code></strong>，其子節點在 <code>Level 1</code>，以此類推。</li>
  <li><strong>Height (高度，Slide 11)</strong>：<strong>最深葉節點的 Level + 1</strong>（即最長路徑的節點數）。
    <ul>
      <li>單一節點（只有 Root）的樹：<code>Level = 0</code> → <strong><code>Height = 1</code></strong>。</li>
      <li>空樹 (Null Tree)：講義標註 <code>Height = -1 (0)</code>。</li>
    </ul>
  </li>
</ul>"""
    },
    {
        "id": "q40",
        "priority": 2,
        "ch": "Ch7",
        "q": "樹的是非題常客：同一層級 (Level) 的節點一定是兄弟 (Siblings) 嗎？單一節點算不算合法的子樹 (Subtree)？",
        "source": "DS_Ch7.pdf Slide 8~14 (PDF P.4~7) [7-1 Siblings & Recursive Definition of Subtree]",
        "a": """<ul>
  <li><strong>兄弟節點 vs. 同層級 (Slide 10)</strong>：
    <ul>
      <li><strong>兄弟 (Siblings) 必須擁有相同的父節點 (Same Parent)</strong>。</li>
      <li><strong>結論</strong>：兄弟節點<strong>必然</strong>位於同一層（Level），但位於同一層的節點<strong>不一定</strong>是兄弟（可能是不同父節點的堂兄弟）。</li>
    </ul>
  </li>
  <li><strong>子樹遞迴定義 (Slide 12~14)</strong>：
    <ul>
      <li>一棵樹要嘛是空樹，要嘛由一個根節點與零或多棵互不相交的子樹組成。</li>
      <li><strong>單一孤立節點（如葉節點）本身也是一棵合法的子樹</strong>！</li>
    </ul>
  </li>
</ul>"""
    },
    {
        "id": "q41",
        "priority": 2,
        "ch": "Ch7",
        "q": "7-5 一般樹 (General Tree) 的三種插入規則 (FIFO / LIFO / Key-Sequenced) 與唯一允許的刪除規則？",
        "source": "DS_Ch7.pdf Slide 62~67 (PDF P.31~34) [7-5 General Tree Insertions & Deletion]",
        "a": """<strong>【三種插入規則（給定目標父節點，以 LCRS 結構實作，Slide 62~66）】</strong>
<ol>
  <li><strong>FIFO Insertion (Slide 63)</strong>：將新節點插在該父節點之<strong>兄弟串列的尾端</strong>（沿 <code>right</code> 指標走到尾端接上，維持先後順序）。</li>
  <li><strong>LIFO Insertion (Slide 64)</strong>：直接插在<strong>兄弟串列的最前端</strong>，成為父節點新的第一個子節點（<code>newNode-&gt;right = parent-&gt;left; parent-&gt;left = newNode;</code>），耗時 <strong><code>O(1)</code></strong>！</li>
  <li><strong>Key-Sequenced Insertion (Slide 65~66)</strong>：從 <code>parent-&gt;left</code> 出發，沿 <code>right</code> 指標搜尋鍵值排序位置後插入。</li>
</ol>
<strong>【一般樹刪除安全規則 (Slide 67)】</strong><br>
<strong>只有葉節點 (Leaf Node) 可以被直接刪除</strong>！若欲刪除仍有子節點的節點，系統應回報錯誤並要求先刪除其所有子孫節點（或採後序遞迴先清空子樹再刪）。"""
    },

    # ============================================================
    # 第三優先：列舉題、結構比較表、邊界細節與易錯題型 (P3: 17 題)
    # ============================================================
    {
        "id": "q42",
        "priority": 3,
        "ch": "Ch3",
        "q": "3-5 串列陣列 (Array of Lists) 的結構定義、與二維稀疏陣列的對應關係及 3 大應用場景？",
        "source": "DS_Ch3.pdf Slide 89~92 (PDF P.45~46) [3-5 Array of Lists / Figure 3-20]",
        "a": """<ul>
  <li><strong>定義</strong>：元素型態為「鏈結串列表頭指標」的一維陣列（<code>Node* listArray[MAX];</code>），每格指向一條獨立串列。</li>
  <li><strong>二維陣列表示法 (Slide 90)</strong>：陣列每一格代表二維陣列的<strong>一列 (Row)</strong>，該串列的每個節點代表該列中的<strong>各欄 (Column)</strong>，極度適合列長不均或大量零元素的稀疏矩陣。</li>
  <li><strong>三大典型應用</strong>：
    <ol>
      <li>二維稀疏矩陣 / 變長表格（Multi-file input build）。</li>
      <li>全校各班學生名冊（陣列索引＝班級代碼）。</li>
      <li>雜湊表鏈結法（Separate Chaining）。</li>
    </ol>
  </li>
</ul>"""
    },
    {
        "id": "q43",
        "priority": 3,
        "ch": "Ch3",
        "q": "3-6 雙向環狀鏈結串列 (Doubly Circularly Linked List) 的指標對稱性與邊界處理優勢？",
        "source": "DS_Ch3.pdf Slide 97 (PDF P.49) [3-6 Doubly Circularly Linked List]",
        "a": """<ul>
  <li><strong>首尾指標對稱性</strong>：
    <ul>
      <li>首節點的 <code>prev</code>（backward pointer）指向<strong>尾節點 (rear)</strong>。</li>
      <li>尾節點的 <code>next</code>（forward pointer）指向<strong>首節點 (head)</strong>。</li>
    </ul>
  </li>
  <li><strong>優勢</strong>：整個串列形成閉合對稱雙向環，<strong>不存在任何 <code>NULL</code> 指標</strong>，插入與刪除操作不需針對首尾端點做特殊 <code>NULL</code> 判斷。</li>
</ul>"""
    },
    {
        "id": "q44",
        "priority": 3,
        "ch": "Ch3",
        "q": "雙向鏈結串列相較單向串列的 2 大優點與 2 大缺點？其 Head Structure 中 rear 指標的角色？",
        "source": "DS_Ch3.pdf Slide 95~98 (PDF P.48~49) [3-6 Doubly Linked Lists / Figure 3-22]",
        "a": """<ul>
  <li><strong>兩大優點</strong>：
    <ol>
      <li>支援<strong>雙向走訪</strong>（向前 <code>next</code> 與向後 <code>prev</code> 皆為 <code>O(1)</code>）。</li>
      <li>已知目標節點指標 <code>pCur</code> 時，可直接透過 <code>pCur-&gt;prev</code> 在 <strong><code>O(1)</code></strong> 完成刪除，無需重頭找前驅。</li>
    </ol>
  </li>
  <li><strong>兩大缺點</strong>：
    <ol>
      <li>每個節點額外多消耗 1 個指標空間（<code>prev</code>）。</li>
      <li>插入與刪除需維護多達 4 個指標，邏輯較複雜且易出錯。</li>
    </ol>
  </li>
  <li><strong>Head Structure 中 <code>rear</code> 的角色 (Slide 96)</strong>：Head 含 <code>count</code>, <code>head</code>, <code>rear</code>；其中 <code>rear</code> 雖非強制必備，但能大幅簡化尾端操作與反向走訪效率。</li>
</ul>"""
    },
    {
        "id": "q45",
        "priority": 3,
        "ch": "Ch3",
        "q": "3-4 Remove Node (Alg 3-14) 的執行步驟與先執行 searchList 驗證存在性的回傳值意義？",
        "source": "DS_Ch3.pdf Slide 75~76 (PDF P.38) [Algorithm 3-14 Remove Node]",
        "a": """<strong>【Remove Node (Alg 3-14) 流程】</strong>
<ol>
  <li>輸入欲刪除的目標鍵值（Target Key）。</li>
  <li>呼叫 <code>searchList</code> 定位目標節點（<code>pLoc</code>）及其前驅指標（<code>pPre</code>），並驗證目標是否確實存在於串列中（Statement 2）。</li>
  <li>若存在：呼叫 <code>deleteNode</code> 執行指標重接與記憶體釋放，並回傳 <strong><code>true</code></strong>。</li>
  <li>若不存在：不執行刪除，直接回傳 <strong><code>false</code></strong> 通知呼叫端查無此鍵值。</li>
</ol>"""
    },
    {
        "id": "q46",
        "priority": 3,
        "ch": "Ch4",
        "q": "如何快速判斷一組出棧序列是否合法？n 個相異元素的合法出棧排列總數公式 (Catalan Number)？",
        "source": "DS_Ch4.pdf Slide 3~13 延伸核心考題 [4-1 Stack LIFO & Catalan Number]",
        "a": """<strong>【快速判斷違法出棧序列口訣】</strong><br>
當某個元素 <code>x</code> 出棧時，<strong>所有比 <code>x</code> 更早入棧且尚未出棧的元素，之後出棧的順序必須嚴格「由大到小遞減」</strong>！<br>
<em>例</em>：輸入 <code>1, 2, 3, 4</code> → <code>4, 3, 1, 2</code> <strong>非法</strong>（4, 3 出棧後，2 必壓在 1 上面，絕不可能先出 1 再出 2）。<br><br>
<strong>【卡特蘭數公式 (Catalan Number)】</strong><br>
<div style="text-align:center;margin:6px 0;font-weight:bold;color:#2563eb;">
C_n = [1 / (n + 1)] × C(2n, n)
</div>
<ul>
  <li><code>n = 3</code>：<code>C_3 = (1/4) × C(6,3) = 20 / 4 = 5</code> 種（唯一非法為 <code>3, 1, 2</code>）。</li>
  <li><code>n = 4</code>：<code>C_4 = (1/5) × C(8,4) = 70 / 5 = 14</code> 種。</li>
</ul>"""
    },
    {
        "id": "q47",
        "priority": 3,
        "ch": "Ch4",
        "q": "Array Stack vs. Linked Stack 的 5 大維度全方位比較？Array Stack 的 top = -1 慣例操作？",
        "source": "DS_Ch4.pdf Slide 14~37, 81~84 (PDF P.7~19, P.41~42) [4-2 & 4-5 Stack Implementations]",
        "a": """<strong>【5 大維度對比】</strong>
<ol>
  <li><strong>Push / Pop 時間複雜度</strong>：兩者皆為 <strong><code>O(1)</code></strong>。</li>
  <li><strong>容量限制</strong>：Array 有固定上限易 <strong>Overflow</strong>；Linked 動態配置，RAM 未耗盡不溢位。</li>
  <li><strong>空間開銷</strong>：Array 預配置可能閒置浪費；Linked 每節點多 1 個 <code>next</code> 指標。</li>
  <li><strong>Cache 局部性</strong>：Array 記憶體連續，<strong>CPU Cache 命中率高</strong>；Linked 節點分散。</li>
  <li><strong>適用場合</strong>：最大容量已知用 Array；大小未知或變動劇烈用 Linked。</li>
</ol>
<strong>【Array Stack 慣例 <code>top = -1</code> 操作】</strong>
<ul>
  <li><strong>空</strong>：<code>top == -1</code>；<strong>滿</strong>：<code>top == MAX - 1</code>；<strong>元素個數</strong>：<code>top + 1</code>。</li>
  <li><strong>Push</strong>：<code>data[++top] = item;</code>；<strong>Pop</strong>：<code>item = data[top--];</code>。</li>
</ul>"""
    },
    {
        "id": "q48",
        "priority": 3,
        "ch": "Ch4",
        "q": "系統呼叫堆疊 (Call Stack) 中，每次呼叫函式動態配置的活動紀錄 (Activation Record / Stack Frame) 包含哪 4 項核心內容？",
        "source": "DS_Ch4.pdf 4-3 延伸系統觀念 [Call Stack & Activation Record]",
        "a": """活動紀錄（Stack Frame）是在<strong>程式執行時期 (Run Time)</strong> 呼叫函式瞬間動態配置於 Stack 段（絕非編譯期預先配置），包含 4 項內容：
<ol>
  <li><strong>函式傳入參數 (Parameters)</strong>。</li>
  <li><strong>區域變數 (Local Variables)</strong>（函式返回即自動銷毀）。</li>
  <li><strong>返回位址 (Return Address)</strong>（指示函式結束後 CPU 應跳回哪一行指令繼續執行）。</li>
  <li><strong>前一個 Frame 的基底指標 (Saved Frame Pointer)</strong>。</li>
</ol>
⚠️ 遞迴若缺少終止條件（Base Case），會無止盡壓入 Stack Frame 導致 <strong>Stack Overflow</strong> 崩潰。"""
    },
    {
        "id": "q49",
        "priority": 3,
        "ch": "Ch4",
        "q": "講義列舉 Backtracking 回溯法常見於哪 3 大應用領域？次方運算子 ^ 在中序轉後序中為何具特殊性？",
        "source": "DS_Ch4.pdf Slide 67 (PDF P.34) [Backtracking] & Slide 54~62 [Operator Associativity]",
        "a": """<strong>【Backtracking 三大常見應用領域 (Slide 67 列舉)】</strong>
<ol>
  <li><strong>Computer gaming</strong>（電腦遊戲／棋類 AI）</li>
  <li><strong>Decision analysis</strong>（決策分析）</li>
  <li><strong>Expert systems</strong>（專家系統）</li>
</ol>
<strong>【次方運算子 <code>^</code> 的特殊性】</strong><br>
加減乘除皆為<strong>左結合 (Left-to-Right)</strong>，故當棧頂與新進入運算子優先權相等時必須 Pop；但次方 <code>^</code> 是<strong>右結合 (Right-to-Left)</strong>（例：<code>2^3^2 = 2^(3^2) = 512</code>），因此 <code>^</code> 的進入優先權 <code>ICP</code> 必須高於棧內優先權 <code>ISP</code>，遇到連續 <code>^</code> 時<strong>不 Pop 直接 Push</strong>！"""
    },
    {
        "id": "q50",
        "priority": 3,
        "ch": "Ch5",
        "q": "Stack (堆疊) 與 Queue (佇列) 在 5 大維度上的全方位差異比較？",
        "source": "DS_Ch5.pdf Slide 3~12 (PDF P.2~6) [5-1 Queue vs. Stack]",
        "a": """<ol>
  <li><strong>存取準則</strong>：Stack 為 <strong>LIFO</strong>（後進先出）；Queue 為 <strong>FIFO</strong>（先進先出）。</li>
  <li><strong>維護端點數</strong>：Stack 僅需 1 個端點（<code>top</code>）；Queue 必須同時維護 2 個端點（<code>front</code> 與 <code>rear</code>）。</li>
  <li><strong>唯讀檢視操作</strong>：Stack 僅 <code>stackTop()</code>；Queue 同時提供 <code>queueFront()</code> 與 <code>queueRear()</code>。</li>
  <li><strong>輸出序列唯一性</strong>：固定輸入 <code>1, 2, 3</code>，Stack 可排出 5 種合法序列（Catalan 數）；Queue <strong>唯一</strong>只能輸出 <code>1, 2, 3</code>。</li>
  <li><strong>典型樹走訪應用</strong>：Stack 用於 <strong>DFS</strong>（前/中/後序）；Queue 用於 <strong>BFS</strong>（層序走訪）。</li>
</ol>"""
    },
    {
        "id": "q51",
        "priority": 3,
        "ch": "Ch5",
        "q": "排隊理論中「單伺服器佇列 (Single-Server)」vs.「多伺服器佇列 (Multi-Server)」差異與決策評估實例？",
        "source": "DS_Ch5.pdf Slide 38~43 (PDF P.19~22) [5-3 Single-Server vs. Multi-Server Queues]",
        "a": """<ul>
  <li><strong>Single-Server Queue（單伺服器佇列）</strong>：同一時間最多只能服務 1 位顧客（例：單一結帳窗口、單核 CPU 排程）。</li>
  <li><strong>Multi-Server Queue（多伺服器佇列）</strong>：後方有多個服務窗口可同時並行服務多位顧客（例：銀行多行員窗口、多核心 CPU）。</li>
  <li><strong>管理決策實務應用 (Slide 43)</strong>：可用排隊模型預測改善方案效益，例如評估「若導入自動化系統讓平均服務時間縮短 15%，銀行可以精簡幾位行員而不增加顧客等待時間？」</li>
</ul>"""
    },
    {
        "id": "q52",
        "priority": 3,
        "ch": "Ch5",
        "q": "taffySimulation 單伺服器模擬維護哪 4 個資料結構？初始設 startTime = 0, svcTime = 0 的啟動巧思為何？",
        "source": "DS_Ch5.pdf Slide 52~56, 69 (PDF P.26~28, P.35) [Figure 5-13 Simulation Data Structures & Alg 5-11]",
        "a": """<strong>【4 個核心資料結構 (Figure 5-13, Slide 52~56)】</strong>
<ol>
  <li><code>head</code>：佇列頭節點（<code>front, rear, count</code>）。</li>
  <li><code>node</code>：排隊顧客節點（<code>custNum, arriveTime, next</code>）。</li>
  <li><code>custStatus</code>：當前櫃檯服務中顧客狀態（<code>custNum, arriveTime, startTime, svcTime</code>）。</li>
  <li><code>simStats</code>：累計報表統計（<code>numCust, totSvcTime, totWaitTime, maxQueueSize</code>）。</li>
</ol>
<strong>【初始化 <code>startTime = 0, svcTime = 0</code> 的啟動巧思 (Slide 69)】</strong><br>
代入 <code>serverFree</code> 閒置判斷式 <code>clock &gt; startTime + svcTime - 1</code>，得 <code>0 + 0 - 1 = -1</code>。模擬從 <code>clock = 1</code> 開始，<code>1 &gt; -1</code> 立即成立，使系統不必寫額外的「第一位客人特例」就能自動判定櫃檯閒置並開始服務！"""
    },
    {
        "id": "q53",
        "priority": 3,
        "ch": "Ch5",
        "q": "taffySimulation 中 newCustomer 的顧客到達機率如何以亂數實作？模擬結束報表如何計算兩大平均時間？",
        "source": "DS_Ch5.pdf Slide 65~68, 73 (PDF P.33~34, P.37) [Alg 5-10 newCustomer & Alg 5-13 printStats]",
        "a": """<ul>
  <li><strong>新客到達亂數公式 (Alg 5-10, Slide 65~67)</strong>：產生 <code>(rand() % 4) + 1</code>（1~4 均勻亂數），若等於 <code>4</code> 代表本分鐘有新客到來 → 每分鐘有 <strong>25%（1/4）</strong> 機率新客入隊（平均每 4 分鐘來 1 人）。</li>
  <li><strong>模擬報表兩大平均公式 (Alg 5-13, Slide 73)</strong>：
    <ul>
      <li><code>avrgSvcTime = totSvcTime / numCust</code>（平均服務時間）</li>
      <li><code>avrgWaitTime = totWaitTime / numCust</code>（平均等待時間）</li>
    </ul>
  </li>
</ul>"""
    },
    {
        "id": "q54",
        "priority": 3,
        "ch": "Ch7",
        "q": "7-1 樹的括號標記法 (Parenthetical Listing, Alg 7-1) 的編碼與還原規則？",
        "source": "DS_Ch7.pdf Slide 16~17 (PDF P.8~9) [7-1 Parenthetical Listing / Algorithm 7-1]",
        "a": """<strong>【括號標記規則】</strong>
<ul>
  <li>寫出父節點名稱後，以一對括號 <code>( ... )</code> 包住其所有子節點（與子樹）。</li>
  <li><strong>左括號 <code>(</code></strong>：代表進入<strong>下一層（子樹）</strong>。</li>
  <li><strong>右括號 <code>)</code></strong>：代表結束目前子樹，<strong>退回上一層（父層）</strong>。</li>
</ul>
<strong>【快速還原範例】</strong><br>
<code>A ( B ( E F ) C G ( H ) )</code> → 根 <code>A</code>（L0）有 3 子 <code>B, C, G</code>（L1）；<code>B</code> 有子 <code>E, F</code>（L2）；<code>G</code> 有子 <code>H</code>（L2）。葉節點為 <code>E, F, C, H</code>，高度 ＝ <code>2 + 1 = 3</code>。"""
    },
    {
        "id": "q55",
        "priority": 3,
        "ch": "Ch7",
        "q": "二元樹 DFS 與 BFS 走訪的時間複雜度、輔助空間複雜度差異 (O(H) vs. O(W)) 與各自實務用途？",
        "source": "DS_Ch7.pdf Slide 28~48 (PDF P.14~24) [7-3 Binary Tree Traversals]",
        "a": """設節點數為 <code>N</code>、樹高為 <code>H</code>、最大層寬為 <code>W</code>：
<ul>
  <li><strong>時間複雜度</strong>：DFS（Pre/In/Post）與 BFS 皆為 <strong><code>O(N)</code></strong>（每節點恰好拜訪一次）。</li>
  <li><strong>輔助空間複雜度</strong>：
    <ul>
      <li><strong>DFS (Stack)</strong>：<strong><code>O(H)</code></strong>（平衡樹僅 <code>O(log N)</code>；最差偏斜樹 <code>O(N)</code>）。</li>
      <li><strong>BFS (Queue)</strong>：<strong><code>O(W)</code></strong>（滿二元樹最後一層寬度約 <code>N/2</code>，最差 <code>O(N)</code>）。</li>
    </ul>
  </li>
  <li><strong>經典實務用途對照</strong>：
    <ul>
      <li>Preorder：複製樹結構；Inorder：BST 排序輸出；Postorder：安全刪除/釋放整棵樹（先刪子再刪父）；BFS：逐層印出、無權重最短路徑。</li>
    </ul>
  </li>
</ul>"""
    },
    {
        "id": "q56",
        "priority": 3,
        "ch": "Ch7",
        "q": "為什麼僅給定「前序 (Preorder) + 後序 (Postorder)」序列，無法唯一還原一棵二元樹？請舉最小反例。",
        "source": "DS_Ch7.pdf Slide 31~44 延伸核心定理 [7-3 Binary Tree Reconstruction]",
        "a": """<strong>【核心原因】</strong><br>
前序（<code>NLR</code>）與後序（<code>LRN</code>）都能鎖定根節點 <code>N</code>，但當某節點<strong>只有一個子節點</strong>時，兩者都無法判斷該子節點究竟是「左子」還是「右子」（必須靠中序 <code>LNR</code> 中根節點的位置把左右子樹切開）。<br><br>
<strong>【2 節點最小反例】</strong>
<ul>
  <li>樹 1：根 <code>A</code>，<strong>左子</strong> <code>B</code> → Preorder = <code>AB</code>、Postorder = <code>BA</code>。</li>
  <li>樹 2：根 <code>A</code>，<strong>右子</strong> <code>B</code> → Preorder = <code>AB</code>、Postorder = <code>BA</code>。</li>
</ul>
兩棵不同結構的二元樹卻擁有完全相同的前序與後序序列！"""
    },
    {
        "id": "q57",
        "priority": 3,
        "ch": "Ch7",
        "q": "定長編碼 (ASCII / EBCDIC) 各佔幾位元、有何缺點？為何霍夫曼「前綴碼 (Prefix Code)」解碼絕無歧義？",
        "source": "DS_Ch7.pdf Slide 68~70 (PDF P.34~35) [7-6 Huffman Code: Fixed-Length vs. Variable-Length]",
        "a": """<ul>
  <li><strong>定長編碼 (Fixed-Length Code, Slide 68)</strong>：
    <ul>
      <li><strong>ASCII</strong>：固定 <strong>7 bits</strong> / 字元；<strong>EBCDIC</strong>：固定 <strong>8 bits</strong> / 字元。</li>
      <li><strong>缺點</strong>：高頻字母（如 <code>E</code>）與罕見字母（如 <code>Z</code>）耗費相同位元數，浪費儲存與傳輸頻寬。</li>
    </ul>
  </li>
  <li><strong>霍夫曼前綴碼 (Prefix Code) 無歧義原因</strong>：所有原始字元都嚴格位於霍夫曼樹的<strong>葉節點</strong>上，不會出現在通往其他字元的內部路徑上，因此<strong>任一字元的編碼絕不會是另一字元編碼的前綴 (Prefix)</strong>，解碼時由根往下走抵達葉子即可唯一切分還原，屬於<strong>無失真壓縮 (Lossless Compression)</strong>。</li>
</ul>"""
    },
    {
        "id": "q58",
        "priority": 3,
        "ch": "Ch7",
        "q": "霍夫曼樹三大是非題必考性質：(1) 編碼字串是否唯一？(2) 最小 WPL 是否唯一？(3) 樹中會不會出現出度為 1 的節點？",
        "source": "DS_Ch7.pdf Slide 71~76 (PDF P.36~38) [7-6 Huffman Tree Properties]",
        "a": """<ol>
  <li><strong>編碼字串是否唯一？</strong> → <strong>不必然唯一！</strong>（因左右子樹可互換，或相同權重節點的挑選順序不同，可能產生多種不同但等價的最佳編碼）。</li>
  <li><strong>最小加權路徑長度 (WPL) 是否唯一？</strong> → <strong>永遠唯一！</strong>（任何合法建構出的霍夫曼樹皆具相同的最小總編碼位元數）。</li>
  <li><strong>會不會出現出度 (Outdegree) 為 1 的節點？</strong> → <strong>絕不會！</strong>（因每次合併都恰好挑 2 個節點，所有內部節點出度必為 2，所有字元節點出度為 0，故總節點數恆為 <code>2k - 1</code>）。</li>
</ol>"""
    }
]

print(f"Total final exam items: {len(items)}")

# Verify chapter and priority counts
ch_counts = {}
p_counts = {1: 0, 2: 0, 3: 0}
for it in items:
    ch_counts[it["ch"]] = ch_counts.get(it["ch"], 0) + 1
    p_counts[it["priority"]] += 1

print("Chapter counts:", ch_counts)
print("Priority counts:", p_counts)

# ============================================================
# Generate Interactive HTML
# ============================================================
html_template = """<!DOCTYPE html>
<html lang="zh-TW">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>DS 期末背誦表 · 資料結構期末核心考點速記卡 (Ch3~Ch5, Ch7)</title>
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
      --success-light: #ecfdf5;
      --accent-ch3: #8b5cf6;
      --accent-ch4: #e11d48;
      --accent-ch5: #d97706;
      --accent-ch7: #059669;
      --badge-bg: #f1f5f9;
      --badge-text: #475569;
      --code-bg: #0f172a;
      --code-text: #f8fafc;
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    body {
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, "PingFang TC", "Microsoft JhengHei", sans-serif;
      background: var(--bg);
      color: var(--text);
      line-height: 1.55;
      padding: 32px 16px 80px 16px;
    }

    .container {
      max-width: 980px;
      margin: 0 auto;
    }

    /* Header */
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
      gap: 10px 18px;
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

    /* Sticky Controls Toolbar */
    .toolbar-wrapper {
      position: sticky;
      top: 12px;
      z-index: 50;
      background: rgba(248, 250, 252, 0.96);
      backdrop-filter: blur(8px);
      padding: 12px 0 16px 0;
      border-bottom: 1px solid rgba(226, 232, 240, 0.8);
      margin-bottom: 24px;
    }

    .controls-row {
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
      align-items: center;
      margin-bottom: 12px;
    }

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

    .btn:hover {
      background: #f1f5f9;
      border-color: var(--border-hover);
    }

    .btn.active {
      background: var(--primary);
      color: #ffffff;
      border-color: var(--primary);
      font-weight: 600;
    }

    .btn-ch.active[data-ch="Ch3"] { background: var(--accent-ch3); border-color: var(--accent-ch3); }
    .btn-ch.active[data-ch="Ch4"] { background: var(--accent-ch4); border-color: var(--accent-ch4); }
    .btn-ch.active[data-ch="Ch5"] { background: var(--accent-ch5); border-color: var(--accent-ch5); }
    .btn-ch.active[data-ch="Ch7"] { background: var(--accent-ch7); border-color: var(--accent-ch7); }

    .search-box {
      flex: 1;
      min-width: 180px;
      position: relative;
    }

    .search-input {
      width: 100%;
      padding: 7px 14px 7px 32px;
      font-size: 13.5px;
      border-radius: 20px;
      border: 1px solid var(--border);
      background: #ffffff;
      outline: none;
      transition: border 0.15s;
    }

    .search-input:focus {
      border-color: var(--primary);
      box-shadow: 0 0 0 2px rgba(37, 99, 235, 0.15);
    }

    .search-icon {
      position: absolute;
      left: 11px;
      top: 50%;
      transform: translateY(-50%);
      color: #94a3b8;
      font-size: 13px;
      pointer-events: none;
    }

    /* Progress Bar */
    .progress-container {
      display: flex;
      align-items: center;
      gap: 12px;
      font-size: 13px;
      font-weight: 500;
      color: #475569;
    }

    .progress-bar-bg {
      flex: 1;
      height: 8px;
      background: #e2e8f0;
      border-radius: 999px;
      overflow: hidden;
    }

    .progress-bar-fill {
      height: 100%;
      width: 0%;
      background: linear-gradient(90deg, #3b82f6, #10b981);
      border-radius: 999px;
      transition: width 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    }

    .btn-reset {
      font-size: 12px;
      color: #64748b;
      background: none;
      border: none;
      cursor: pointer;
      text-decoration: underline;
      padding: 0 4px;
    }
    .btn-reset:hover { color: #dc2626; }

    /* Sections */
    .section-block {
      margin-bottom: 36px;
    }

    .section-header {
      display: flex;
      flex-wrap: wrap;
      align-items: baseline;
      gap: 10px;
      margin-bottom: 12px;
      padding-bottom: 6px;
      border-bottom: 2px solid #e2e8f0;
    }

    .section-title {
      font-size: 18px;
      font-weight: 700;
      color: #0f172a;
    }

    .section-desc {
      font-size: 13px;
      color: #64748b;
    }

    .section-badge-counter {
      font-size: 12px;
      font-weight: 600;
      padding: 2px 8px;
      border-radius: 12px;
      background: #e2e8f0;
      color: #475569;
      margin-left: auto;
    }

    /* Card List */
    .card-list {
      display: flex;
      flex-direction: column;
      gap: 8px;
    }

    .card {
      background: var(--card-bg);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 12px 16px;
      transition: all 0.15s ease;
      position: relative;
    }

    .card:hover {
      border-color: var(--border-hover);
      box-shadow: 0 2px 4px rgba(0, 0, 0, 0.04);
    }

    .card.memorized {
      background: #f8fafc;
      border-color: #cbd5e1;
      opacity: 0.85;
    }

    .card.memorized .card-question {
      color: #64748b;
    }

    .card-top {
      display: flex;
      align-items: center;
      gap: 12px;
      cursor: pointer;
    }

    .q-num {
      font-size: 12px;
      font-weight: 700;
      color: #64748b;
      min-width: 30px;
      flex-shrink: 0;
    }

    .ch-badge {
      font-size: 11px;
      font-weight: 700;
      padding: 2px 8px;
      border-radius: 6px;
      flex-shrink: 0;
      letter-spacing: 0.3px;
    }

    .ch-badge.Ch3 { background: #ede9fe; color: #5b21b6; }
    .ch-badge.Ch4 { background: #ffe4e6; color: #9f1239; }
    .ch-badge.Ch5 { background: #fef3c7; color: #92400e; }
    .ch-badge.Ch7 { background: #d1fae5; color: #065f46; }

    .card-question {
      flex: 1;
      font-size: 14.5px;
      font-weight: 600;
      color: #1e293b;
      line-height: 1.45;
      user-select: text;
    }

    .card-actions {
      display: flex;
      align-items: center;
      gap: 10px;
      flex-shrink: 0;
    }

    .reveal-btn {
      font-size: 12px;
      font-weight: 500;
      color: var(--primary);
      background: #eff6ff;
      border: 1px solid #dbeafe;
      padding: 4px 10px;
      border-radius: 6px;
      cursor: pointer;
      transition: background 0.15s;
    }

    .reveal-btn:hover {
      background: #dbeafe;
    }

    .check-btn {
      width: 24px;
      height: 24px;
      border-radius: 50%;
      border: 2px solid #cbd5e1;
      background: #ffffff;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: center;
      transition: all 0.15s ease;
      padding: 0;
      color: transparent;
    }

    .check-btn:hover {
      border-color: #10b981;
    }

    .card.memorized .check-btn {
      background: #10b981;
      border-color: #10b981;
      color: #ffffff;
    }

    /* Answer Box */
    .card-answer {
      margin-top: 12px;
      padding-top: 12px;
      border-top: 1px dashed #e2e8f0;
      font-size: 13.5px;
      color: #334155;
      line-height: 1.65;
      display: none;
    }

    .card-answer.visible {
      display: block;
      animation: fadeIn 0.15s ease-out;
    }

    @keyframes fadeIn {
      from { opacity: 0; transform: translateY(-4px); }
      to { opacity: 1; transform: translateY(0); }
    }

    .card-answer ul, .card-answer ol {
      padding-left: 20px;
      margin: 6px 0;
    }

    .card-answer li {
      margin-bottom: 4px;
    }

    .card-answer code {
      font-family: Consolas, Monaco, "Courier New", monospace;
      font-size: 12.5px;
      background: #f1f5f9;
      color: #0f172a;
      padding: 1px 5px;
      border-radius: 4px;
      border: 1px solid #e2e8f0;
    }

    .card-answer pre {
      background: #0f172a;
      color: #f8fafc;
      padding: 10px 14px;
      border-radius: 6px;
      font-family: Consolas, Monaco, "Courier New", monospace;
      font-size: 12px;
      overflow-x: auto;
      margin: 8px 0;
      line-height: 1.5;
    }

    .card-answer pre code {
      background: none;
      color: inherit;
      padding: 0;
      border: none;
    }

    /* Source Tag Styling */
    .source-tag {
      display: flex;
      align-items: flex-start;
      gap: 8px;
      background: #f8fafc;
      border-left: 3px solid #3b82f6;
      border-radius: 4px;
      padding: 7px 12px;
      margin-bottom: 12px;
      font-size: 12px;
      line-height: 1.5;
      color: #334155;
    }

    .source-tag .source-icon {
      font-size: 13px;
      flex-shrink: 0;
      line-height: 1.4;
    }

    .source-tag .source-label {
      font-weight: 700;
      color: #1e293b;
      flex-shrink: 0;
    }

    /* Print styling */
    @media print {
      body { padding: 0; background: #ffffff; }
      .toolbar-wrapper, .check-btn, .reveal-btn { display: none !important; }
      .card-answer { display: block !important; }
      .card { break-inside: avoid; border: 1px solid #ccc; box-shadow: none; margin-bottom: 12px; }
    }
  </style>
</head>
<body>
  <div class="container">
    <!-- Header -->
    <div class="breadcrumbs">資料結構 (Data Structures) · 115-1 期末考 · CH3 (3-4~3-6) · CH4 · CH5 · CH7</div>
    <h1 class="title">DS 期末背誦表</h1>
    <div class="exam-banner">
      <span>🗓️ 考試時間：2026-12-18 (五) 09:00</span>
      <span>📚 範圍：Ch3 (3-4~3-6)、Ch4、Ch5、Ch7</span>
      <span>⛔ Ch6 (Recursion) 不列入範圍</span>
      <span>⚠️ 禁帶計算機／字典、不可用鉛筆作答</span>
    </div>
    <div class="description">
      只收錄「<strong>考卷上要寫出來與最易踩坑</strong>」的核心內容：指標操作順序、講義勘誤、必背公式、算式推演、模擬邊界與蘇教授講義專屬定義。由上到下依優先順序排列，<strong>第一區（21 題）沒背熟前請勿往下跳</strong>。<br>
      開啟「<strong>遮住答案</strong>」後先在腦中默背或紙上默寫，再點擊展開對照；背熟按右側圓圈打勾（進度自動存於本機瀏覽器）。
    </div>

    <!-- Controls -->
    <div class="toolbar-wrapper">
      <div class="controls-row">
        <button class="btn active" id="btnToggleHide" onclick="toggleHideAll()">遮住答案</button>
        <button class="btn" id="btnToggleHideMemorized" onclick="toggleHideMemorized()">隱藏已背熟</button>
        <span style="border-left: 1px solid #cbd5e1; height: 20px; margin: 0 4px;"></span>
        <button class="btn btn-ch active" data-ch="all" onclick="filterChapter('all')">全部 (<span id="countAll">__TOTAL__</span>)</button>
        <button class="btn btn-ch" data-ch="Ch3" onclick="filterChapter('Ch3')">Ch3 (<span id="countCh3">__C3__</span>)</button>
        <button class="btn btn-ch" data-ch="Ch4" onclick="filterChapter('Ch4')">Ch4 (<span id="countCh4">__C4__</span>)</button>
        <button class="btn btn-ch" data-ch="Ch5" onclick="filterChapter('Ch5')">Ch5 (<span id="countCh5">__C5__</span>)</button>
        <button class="btn btn-ch" data-ch="Ch7" onclick="filterChapter('Ch7')">Ch7 (<span id="countCh7">__C7__</span>)</button>

        <div class="search-box">
          <span class="search-icon">🔍</span>
          <input type="text" class="search-input" id="searchInput" placeholder="搜尋考點、公式、演算法或頁碼..." oninput="filterSearch()">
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

    <!-- Priority 1 -->
    <div class="section-block" id="secP1">
      <div class="section-header">
        <h2 class="section-title">🔥 第一優先：高頻必考大題、核心演算法與指標／名詞陷阱</h2>
        <span class="section-desc">配分最高、必考手寫／計算大題、蘇教授特別強調之勘誤與邊界陷阱</span>
        <span class="section-badge-counter" id="badgeP1">0 / __P1__</span>
      </div>
      <div class="card-list" id="listP1"></div>
    </div>

    <!-- Priority 2 -->
    <div class="section-block" id="secP2">
      <div class="section-header">
        <h2 class="section-title">⭐ 第二優先：簡答定義題、必背英文關鍵詞與核心規格</h2>
        <span class="section-desc">名詞解釋、演算法設計決策、操作清單與講義專屬定義</span>
        <span class="section-badge-counter" id="badgeP2">0 / __P2__</span>
      </div>
      <div class="card-list" id="listP2"></div>
    </div>

    <!-- Priority 3 -->
    <div class="section-block" id="secP3">
      <div class="section-header">
        <h2 class="section-title">💡 第三優先：列舉題、結構對比、邊界細節與是非題常客</h2>
        <span class="section-desc">全方位優缺點比較、複雜度對照與選擇／是非易錯細節</span>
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
        const saved = localStorage.getItem('ds_final_recitation_checks_v1');
        if (saved) checkedState = JSON.parse(saved);
      } catch (e) {
        checkedState = {};
      }
    }

    function saveStorage() {
      try {
        localStorage.setItem('ds_final_recitation_checks_v1', JSON.stringify(checkedState));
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
            <div class="answer-content">
              ${item.a}
            </div>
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
      let visibleCountP1 = 0, visibleCountP2 = 0, visibleCountP3 = 0;

      items.forEach(item => {
        const card = document.getElementById(`card-${item.id}`);
        const isMemorized = !!checkedState[item.id];
        const matchCh = (currentChapter === 'all' || item.ch === currentChapter);
        const matchMem = (!hideMemorized || !isMemorized);
        let matchSearch = true;

        if (searchQuery) {
          const rawText = (item.q + ' ' + item.a + ' ' + item.ch + ' ' + (item.source || '')).toLowerCase();
          matchSearch = rawText.includes(searchQuery);
        }

        const isVisible = matchCh && matchMem && matchSearch;
        card.style.display = isVisible ? 'block' : 'none';

        if (isVisible) {
          if (item.priority === 1) visibleCountP1++;
          else if (item.priority === 2) visibleCountP2++;
          else visibleCountP3++;
        }
      });

      document.getElementById('secP1').style.display = visibleCountP1 > 0 ? 'block' : 'none';
      document.getElementById('secP2').style.display = visibleCountP2 > 0 ? 'block' : 'none';
      document.getElementById('secP3').style.display = visibleCountP3 > 0 ? 'block' : 'none';
    }

    function updateProgress() {
      const total = items.length;
      let memorizedCount = 0;
      let memP1 = 0, totP1 = 0;
      let memP2 = 0, totP2 = 0;
      let memP3 = 0, totP3 = 0;

      items.forEach(item => {
        const isMem = !!checkedState[item.id];
        if (isMem) memorizedCount++;
        if (item.priority === 1) { totP1++; if (isMem) memP1++; }
        else if (item.priority === 2) { totP2++; if (isMem) memP2++; }
        else { totP3++; if (isMem) memP3++; }
      });

      const pct = Math.round((memorizedCount / total) * 100);
      document.getElementById('progressText').textContent = `${memorizedCount} / ${total} 背熟 (${pct}%)`;
      document.getElementById('progressBar').style.width = `${pct}%`;
      document.getElementById('badgeP1').textContent = `${memP1} / ${totP1}`;
      document.getElementById('badgeP2').textContent = `${memP2} / ${totP2}`;
      document.getElementById('badgeP3').textContent = `${memP3} / ${totP3}`;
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
    .replace("__C3__", str(ch_counts.get("Ch3", 0)))
    .replace("__C4__", str(ch_counts.get("Ch4", 0)))
    .replace("__C5__", str(ch_counts.get("Ch5", 0)))
    .replace("__C7__", str(ch_counts.get("Ch7", 0)))
    .replace("__P1__", str(p_counts[1]))
    .replace("__P2__", str(p_counts[2]))
    .replace("__P3__", str(p_counts[3]))
)

out_dir = "c:/Users/Cupid/Downloads/Study-space/Study_Materials/資料結構"
html_path = os.path.join(out_dir, "DS_期末背誦表.html")
with open(html_path, "w", encoding="utf-8") as f:
    f.write(html_final)

print(f"Generated: {html_path}")

# ============================================================
# Generate Clean Markdown Version
# ============================================================
def clean_html_to_markdown(html_str):
    s = html_str
    # Protect code blocks first
    code_blocks = []
    def _save_code(m):
        code = m.group(1).replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&")
        code_blocks.append(f"\n```cpp\n{code}\n```\n")
        return f"__CODE_BLOCK_{len(code_blocks)-1}__"
    s = re.sub(r'<pre><code>(.*?)</code></pre>', _save_code, s, flags=re.S)
    s = re.sub(r'<pre>(.*?)</pre>', _save_code, s, flags=re.S)

    # Styled center formula divs -> bold blockquote
    s = re.sub(r'<div[^>]*>\s*(.*?)\s*</div>', r'\n> **\1**\n', s, flags=re.S)
    # Inline formatting
    s = s.replace("<strong>", "**").replace("</strong>", "**")
    s = s.replace("<em>", "*").replace("</em>", "*")
    s = s.replace("<code>", "`").replace("</code>", "`")
    s = s.replace("<br><br>", "\n\n").replace("<br>", "\n")
    s = s.replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&")

    # Convert nested <ul>/<ol>/<li> cleanly by tracking depth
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
            # Collapse indentation newlines inside list items without eating intentional line breaks
            cleaned_tok = re.sub(r'\n[ \t]+', '\n', tok)
            if out and out[-1].endswith("- "):
                cleaned_tok = cleaned_tok.lstrip(" \t\n")
            out.append(cleaned_tok)

    result = "".join(out)
    for idx_cb, cb in enumerate(code_blocks):
        result = result.replace(f"__CODE_BLOCK_{idx_cb}__", cb)
    lines = [line.rstrip() for line in result.split("\n")]
    cleaned = "\n".join(lines)
    return re.sub(r'\n{3,}', '\n\n', cleaned).strip()

p1_end = p_counts[1]
p2_start = p1_end + 1
p2_end = p1_end + p_counts[2]
p3_start = p2_end + 1
p3_end = len(items)

md_lines = [
    "# DS 期末背誦表 (Data Structures Final Exam Active Recall Sheet)",
    "",
    "> 📚 **課程名稱**：資料結構 (Data Structures) — 蘇昆良 教授 (NCU IM)  ",
    "> 🗓️ **考試時間**：**2026-12-18 (五) 09:00**（禁帶計算機／字典、不可用鉛筆作答）  ",
    f"> 🎯 **期末考範圍**：**Ch3 (`3-4~3-6`)、Ch4、Ch5、Ch7** 全覆蓋（共 **{len(items)} 題**核心考點；⛔ **Ch6 Recursion 不列入範圍**）  ",
    "> 💡 **互動模式**：建議於瀏覽器開啟互動刷題網頁：[DS_期末背誦表.html](./DS_期末背誦表.html)  ",
    "",
    "---",
    "",
    "## 📌 使用方法與考前衝刺策略",
    "",
    "1. **核心原則**：只收錄「**考卷上要寫出來與最易扣分**」的內容——指標操作、講義勘誤、必背公式、算式推演、離散模擬邊界與蘇教授講義專屬定義。",
    "2. **優先級刷題法**：由上到下依優先級複習；**第一優先（P1）21 題**為最高頻必考大題與扣分陷阱，未完全熟練前切勿跳題。",
    "3. **主動回想 (Active Recall)**：所有答案預設摺疊於 `<details>` 中，務必先在腦中默背或紙上默寫，再展開對照。",
    "4. **精準頁碼對照**：每題皆附 `DS_Ch*.pdf` 的精確投影片與 PDF 頁碼（`📍 講義出處`），隨時回查原文。",
    "",
    "---",
    "",
    "## 📑 目錄導覽 (Table of Contents)",
    "",
    "### ⚡ 快速跳轉分區",
    "",
    f"- [🔥 第一優先：高頻必考大題、核心演算法與指標／名詞陷阱 (Q1 ~ Q{p1_end})](#第一優先高頻必考大題核心演算法與指標名詞陷阱)",
    f"- [⭐ 第二優先：簡答定義題、必背英文關鍵詞與核心規格 (Q{p2_start} ~ Q{p2_end})](#第二優先簡答定義題必背英文關鍵詞與核心規格)",
    f"- [💡 第三優先：列舉題、結構對比、邊界細節與是非題常客 (Q{p3_start} ~ Q{p3_end})](#第三優先列舉題結構對比邊界細節與是非題常客)",
    "",
    f"### 📋 全 {len(items)} 題總覽索引表",
    "",
    "| 題號 | 優先級 | 章節 | 核心問題 / 考點摘要 | 講義出處 (Slide / Page) |",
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
    (1, "第一優先：高頻必考大題、核心演算法與指標／名詞陷阱", "配分最高、必考手寫／計算大題、蘇教授特別強調之勘誤與邊界陷阱"),
    (2, "第二優先：簡答定義題、必背英文關鍵詞與核心規格", "名詞解釋、演算法設計決策、操作清單與講義專屬定義"),
    (3, "第三優先：列舉題、結構對比、邊界細節與是非題常客", "全方位優缺點比較、複雜度對照與選擇／是非易錯細節"),
]

for p_num, p_title, p_desc in priorities:
    md_lines.append(f"## {p_title}")
    md_lines.append(f"> {p_desc}\n")
    p_items = [it for it in items if it["priority"] == p_num]
    for it in p_items:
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

md_path = os.path.join(out_dir, "DS_期末背誦表.md")
with open(md_path, "w", encoding="utf-8") as f:
    f.write("\n".join(md_lines))

print(f"Generated: {md_path}")
