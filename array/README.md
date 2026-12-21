# Array（Python `list`）

> 放在這裡的題目：**除了 array / index 之外，不需要別的工具**就能解。
> input 是 string 也算（string 就是一排字元）。DP 的 dp table、backtracking 的 path 也都是 array。

## 這是什麼

一排**連續存放**的元素，每個位置有編號（index），從 0 開始。

```
index:   0   1   2   3   4   5
prices: [7,  1,  5,  3,  6,  4]
```

```python
prices = [7, 1, 5, 3, 6, 4]
prices[0]        # 7，第一個
prices[-1]       # 4，最後一個
len(prices)      # 6
prices[1:]       # [1, 5, 3, 6, 4]，從 index 1 到最後（slice，會複製一份）
for i in range(len(prices)): ...   # 走 index
for p in prices: ...               # 走值
for i, p in enumerate(prices): ... # 同時要 index 和值
```

## 複雜度

| 操作 | 複雜度 |
|---|---|
| 用 index 取值 / 改值 | O(1) |
| 尾端 `append` / `pop()` | O(1) |
| 開頭或中間插入 / 刪除 | O(n)，後面全部要搬 |
| `x in arr`（找值） | O(n) |
| `arr[a:b]` slice | O(b − a)，會複製 |
| `sort()` | O(n log n) |

## 常見陷阱

- **Off-by-one**：`range(len(a))` 是 0 到 len−1；用 `a[i + 1]` 時迴圈要少跑一次
- 空陣列或只有一個元素時，`a[0]`、`a[1]` 會不會出錯
- 一邊走訪一邊刪除元素 → index 會亂掉
- slice（`a[1:]`）會複製一份，佔 O(n) 空間

---

# 常用 technique

