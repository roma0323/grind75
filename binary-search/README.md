# Binary Search（二分搜尋）

## 這是什麼

在**已排序**的資料裡找東西：每次看中間那個，就能丟掉一半不可能的範圍。

像翻字典找 "m"：不會從第一頁翻起，而是翻到中間，看到 "p" 就知道要往前，後半本直接不看。

```
找 9：
index: 0   1   2   3   4   5
nums: [-1, 0,  3,  5,  9,  12]
       L       M           R     nums[M]=3 < 9 → 答案在右半，L = M+1
                   L   M   R     nums[M]=9 → 找到
```

## 標準寫法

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

## 為什麼是 O(log n)

每一步範圍砍半：n → n/2 → n/4 → … → 1，最多砍 log₂n 次。
n = 10⁴ 時，線性掃描最多 10000 步，二分搜尋最多約 14 步。

## 什麼時候想到它

- 資料**已排序**，要找某個值或某個位置
- 題目要求 **O(log n)**
- 答案有「單調性」：某個點之前都不行、之後都行（例：First Bad Version）→ 二分找那個分界點

## 常見陷阱

- `while left <= right`（有 `=`）：範圍只剩一個元素時也要檢查
- `left = mid + 1` / `right = mid - 1`：忘了 ±1 → `left == right` 時 mid 不變，**無窮迴圈**
- `//` 是整數除法；`/` 會得到小數，不能當 index
- 其他語言要寫 `left + (right - left) // 2` 避免整數溢位；Python 整數不會溢位，但面試時可以提一句

## 題目

| # | Problem | Difficulty | File |
|---|---|---|---|
| 704 | [Binary Search](https://leetcode.com/problems/binary-search/) | Easy | [0704-binary-search.py](0704-binary-search.py) |
