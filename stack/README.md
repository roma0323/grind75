# Stack（Python `list`）

## 這是什麼

**後進先出（LIFO, Last In First Out）**：像一疊盤子，最後放上去的最先拿走。只能從「頂端」放和拿。

Python 直接用 `list` 當 stack，把尾端當頂端：

```python
stack = []
stack.append("(")     # push：放到頂端
stack[-1]             # peek：看頂端，不拿走
stack.pop()           # pop：拿走頂端並回傳
not stack             # 是否為空 → True / False
```

## 複雜度

| 操作 | 複雜度 |
|---|---|
| push（`append`） | O(1) |
| pop（`pop()`） | O(1) |
| peek（`[-1]`） | O(1) |
| 空間 | O(n) |

> 只能從尾端操作。`pop(0)` / `insert(0, x)` 是 O(n)，那是 queue 的需求 → 用 `collections.deque`。

## 什麼時候想到它

- **配對 / 巢狀結構**：括號、HTML tag — 最近打開的要最先關掉
- **「最近的那一個」**：處理新元素時，只需要跟最近還沒處理完的元素比
- **撤銷 / 回溯**：undo、DFS 的迭代寫法
- **Monotonic stack**：找「下一個更大 / 更小的元素」（之後的題目會遇到）

## 常見陷阱

- 空 stack 直接 `pop()` 或 `[-1]` → `IndexError`；先檢查 `if stack`
- 迴圈結束後忘了檢查 stack 是否為空（例：`"(("` 沒有錯誤的 close，但仍然無效）
- 一次 pop 兩個時：先 pop 的是**右邊**的數（`b`），再 pop 的才是左邊（`a`）→ `a - b`、`a / b`
- Python 的 `//` 是往下取整（`-7 // 2 = -4`）；題目要「往 0 截斷」時用 `int(a / b)`（= -3）

## 常用 technique

| Technique | 什麼時候想到 | 例題 |
|---|---|---|
| Matching | 配對 / 巢狀：最近打開的要最先關掉 | Valid Parentheses |
| Evaluate / simulate | 遇到運算子就拿頂端兩個數來算；退格就 pop | Evaluate RPN、Backspace String Compare |
| Design | 用一個或兩個 stack 實作別的功能 | Min Stack、Implement Queue using Stacks |
| Monotonic stack | 找「下一個更大 / 更小」：stack 保持遞增或遞減 | Daily Temperatures |

## 題目

| # | Problem | Difficulty | Technique | File |
|---|---|---|---|---|
| 20 | [Valid Parentheses](https://leetcode.com/problems/valid-parentheses/) | Easy | matching | [0020-valid-parentheses.py](0020-valid-parentheses.py) |
| 232 | [Implement Queue using Stacks](https://leetcode.com/problems/implement-queue-using-stacks/) | Easy | design: two stacks (in / out), transfer only when out is empty | [0232-implement-queue-using-stacks.py](0232-implement-queue-using-stacks.py) |
| 844 | [Backspace String Compare](https://leetcode.com/problems/backspace-string-compare/) | Easy | simulate with a stack (pop on `#`); optimal: two pointers from the end + skip count | [0844-backspace-string-compare.py](0844-backspace-string-compare.py) |
| 155 | [Min Stack](https://leetcode.com/problems/min-stack/) | Medium | design: each cell stores (val, min so far) | [0155-min-stack.py](0155-min-stack.py) |
| 150 | [Evaluate Reverse Polish Notation](https://leetcode.com/problems/evaluate-reverse-polish-notation/) | Medium | evaluate: push numbers; operator → pop b then a, push `a op b`; `int(a / b)` truncates toward 0 | [0150-evaluate-reverse-polish-notation.py](0150-evaluate-reverse-polish-notation.py) |
| 739 | [Daily Temperatures](https://leetcode.com/problems/daily-temperatures/) | Medium | monotonic stack: indices of days still waiting (temps decreasing); a warmer day pops them and fills `i - j` | [0739-daily-temperatures.py](0739-daily-temperatures.py) |
