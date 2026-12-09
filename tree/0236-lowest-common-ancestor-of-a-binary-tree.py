r"""
#236 Lowest Common Ancestor of a Binary Tree · Medium · Tree · Technique: DFS post-order — return the found node up, split point = LCA
Problem: https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/
Editorial: https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/editorial/

Given a binary tree, find the lowest common ancestor (LCA) of two given nodes in the tree.
"The lowest common ancestor is defined between two nodes p and q as the lowest node in T that has both
p and q as descendants (where we allow a node to be a descendant of itself)."
（白話：找「最深的」那個 node，它底下（含自己）同時有 p 和 q。跟 #235 不同：這是普通二元樹，
  沒有大小關係，不能靠比大小決定往左或往右。）
            3
          /   \
         5     1
        / \   / \
       6   2 0   8
          / \
         7   4
Example 1: p = 5, q = 1 → 3     （5 在左、1 在右 → 分岔點 3）
Example 2: p = 5, q = 4 → 5     （4 在 5 底下，自己算自己的後代 → 5）
Example 3: root = [1,2], p = 1, q = 2 → 1
Constraints: number of nodes in [2, 10^5]; -10^9 <= Node.val <= 10^9; all values unique; p != q;
p and q will exist in the tree.

Source: reference solutions written by Claude (not a practice attempt yet)

Approach 1 — Brute force: at each node ask "is p in my left / right subtree?" and walk down
  Start at root. If p and q are both in the left subtree → go left; both in the right → go right;
  otherwise (split, or the current node is p or q) → current node is the LCA.
  Each "is x in this subtree?" is a full DFS of that subtree, repeated at every level.
  Complexity: O(n·h) time (O(n²) for a line), O(h) space

Approach 2 — Middle: find the root→p and root→q paths, the last common node is the LCA
  One DFS that records the path to a target (backtrack when the branch doesn't contain it).
  Compare the two paths from the root; the last position where they match is the LCA.
  Complexity: O(n) time, O(n) space (two paths, up to n each) + O(h) recursion

Approach 3 — Best: one post-order DFS that returns what it found
  dfs(node) returns: None if neither p nor q is below; p or q (or the LCA) if found.
    - node is None → None; node is p or q → return node (no need to look deeper:
      if the other one is below, this node is the LCA anyway).
    - left = dfs(left), right = dfs(right).
    - both non-None → p and q are on different sides → this node is the LCA.
    - otherwise return whichever side is non-None (carry the found node upward).
  Complexity: O(n) time (each node once), O(h) space (recursion)

No try · 2026-12-09 · Roma asked for the answer before attempting (Hint S)
"""


# Definition for a binary tree node (LeetCode provides this).
class TreeNode:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None


# ---------- Approach 1: Brute force — "contains" check at every level ----------
class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        def contains(node, target):                         # target 在不在這棵子樹裡？（整棵 DFS）
            if node is None:
                return False
            if node is target:
                return True
            return contains(node.left, target) or contains(node.right, target)

        node = root
        while node:
            if node is p or node is q:                      # 自己就是其中一個 → 另一個一定在底下 → 就是它
                return node
            p_left = contains(node.left, p)
            q_left = contains(node.left, q)
            if p_left and q_left:                           # 兩個都在左邊 → 往左
                node = node.left
            elif not p_left and not q_left:                 # 兩個都在右邊 → 往右
                node = node.right
            else:                                           # 一左一右 → 分岔點
                return node
        return None


# ---------- Approach 2: Middle — compare root→p and root→q paths ----------
class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        def find_path(node, target, path):                  # 找到 target 時 path = root → target
            if node is None:
                return False
            path.append(node)                               # 先假設 target 在這條路上
            if node is target:
                return True
            if find_path(node.left, target, path) or find_path(node.right, target, path):
                return True
            path.pop()                                      # 這邊沒有 → 退回來（backtrack）
            return False

        path_p, path_q = [], []
        find_path(root, p, path_p)
        find_path(root, q, path_q)
        lca = None
        for a, b in zip(path_p, path_q):                    # 從 root 開始一起往下比
            if a is not b:                                  # 開始分岔 → 前一個就是答案
                break
            lca = a
        return lca


