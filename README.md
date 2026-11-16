# grind75
Grind 75 practice log for Google SWE intern intervie prep (Python)
tsing 

## File convention

**資料夾 = 拿來解題的工具（資料結構）**，不是題目給的 input。
- Valid Parentheses 的 input 是 string，但解題工具是 stack → `stack/`
- Two Sum 的 input 是 array，但解題工具是 hashmap → `hashmap/`
- 除了 array / index 之外不需要別的工具（two pointers、binary search、DP、backtracking…）→ `array/`
- Tree / graph / linked list 題目留在各自資料夾（BFS 用到的 queue 算 technique 的一部分）

**Technique** 標在每個資料夾 README 的題目表格，以及 `.py` docstring 第二行：
`#15 3Sum · Medium · Array · Technique: two pointers`

想按 technique 刷題 → 看 [`roadmap.md`](roadmap.md)（technique 索引，80 題）。

```
grind75/
├── README.md
├── roadmap.md             ← technique 索引 + 刷題順序
├── plan.md                ← 每日刷題計畫（到 12/18 面試）
├── log.md                 ← practice log
├── mock-interview/        ← 跟朋友練的逐字稿（interviewer.md / candidate.md）
├── array/                 ← 每個資料夾：README（資料結構 + 常用 technique + 題目表）+ 題目
├── hashmap/
├── stack/
├── linked-list/
├── tree/
├── trie/                  ← 之後做到再建
├── graph/
└── heap/                  ← 之後做到再建
```

Each problem `.py` file starts with the LeetCode problem + editorial links and holds two approaches, added at different times:

1. **Brute force** — written first
2. **Better solution** — added in a later try
