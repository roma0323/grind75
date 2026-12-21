# Array（Python `list`）

> 放在這裡的題目：**除了 array / index 之外，不需要別的工具**就能解。
> input 是 string 也算（string 就是一排字元）。DP、Backtracking 雖然也只用 array，但另外開了 `dp/`、`backtracking/` 資料夾。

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
| Backtracking → [`backtracking/`](../backtracking/README.md) | 列出所有組合 / 排列 / 子集合：選 → 遞迴 → 撤銷 |
| DP → [`dp/`](../dp/README.md) | 大問題可以拆成重疊的小問題，用 dp array 記住小問題的答案 |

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
