r"""
#230 Kth Smallest Element in a BST · Medium · Tree · Technique: BST property — inorder is sorted, stop at the kth node
Problem: https://leetcode.com/problems/kth-smallest-element-in-a-bst/
Editorial: https://leetcode.com/problems/kth-smallest-element-in-a-bst/editorial/

Given the root of a binary search tree, and an integer k, return the kth smallest value (1-indexed)
of all the values of the nodes in the tree.
（白話：把 BST 裡所有值由小排到大，回傳第 k 個；k 從 1 開始算。）
Example 1: root = [3,1,4,null,2], k = 1 → 1
        3
       / \
      1   4
       \
        2          排序：1, 2, 3, 4 → 第 1 個 = 1
Example 2: root = [5,3,6,2,4,null,null,1], k = 3 → 3
          5
         / \
        3   6
       / \
      2   4
     /
    1              排序：1, 2, 3, 4, 5, 6 → 第 3 個 = 3
Constraints: number of nodes n; 1 <= k <= n <= 10^4; 0 <= Node.val <= 10^4
Follow up: If the BST is modified often (insert / delete) and you need to find the kth smallest
frequently, how would you optimize?

Source: reference solutions written by Claude (not a practice attempt yet)

Approach 1 — Brute force: inorder the whole tree into a list, return list[k - 1]
  Inorder (left → node → right) of a BST visits values in sorted order. Collect all of them,
  then index k - 1. Works, but always walks all n nodes and stores all n values even when k = 1.
  Complexity: O(n) time, O(n) space (the list) + O(h) recursion

Approach 2 — Best: iterative inorder with a stack, stop as soon as we pop the kth node
  Go left as far as possible pushing nodes; pop = the next smallest value; count it;
  if count == k → return it; otherwise move to its right child and repeat.
  Only visits the h nodes on the way down plus the first k values, and keeps only one path in the stack.
  Complexity: O(h + k) time, O(h) space (h = log n balanced, n for a line)

No try · 2026-12-09 · Roma asked for the answer before attempting (Hint S)
"""
from typing import Optional


# Definition for a binary tree node (LeetCode provides this).
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# ---------- Approach 1: Brute force — full inorder list ----------
class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        values = []

        def inorder(node):                                  # 左 → 自己 → 右：BST 走出來由小到大
            if node is None:
                return
            inorder(node.left)
            values.append(node.val)
            inorder(node.right)

        inorder(root)                                       # 全部 n 個都走完、都存起來
        return values[k - 1]                                # k 是 1-indexed → index 要 -1


# ---------- Approach 2: Best — iterative inorder, stop at k ----------
class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        stack = []
        node = root
        while node or stack:                                # 還有路可以走，或 stack 裡還有等著被拿的
            while node:                                     # 一路往左走到底，沿路的 node 先放進 stack
                stack.append(node)
                node = node.left
            node = stack.pop()                              # 拿出來的 = 目前還沒數過的最小值
            k -= 1                                          # 數到它了
            if k == 0:                                      # 剛好是第 k 個 → 直接回傳，後面不用走
                return node.val
            node = node.right                               # 比它大的下一批在右子樹 → 換走右邊
        return -1                                           # 題目保證 k <= n，不會走到這


# ---------- Interview walkthrough（照面試流程，全英文） ----------
# 流程：1 Clarify → 2 Approach → 3 Code (say it out loud) → 4 Test → 5 Complexity → 6 Follow-up
# 只用最佳解（Approach 2, iterative inorder that stops at k）。

# ── 1. Clarify ──
# Restate: "I'm given the root of a BST and an integer k, and I return the kth smallest value,
#  counting from 1."
# Ask:
#   "Is k always valid, 1 <= k <= n?"       → Yes.
#   "Can there be duplicate values?"         → Treat it as a standard BST with unique values;
#                                              if duplicates existed, each node still counts once.
#   "Is the tree balanced?"                  → Not guaranteed, so height h can be up to n.

# ── 2. Approach ──
# "The key property: an inorder traversal of a BST — left, node, right — visits the values in
#  sorted order."
# "Brute force: do a full inorder, store every value in a list, and return list[k - 1].
#  O of n time and O of n extra space, even when k is 1."
# "Better: do the inorder iteratively with a stack and count as I pop. The kth pop is the answer,
#  so I can stop right there. That's O of h plus k time and O of h space. Does that sound good?"

# ── 3. Code — say it out loud（literal = 照字面唸 / natural = 面試時講） ──
# stack = []; node = root
#     literal: "stack equals empty list, node equals root"
#     natural: "The stack holds the nodes I've passed on the way left but haven't counted yet."
# while node or stack:
#     literal: "while node or stack"
#     natural: "Keep going while there's a subtree to explore or a node waiting to be counted."
# while node: stack.append(node); node = node.left
#     literal: "while node, stack dot append node, node equals node dot left"
#     natural: "Walk left as far as I can; the leftmost node is the smallest one left."
# node = stack.pop()
#     literal: "node equals stack dot pop"
#     natural: "This is the next smallest value in sorted order."
# k -= 1; if k == 0: return node.val
#     literal: "k minus equals one; if k equals zero, return node dot val"
#     natural: "Count it; if it's the kth one, I'm done — no need to visit the rest."
# node = node.right
#     literal: "node equals node dot right"
#     natural: "The next values bigger than this one live in its right subtree, so go there."

# ── 4. Test ──
# Example 1: [3,1,4,null,2], k = 1
#   walk left: stack [3, 1], node None
#   pop 1 → k = 0 → return 1  ✓
# Example 2: [5,3,6,2,4,null,null,1], k = 3
#   walk left: stack [5, 3, 2, 1]
#   pop 1 → k = 2, right None
#   pop 2 → k = 1, right None
#   pop 3 → k = 0 → return 3  ✓   (never touched 4, 5, 6)
# Edge — single node, k = 1: stack [root] → pop → k = 0 → return root.val  ✓
# Edge — k = n (largest): visits everything, returns the rightmost node  ✓
# Edge — a line going left (sorted descending insert): stack grows to n, still correct  ✓

# ── 5. Complexity ──
# "O of h plus k time: I go down h nodes to reach the smallest, then pop k nodes. Worst case O of n.
#  O of h space for the stack — O of log n if balanced, O of n for a line."

# ── 6. Follow-up ──
# Q: "The BST is modified often and kth smallest is queried often — how to optimize?"
#    "Store in each node the size of its subtree. At a node, let left_size = size of left child:
#     if k <= left_size go left; if k == left_size + 1 it's this node; else go right with
#     k - left_size - 1. That's O of h per query, and insert / delete update sizes along the path
#     in O of h. With a balanced BST, both are O of log n."
# Q: "Why iterative instead of recursive?"
#    "It's easy to stop early, and it avoids Python's ~1000 recursion limit when the tree is a line
#     of 10^4 nodes. A recursive version works too with a counter and an early return."
# Q: "What about the kth largest?"
#    "Reverse inorder: right, node, left — walk right first, and the kth pop is the kth largest."
