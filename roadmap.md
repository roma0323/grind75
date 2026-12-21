# Grind 75 Roadmap（Technique 索引）

來源：[Grind 75](https://www.techinterviewhandbook.org/grind75/?hours=13&weeks=5&difficulty=Easy&difficulty=Medium)，設定為 5 weeks、13 hours/week、Easy + Medium，共 **80 題**（Easy 27、Medium 53）。

- **資料夾** = 拿來解題的工具（資料結構）；例外：`dp/`、`backtracking/` 是 technique 資料夾→ 想理解資料結構，看各資料夾的 `README.md`
- **這份索引** = 照 technique 排 → 想按主題刷題，照下面的順序一段一段做

同一個 technique 連續做完，再進下一個。全部刷完一輪之後，照 `log.md` 的 Next 日期混著複習。

✅ = repo 裡已經有檔案 · 🔒 = LeetCode Premium（可改用 LintCode 上的同一題）

## 1. Hashmap lookup / counting
| # | Problem | Diff | Folder | |
|---|---|---|---|---|
| 1 | Two Sum | E | `hashmap/` | ✅ |
| 242 | Valid Anagram | E | `hashmap/` | ✅ |
| 383 | Ransom Note | E | `hashmap/` | ✅ |
| 409 | Longest Palindrome | E | `hashmap/` | ✅ |
| 217 | Contains Duplicate | E | `hashmap/` | ✅ |
| 49 | Group Anagrams | M | `hashmap/` | ✅ |
| 36 | Valid Sudoku | M | `hashmap/` | ✅ |

## 2. One pass / prefix / greedy
| # | Problem | Diff | Folder | |
|---|---|---|---|---|
| 121 | Best Time to Buy and Sell Stock | E | `array/` | ✅ |
| 169 | Majority Element | E | `array/` | ✅ |
| 53 | Maximum Subarray（Kadane） | M | `array/` | ✅ |
| 238 | Product of Array Except Self（prefix / suffix） | M | `array/` | ✅ |
| 134 | Gas Station（greedy） | M | `array/` | ✅ |
| 31 | Next Permutation | M | `array/` | ✅ |

## 3. Two pointers
| # | Problem | Diff | Folder | |
|---|---|---|---|---|
| 125 | Valid Palindrome | E | `array/` | ✅ |
| 15 | 3Sum | M | `array/` | ✅ |
| 11 | Container With Most Water | M | `array/` | ✅ |
| 75 | Sort Colors | M | `array/` | ✅ |
| 141 | Linked List Cycle（fast / slow） | E | `linked-list/` | ✅ |
| 876 | Middle of the Linked List（fast / slow） | E | `linked-list/` | ✅ |
| 19 | Remove Nth Node From End of List | M | `linked-list/` | ✅ |

## 4. Sliding window
| # | Problem | Diff | Folder | |
|---|---|---|---|---|
| 3 | Longest Substring Without Repeating Characters | M | `hashmap/` | ✅ |
| 438 | Find All Anagrams in a String | M | `hashmap/` | ✅ |

## 5. Binary search
| # | Problem | Diff | Folder | |
|---|---|---|---|---|
| 704 | Binary Search | E | `array/` | ✅ |
| 278 | First Bad Version | E | `array/` | ✅ |
| 33 | Search in Rotated Sorted Array | M | `array/` | ✅ |
| 981 | Time Based Key-Value Store | M | `hashmap/` | ✅ |

## 6. Stack：matching / design / monotonic
| # | Problem | Diff | Folder | |
|---|---|---|---|---|
| 20 | Valid Parentheses | E | `stack/` | ✅ |
| 232 | Implement Queue using Stacks | E | `stack/` | ✅ |
| 844 | Backspace String Compare | E | `stack/` | ✅ |
| 155 | Min Stack | M | `stack/` | ✅ |
| 150 | Evaluate Reverse Polish Notation | M | `stack/` | ✅ |
| 739 | Daily Temperatures（monotonic stack） | M | `stack/` | ✅ |

## 7. Linked list：dummy node / reverse / design
| # | Problem | Diff | Folder | |
|---|---|---|---|---|
| 21 | Merge Two Sorted Lists | E | `linked-list/` | ✅ |
| 206 | Reverse Linked List | E | `linked-list/` | ✅ |
| 146 | LRU Cache | M | `linked-list/` | ✅ |

## 8. Tree：DFS / BFS / BST
| # | Problem | Diff | Folder | |
|---|---|---|---|---|
| 226 | Invert Binary Tree | E | `tree/` | ✅ |
| 104 | Maximum Depth of Binary Tree | E | `tree/` | ✅ |
| 110 | Balanced Binary Tree | E | `tree/` | ✅ |
| 543 | Diameter of Binary Tree | E | `tree/` | |
| 235 | Lowest Common Ancestor of a BST | E | `tree/` | ✅ |
| 102 | Binary Tree Level Order Traversal（BFS） | M | `tree/` | ✅ |
| 199 | Binary Tree Right Side View（BFS） | M | `tree/` | ✅ |
| 98 | Validate Binary Search Tree | M | `tree/` | ✅ |
| 230 | Kth Smallest Element in a BST（inorder） | M | `tree/` | ✅ |
| 236 | Lowest Common Ancestor of a Binary Tree | M | `tree/` | ✅ |
| 105 | Construct Binary Tree from Preorder and Inorder Traversal | M | `tree/` | ✅ |

## 9. Trie
| # | Problem | Diff | Folder | |
|---|---|---|---|---|
| 208 | Implement Trie (Prefix Tree) | M | `trie/` | ✅ |
| 211 | Design Add and Search Words Data Structure | M | `trie/` | ✅ |

## 10. Graph：BFS / DFS / union find / topological sort
| # | Problem | Diff | Folder | |
|---|---|---|---|---|
| 733 | Flood Fill | E | `graph/` | ✅ |
| 200 | Number of Islands | M | `graph/` | ✅ |
| 133 | Clone Graph | M | `graph/` | |
| 417 | Pacific Atlantic Water Flow | M | `graph/` | |
| 994 | Rotting Oranges（multi-source BFS） | M | `graph/` | ✅ |
| 542 | 01 Matrix（multi-source BFS） | M | `graph/` | |
| 1730 | Shortest Path to Get Food 🔒 | M | `graph/` | |
| 721 | Accounts Merge（union find） | M | `graph/` | |
| 207 | Course Schedule（topological sort） | M | `graph/` | ✅ |
| 310 | Minimum Height Trees（topological sort） | M | `graph/` | |

## 11. Heap / top K
| # | Problem | Diff | Folder | |
|---|---|---|---|---|
| 973 | K Closest Points to Origin | M | `heap/` | |
| 621 | Task Scheduler | M | `heap/` | |

## 12. Intervals
| # | Problem | Diff | Folder | |
|---|---|---|---|---|
| 252 | Meeting Rooms 🔒 | E | `array/` | |
| 57 | Insert Interval | M | `array/` | |
| 56 | Merge Intervals | M | `array/` | |

## 13. Simulation / math
| # | Problem | Diff | Folder | |
|---|---|---|---|---|
| 67 | Add Binary | E | `array/` | |
| 13 | Roman to Integer | E | `hashmap/` | |
| 54 | Spiral Matrix | M | `array/` | |
| 8 | String to Integer (atoi) | M | `array/` | |

## 14. Backtracking
| # | Problem | Diff | Folder | |
|---|---|---|---|---|
| 78 | Subsets | M | `backtracking/` | ✅ |
| 46 | Permutations | M | `backtracking/` | |
| 39 | Combination Sum | M | `backtracking/` | |
| 17 | Letter Combinations of a Phone Number | M | `backtracking/` | |
| 79 | Word Search | M | `backtracking/` | |

## 15. Dynamic programming
| # | Problem | Diff | Folder | |
|---|---|---|---|---|
| 70 | Climbing Stairs | E | `dp/` | ✅ |
| 198 | House Robber | M | `dp/` | ✅ |
| 62 | Unique Paths | M | `dp/` | |
| 322 | Coin Change | M | `dp/` | ✅ |
| 152 | Maximum Product Subarray | M | `dp/` | |
| 139 | Word Break | M | `dp/` | |
| 416 | Partition Equal Subset Sum | M | `dp/` | |
| 5 | Longest Palindromic Substring | M | `dp/` | |

## 各資料夾題數

| Folder | 題數 |
|---|---|
| `array/` | 19 |
| `hashmap/` | 11 |
| `tree/` | 11 |
| `graph/` | 10 |
| `stack/` | 6 |
| `linked-list/` | 6 |
| `trie/` | 2 |
| `dp/` | 8 |
| `backtracking/` | 5 |
| `heap/` | 2 |
