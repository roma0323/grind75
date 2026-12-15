# Trie（字典樹 / Prefix Tree）

## 這是什麼

一棵「字元樹」：每條邊是一個字元，從 root 往下走的路徑拼起來就是一個字。**共用前綴的字共用同一條路**。

```
insert("apple"), insert("app"), insert("ape")

root
 └ a
   └ p
     ├ p  (end ✓ "app")
     │ └ l
     │   └ e  (end ✓ "apple")
     └ e  (end ✓ "ape")
```

```python
class TrieNode:
    def __init__(self):
        self.children = {}     # 字元 → 下一個 node
        self.is_end = False    # 有沒有一個字在這裡結束
```

## 三個基本操作（都是 O(L)，L = 字的長度）

| 操作 | 怎麼做 |
|---|---|
| insert | 從 root 一個字元一個字元往下走，沒有路就開新 node；最後一個 node 設 `is_end = True` |
| search（整個字） | 一路往下走，路斷了 → False；走完要看 `is_end` |
| startsWith（前綴） | 一路往下走，走得完就 True（不用看 `is_end`） |

## 為什麼不用 set

`set` 查整個字很快，但「有沒有字用 `app` 開頭」要掃過全部字 → O(N·L)。Trie 只要走 L 步，跟存了多少字無關。

## 常見陷阱

- `search` 忘了檢查 `is_end` → 只放了 "apple" 也會說 "app" 存在
- root 本身不代表任何字元
- `children` 用 dict 或長度 26 的 list 都可以；dict 比較好寫

## 常用 technique

| Technique | 什麼時候想到 | 例題 |
|---|---|---|
| 基本 trie | 查前綴、autocomplete | Implement Trie |
| Trie + DFS | 有萬用字元 `.`，要試每個小孩 | Add and Search Words |
| Trie + backtracking | 在格子裡找很多個字 | Word Search II |

## 題目

| # | Problem | Difficulty | Technique | File |
|---|---|---|---|---|
| 208 | [Implement Trie (Prefix Tree)](https://leetcode.com/problems/implement-trie-prefix-tree/) | Medium | trie (children dict + is_end) | [0208-implement-trie-prefix-tree.py](0208-implement-trie-prefix-tree.py) |
| 211 | [Design Add and Search Words Data Structure](https://leetcode.com/problems/design-add-and-search-words-data-structure/) | Medium | trie + DFS（`.` 試每個小孩） | [0211-design-add-and-search-words-data-structure.py](0211-design-add-and-search-words-data-structure.py) |
