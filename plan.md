# 刷題計畫：11/17 → 12/23 面試

- **新題日**：25 天，每天 3–4 題，照 [`roadmap.md`](roadmap.md) 的 technique 順序排
- **週日**：複習 + 補進度，不排新題
- **12/16、12/17**：最後兩天總複習
- 範圍：Grind 75 的 80 題，扣掉已經自己寫過兩次的 Two Sum，共 **79 題**
  （repo 裡另外 8 題目前是 Claude 寫的 reference，還沒有自己寫過，所以也排進來，從空白重寫）

## 每週四：雙人 mock interview（14:00–16:10，全英文，和 vincennlin 輪流當面試官）

| 日期 | 題型 |
|---|---|
| 11/19 (四) | 陣列與雜湊（寫過的題） |
| 11/26 (四) | 字串（寫過的題） |
| 12/3 (四) | 二元樹（新題） |
| 12/10 (四) | 圖（新題） |
| 12/17 (四) | 四個題型混抽，兩回合都是你被面試 |

mock 那天新題照排，但可以少做一題。

## 每天的流程

1. ~~先複習~~：12/08 起不做每天的複習，只寫新題
2. **寫新題**：每題照面試流程做：先用英文重述題目、列 clarifying questions，講 brute force → better 再寫 code；寫完自己 dry run 例子和 edge case。卡住 15–20 分鐘再看 hint，最後才看解答
3. **交給 Claude**：每題寫完把 code 貼給 Claude（或寫在當天的 Docs 裡），附上花多久、有沒有看 hint。Claude 會標出錯誤、建檔、記 `log.md`、勾掉這裡的 `[ ]`

開新 session 時，只要說「開始」或「今天做啥」，Claude 會照 `CLAUDE.md` 的 Daily session workflow 列出今天的題目，並開好當天的 Docs。

進度落後就用週日補，**不要壓縮最後兩天的複習**。

---

## Week 1 · Hashmap → One pass → Two pointers

| 日期 | 題目 | Technique |
|---|---|---|
| 11/17 (二) | [x] 242 Valid Anagram (E) · [x] 383 Ransom Note (E) · [x] 409 Longest Palindrome (E) · [x] 217 Contains Duplicate (E) | hashmap counting |
| 11/18 (三) | [x] 49 Group Anagrams (M) · [x] 36 Valid Sudoku (M) · [x] 121 Best Time to Buy and Sell Stock (E) | grouping / seen set / one pass |
| 11/19 (四) | [x] 169 Majority Element (E) · [x] 53 Maximum Subarray (M) · [x] 238 Product of Array Except Self (M) | Kadane / prefix |
| 11/20 (五) | [x] 134 Gas Station (M) · [x] 31 Next Permutation (M) · [ ] 125 Valid Palindrome (E) | greedy / two pointers |
| 11/21 (六) | [x] 15 3Sum (M) · [x] 11 Container With Most Water (M) · [x] 75 Sort Colors (M) | two pointers |
| 11/22 (日) | ✅ 🔁 **複習**：本週 Fail / 用 hint 的題目重寫（11/28 補完 7 題） | |

## Week 2 · Linked list → Sliding window → Binary search → Stack

| 日期 | 題目 | Technique |
|---|---|---|
| 11/23 (一) | [x] 21 Merge Two Sorted Lists (E) · [x] 141 Linked List Cycle (E) · [x] 876 Middle of the Linked List (E) · [x] 19 Remove Nth Node From End (M) | dummy node / fast-slow |
| 11/24 (二) | [x] 3 Longest Substring Without Repeating (M) · [x] 438 Find All Anagrams (M) · [x] 704 Binary Search (E) | sliding window / binary search |
| 11/25 (三) | [x] 278 First Bad Version (E) · [x] 33 Search in Rotated Sorted Array (M) · [x] 981 Time Based Key-Value Store (M) | binary search |
| 11/26 (四) | [ ] 20 Valid Parentheses (E) · [x] 232 Queue using Stacks (E) · [x] 844 Backspace String Compare (E) · [x] 155 Min Stack (M) | stack |
| 11/27 (五) | [x] 150 Evaluate RPN (M) · [x] 739 Daily Temperatures (M) · [x] 206 Reverse Linked List (E) | monotonic stack / reverse |
| 11/28 (六) | [x] 146 LRU Cache (M) · [x] 226 Invert Binary Tree (E) · [x] 104 Maximum Depth of Binary Tree (E) | design / tree DFS |
| 11/29 (日) | 🔁 **複習**：本週 Fail / hint 題 + 重寫 LRU Cache | |

## Week 3 · Tree → Trie → Graph

