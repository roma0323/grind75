# Backtracking（回溯）

> 這是 technique 資料夾（Roma 2026-12-21 決定另開）：解題只用 array（`path`）+ 遞迴。

## 這是什麼

要「**列出所有**」組合 / 排列 / 子集合時用。想成走一棵決策樹：每一層做一個選擇，走到底就記錄答案，然後**撤銷**剛剛的選擇，回頭試下一個。

```
Subsets of [1,2,3]：每個數「拿或不拿」
                    []
           拿1 /          \ 不拿1
            [1]            []
         /     \        /    \
      [1,2]    [1]     [2]    []
      /  \    /  \    / \    / \
 [1,2,3][1,2][1,3][1][2,3][2][3] []   ← 葉子 = 2³ = 8 個答案
```

### 模板：選 → 遞迴 → 撤銷

> 上圖是「拿 / 不拿」的想法；下面的模板是另一種常見寫法（for 迴圈挑下一個要拿誰），產生的答案一樣。

```python
result = []
path = []

def backtrack(start):
    result.append(path[:])          # 記錄答案（要複製！path 之後還會被改）
    for i in range(start, len(nums)):
        path.append(nums[i])        # 選
        backtrack(i + 1)            # 遞迴：往下一層
        path.pop()                  # 撤銷：回到選之前的樣子

backtrack(0)
return result
```

### 三種題型差在哪

| 題型 | 下一層從哪開始 | 什麼時候記錄答案 | 例題 |
|---|---|---|---|
| 子集合 Subsets | `i + 1`（不回頭，避免重複） | 每個節點都記 | 78 Subsets |
| 組合 Combination | `i + 1`；**可重複用**同一個數就傳 `i` | 湊到目標時才記 | 39 Combination Sum（傳 `i`） |
| 排列 Permutation | 每次都從 0 開始，用 `used` 跳過已選的 | `len(path) == len(nums)` 才記 | 46 Permutations |

**複雜度**：通常是指數級（子集合 O(2ⁿ · n)、排列 O(n! · n)）。這是正常的，因為答案本身就有那麼多個。

**常見陷阱**
- `result.append(path)` 沒複製 → 最後全部變成同一個空 list；要寫 `path[:]` 或 `list(path)`
- 忘了 `pop()` 撤銷 → path 越來越長
- 剪枝（pruning）：Combination Sum 先 sort，`total > target` 就 `break`，不用再試更大的數
- Word Search 是在 grid 上 backtrack：走過的格子先改成 `#`，遞迴完再改回來

## 什麼時候想到它

- 題目說「**列出所有** / return all」組合、排列、子集合、切法
- n 很小（通常 ≤ 10~20），因為答案數量是指數級
- 每一步有幾個選擇，選完剩下的問題跟原題長得一樣

## 題目

| # | Problem | Difficulty | Technique | File |
|---|---|---|---|---|
| 78 | [Subsets](https://leetcode.com/problems/subsets/) | Medium | 子集合：每個節點都記答案，下一層從 `i + 1` | [0078-subsets.py](0078-subsets.py) |
| 46 | [Permutations](https://leetcode.com/problems/permutations/) | Medium | 排列：`used` 跳過已選，`len(path) == n` 才記 | 還沒做 |
| 39 | [Combination Sum](https://leetcode.com/problems/combination-sum/) | Medium | 組合 + 可重複用（傳 `i`）+ sort 剪枝 | 還沒做 |
| 17 | [Letter Combinations of a Phone Number](https://leetcode.com/problems/letter-combinations-of-a-phone-number/) | Medium | 每一層 = 一個數字，選它對應的一個字母 | 還沒做 |
| 79 | [Word Search](https://leetcode.com/problems/word-search/) | Medium | grid 上 backtrack：走過改 `#`，遞迴完改回來 | 還沒做 |
