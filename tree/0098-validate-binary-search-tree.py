r"""
#98 Validate Binary Search Tree · Medium · Tree · Technique: BST property — DFS passing a (low, high) range down
Problem: https://leetcode.com/problems/validate-binary-search-tree/
Editorial: https://leetcode.com/problems/validate-binary-search-tree/editorial/

Given the root of a binary tree, determine if it is a valid binary search tree (BST).
A valid BST is defined as follows:
  - The left subtree of a node contains only nodes with keys strictly less than the node's key.
  - The right subtree of a node contains only nodes with keys strictly greater than the node's key.
  - Both the left and right subtrees must also be binary search trees.
  （白話：每個 node，左邊「整棵」都要比它小、右邊「整棵」都要比它大；一樣大也不行。
    只跟爸爸比是不夠的 → 要跟上面所有祖先比。）
Example 1: root = [2,1,3] → true
Example 2: root = [5,1,4,null,null,3,6] → false   （5 的右小孩 4 比 5 小）
        5
       / \
      1   4      ← 4 < 5，卻在右邊 → false
         / \
        3   6
Trap:      root = [5,4,6,null,null,3,7] → false
        5
       / \
      4   6
         / \
        3   7    ← 3 < 6 對爸爸 OK，但 3 在 5 的右邊，必須 > 5 → false
Constraints: number of nodes in [1, 10^4]; -2^31 <= Node.val <= 2^31 - 1

Source: reference solutions written by Claude (not a practice attempt yet)

Approach 1 — Brute force: for every node, scan its whole left and right subtrees
  For each node: max(left subtree) < node.val < min(right subtree), then check both children the same way.
  Finding the max / min walks the whole subtree, and we do it at every node.
  Complexity: O(n·h) time (each node is re-scanned once per ancestor; O(n²) for a line), O(h) space

Approach 2 — Middle: inorder traversal must be strictly increasing
  Inorder (left → node → right) of a BST lists the values in sorted order. Collect the inorder list,
  then check every value is strictly bigger than the previous one.
  Complexity: O(n) time, O(n) space (the list) + O(h) stack

Approach 3 — Best: DFS passing the allowed range (low, high) down
  Every node must fit an open range (low, high) set by its ancestors. Root: (-inf, +inf).
  Going left, the node's value becomes the new upper bound: (low, node.val).
  Going right, it becomes the new lower bound: (node.val, high).
  Any node outside its range → False. None → True.
  Complexity: O(n) time (each node checked once), O(h) space (recursion)

No try · 2026-12-09 · Roma asked for the answer before attempting (Hint S)
"""
from typing import Optional


# Definition for a binary tree node (LeetCode provides this).
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# ---------- Approach 1: Brute force — scan both subtrees at every node ----------
class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def subtree_max(node):                              # 整棵子樹最大值（空的 = -inf，不會擋到）
            if node is None:
                return float('-inf')
            return max(node.val, subtree_max(node.left), subtree_max(node.right))

        def subtree_min(node):                              # 整棵子樹最小值（空的 = +inf）
            if node is None:
                return float('inf')
            return min(node.val, subtree_min(node.left), subtree_min(node.right))

        if root is None:
            return True
        if subtree_max(root.left) >= root.val:              # 左邊整棵最大的也要 < 我
            return False
        if subtree_min(root.right) <= root.val:             # 右邊整棵最小的也要 > 我
            return False
        return self.isValidBST(root.left) and self.isValidBST(root.right)   # 每個 node 都重新掃 → 重複


# ---------- Approach 2: Middle — inorder must be strictly increasing ----------
class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        values = []

        def inorder(node):                                  # 左 → 自己 → 右：BST 走出來會由小到大
            if node is None:
                return
            inorder(node.left)
            values.append(node.val)
            inorder(node.right)

        inorder(root)
        for i in range(1, len(values)):
            if values[i] <= values[i - 1]:                  # 一樣大也不行（strictly）
                return False
        return True


# ---------- Approach 3: Best — DFS with (low, high) range ----------
class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def valid(node, low, high):                         # node 的值必須在 (low, high) 之間（不含等於）
            if node is None:                                # 空樹 = 合法
                return True
            if not (low < node.val < high):                 # 超出祖先們給的範圍 → 不合法
                return False
            return (valid(node.left, low, node.val) and     # 往左：上限變成我（左邊都要 < 我）
                    valid(node.right, node.val, high))      # 往右：下限變成我（右邊都要 > 我）

        return valid(root, float('-inf'), float('inf'))     # root 沒有限制；用 inf 不會撞到 -2^31 / 2^31-1


