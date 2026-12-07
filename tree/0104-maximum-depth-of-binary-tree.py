r"""
#104 Maximum Depth of Binary Tree · Easy · Tree · Technique: DFS (recursion) — depth = 1 + max(left depth, right depth) (BFS level count also works)
Problem: https://leetcode.com/problems/maximum-depth-of-binary-tree/
Editorial: https://leetcode.com/problems/maximum-depth-of-binary-tree/editorial/

Given the root of a binary tree, return its maximum depth.
A binary tree's maximum depth is the number of nodes along the longest path from the root node
down to the farthest leaf node.
  （白話：從 root 往下走到最遠的葉子，路上經過幾個 node（root 也算）。也就是這棵樹有幾層。）
Example 1: [3,9,20,null,null,15,7] → 3
        3          ← 第 1 層
       / \
      9   20       ← 第 2 層
         /  \
        15   7     ← 第 3 層
Example 2: [1,null,2] → 2
Constraints: number of nodes in [0, 10^4]; -100 <= Node.val <= 100

Source: reference solutions written by Claude (not a practice attempt yet)

Note: like 226, there's no slower "brute force" — every node must be visited once to know the
deepest one, so O(n) is optimal. The two approaches differ in HOW we visit.

Approach 1 — Iterative (BFS, count the levels)
  Go level by level with a queue. Each time a whole level is processed, depth += 1.
  The number of levels is the maximum depth.
  Complexity: O(n) time, O(w) space (w = widest level, up to n/2)

Approach 2 — Best: Recursion (DFS)
  The depth of a tree = 1 (the root itself) + the deeper of its two subtrees.
  An empty tree has depth 0.
  Complexity: O(n) time, O(h) space for the call stack
              (h = height: O(log n) if balanced, O(n) if it's a line)

No try · 2026-12-07 · Roma asked for the answer before attempting (Hint S)

Next: try 1 — 2026-12-09, write the recursion from blank
"""
from collections import deque  # deque 唸 "deck" /dɛk/，不是 "dee-queue"
from typing import Optional


# Definition for a binary tree node (LeetCode provides this).
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# ---------- Approach 1: Iterative (BFS, count the levels) ----------
class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if root is None:                            # 空樹 0 層
            return 0
        queue = deque([root])                       # 隊伍一開始只有 root（第 1 層）
        depth = 0
        while queue:                                # 還有某一層沒處理
            for _ in range(len(queue)):             # 先記住「這一層有幾個」，只處理這幾個
                node = queue.popleft()
                if node.left:
                    queue.append(node.left)         # 下一層的排到後面
                if node.right:
                    queue.append(node.right)
            depth += 1                              # 整層處理完 → 層數 +1
        return depth


# ---------- Approach 2: Best — Recursion (DFS) ----------
class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if root is None:                            # 空樹深度 0（遞迴停下來的地方）
            return 0
        left = self.maxDepth(root.left)             # 左子樹有幾層
        right = self.maxDepth(root.right)           # 右子樹有幾層
        return 1 + max(left, right)                 # 自己這層 1 + 比較深的那邊


# ---------- Interview walkthrough（照面試流程，全英文） ----------
# 流程：1 Clarify → 2 Approach → 3 Code (say it out loud) → 4 Test → 5 Complexity → 6 Follow-up
# 只用最佳解（Approach 2, recursion）。

# ── 1. Clarify ──
# Restate: "I'm given the root of a binary tree. I return the number of nodes on the longest path
#  from the root down to a leaf."
# Ask:
#   "Do we count nodes or edges?"               → Nodes, so a single node has depth 1.
#   "What does an empty tree return?"           → 0.
#   "How big can it be?"                        → Up to 10^4 nodes.

# ── 2. Approach ──
# "I have to look at every node to know which one is deepest, so O of n is the floor."
# "One way is BFS: process the tree level by level with a queue and count the levels."
# "The cleanest is recursion: the depth of a tree is one for the root plus the larger of the left
#  and right subtree depths. An empty tree has depth zero. O of n time, O of h space.
#  Does that sound good?"

# ── 3. Code — say it out loud（literal = 照字面唸 / natural = 面試時講） ──
# if root is None: return 0
#     literal: "if root is None, return zero"
#     natural: "Base case: an empty tree has depth zero."
# left = self.maxDepth(root.left)
#     literal: "left equals self dot max-depth of root dot left"
#     natural: "Get the depth of the left subtree,"
# right = self.maxDepth(root.right)
#     literal: "right equals self dot max-depth of root dot right"
#     natural: "and the depth of the right subtree."
# return 1 + max(left, right)
#     literal: "return one plus max of left, right"
#     natural: "My depth is one for this node plus the deeper side."

# ── 4. Test ──
# Example: [3,9,20,null,null,15,7]
#   maxDepth(9)  → left 0, right 0 → 1
#   maxDepth(15) → 1, maxDepth(7) → 1 → maxDepth(20) = 1 + max(1, 1) = 2
#   maxDepth(3)  = 1 + max(1, 2) = 3  ✓
# Example 2: [1,null,2] → maxDepth(2) = 1, maxDepth(1) = 1 + max(0, 1) = 2  ✓
# Edge — empty tree: 0  ✓
# Edge — one node: 1 + max(0, 0) = 1  ✓
# Edge — a line of 10^4 nodes: answer 10^4, but recursion goes 10^4 deep (see follow-up).

# ── 5. Complexity ──
# "O of n time, each node is visited once. O of h space for the call stack — O of log n if the tree is
#  balanced, O of n when it's a straight line."

# ── 6. Follow-up ──
# Q: "The tree can be a line of 10^4 nodes. Is recursion safe in Python?"
#    "Python's default recursion limit is about 1000, so it could crash. I'd use the BFS version, or DFS
#     with an explicit stack of (node, depth) pairs."
# Q: "What about the minimum depth?" (LeetCode 111)
#    "Careful: if one child is None, you can't take min with 0 — that side isn't a leaf. Only take the min
#     of children that exist. BFS is natural here: return the level of the first leaf you meet."
# Q: "How would you check if the tree is balanced?" (LeetCode 110)
#    "Same recursion, but return -1 if the two subtree heights differ by more than one, and pass -1 up."
# Q: "Diameter of the tree?" (LeetCode 543)
#    "Same height recursion; at each node, left height plus right height is a candidate, keep the max."
