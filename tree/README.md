# Binary Tree（二元樹）

## 這是什麼

和 linked list 很像，也是一堆 node 用指標串起來；差別是每個 node 有**兩個**「下一個」：`left`（左小孩）和 `right`（右小孩）。

```
        4          ← root（根）
      /   \
     2     7       ← 4 的左小孩是 2、右小孩是 7
    / \   / \
   1   3 6   9     ← leaf（葉子）：沒有小孩的 node
```

LeetCode 給的定義：

```python
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
```

手上通常只有 `root`。

### 名詞

| 名詞 | 意思 |
|---|---|
| root | 最上面那個 node |
| leaf | 沒有小孩的 node |
| subtree（子樹） | 某個 node 和它底下全部的 node；例如以 2 為 root 的子樹是 2、1、3 |
| height（高度） | root 到最深的 leaf 有幾層 |

### LeetCode 的陣列表示法

`[4,2,7,1,3,6,9]` 是**一層一層、由左到右**寫下來的：第 1 層 `4`，第 2 層 `2,7`，第 3 層 `1,3,6,9`。空位會寫 `null`。

規則（就是 BFS 的順序）：

1. 第一格是 root。
2. 之後每個**真的 node**，照順序往後拿兩格：先放左小孩，再放右小孩；沒有那個小孩就寫 `null`。
3. `null` 本身沒有小孩，**不會**再往後佔格子。
4. 最後面多出來的 `null` 會省略不寫。

例：`[3,9,20,null,null,15,7]`

| 輪到誰 | 拿走的兩格 | 意思 |
|---|---|---|
| 3 | `9, 20` | 3 的左 = 9、右 = 20 |
| 9 | `null, null` | 9 沒有小孩（是 leaf） |
| 20 | `15, 7` | 20 的左 = 15、右 = 7 |

```
    3
   / \
  9   20
     /  \
    15   7
```

因為規則 3，不能用 heap 的公式 `2i+1`、`2i+2` 去找小孩。例：`[1,null,2,3]` 的 `3` 是 `2` 的左小孩。

## 最重要的觀念：遞迴

**每個 node 的左邊、右邊本身也是一棵樹。** 所以樹的題目常常可以寫成：

> 處理好自己 + 交給遞迴處理左子樹 + 交給遞迴處理右子樹

而且一定要有**終止條件**：`root is None`（空樹）時直接回傳。

## 走訪方式

| 方式 | 順序 | 常用工具 |
|---|---|---|
| DFS（深度優先） | 一路往下走到底再回頭 | 遞迴，或自己用 stack |
| BFS（廣度優先） | 一層一層走 | queue（`collections.deque`） |

```python
from collections import deque
queue = deque([root])
queue.append(x)     # 從右邊放進去，O(1)
queue.popleft()     # 從左邊拿出來，O(1)（list.pop(0) 是 O(n)，不要用）
```

## 複雜度

- 每個 node 看一次 → **O(n) time**
- 遞迴的 call stack 深度 = 樹高 h → **O(h) space**
  - 平衡的樹：h ≈ log n
  - 歪成一條線（每個 node 只有一個小孩）：h = n

## 常見陷阱

- 忘了寫 `if root is None` → `None.left` → `AttributeError`
- 交換左右時寫成兩行：`root.left = root.right` 之後原本的 left 就不見了；用 Python 的同時賦值 `a, b = b, a`
- BFS 用 `list.pop(0)` → 每次 O(n)；改用 `deque.popleft()`

## 常用 technique

| Technique | 什麼時候想到 | 例題 |
|---|---|---|
| DFS（recursion） | 答案可以由「左子樹的答案 + 右子樹的答案」組出來 | Invert、Max Depth、Balanced、Diameter、LCA |
| BFS（level order） | 跟「層」有關：每層的值、每層最右邊 | Level Order Traversal、Right Side View |
| BST property | 左 < 根 < 右 → 可以只走一邊；inorder 走出來是排序好的 | LCA of BST、Validate BST、Kth Smallest |
| Build tree | preorder 第一個是 root，到 inorder 找它切左右 | Construct from Preorder and Inorder |

## 題目

| # | Problem | Difficulty | Technique | File |
|---|---|---|---|---|
| 226 | [Invert Binary Tree](https://leetcode.com/problems/invert-binary-tree/) | Easy | DFS recursion: swap left / right, then recurse (BFS also works) | [0226-invert-binary-tree.py](0226-invert-binary-tree.py) |
| 104 | [Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/) | Easy | DFS recursion: 1 + max(left, right) (BFS level count also works) | [0104-maximum-depth-of-binary-tree.py](0104-maximum-depth-of-binary-tree.py) |
| 110 | [Balanced Binary Tree](https://leetcode.com/problems/balanced-binary-tree/) | Easy | DFS post-order (bottom-up): return height, or -1 if unbalanced | [0110-balanced-binary-tree.py](0110-balanced-binary-tree.py) |
| 235 | [Lowest Common Ancestor of a BST](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/) | Medium | BST property: both smaller → left, both bigger → right, else split point = LCA | [0235-lowest-common-ancestor-of-a-binary-search-tree.py](0235-lowest-common-ancestor-of-a-binary-search-tree.py) |
| 102 | [Binary Tree Level Order Traversal](https://leetcode.com/problems/binary-tree-level-order-traversal/) | Medium | BFS with a queue: `for _ in range(len(queue))` processes one level per round | [0102-binary-tree-level-order-traversal.py](0102-binary-tree-level-order-traversal.py) |
| 199 | [Binary Tree Right Side View](https://leetcode.com/problems/binary-tree-right-side-view/) | Medium | BFS level order: keep the last node of each level (`i == size - 1`) | [0199-binary-tree-right-side-view.py](0199-binary-tree-right-side-view.py) |
| 98 | [Validate Binary Search Tree](https://leetcode.com/problems/validate-binary-search-tree/) | Medium | BST property: DFS passing (low, high) down — left gets (low, val), right gets (val, high) | [0098-validate-binary-search-tree.py](0098-validate-binary-search-tree.py) |
| 230 | [Kth Smallest Element in a BST](https://leetcode.com/problems/kth-smallest-element-in-a-bst/) | Medium | BST property: inorder is sorted — iterative inorder with a stack, return on the kth pop | [0230-kth-smallest-element-in-a-bst.py](0230-kth-smallest-element-in-a-bst.py) |
| 236 | [Lowest Common Ancestor of a Binary Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/) | Medium | DFS post-order: return p / q / None up; found on both sides → current node is the LCA | [0236-lowest-common-ancestor-of-a-binary-tree.py](0236-lowest-common-ancestor-of-a-binary-tree.py) |
| 105 | [Construct Binary Tree from Preorder and Inorder Traversal](https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/) | Medium | Build tree: preorder pointer gives each root, hashmap finds it in inorder, recurse on (left, mid-1) then (mid+1, right) | [0105-construct-binary-tree-from-preorder-and-inorder-traversal.py](0105-construct-binary-tree-from-preorder-and-inorder-traversal.py) |
