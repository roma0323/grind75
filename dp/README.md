# DP（Dynamic Programming，動態規劃）

> 這是 technique 資料夾（Roma 2026-12-21 決定另開）：解題只用 dp array（或 memo dict）。

## 這是什麼

一句話：**大問題的答案可以用小問題的答案組出來，而且小問題會被重複問很多次 → 算一次就存起來。**

用 Climbing Stairs 看：爬到第 n 階的方法數 = 從 n-1 階跨 1 步 + 從 n-2 階跨 2 步。

```
f(5) = f(4) + f(3)
       f(4) = f(3) + f(2)     ← f(3) 被算了兩次
              ...
純遞迴：O(2ⁿ)，一直重算
存起來：每個 f(i) 只算一次 → O(n)
```

### 解 DP 的四步（面試時照這個講）

1. **定義狀態**：`dp[i]` 代表什麼？（例：「爬到第 i 階的方法數」「搶到第 i 間為止最多拿多少」）
2. **轉移式**：`dp[i]` 怎麼用前面的算出來？（例：`dp[i] = dp[i-1] + dp[i-2]`）
3. **起始值**：最小的情況直接給答案（`dp[0]`、`dp[1]`）
4. **答案在哪**：`dp[n]`？`max(dp)`？

### 兩種寫法

```python
# Top-down：遞迴 + memo（從大問題往下拆，比較好想）
from functools import cache
@cache
def f(i):
    if i <= 1:
        return 1
    return f(i - 1) + f(i - 2)

# Bottom-up：填表（從小問題往上算，沒有遞迴深度問題）
dp = [0] * (n + 1)
dp[0] = dp[1] = 1
for i in range(2, n + 1):
    dp[i] = dp[i - 1] + dp[i - 2]
return dp[n]
```

> 如果 `dp[i]` 只用到前一兩格，可以只留兩個變數 → O(1) space（面試加分的 follow-up）。

## 常用 technique（這 80 題的 DP 分類）

| 類型 | 狀態長怎樣 | 例題 |
|---|---|---|
| 1D：看前一兩格 | `dp[i]` 只靠 `dp[i-1]`、`dp[i-2]` | 70 Climbing Stairs · 198 House Robber（`dp[i] = max(dp[i-1], dp[i-2] + nums[i])`） |
| 1D：看前面很多格 | `dp[i]` 要試所有選擇 | 322 Coin Change（`dp[a] = min(dp[a - coin] + 1)`）· 139 Word Break（`dp[i]` = 前 i 個字能不能切） |
| 2D grid | `dp[r][c]` 從上面和左邊來 | 62 Unique Paths（`dp[r][c] = dp[r-1][c] + dp[r][c-1]`） |
| 背包（選或不選） | `dp[s]` = 能不能湊出總和 s | 416 Partition Equal Subset Sum（湊出 `total / 2`） |
| 同時記最大和最小 | 負負得正 → 兩個都要記 | 152 Maximum Product Subarray |
| 從中間往外擴 | 每個中心往兩邊擴 | 5 Longest Palindromic Substring |

## 什麼時候想到它
- 問「**有幾種方法**」「**最少 / 最多**」「**能不能**」
- 每一步有幾個選擇，而且選了之後剩下的問題跟原題長得一樣（只是比較小）
- 暴力遞迴寫得出來，但會重算 → 加 memo 就是 DP

## 常見陷阱
- `dp` 長度：通常要 `n + 1`（多一格放「0 個」的情況）
- 起始值放錯（Coin Change：`dp[0] = 0`，其他設成 `inf`，最後還是 `inf` → 回傳 -1）
- 0/1 背包（每個只能用一次）bottom-up 時要**從大到小**跑，不然同一個數會被用兩次
- 先講 brute force 遞迴（指數級）→ 再加 memo → 再改成填表，這個順序面試官最愛聽

## 題目

| # | Problem | Difficulty | Technique | File |
|---|---|---|---|---|
| 70 | [Climbing Stairs](https://leetcode.com/problems/climbing-stairs/) | Easy | 1D：`dp[i] = dp[i-1] + dp[i-2]` → 兩個變數 O(1) space | [0070-climbing-stairs.py](0070-climbing-stairs.py) |
| 198 | [House Robber](https://leetcode.com/problems/house-robber/) | Medium | 1D：`dp[i] = max(dp[i-1], dp[i-2] + nums[i])`（不偷 vs 偷）→ 兩個變數 O(1) space | [0198-house-robber.py](0198-house-robber.py) |
| 62 | [Unique Paths](https://leetcode.com/problems/unique-paths/) | Medium | 2D grid：上面 + 左邊 | 還沒做 |
| 322 | [Coin Change](https://leetcode.com/problems/coin-change/) | Medium | 1D 試所有硬幣：`dp[a] = min(dp[a - coin] + 1)`，`dp[0] = 0`、其他 `inf`；要整張表 | [0322-coin-change.py](0322-coin-change.py) |
| 152 | [Maximum Product Subarray](https://leetcode.com/problems/maximum-product-subarray/) | Medium | 同時記最大和最小（負負得正） | 還沒做 |
| 139 | [Word Break](https://leetcode.com/problems/word-break/) | Medium | 1D：`dp[i]` = 前 i 個字能不能切 | 還沒做 |
| 416 | [Partition Equal Subset Sum](https://leetcode.com/problems/partition-equal-subset-sum/) | Medium | 0/1 背包：湊出 `total / 2`，由大到小跑 | 還沒做 |
| 5 | [Longest Palindromic Substring](https://leetcode.com/problems/longest-palindromic-substring/) | Medium | 從每個中心往外擴（或 2D dp） | 還沒做 |
