r"""
#110 Balanced Binary Tree · Easy · Tree · Technique: DFS (post-order) — return height, or -1 if unbalanced (bottom-up, one pass)
Problem: https://leetcode.com/problems/balanced-binary-tree/
Editorial: https://leetcode.com/problems/balanced-binary-tree/editorial/

Given a binary tree, determine if it is height-balanced.
A height-balanced binary tree is a binary tree in which the depth of the two subtrees of every node
never differs by more than one.
  （白話：**每一個** node 的左子樹高度和右子樹高度，最多只能差 1。不是只看 root。）
Example 1: [3,9,20,null,null,15,7] → true
        3          ← 左邊高 1、右邊高 2，差 1 ✓
       / \
      9   20
         /  \
        15   7
Example 2: [1,2,2,3,3,null,null,4,4] → false
            1      ← 左邊高 3、右邊高 1，差 2 ✗
           / \
          2   2
         / \
        3   3
       / \
      4   4
Example 3: [] → true
Constraints: number of nodes in [0, 5000]; -10^4 <= Node.val <= 10^4

Source: reference solutions written by Claude (not a practice attempt yet)

Note: this is 104 Maximum Depth with one extra check. The question is how many times we compute heights.

Approach 1 — Brute force: top-down, recompute heights at every node
  For each node: compute the height of the left and right subtrees with the 104 function,
  check |left - right| <= 1, then recurse into both children and check them the same way.
  Problem: height() walks a whole subtree, and we call it again at every node below →
  the same heights are recomputed over and over.
  Complexity: O(n · h) time — each node is walked once for every ancestor above it
              (O(n log n) if the tree is balanced, O(n²) as the loose upper bound); O(h) space

Approach 2 — Best: bottom-up, one pass (height or -1)
  Do 104's recursion once, but let it report two things through one number:
    - a real height (>= 0) if the subtree is balanced
    - -1 if anything inside the subtree is unbalanced
  At each node: get left height; if -1, pass -1 up. Same for right. If |left - right| > 1, return -1.
  Otherwise return 1 + max(left, right). Answer = height(root) != -1.
  Each node is visited once.
  Complexity: O(n) time, O(h) space for the call stack
              (h = height: O(log n) if balanced, O(n) if it's a line)

No try · 2026-12-08 · Roma asked for the answer before attempting (Hint S)
"""
from typing import Optional


# Definition for a binary tree node (LeetCode provides this).
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# ---------- Approach 1: Brute force — top-down, recompute heights ----------
class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if root is None:                                    # 空樹算平衡
            return True
        left = self.height(root.left)                       # 左子樹高度（整棵走一遍）；呼叫的是「另一個」function height，不是 isBalanced 自己
        right = self.height(root.right)                     # 右子樹高度（整棵走一遍）；一樣只是問 height 要一個數字
        if abs(left - right) > 1:                           # 自己這個 node 就不平衡
            return False
        return self.isBalanced(root.left) and self.isBalanced(root.right)  # 這才是 isBalanced 自己的遞迴：root 只檢查了自己，還要叫左右小孩各自去檢查；底下的高度又重算一次

    def height(self, node: Optional[TreeNode]) -> int:     # 就是 104 maxDepth：另一個獨立的遞迴，只負責回傳高度，不管平不平衡
        if node is None:
            return 0
        return 1 + max(self.height(node.left), self.height(node.right))  # height 自己的遞迴：我的高度 = 1 + 比較高的那個小孩


# ---------- Approach 2: Best — bottom-up, one pass (height or -1) ----------
class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def height(node: Optional[TreeNode]) -> int:
            if node is None:                                # 空樹高度 0
                return 0
            left = height(node.left)                        # 左子樹高度（-1 = 裡面已經不平衡）
            if left == -1:                                  # 左邊壞了 → 不用看右邊，直接往上傳 -1
                return -1
            right = height(node.right)                      # 右子樹高度
            if right == -1:                                 # 右邊壞了 → 往上傳 -1
                return -1
            if abs(left - right) > 1:                       # 自己這個 node 差超過 1 → 不平衡
                return -1
            return 1 + max(left, right)                     # 平衡 → 回傳真的高度（同 104）

        return height(root) != -1                           # 沒有拿到 -1 就是平衡


# ---------- Interview walkthrough（照面試流程，全英文） ----------
# 流程：1 Clarify → 2 Approach → 3 Code (say it out loud) → 4 Test → 5 Complexity → 6 Follow-up
# 只用最佳解（Approach 2, bottom-up height or -1）。