| Technique | 什麼時候想到 |
|---|---|
| [One pass / prefix / greedy](#one-pass--prefix--greedy) | 一路掃過去，順便記住「到目前為止」的某個值 |
| [Two pointers](#two-pointers) | 對稱 / 回文、已排序找一對數、原地修改 |
| [Binary search](#binary-search) | 已排序、要求 O(log n)、答案有單調性 |
| [Intervals](#intervals) | 區間合併 / 插入：先照起點 sort，再一個一個比 |
| [Simulation](#simulation) | 照題意一步一步做，沒有特別套路（Spiral Matrix、atoi） |
| [Backtracking](#backtracking) | 列出所有組合 / 排列 / 子集合：選 → 遞迴 → 撤銷 |
| [DP（Dynamic Programming）](#dpdynamic-programming) | 大問題可以拆成重疊的小問題，用 dp array 記住小問題的答案 |

## One pass / prefix / greedy

- 雙迴圈常常能降成一個迴圈：掃過去時順便記住「到目前為止」的最小值、最大值、總和
- 例：Best Time to Buy and Sell Stock 記最低價；Maximum Subarray（Kadane）記「以這格結尾的最大和」
- **Prefix sum**：`prefix[i]` = 前 i 個的總和 → 任一段 `a[l:r]` 的和 = `prefix[r] - prefix[l]`，O(1)

## Two pointers

同時用兩個 index（指標）在資料上移動，每一步根據比較結果決定移哪一個。

```
1) 從兩端往中間（相向）
   left →               ← right
   [a, b, c, d, c, b, a]

2) 同方向，一快一慢
   slow →
   fast →→
   [1, 1, 2, 3, 3, 4]
```

```python
left, right = 0, len(s) - 1
while left < right:
    # 比較 s[left] 和 s[right]
    left += 1
    right -= 1
```

**為什麼快**：暴力解常常是雙迴圈 O(n²)，或是先複製一份資料 O(n) 空間。兩個指標**每一步至少有一個往前走**，總共最多走 n 步 → **O(n) time**，只用兩個整數 → **O(1) space**。

**什麼時候想到它**
- **對稱 / 回文**：頭尾一起比（Valid Palindrome）
- **已排序的 array 找一對數**：和太小就移 left、太大就移 right（3Sum）
- **原地（in-place）修改 array**：一個指標讀、一個指標寫（Sort Colors）
- Linked list 的快慢指標 → 見 `linked-list/`

**常見陷阱**
- `left < right` 還是 `left <= right`：中間那一個要不要比？（回文題中間那一個不用比）
- 內層 `while` 跳過字元時忘了也檢查 `left < right` → 可能跑出界（例：整串都是符號 `",."`）
- 比較完忘了移動指標 → 無窮迴圈

## Binary search

在**已排序**的資料裡找東西：每次看中間那個，就能丟掉一半不可能的範圍。像翻字典找 "m"：翻到中間看到 "p"，就知道要往前，後半本直接不看。

```
找 9：
index: 0   1   2   3   4   5
nums: [-1, 0,  3,  5,  9,  12]
       L       M           R     nums[M]=3 < 9 → 答案在右半，L = M+1
                   L   M   R     nums[M]=9 → 找到
```

```python
left, right = 0, len(nums) - 1
while left <= right:
    mid = (left + right) // 2
    if nums[mid] == target:
        return mid
    elif nums[mid] < target:
        left = mid + 1      # mid 已經看過、太小 → 丟掉 mid 和左邊
    else:
        right = mid - 1     # mid 已經看過、太大 → 丟掉 mid 和右邊
return -1
```

**為什麼是 O(log n)**：每一步範圍砍半，n → n/2 → n/4 → … → 1，最多 log₂n 次。n = 10⁴ 時，線性掃描最多 10000 步，二分搜尋最多約 14 步。

**什麼時候想到它**
- 資料**已排序**，要找某個值或某個位置
- 題目要求 **O(log n)**
- 答案有「單調性」：某個點之前都不行、之後都行（First Bad Version）→ 二分找那個分界點

**常見陷阱**
- `while left <= right`（有 `=`）：範圍只剩一個元素時也要檢查
- `left = mid + 1` / `right = mid - 1`：忘了 ±1 → `left == right` 時 mid 不變，**無窮迴圈**
- `//` 是整數除法；`/` 會得到小數，不能當 index
- 其他語言要寫 `left + (right - left) // 2` 避免整數溢位；Python 不會溢位，但面試時可以提一句

## Intervals

每個東西是一段 `[start, end]`（會議時間、區段）。幾乎每一題的第一步都是：**照 start 排序**，排完之後只要跟「前一段」比就好。

```
排序後：[1,3] [2,6] [8,10] [15,18]
         └──┬──┘
        2 <= 3 → 重疊 → 合成 [1,6]
```

```python
intervals.sort(key=lambda x: x[0])     # 照 start 排
merged = [intervals[0]]
for start, end in intervals[1:]:
    if start <= merged[-1][1]:           # 跟上一段重疊
        merged[-1][1] = max(merged[-1][1], end)   # 延長（要取 max，可能整段被包住）
    else:
        merged.append([start, end])
```

**兩段 `[a, b]`、`[c, d]` 什麼時候重疊**：`a <= d and c <= b`。排過序（a <= c）之後只要看 `c <= b`。

**什麼時候想到它**：題目給一堆 `[start, end]`，問合併、插入、會不會撞、最少要幾個房間。

**常見陷阱**
- 忘了 sort（題目沒說有排好）
- 合併時直接用 `end` 蓋掉，沒取 `max` → `[1,10]` 加 `[2,3]` 會變 `[1,3]`
- 端點相碰算不算重疊（`[1,4]`、`[4,5]`）→ 先問；Merge Intervals 算重疊（用 `<=`）
- 「最少幾間會議室」要另外排 end（或用 heap），不是單純合併

**這 80 題裡的**：252 Meeting Rooms 🔒（排序後看相鄰有沒有撞）· 57 Insert Interval（左邊不重疊的、重疊的合成一段、右邊不重疊的）· 56 Merge Intervals（上面的模板）

## Simulation

沒有特別的演算法，**照題目說的一步一步做**。難的地方是細節：邊界、進位、正負號、空白。

**怎麼做**
1. 先把規則用自己的話講一次，列出所有特殊情況
2. 用幾個變數記「現在的狀態」（位置、方向、進位、正負號）
3. 一步一步更新狀態，直到結束

**常見陷阱**
- Spiral Matrix：四個邊界 `top / bottom / left / right` 每走完一條就要縮；最後一圈只剩一列或一行時會重複走 → 每條邊走之前再檢查 `top <= bottom`、`left <= right`
- Add Binary：從**右邊**加回來，記 `carry`；兩條長度不同；最後 `carry` 還有 1 要補上
- Roman to Integer：小的在大的**左邊**就是減（IV = 4）→ 看下一個字比自己大就減
- atoi：前導空白、`+` / `-`、遇到非數字就停、超過 32-bit 要夾在 `[-2^31, 2^31 - 1]`

**這 80 題裡的**：67 Add Binary · 13 Roman to Integer（用 hashmap 存字母對應的值，放在 `hashmap/`）· 54 Spiral Matrix · 8 String to Integer (atoi)

## Backtracking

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

**這 80 題裡的**：78 Subsets · 46 Permutations · 39 Combination Sum · 17 Letter Combinations of a Phone Number（每一層 = 一個數字，選它對應的一個字母）· 79 Word Search（grid + backtrack）

## DP（Dynamic Programming）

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

### 這 80 題的 DP 分類

| 類型 | 狀態長怎樣 | 例題 |
|---|---|---|
| 1D：看前一兩格 | `dp[i]` 只靠 `dp[i-1]`、`dp[i-2]` | 70 Climbing Stairs · 198 House Robber（`dp[i] = max(dp[i-1], dp[i-2] + nums[i])`） |
| 1D：看前面很多格 | `dp[i]` 要試所有選擇 | 322 Coin Change（`dp[a] = min(dp[a - coin] + 1)`）· 139 Word Break（`dp[i]` = 前 i 個字能不能切） |
| 2D grid | `dp[r][c]` 從上面和左邊來 | 62 Unique Paths（`dp[r][c] = dp[r-1][c] + dp[r][c-1]`） |
| 背包（選或不選） | `dp[s]` = 能不能湊出總和 s | 416 Partition Equal Subset Sum（湊出 `total / 2`） |
| 同時記最大和最小 | 負負得正 → 兩個都要記 | 152 Maximum Product Subarray |
| 從中間往外擴 | 每個中心往兩邊擴 | 5 Longest Palindromic Substring |

**什麼時候想到它**
- 問「**有幾種方法**」「**最少 / 最多**」「**能不能**」
- 每一步有幾個選擇，而且選了之後剩下的問題跟原題長得一樣（只是比較小）
- 暴力遞迴寫得出來，但會重算 → 加 memo 就是 DP

**常見陷阱**
- `dp` 長度：通常要 `n + 1`（多一格放「0 個」的情況）
- 起始值放錯（Coin Change：`dp[0] = 0`，其他設成 `inf`，最後還是 `inf` → 回傳 -1）
- 0/1 背包（每個只能用一次）bottom-up 時要**從大到小**跑，不然同一個數會被用兩次
- 先講 brute force 遞迴（指數級）→ 再加 memo → 再改成填表，這個順序面試官最愛聽

---

## 題目

| # | Problem | Difficulty | Technique | File |
|---|---|---|---|---|
| 11 | [Container With Most Water](https://leetcode.com/problems/container-with-most-water/) | Medium | two pointers (move the shorter side) | [0011-container-with-most-water.py](0011-container-with-most-water.py) |
| 15 | [3Sum](https://leetcode.com/problems/3sum/) | Medium | sort + two pointers | [0015-3sum.py](0015-3sum.py) |
| 31 | [Next Permutation](https://leetcode.com/problems/next-permutation/) | Medium | scan from right (pivot, swap, reverse) | [0031-next-permutation.py](0031-next-permutation.py) |
| 33 | [Search in Rotated Sorted Array](https://leetcode.com/problems/search-in-rotated-sorted-array/) | Medium | binary search (pick the sorted half) | [0033-search-in-rotated-sorted-array.py](0033-search-in-rotated-sorted-array.py) |
| 53 | [Maximum Subarray](https://leetcode.com/problems/maximum-subarray/) | Medium | Kadane (one pass) | [0053-maximum-subarray.py](0053-maximum-subarray.py) |
| 75 | [Sort Colors](https://leetcode.com/problems/sort-colors/) | Medium | three pointers (Dutch National Flag) | [0075-sort-colors.py](0075-sort-colors.py) |
| 121 | [Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) | Easy | one pass (track min) | [0121-best-time-to-buy-and-sell-stock.py](0121-best-time-to-buy-and-sell-stock.py) |
| 125 | [Valid Palindrome](https://leetcode.com/problems/valid-palindrome/) | Easy | two pointers | [0125-valid-palindrome.py](0125-valid-palindrome.py) |
| 134 | [Gas Station](https://leetcode.com/problems/gas-station/) | Medium | greedy (one pass, reset start) | [0134-gas-station.py](0134-gas-station.py) |
| 169 | [Majority Element](https://leetcode.com/problems/majority-element/) | Easy | Boyer-Moore voting (one pass) | [0169-majority-element.py](0169-majority-element.py) |
| 238 | [Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/) | Medium | prefix / suffix product | [0238-product-of-array-except-self.py](0238-product-of-array-except-self.py) |
| 278 | [First Bad Version](https://leetcode.com/problems/first-bad-version/) | Easy | binary search (find the first true) | [0278-first-bad-version.py](0278-first-bad-version.py) |
| 704 | [Binary Search](https://leetcode.com/problems/binary-search/) | Easy | binary search (closed interval) | [0704-binary-search.py](0704-binary-search.py) |
