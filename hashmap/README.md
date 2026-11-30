# Hashmap（Python `dict`）

## 這是什麼

存「key → value」配對的資料結構。用 key 算出一個 hash 值，直接跳到存放位置，所以查找、新增、刪除**平均都是 O(1)**。

```python
seen = {}             # 空 dict
seen[2] = 0           # 新增 / 更新：key 2 → value 0
seen[2]               # 取值 → 0（key 不存在會 KeyError）
seen.get(5, -1)       # 安全取值，不存在回傳 -1
2 in seen             # 查 key 在不在 → True，O(1)
del seen[2]           # 刪除
for k, v in seen.items(): ...
```

## 複雜度

| 操作 | dict | list |
|---|---|---|
| `x in ...` | O(1) | O(n) |
| 用 key / index 取值 | O(1) | O(1)（index） |
| 新增 | O(1) | O(1)（append） |
| 空間 | O(n) | O(n) |

> dict 的 O(1) 是**平均**；hash 碰撞極端時最壞 O(n)。面試講 "average O(1)" 比較精確。

## 什麼時候想到它

- 要快速回答「**之前看過 X 嗎？**」→ 存看過的東西（例：Two Sum 找 complement）
- 要**計數**（每個元素出現幾次）
- 要**分組**（同一個特徵的東西放一起）
- 暴力解的瓶頸是「內層迴圈在找東西」→ 換成 dict 查，O(n²) 降成 O(n)

核心取捨：**用空間換時間**。

## 常用工具

```python
from collections import Counter, defaultdict

Counter("aab")              # {'a': 2, 'b': 1}，計數
groups = defaultdict(list)  # 不存在的 key 自動給 []
groups["x"].append(1)       # 不會 KeyError
```

## 常見陷阱

- key 不存在直接 `d[k]` → `KeyError`；用 `in`、`.get()` 或 `defaultdict`
- key 必須 hashable：`int`、`str`、`tuple` 可以；`list`、`dict` 不行（要轉成 `tuple`）
- 「先查再存」還是「先存再查」順序會影響答案（Two Sum：要先查，否則會配到自己）

## 常用 technique

| Technique | 什麼時候想到 | 例題 |
|---|---|---|
| Complement lookup | 找「另一半」：存看過的，查 `target - x` 在不在 | Two Sum |
| Counting | 比較出現次數：`Counter` 或 dict 計數 | Valid Anagram、Ransom Note、Longest Palindrome |
| Mapping table | 固定的對照表（符號 → 數值） | Roman to Integer |
| Grouping | 同一個特徵的放一起：特徵當 key | Group Anagrams |
| Seen set | 只要知道「看過沒」→ 用 `set` | Contains Duplicate、Valid Sudoku |
| Sliding window + set / counter | 連續一段的條件，用 set / counter 記窗口內容 | Longest Substring Without Repeating Characters、Find All Anagrams |
| Hashmap + binary search | 每個 key 底下是排序好的 list，再二分 | Time Based Key-Value Store |

## 題目

| # | Problem | Difficulty | Technique | File |
|---|---|---|---|---|
| 1 | [Two Sum](https://leetcode.com/problems/two-sum/) | Easy | complement lookup | [0001-two-sum.py](0001-two-sum.py) |
| 242 | [Valid Anagram](https://leetcode.com/problems/valid-anagram/) | Easy | counting | [0242-valid-anagram.py](0242-valid-anagram.py) |
| 383 | [Ransom Note](https://leetcode.com/problems/ransom-note/) | Easy | counting | [0383-ransom-note.py](0383-ransom-note.py) |
| 409 | [Longest Palindrome](https://leetcode.com/problems/longest-palindrome/) | Easy | counting | [0409-longest-palindrome.py](0409-longest-palindrome.py) |
| 217 | [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) | Easy | seen set | [0217-contains-duplicate.py](0217-contains-duplicate.py) |
| 49 | [Group Anagrams](https://leetcode.com/problems/group-anagrams/) | Medium | grouping (count tuple key) | [0049-group-anagrams.py](0049-group-anagrams.py) |
| 36 | [Valid Sudoku](https://leetcode.com/problems/valid-sudoku/) | Medium | seen set (per row / column / box) | [0036-valid-sudoku.py](0036-valid-sudoku.py) |
| 3 | [Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/) | Medium | sliding window + last-seen index | [0003-longest-substring-without-repeating-characters.py](0003-longest-substring-without-repeating-characters.py) |
| 438 | [Find All Anagrams in a String](https://leetcode.com/problems/find-all-anagrams-in-a-string/) | Medium | fixed-size sliding window + letter counts | [0438-find-all-anagrams-in-a-string.py](0438-find-all-anagrams-in-a-string.py) |
| 981 | [Time Based Key-Value Store](https://leetcode.com/problems/time-based-key-value-store/) | Medium | hashmap of sorted lists + binary search | [0981-time-based-key-value-store.py](0981-time-based-key-value-store.py) |