# ── 1. Clarify ──
# Restate: "I'm given the root of a binary tree. I return true if, at every node, the heights of the
#  left and right subtrees differ by at most one."
# Ask:
#   "Does every node have to satisfy it, or just the root?"   → Every node.
#   "What does an empty tree return?"                         → True.
#   "Is height counted in nodes or edges?"                    → Doesn't matter here, only the difference
#                                                               matters; I'll count nodes, empty = 0.
#   "How big can it be?"                                      → Up to 5000 nodes.

# ── 2. Approach ──
# "The brute force is top-down: at each node, compute the left and right heights with a separate height
#  function, check the difference, then recurse into both children. But height walks the whole subtree,
#  and I call it again at every level, so that's O of n times h — O of n squared in the worst case."
# "Better: compute heights bottom-up in one pass. My helper returns the height of a subtree, or minus one
#  if it's already unbalanced. At each node I get the left and right heights; if either is minus one, or
#  they differ by more than one, I return minus one. Otherwise I return one plus the max.
#  Every node is visited once, so O of n time, O of h space. Does that sound good?"

# ── 3. Code — say it out loud（literal = 照字面唸 / natural = 面試時講） ──
# def height(node):
#     literal: "define height of node"
#     natural: "I'll write a helper that returns the height, or minus one if the subtree isn't balanced."
# if node is None: return 0
#     literal: "if node is None, return zero"
#     natural: "Base case: an empty tree is balanced with height zero."
# left = height(node.left)
#     literal: "left equals height of node dot left"
#     natural: "Get the left subtree's height."
# if left == -1: return -1
#     literal: "if left equals minus one, return minus one"
#     natural: "If the left side is already unbalanced, pass that up and skip the right side."
# right = height(node.right)
#     literal: "right equals height of node dot right"
#     natural: "Same for the right subtree,"
# if right == -1: return -1
#     literal: "if right equals minus one, return minus one"
#     natural: "and pass it up if it's unbalanced."
# if abs(left - right) > 1: return -1
#     literal: "if abs of left minus right is greater than one, return minus one"
#     natural: "Now check this node: if the two sides differ by more than one, it's unbalanced."
# return 1 + max(left, right)
#     literal: "return one plus max of left, right"
#     natural: "Otherwise it's balanced, and its height is one plus the taller side."
# return height(root) != -1
#     literal: "return height of root is not equal to minus one"
#     natural: "The whole tree is balanced if we never got minus one."

# ── 4. Test ──
# Example 1: [3,9,20,null,null,15,7]
#   height(9)  → left 0, right 0, diff 0 → 1
#   height(15) → 1, height(7) → 1 → height(20): left 1, right 1, diff 0 → 2
#   height(3): left 1, right 2, diff 1 → 3  → 3 != -1 → True  ✓
# Example 2: [1,2,2,3,3,null,null,4,4]
#   height(4) → 1, height(4) → 1 → height(3, left one) = 2
#   height(3, right one) = 1 → height(2, left one): left 2, right 1 → 3
#   height(2, right one) = 1
#   height(1): left 3, right 1, diff 2 → -1 → False  ✓
# Edge — empty tree: height 0 → True  ✓
# Edge — one node: left 0, right 0 → 1 → True  ✓
# Edge — a line 1 → 2 → 3 (all right children):
#   height(3) = 1; height(2): left 0, right 1 → 2; height(1): left 0, right 2, diff 2 → -1 → False  ✓

# ── 5. Complexity ──
# "O of n time: each node is visited once and does constant work. O of h space for the call stack —
#  O of log n if the tree is balanced, O of n if it's a straight line."

# ── 6. Follow-up ──
# Q: "Why minus one?"
#    "A real height is never negative, so minus one can't be mistaken for one. I could also return a pair
#     (is_balanced, height), but one number is shorter."
# Q: "The tree can be 5000 deep. Is recursion safe in Python?"
#    "Python's default recursion limit is about 1000, and my recursion goes to the bottom before it checks
#     anything, so a long line could crash. I'd raise it with sys.setrecursionlimit, or do an iterative
#     post-order traversal with a stack and store each node's height in a dictionary."
# Q: "Why not top-down?"
#    "Top-down asks for heights before the children are known, so it recomputes them at every level.
#     Bottom-up (post-order) gets the children's answers first and builds on them — each node once."
# Q: "Diameter of the tree?" (LeetCode 543)
#    "Same bottom-up height function; at each node, left height plus right height is a candidate path,
#     and I keep the max in a variable outside the recursion."