| 日期 | 題目 | Technique |
|---|---|---|
| 11/30 (一) | [x] 110 Balanced Binary Tree (E) · [ ] 543 Diameter of Binary Tree (E) · [x] 235 LCA of a BST (E) | tree DFS / BST |
| 12/1 (二) | [x] 102 Level Order Traversal (M) · [x] 199 Right Side View (M) · [x] 98 Validate BST (M) | tree BFS / BST |
| 12/2 (三) | [x] 230 Kth Smallest in a BST (M) · [x] 236 LCA of a Binary Tree (M) · [x] 105 Construct from Preorder & Inorder (M) | inorder / DFS / build |
| 12/3 (四) | [x] 208 Implement Trie (M) · [x] 211 Add and Search Words (M) · [x] 733 Flood Fill (E) | trie / graph DFS |
| 12/4 (五) | [x] 200 Number of Islands (M) · [ ] 133 Clone Graph (M) · [ ] 417 Pacific Atlantic Water Flow (M) | graph DFS / BFS |
| 12/5 (六) | [ ] 994 Rotting Oranges (M) · [ ] 542 01 Matrix (M) · [ ] 1730 Shortest Path to Get Food 🔒 (M) | multi-source BFS |
| 12/6 (日) | 🔁 **複習**：本週 Fail / hint 題，tree 題各用 recursive 和 iterative 寫一次 | |

## Week 4 · Graph → Heap → Intervals → Simulation → Backtracking

| 日期 | 題目 | Technique |
|---|---|---|
| 12/7 (一) | [ ] 721 Accounts Merge (M) · [ ] 207 Course Schedule (M) · [ ] 310 Minimum Height Trees (M) | union find / topological sort |
| 12/8 (二) | [ ] 973 K Closest Points (M) · [ ] 621 Task Scheduler (M) · [ ] 252 Meeting Rooms 🔒 (E) | heap / intervals |
| 12/9 (三) | [ ] 57 Insert Interval (M) · [ ] 56 Merge Intervals (M) · [ ] 67 Add Binary (E) · [ ] 13 Roman to Integer (E) | intervals / simulation |
| 12/10 (四) | [ ] 54 Spiral Matrix (M) · [ ] 8 String to Integer (atoi) (M) · [ ] 78 Subsets (M) | simulation / backtracking |
| 12/11 (五) | [ ] 46 Permutations (M) · [ ] 39 Combination Sum (M) · [ ] 17 Letter Combinations (M) | backtracking |
| 12/12 (六) | [ ] 79 Word Search (M) · [x] 70 Climbing Stairs (E) · [ ] 198 House Robber (M) | backtracking / DP |
| 12/13 (日) | 🔁 **複習**：本週 Fail / hint 題 | |

## Week 5 · DP → 總複習

| 日期 | 題目 | Technique |
|---|---|---|
| 12/14 (一) | [ ] 62 Unique Paths (M) · [ ] 322 Coin Change (M) · [ ] 152 Maximum Product Subarray (M) | DP |
| 12/15 (二) | [ ] 139 Word Break (M) · [ ] 416 Partition Equal Subset Sum (M) · [ ] 5 Longest Palindromic Substring (M) | DP |
| 12/16 (三) | 🔁 **總複習 1**：`log.md` 裡所有 Fail / hint 的題目重寫；每個 technique 挑 1 題，從空白寫到 AC | |
| 12/17 (四) | 🔁 **總複習 2**：下午雙人 mock（兩回合都是你）；複習各資料夾 README 的「常見陷阱」；早點睡 | |
| 12/18 (五) | （原訂面試日，實際面試改到 12/23，這天當緩衝） | |

## Week 6 · 衝刺：每個沒碰過的 technique 挑代表題，自己從空白寫

剩下的題目寫不完，所以只挑代表題。每題計時 25 分鐘，用英文照面試流程講出來。

| 日期 | 題目 | Technique |
|---|---|---|
| 12/21 (一) | [x] 200 Number of Islands (M) · [ ] 994 Rotting Oranges (M) · [ ] 207 Course Schedule (M) · [ ] 56 Merge Intervals (M) · [ ] 973 K Closest Points (M) | graph DFS/BFS / multi-source BFS / topological sort / intervals / heap |
| 12/22 (二) | [x] 70 Climbing Stairs (E) · [ ] 198 House Robber (M) · [ ] 322 Coin Change (M) · [ ] 78 Subsets (M) · [ ] 146 LRU Cache 重寫 (M) | DP / backtracking / 從空白重寫 |
| **12/23 (三)** | 🎯 **面試** | |

---

## 進度

| 週 | 新題 | 主題 |
|---|---|---|
| Week 1 | 16 | hashmap、one pass、two pointers |
| Week 2 | 20 | linked list、sliding window、binary search、stack |
| Week 3 | 18 | tree、trie、graph |
| Week 4 | 19 | graph、heap、intervals、simulation、backtracking |
| Week 5 | 6 | DP |
| **合計** | **79** | |
