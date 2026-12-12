# Practice Log

New rows go on top. One row per attempt.

| Date | # | Problem | Topic | Try | Time | Hint | Result | Mistake | Next |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-12 | 208 | Implement Trie (Prefix Tree) | Trie | 0 | – | S | Gave up | 沒嘗試，直接看答案；重點：brute = set 存字，search O(L) 但 startsWith 要掃全部字 O(N·L)；最佳 = Trie：`TrieNode` 有 `children = {}`（字元 → node）和 `is_end`；insert 一路往下走、沒路就開新 node，最後設 `is_end = True`；search 走完要看 `is_end`（只放 "apple" 時 "app" 是 False）；startsWith 走得完就 True；共用 `_walk` helper；每個操作 O(L) time，space O(總字元數) | – |
| 2026-12-12 | 105 | Construct Binary Tree from Preorder and Inorder Traversal | Tree | 0 | – | S | Gave up | 沒嘗試，直接看答案；重點：preorder（自己→左→右）第一個 = root；inorder（左→自己→右）root 左邊 = 左子樹、右邊 = 右子樹；brute = `mid = inorder.index(root)` + slice（左：`preorder[1:mid+1]`、`inorder[:mid]`；右：`preorder[mid+1:]`、`inorder[mid+1:]`）→ O(n²)；最佳 = `index_of` hashmap（值→inorder 位置）+ 共用的 `pre_i` 指標 + `build(left, right)` 只傳範圍不切片；`left > right` → None；**一定先建左再建右**（preorder 順序）；O(n) time、O(n) space | – |
| 2026-12-09 | 236 | Lowest Common Ancestor of a Binary Tree | Tree | 0 | – | S | Gave up | 沒嘗試，直接看答案；重點：普通樹沒有大小關係（不能用 #235 比大小）；brute = 每層用 `contains` DFS 判斷 p、q 在左還在右，一左一右就停 → O(n·h)；中間 = 找 root→p、root→q 兩條路徑（backtrack `path.pop()`），最後一個相同的 node，O(n) space；最佳 = 一次 post-order DFS：`root is None or root is p or root is q` → return root；`left`、`right` 各遞迴；兩邊都有 → root 是 LCA；否則回傳非 None 那邊；p 是 q 祖先時碰到 p 就回傳（不用往下看）；比 node 用 `is`；O(n) time、O(h) space | – |
| 2026-12-09 | 230 | Kth Smallest Element in a BST | Tree | 0 | – | S | Gave up | 沒嘗試，直接看答案；重點：BST 的 inorder（左→自己→右）走出來由小到大；brute = 整棵 inorder 存成 list 回傳 `values[k-1]`（k 是 1-indexed），O(n) time、O(n) space；最佳 = iterative inorder：`while node or stack` → 一路往左 push → `pop` 出來就是下一個最小 → `k -= 1`，`k == 0` 就 return → 否則 `node = node.right`；只走 O(h + k)、O(h) space；follow-up 常改動 → 每個 node 存 subtree size，依 left_size 決定往左 / 自己 / 往右（k - left_size - 1），O(h) | – |
| 2026-12-09 | 98 | Validate Binary Search Tree | Tree | 0 | – | S | Gave up | 沒嘗試，直接看答案；重點：只跟爸爸比不夠，要符合所有祖先（例 `[5,4,6,null,null,3,7]`：3 < 6 但在 5 右邊 → false）；一樣大也不行；brute = 每個 node 掃左子樹最大、右子樹最小 → O(n·h)；中間 = inorder（左→自己→右）要嚴格遞增，O(n) space；最佳 = DFS 傳 `(low, high)`：`not (low < node.val < high)` → False，往左 `(low, node.val)`、往右 `(node.val, high)`，root 用 `(-inf, inf)`（值可到 ±2^31，不能用 INT_MIN/MAX 當邊界）；O(n) time、O(h) space | – |
| 2026-12-09 | 199 | Binary Tree Right Side View | Tree | 0 | – | S | Gave up | 沒嘗試，直接看答案；重點：每層最右邊的 node，不一定在右子樹（右邊短時會看到左子樹的，例 `[1,2,3,4]` → `[1,3,4]`），所以不能只沿 `root.right` 往下走；brute = #102 全部層收起來再取 `level[-1]`（多存了沒用的值）；最佳 = 同一個 BFS 模板，`size = len(queue)` 固定這層，`i == size - 1` 那個就是最右邊 → append；左小孩也要放進 queue；O(n) time、O(w) space；DFS 版：先右後左，`depth == len(result)` 時 append | – |
| 2026-12-09 | 102 | Binary Tree Level Order Traversal | Tree | 0 | – | S | Gave up | 沒嘗試，直接看答案；重點：brute = 先算高度，每層都從 root 跑一次 DFS 只收那層 → O(n·h)；最佳 = BFS + `deque`：每輪開始時 queue 裡剛好是一整層 → `for _ in range(len(queue))` 先固定這層的數量（迴圈中加進去的小孩屬於下一層）；`popleft()` 收值、有小孩才 append（先左再右）；這層收完 `result.append(level)`；空樹先 return `[]`；別用 `list.pop(0)`（O(n)）；O(n) time、O(w) space | – |
| 2026-12-09 | 235 | Lowest Common Ancestor of a BST | Tree | 0 | – | S | Gave up | 沒嘗試，直接看答案；重點：brute = 當普通樹，DFS 找 root→p、root→q 兩條路徑，最後一個共同 node 就是答案，O(n)；最佳 = 用 BST 大小關係從 root 往下走：p、q 都比 node 小 → 往左、都比 node 大 → 往右、其他（一左一右，或其中一個就是 node）→ 回傳 node；比的是 `.val`；自己算自己的後代（p 在 q 上面 → 答案 p）；用 while 迴圈 O(h) time、O(1) space | – |
| 2026-12-08 | 110 | Balanced Binary Tree | Tree | 0 | – | S | Gave up | 沒嘗試，直接看答案；重點：每個 node 都要檢查（不是只看 root）；brute = top-down，每個 node 都用 104 的 height 算左右高度再遞迴 → 同一個 subtree 高度被重算 → O(n·h)；最佳 = bottom-up 一次走完：helper 回傳高度，不平衡就回傳 `-1`；`left == -1` 直接往上傳 -1（不用看右邊）、`right == -1` 一樣、`abs(left - right) > 1` → -1，否則 `1 + max(left, right)`；答案 `height(root) != -1`；O(n) time、O(h) space | – |
| 2026-12-07 | 104 | Maximum Depth of Binary Tree | Tree | 0 | – | S | Gave up | 沒嘗試，直接看答案；重點：沒有更慢的 brute，O(n) 就是最好；遞迴：`root is None` → 0；`left = maxDepth(root.left)`、`right = maxDepth(root.right)`；`return 1 + max(left, right)`（自己這層 + 比較深的那邊）；算的是 node 數不是邊數，單一 node = 1；BFS 版：每次 `for _ in range(len(queue))` 處理完一整層 → depth += 1；一直線 10^4 層時 Python 遞迴可能爆（上限約 1000）→ 改 BFS | 2026-12-09 |
| 2026-12-07 | 226 | Invert Binary Tree | Tree | 0 | – | S | Gave up | 沒嘗試，直接看答案；重點：沒有更慢的 brute，每個 node 都要碰一次 → O(n) 就是最好；遞迴三步：① `root is None` → return None（停下來的地方）② `root.left, root.right = root.right, root.left`（同時換，不用 temp）③ `invertTree(root.left)`、`invertTree(root.right)`，return root；先換再遞迴或先遞迴再換都可以，中序會把同一邊換兩次；BFS 版：queue 拿出 node → 換小孩 → 非空的小孩排進去；space O(h)，一直線時 O(n) | 2026-12-09 |
| 2026-12-04 | 146 | LRU Cache | Linked List | 0 | – | S | Gave up | 沒嘗試，直接看答案；重點：brute = dict + list 記順序，`remove` / `pop(0)` 是 O(n)；最佳 = hashmap（key → node）+ doubly linked list；dummy head / tail，`head.next` = 最久沒用、`tail.prev` = 最新；兩個 helper：`_remove(node)`（前後互指跳過它）、`_add_to_end(node)`（插在 tail 前）；get = 找到 → remove + add_to_end；put = 有舊的先 remove → 新 node add_to_end → 存 dict → 超過容量踢 `head.next` 並 `del cache[lru.key]`（所以 node 要存 key）；要雙向才能 O(1) 拔掉自己 | 2026-12-06 |
| 2026-12-04 | 206 | Reverse Linked List | Linked List | 0 | – | S | Gave up | 沒嘗試，直接看答案；重點：brute = 值抄進 Python list 再倒著寫回去（O(n) space、動的是值不是箭頭）；最佳 = `prev = None, curr = head`，迴圈四步：① `next_node = curr.next` 先存（不然改完找不到）② `curr.next = prev` 轉向 ③ `prev = curr` ④ `curr = next_node`；回傳 `prev`（不是 curr，curr 已是 None）；recursive：反轉 `head.next` 後 `head.next.next = head`、`head.next = None`（漏了會繞圈） | 2026-12-06 |
| 2026-12-02 | 739 | Daily Temperatures | Stack | 0 | – | S | Gave up | 沒嘗試，直接看答案；重點：brute = 每天往後掃到第一個「更熱」的，O(n²)（n = 10^5 會 TLE）；最佳 = monotonic stack 存「還在等更熱那天」的 **index**（溫度由底到頂遞減）；今天 t：`while stack and temperatures[stack[-1]] < t` → `j = stack.pop()`、`answer[j] = i - j`；再 `stack.append(i)`；`answer` 先全設 0 → 留在 stack 裡的就是 0；一樣熱不算（用 `<`）；每個 index 進出各一次 → O(n) | 2026-12-04 |
| 2026-12-02 | 150 | Evaluate Reverse Polish Notation | Stack | 0 | – | S | Gave up | 沒嘗試，直接看答案；重點：數字 push；運算子 → 先 pop 的是**右邊** b、再 pop 左邊 a，算 `a op b` 再 push 回去（結果是後面運算子的運算元）；`-` 和 `/` 順序不能反；除法往 0 截斷用 `int(a / b)`，不能用 `//`（`-6 // 132 = -1`）；用整個 token 比運算子（`"-11"` 是數字），別用 `isdigit()`（負數會判錯）；最後 `stack[0]` 就是答案 | 2026-12-04 |
| 2026-12-02 | 155 | Min Stack | Stack | 0 | – | S | Gave up | 沒嘗試，直接看答案；重點：brute = getMin 用 `min(stack)` 掃一遍 O(n)（不符合要求）；最佳 = 每一格存 tuple `(val, 到這格為止的最小)`；push 時 `cur_min = min(val, stack[-1][1])`（空的就是 val）；top = `stack[-1][0]`、getMin = `stack[-1][1]`；pop 整格拿走，下面那格記的最小沒算到它 → 還是對的 | 2026-12-04 |
| 2026-12-02 | 844 | Backspace String Compare | Stack | 0 | – | S | Gave up | 沒嘗試，直接看答案；重點：brute = 各自用 stack 打字（字母 append、`#` 且 stack 不空才 pop）再比兩個 stack；最佳（O(1) space）= 從**右邊**往左走：`#` 只刪左邊的字，從右讀會先看到 `#` → 用 `skip` 計數；`next_valid` 找下一個留下來的字（`#` → skip+1、字母且 skip>0 → 被刪 skip-1、否則回傳 index）；兩邊同時用完 → True、只有一邊用完 → False、字不同 → False | 2026-12-04 |
| 2026-12-02 | 232 | Implement Queue using Stacks | Stack | 0 | – | S | Gave up | 沒嘗試，直接看答案；重點：兩個 stack：`in_stack` 收 push、`out_stack` 出隊（頂端 = 最舊）；pop / peek 時 **out 空了才**把 in 整疊倒進 out（順序反過來 → 最早的到頂端）；out 還有東西就不能倒（新的會插隊）；pop 直接呼叫 peek 再 `out_stack.pop()`；empty = 兩個都空；每個元素最多搬一次 → amortized O(1) | 2026-12-04 |
| 2026-11-30 | 981 | Time Based Key-Value Store | Hashmap | 0 | – | S | Gave up | 沒嘗試，直接看答案；重點：dict 存 key → list of `(timestamp, value)`；set 的 timestamp 嚴格遞增 → append 完自動排好；get = 找「最後一個時間 <= timestamp」：704 模板 + `answer`，`pairs[mid][0] <= timestamp` → 記下 `pairs[mid][1]`、`left = mid + 1`，否則 `right = mid - 1`；沒有 key / 全部太晚 → `""` | 2026-12-02 |
| 2026-11-30 | 33 | Search in Rotated Sorted Array | Array | 0 | – | S | Gave up | 沒嘗試，直接看答案；重點：從 mid 切開，至少有一半是排好的；`nums[left] <= nums[mid]`（要有 =，例 `[3,1]`）→ 左半排好：target 在 `[nums[left], nums[mid])` 就往左、否則往右；不然右半排好：target 在 `(nums[mid], nums[right]]` 就往右、否則往左；其餘照 704 模板（`left <= right`、mid ±1） | 2026-12-02 |
| 2026-11-30 | 278 | First Bad Version | Array | 0 | – | S | Gave up | 沒嘗試，直接看答案；重點：找「第一個 true」的 binary search（G G G B B 找分界）；`left, right = 1, n`（版本從 1 開始）；`while left < right`；mid 壞 → `right = mid`（mid 可能就是答案，不能 -1）；mid 好 → `left = mid + 1`；停下時 `left == right` 就是答案；其他語言 mid 寫 `left + (right-left)//2` 防 overflow（n 到 2³¹−1） | 2026-12-02 |
| 2026-11-30 | 49 | Group Anagrams | Hashmap | 3 | – | N | AC | 11/24 複習；沒貼 code（自評） | done |
| 2026-11-30 | 242 | Valid Anagram | Hashmap | 3 | – | N | AC | 11/24 複習；沒貼 code（自評） | done |
| 2026-11-29 | 704 | Binary Search | Array | 0 | – | S | Gave up | 沒嘗試，直接看答案；重點：閉區間 `left, right = 0, n-1`；`while left <= right`（相等時還剩 1 個沒檢查）；`mid = (left+right)//2`；太小 → `left = mid + 1`、太大 → `right = mid - 1`（mid 已檢查過，不能留，否則可能無窮迴圈）；跑完沒找到 → -1 | 2026-12-01 |
| 2026-11-29 | 438 | Find All Anagrams in a String | Hashmap | 0 | – | S | Gave up | 沒嘗試，直接看答案；重點：fixed sliding window，大小 k = len(p)；p 和 window 各一個 26 格 count；`s[right]` 進來 +1，`right >= k` 時 `s[right-k]` 出去 -1；window 滿了（`right >= k-1`）且兩個 count 相等 → 記起點 `right-k+1` | 2026-12-01 |
| 2026-11-29 | 3 | Longest Substring Without Repeating Characters | Hashmap | 0 | – | S | Gave up | 沒嘗試，直接看答案；重點：sliding window，window `s[left..right]` 不能有重複；dict 記每個字元「最後出現的 index」；ch 在 window 裡（`last[ch] >= left`，比 left 小的是舊紀錄）→ `left = last[ch] + 1`；每步 `best = max(best, right - left + 1)` | 2026-12-01 |
| 2026-11-28 | 19 | Remove Nth Node From End of List | Linked List | 0 | – | S | Gave up | 沒嘗試，直接看答案；重點：dummy 接在 head 前、slow/fast 都從 dummy；fast 先走 n+1 步 → 一起走到 fast 是 None → slow 在目標前一個 → `slow.next = slow.next.next`；回傳 `dummy.next`（head 可能被刪） | 2026-11-30 |
| 2026-11-28 | 876 | Middle of the Linked List | Linked List | 0 | – | S | Gave up | 沒嘗試，直接看答案；重點：跟 141 同模板 slow 1 / fast 2、`while fast and fast.next`，fast 到底時 return slow；偶數個自然停在第二個中點 | 2026-11-30 |
| 2026-11-28 | 141 | Linked List Cycle | Linked List | 0 | – | S | Gave up | 沒嘗試，直接看答案；重點：slow 走 1、fast 走 2；條件 `while fast and fast.next`；`slow is fast`（比盒子不是比 val）→ 有環；fast 走到 None → 沒環 | 2026-11-30 |
| 2026-11-28 | 21 | Merge Two Sorted Lists | Linked List | 0 | – | S | Gave up | 沒嘗試，直接看答案；重點：dummy node 當假頭、tail 負責接；兩條都還有就比開頭、接小的、那條往後；剩下的整段 `tail.next = list1 or list2`；回傳 `dummy.next` | 2026-11-30 |
| 2026-11-28 | 238 | Product of Array Except Self | Array | 2 | – | N | AC | 11/22 複習；在別處寫完、沒貼 code（自評） | 2026-12-02 |
| 2026-11-28 | 53 | Maximum Subarray | Array | 1 | – | N | AC | 11/22 複習；在別處寫完、沒貼 code（自評） | 2026-11-30 |
| 2026-11-28 | 169 | Majority Element | Array | 1 | – | N | AC | 11/22 複習；在別處寫完、沒貼 code（自評） | 2026-11-30 |
| 2026-11-28 | 134 | Gas Station | Array | 1 | – | N | AC | 11/22 複習；在別處寫完、沒貼 code（自評） | 2026-11-30 |
| 2026-11-28 | 31 | Next Permutation | Array | 1 | – | N | AC | 11/22 複習；在別處寫完、沒貼 code（自評） | 2026-11-30 |
| 2026-11-28 | 121 | Best Time to Buy and Sell Stock | Array | 2 | – | N | AC | 11/22 複習；在別處寫完、沒貼 code（自評） | done |
| 2026-11-28 | 36 | Valid Sudoku | Hashmap | 2 | – | N | AC | 11/22 複習；在別處寫完、沒貼 code（自評） | done |
| 2026-11-27 | 75 | Sort Colors | Array | 0 | – | S | Gave up | 沒嘗試，直接看答案；重點：low/mid/high 三指標；0 → 跟 low 換、low/mid 都 +1；1 → mid+1；2 → 跟 high 換、high-1、mid 不動（換回來的還沒檢查）；條件 `mid <= high` | 2026-11-29 |
| 2026-11-27 | 11 | Container With Most Water | Array | 0 | – | S | Gave up | 沒嘗試，直接看答案；重點：從兩端（最寬）開始，面積 = 短的高 × 寬；每次移「短的那根」（移高的只會更窄、高度還是被短的卡住） | 2026-11-29 |
| 2026-11-27 | 15 | 3Sum | Array | 0 | – | S | Gave up | 沒嘗試，直接看答案；重點：先 sort → 固定 nums[i]（>0 就 break、跟前一個一樣就跳過）→ left/right 夾：和 <0 移 left、>0 移 right、=0 記錄後兩邊都移並跳過重複的 left | 2026-11-29 |
| 2026-11-24 | 31 | Next Permutation | Array | 0 | – | S | Gave up | 沒嘗試，直接看答案；重點：從右找第一個「往右變大」的 pivot → 從右找第一個比 pivot 大的數交換 → 反轉 pivot 右邊 | 2026-11-26 |
| 2026-11-24 | 134 | Gas Station | Array | 0 | – | S | Gave up | 沒嘗試，直接看答案；重點：總油量 < 總花費 → -1；油箱變負就把起點跳到 i+1、油箱歸零 | 2026-11-26 |
| 2026-11-24 | 121 | Best Time to Buy and Sell Stock | Array | 1 | – | N | AC（口頭順過） | | 2026-11-26 |
| 2026-11-24 | 36 | Valid Sudoku | Hashmap | 1 | – | N | AC（口頭順過） | | 2026-11-26 |
| 2026-11-24 | 49 | Group Anagrams | Hashmap | 2 | – | N | AC（口頭順過） | | 2026-11-28 |
| 2026-11-24 | 217 | Contains Duplicate | Hashmap | 2 | – | N | AC（口頭順過） | | done |
| 2026-11-24 | 409 | Longest Palindrome | Hashmap | 2 | – | N | AC（口頭順過） | | done |
| 2026-11-24 | 383 | Ransom Note | Hashmap | 2 | – | N | AC（口頭順過） | | done |
| 2026-11-24 | 242 | Valid Anagram | Hashmap | 2 | – | N | AC（口頭順過） | | 2026-11-28 |
| 2026-11-24 | 1 | Two Sum | Hashmap | 4 | – | N | AC（口頭順過） | | 2026-12-01 |
| 2026-11-22 | 238 | Product of Array Except Self | Array | 1 | ? | S | Fail | 用除法（題目禁止，遇 0 會 ZeroDivisionError）；`all_product` 沒初始化 = 1；`for i in nums` 把值當 index；縮排 7 格 | 2026-11-24 |
| 2026-11-22 | 238 | Product of Array Except Self | Array | 0 | – | S | Gave up | 沒嘗試，直接看答案；重點：answer[i] = 左邊乘積 × 右邊乘積；先從左存進 answer，再從右用一個 `right` 變數乘進去 | 2026-11-24 |
| 2026-11-22 | 53 | Maximum Subarray | Array | 0 | – | S | Gave up | 沒嘗試，直接看答案；重點：Kadane，`cur = max(x, cur + x)`（前面是負的就重新開始），`best` 從 `nums[0]` 開始（可能全負） | 2026-11-24 |
| 2026-11-22 | 169 | Majority Element | Array | 0 | – | S | Gave up | 沒嘗試，直接看答案；重點：Boyer-Moore voting，count 歸零就換候選人，同數 +1、不同 -1 | 2026-11-24 |
| 2026-11-18 | 121 | Best Time to Buy and Sell Stock | Array | 0 | – | S | Gave up | 沒嘗試，直接看答案；重點：一邊掃一邊記「目前最低價」，今天賣的利潤 = price − min_price | 2026-11-20 |
| 2026-11-18 | 36 | Valid Sudoku | Hashmap | 0 | – | S | Gave up | 沒嘗試，直接看答案；重點：每列 / 每行 / 每個 box 各一個 seen set，box 編號 `(r//3)*3 + c//3` | 2026-11-20 |
| 2026-11-18 | 49 | Group Anagrams | Hashmap | 1 | ? | S | Fail | 卡住要答案；沒想到「排序後的字當 key」分組；一個 hashmap 被所有字共用、`hashmap[ch] < 2` 判斷不了 anagram；`for` 少冒號、縮排 3 格 | 2026-11-20 |
| 2026-11-18 | 217 | Contains Duplicate | Hashmap | 1 | ? | N | | AC（syntax only）| 邏輯 + complexity 全對；`return False` 縮排 9 格 vs 8 格 → IndentationError（連續第 3 題縮排錯） | 2026-11-20 |
| 2026-11-18 | 409 | Longest Palindrome | Hashmap | 1 | ? | N | | AC（syntax only）| 思路全對；`if ch is even` 不是 Python（→ `count[ch] % 2 == 0`）；最後兩行縮排對不上 → IndentationError | 2026-11-20 |
| 2026-11-17 | 383 | Ransom Note | Hashmap | 1 | ? | N | | AC（syntax only）| 邏輯全對；`return True` 縮排 6 格 vs 上面 5 格 → IndentationError | 2026-11-19 |
| 2026-11-16 | 242 | Valid Anagram | Hashmap | 1 | ? | N | Fail→AC | `false`/`true` 要大寫；`d[k] += 1` 遇到新 key → KeyError（用 `.get(k, 0)`）；第二個迴圈用了 `s[i]` 而不是 `ch` | 2026-11-18 |
| 2026-11-16 | 1 | Two Sum | Hashmap | 3 | ? | N | Fail | Python syntax（宣告、dict、`in`）；存了 complement 而不是 nums[i]；回傳值不是 index | 2026-11-18 |
| 2026-11-10 | 1 | Two Sum | Array / Hash | 2 | ? | ? | AC | | 2026-11-14 |
| 2026-11-09 | 1 | Two Sum | Array / Hash | 1 | ? | H | Fail→AC | syntax, index-vs-value | 2026-11-11 |

- **Hint**: N = none · H = hint · S = read solution
- **Result**: AC · Fail→AC · Gave up — 只看邏輯與流程；縮排 / typo / 小 syntax 錯仍算 AC（記在 Mistake）
- **Next**: 2026-12-08 起不做複習，新的列寫 `–`（之前的規則：try 1 → +2 days · try 2 → +4 days · try 3 → +7 days · two clean N + AC in a row → `done`）