# ---------- Approach 3: Best — one post-order DFS ----------
class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        if root is None or root is p or root is q:          # 空 → None；碰到 p 或 q → 把自己往上交
            return root
        left = self.lowestCommonAncestor(root.left, p, q)   # 左邊找到什麼？（p / q / LCA / None）
        right = self.lowestCommonAncestor(root.right, p, q) # 右邊找到什麼？
        if left and right:                                  # 一邊一個 → 我就是分岔點 = LCA
            return root
        return left if left else right                      # 只有一邊有 → 把找到的往上傳；都沒有 → None


# ---------- Interview walkthrough（照面試流程，全英文） ----------
# 流程：1 Clarify → 2 Approach → 3 Code (say it out loud) → 4 Test → 5 Complexity → 6 Follow-up
# 只用最佳解（Approach 3, one post-order DFS）。

# ── 1. Clarify ──
# Restate: "I'm given the root of a binary tree — not a BST — and two nodes p and q, and I return the
#  deepest node that has both p and q in its subtree, where a node counts as its own descendant."
# Ask:
#   "Are p and q guaranteed to exist in the tree?"  → Yes.
#   "Can p equal q?"                                → No, p != q.
#   "Are values unique / do I compare nodes or values?" → Unique; I'll compare the node objects.
#   "If p is an ancestor of q?"                     → Then the answer is p itself.

# ── 2. Approach ──
# "Brute force: from the root, check whether p and q are both in the left subtree or both in the
#  right, and walk that way; when they split, that's the LCA. Each check is a DFS, so O of n times h."
# "Better: record the path from the root to p and to q, then the last common node is the LCA.
#  O of n time, but O of n extra space for the paths."
# "Best: one DFS that returns what it found. A node returns itself if it is p or q. Otherwise it asks
#  both children. If both sides found something, p and q are split across me, so I'm the LCA.
#  If only one side found something, I pass it up. O of n time, O of h space. Does that sound good?"

# ── 3. Code — say it out loud（literal = 照字面唸 / natural = 面試時講） ──
# if root is None or root is p or root is q: return root
#     literal: "if root is None or root is p or root is q, return root"
#     natural: "Base case: empty means nothing found; if I'm p or q, I report myself up. I don't need
#               to look below — if the other one is under me, I'm the LCA anyway."
# left = self.lowestCommonAncestor(root.left, p, q)
#     literal: "left equals lowest common ancestor of root dot left, p, q"
#     natural: "Ask the left subtree what it found."
# right = self.lowestCommonAncestor(root.right, p, q)
#     literal: "right equals lowest common ancestor of root dot right, p, q"
#     natural: "Same for the right subtree."
# if left and right: return root
#     literal: "if left and right, return root"
#     natural: "One on each side — I'm where they split, so I'm the LCA."
# return left if left else right
#     literal: "return left if left else right"
#     natural: "Otherwise pass up whatever was found, or None if neither side found anything."

# ── 4. Test ──
# Tree [3,5,1,6,2,0,8,null,null,7,4]
# Example 1: p = 5, q = 1
#   dfs(3): left = dfs(5) → 5 is p → returns 5
#           right = dfs(1) → 1 is q → returns 1
#           both non-None → return 3  ✓
# Example 2: p = 5, q = 4
#   dfs(3): left = dfs(5) → 5 is p → returns 5 immediately (never looks at 4)
#           right = dfs(1): dfs(0) None, dfs(8) None → None
#           only left → return 5  ✓
# Example 3: [1,2], p = 1, q = 2 → root is p → return 1  ✓
# Edge — p and q are siblings deep down (7 and 4): dfs(2) gets 7 and 4 → returns 2; passed up
#   through 5 and 3 as the only non-None side → 2  ✓

# ── 5. Complexity ──
# "O of n time: each node is visited at most once. O of h space for the recursion — O of log n if
#  balanced, O of n for a line."

# ── 6. Follow-up ──
# Q: "What if p or q might not be in the tree?"
#    "The early return on finding p would be wrong, so do a full traversal and count how many of p and
#     q were actually found; only return the LCA if the count is 2."
# Q: "What if it's a BST?" (#235)
#    "Use the values: both smaller → go left, both bigger → go right, else the current node. O of h
#     time, O of 1 space iteratively."
# Q: "What if each node has a parent pointer?"
#    "Walk up from p storing ancestors in a set, then walk up from q until I hit one in the set —
#     or the two-pointer trick like linked list intersection. O of h time."
# Q: "Recursion depth with 10^5 nodes in a line?"
#    "Python's default limit is ~1000, so use an iterative DFS with a parent map: build parent pointers
#     with a stack until both p and q are seen, then do the parent-pointer approach."
