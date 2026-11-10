# Array（Python `list`）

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

## 什麼時候想到哪種技巧

- **一路掃過去，順便記住「到目前為止」的某個值**（最小值、最大值、總和）→ 雙迴圈常常能降成一個迴圈（例：Best Time to Buy and Sell Stock 記最低價）
- **找「某一對」元素** → 先想 hashmap（Two Sum）或排序 + 兩個指標
- **連續一段（subarray）** → prefix sum、sliding window（之後的題目會遇到）

## 常見陷阱

- **Off-by-one**：`range(len(a))` 是 0 到 len−1；用 `a[i + 1]` 時迴圈要少跑一次
- 空陣列或只有一個元素時，`a[0]`、`a[1]` 會不會出錯
- 一邊走訪一邊刪除元素 → index 會亂掉
- slice（`a[1:]`）會複製一份，佔 O(n) 空間

## 題目

| # | Problem | Difficulty | File |
|---|---|---|---|
| 121 | [Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) | Easy | [0121-best-time-to-buy-and-sell-stock.py](0121-best-time-to-buy-and-sell-stock.py) |
