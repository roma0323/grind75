# Linked List（單向鏈結串列）

## 這是什麼

一串「節點（node）」用指標串起來。每個 node 存兩樣東西：**值（`val`）** 和 **下一個 node 在哪（`next`）**。最後一個 node 的 `next` 是 `None`。

```
head
 ↓
[1] → [2] → [4] → None
```

LeetCode 給的定義：

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
```

手上通常只有 `head`（第一個 node）；要找其他 node 只能從 head 一個一個往後走。

## 和 list（array）比較

| 操作 | Linked list | Python list |
|---|---|---|
| 取第 i 個 | O(n)，要從 head 走過去 | O(1) |
| 在已知 node 後面插入 / 刪除 | O(1)，改指標就好 | O(n)，後面全部要搬 |
| 在開頭插入 | O(1) | O(n) |
| 找某個值 | O(n) | O(n) |

## 基本操作

```python
# 走訪
cur = head
while cur:
    print(cur.val)
    cur = cur.next

# 在 node 後面插入 new
new.next = node.next
node.next = new

# 刪除 node 的下一個
node.next = node.next.next
```

## 常用技巧

- **Dummy node**：在真正的 head 前面放一個假 node，最後回傳 `dummy.next`。新串列的第一個 node 就不用特別處理（例：Merge Two Sorted Lists）。
- **兩個指標同時走**：合併兩條串列、比較兩條串列。
- **快慢指標**（之後題目會遇到）：slow 一次走 1 步、fast 一次走 2 步 → 找中點、判斷有沒有環。
- **反轉**：用 `prev`、`cur`、`nxt` 三個變數一路改 `next` 的方向。

## 常見陷阱

- 存取 `None.val` / `None.next` → `AttributeError`；迴圈條件先檢查 `while cur` / `while a and b`
- 改 `next` 之前沒先存原本的下一個 → 後面整串遺失
- 忘了把最後一個 node 的 `next` 設成 `None` → 形成環或接到舊的 node
- 空串列（`head is None`）要當場處理

## 常用 technique

| Technique | 什麼時候想到 | 例題 |
|---|---|---|
| Dummy node | 新串列的 head 可能會變 → 前面放一個假 node | Merge Two Sorted Lists、Remove Nth Node |
| Reverse | `prev`、`cur`、`nxt` 三個變數一路改方向 | Reverse Linked List |
| Fast / slow pointers | slow 走 1 步、fast 走 2 步 → 找中點、判斷環 | Middle of the Linked List、Linked List Cycle |
| Gap pointers | 先讓一個指標走 n 步，兩個再一起走 | Remove Nth Node From End of List |
| Design | hashmap 找 node + doubly linked list 調順序 | LRU Cache |

## 題目

| # | Problem | Difficulty | Technique | File |
|---|---|---|---|---|
| 21 | [Merge Two Sorted Lists](https://leetcode.com/problems/merge-two-sorted-lists/) | Easy | dummy node + two pointers | [0021-merge-two-sorted-lists.py](0021-merge-two-sorted-lists.py) |
| 141 | [Linked List Cycle](https://leetcode.com/problems/linked-list-cycle/) | Easy | fast / slow pointers (Floyd) | [0141-linked-list-cycle.py](0141-linked-list-cycle.py) |
| 876 | [Middle of the Linked List](https://leetcode.com/problems/middle-of-the-linked-list/) | Easy | fast / slow pointers | [0876-middle-of-the-linked-list.py](0876-middle-of-the-linked-list.py) |
| 19 | [Remove Nth Node From End of List](https://leetcode.com/problems/remove-nth-node-from-end-of-list/) | Medium | dummy node + gap pointers | [0019-remove-nth-node-from-end-of-list.py](0019-remove-nth-node-from-end-of-list.py) |
| 206 | [Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/) | Easy | reverse in place: prev / curr / next_node (recursive as follow-up) | [0206-reverse-linked-list.py](0206-reverse-linked-list.py) |
| 146 | [LRU Cache](https://leetcode.com/problems/lru-cache/) | Medium | design: hashmap (key → node) + doubly linked list, dummy head / tail | [0146-lru-cache.py](0146-lru-cache.py) |
