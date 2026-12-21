# grind75
Grind 75 practice log for Google SWE intern intervie prep (Python)
tsing 

## File convention

**資料夾 = 拿來解題的工具（資料結構）**，不是題目給的 input。
- Valid Parentheses 的 input 是 string，但解題工具是 stack → `stack/`
- Two Sum 的 input 是 array，但解題工具是 hashmap → `hashmap/`
- 除了 array / index 之外不需要別的工具（two pointers、binary search、intervals…）→ `array/`
- 例外：DP → `dp/`、Backtracking → `backtracking/`（technique 資料夾，方便單獨看）
- Tree / graph / linked list 題目留在各自資料夾（BFS 用到的 queue 算 technique 的一部分）

**Technique** 標在每個資料夾 README 的題目表格，以及 `.py` docstring 第二行：
`#15 3Sum · Medium · Array · Technique: two pointers`

想按 technique 刷題 → 看 [`roadmap.md`](roadmap.md)（technique 索引，80 題）。

```
grind75/
├── README.md
├── roadmap.md             ← technique 索引 + 刷題順序
├── plan.md                ← 每日刷題計畫（到 12/23 面試）
├── log.md                 ← practice log
├── mock-interview/        ← 跟朋友練的逐字稿（interviewer.md / candidate.md）
├── array/                 ← 每個資料夾：README（資料結構 + 常用 technique + 題目表）+ 題目
├── hashmap/
├── stack/
├── linked-list/
├── tree/
├── trie/
├── graph/
├── heap/
├── dp/                    ← technique 資料夾
└── backtracking/          ← technique 資料夾
```

## 主題速覽：每個 technique 的說明在哪個 README

| 主題 | 一句話 | 看哪裡 |
|---|---|---|
| Hashmap lookup / counting | O(1) 查「看過沒、出現幾次」 | [`hashmap/`](hashmap/README.md) |
| Sliding window | 一段連續區間，右邊進、左邊出 | [`hashmap/`](hashmap/README.md) |
| One pass / prefix / greedy | 掃一次，順便記「到目前為止」的值 | [`array/`](array/README.md#one-pass--prefix--greedy) |
| Two pointers | 兩個 index 一起移動，O(n²) → O(n) | [`array/`](array/README.md#two-pointers) |
| Binary search | 已排序 / 有單調性，每次砍半 | [`array/`](array/README.md#binary-search) |
| Intervals | 先照 start 排序，再跟前一段比 | [`array/`](array/README.md#intervals) |
| Simulation | 照題意一步一步做，小心邊界 | [`array/`](array/README.md#simulation) |
| Backtracking | 列出所有組合：選 → 遞迴 → 撤銷 | [`backtracking/`](backtracking/README.md) |
| DP | 小問題的答案存起來，組出大問題 | [`dp/`](dp/README.md) |
| Stack | 後進先出：配對、monotonic stack | [`stack/`](stack/README.md) |
| Linked list | dummy node、快慢指標、反轉 | [`linked-list/`](linked-list/README.md) |
| Tree | DFS 遞迴、BFS 一層一層、BST 大小關係 | [`tree/`](tree/README.md) |
| Trie | 字元樹，查前綴 | [`trie/`](trie/README.md) |
| Graph / grid | DFS / BFS、multi-source BFS、topological sort、union find | [`graph/`](graph/README.md) |
| Heap | 隨時拿最小 / 最大，top K | [`heap/`](heap/README.md) |

Each problem `.py` file starts with the LeetCode problem + editorial links and holds two approaches, added at different times:

1. **Brute force** — written first
2. **Better solution** — added in a later try
