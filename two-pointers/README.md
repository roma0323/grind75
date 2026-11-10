# Two Pointers（兩個指標）

## 這是什麼

不是一種資料結構，而是一種**走訪 array / string 的技巧**：同時用兩個 index（指標）在資料上移動，每一步根據比較結果決定移哪一個。

最常見的兩種形式：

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

## 為什麼快

暴力解常常是雙迴圈 O(n²)，或是先複製一份資料 O(n) 空間。兩個指標**每一步至少有一個往前走**，所以總共最多走 n 步 → **O(n) time**，而且只用兩個整數 → **O(1) space**。

## 什麼時候想到它

- **對稱 / 回文**：頭尾一起比（例：Valid Palindrome）
- **已排序的 array 找一對數**：和太小就移 left、太大就移 right
- **原地（in-place）修改 array**：一個指標讀、一個指標寫，例如移除重複元素
- **Linked list 快慢指標**：找中點、判斷有沒有環（和 `linked-list/` 一起看）

## 常見陷阱

- 迴圈條件是 `left < right` 還是 `left <= right`：中間那一個要不要比？（回文題中間那一個不用比）
- 內層 `while` 跳過字元時忘了也檢查 `left < right` → 可能跑出界（例：整串都是符號 `",."`）
- 比較完忘了移動指標 → 無窮迴圈

## 題目

| # | Problem | Difficulty | File |
|---|---|---|---|
| 125 | [Valid Palindrome](https://leetcode.com/problems/valid-palindrome/) | Easy | [0125-valid-palindrome.py](0125-valid-palindrome.py) |