# ---------- Interview walkthrough（照面試流程，全英文） ----------
# 流程：1 Clarify → 2 Approach → 3 Code (say it out loud) → 4 Test → 5 Complexity → 6 Follow-up
# 只用最佳解（Approach 3, DFS with a (low, high) range）。

# ── 1. Clarify ──
# Restate: "I'm given the root of a binary tree and return whether it's a valid BST: for every node,
#  everything in its left subtree is strictly smaller and everything in its right subtree is strictly
#  bigger."
# Ask:
#   "Are duplicates allowed?"               → No, strictly less / strictly greater; equal is invalid.
#   "Is it enough to compare with the parent?" (ask yourself out loud) → No, [5,4,6,null,null,3,7]:
#    3 is fine under 6 but it's in 5's right subtree, so it's invalid.
#   "Value range?"                          → Full 32-bit int, so I shouldn't use INT_MIN / INT_MAX
#                                              as sentinels; I'll use infinity.
#   "Can it be empty?"                      → At least 1 node, but I'll treat None as valid anyway.

# ── 2. Approach ──
# "The brute force: at each node, find the max of the left subtree and the min of the right subtree
#  and compare. That rescans subtrees at every node: O of n times h, O of n squared for a line."
# "Better: an inorder traversal of a BST is sorted, so I can collect it and check it's strictly
#  increasing. O of n time but O of n extra space for the list."
# "Best: pass down the range each node must fall in. The root can be anything. When I go left, the
#  current value becomes the upper bound; when I go right, it becomes the lower bound. That carries
#  every ancestor's constraint at once. O of n time, O of h space. Does that sound good?"

# ── 3. Code — say it out loud（literal = 照字面唸 / natural = 面試時講） ──
# def valid(node, low, high):
#     literal: "define valid of node, low, high"
#     natural: "A helper: is this subtree valid if every value must be strictly between low and high?"
# if node is None: return True
#     literal: "if node is None, return True"
#     natural: "An empty subtree is always valid."
# if not (low < node.val < high): return False
#     literal: "if not low less than node dot val less than high, return False"
#     natural: "If this value breaks a bound from any ancestor, it's not a BST."
# return valid(node.left, low, node.val) and valid(node.right, node.val, high)
#     literal: "return valid of node dot left, low, node dot val, and valid of node dot right,
#               node dot val, high"
#     natural: "Everything on the left must be below me, so my value is their new upper bound;
#               everything on the right must be above me, so it's their new lower bound."
# return valid(root, float('-inf'), float('inf'))
#     literal: "return valid of root, negative infinity, infinity"
#     natural: "The root has no limits."

# ── 4. Test ──
# Example 1: [2,1,3]
#   valid(2, -inf, inf): ok → valid(1, -inf, 2): ok, children None → True
#                           → valid(3, 2, inf): ok → True
#   → True  ✓
# Example 2: [5,1,4,null,null,3,6]
#   valid(5, -inf, inf) ok → left valid(1, -inf, 5) True → right valid(4, 5, inf): 4 > 5? no → False
#   → False  ✓
# Trap: [5,4,6,null,null,3,7]
#   valid(6, 5, inf) ok → valid(3, 5, 6): 3 > 5? no → False  ✓  (parent-only check would say True)
# Edge — duplicate [2,2]: valid(2, -inf, 2): 2 < 2? no → False  ✓
# Edge — single node with value 2^31 - 1: -inf < 2147483647 < inf → True  ✓

# ── 5. Complexity ──
# "O of n time: each node is checked once with O of 1 work. O of h space for the recursion — O of log n
#  if balanced, O of n if it's a line."

# ── 6. Follow-up ──
# Q: "Can you do it iteratively?"
#    "Yes, iterative inorder with a stack, keeping only the previous value: if the current value is
#     less than or equal to prev, return False. O of n time, O of h space, no list needed."
# Q: "Why not INT_MIN / INT_MAX as the starting bounds?"
#    "A node can be exactly -2^31 or 2^31 - 1, and the strict comparison would wrongly fail.
#     Infinity, or None meaning 'no bound', avoids that."
# Q: "What if duplicates were allowed on the left?"
#    "Change the left check to allow equal: low < val <= high for nodes in a left subtree — i.e. pass
#     a flag, or make the left upper bound inclusive."
# Q: "Python recursion limit with 10^4 nodes in a line?"
#    "Could exceed the default ~1000 depth; use the iterative inorder with an explicit stack."
