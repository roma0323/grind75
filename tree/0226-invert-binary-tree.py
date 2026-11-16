"""
#226 Invert Binary Tree · Easy · Tree · Technique: DFS / BFS
Problem: https://leetcode.com/problems/invert-binary-tree/
Editorial: https://leetcode.com/problems/invert-binary-tree/editorial/

Source: reference solutions written by Claude (not a practice attempt yet)

Note: this problem has no slower "brute force" — every node must be visited
once, so O(n) is already optimal. The two approaches differ in HOW we visit.

Approach 1 — Recursion (DFS)
  Inverting a tree = swap root's left and right children, then invert each
  subtree. An empty tree (None) is already inverted.
  Complexity: O(n) time, O(h) space for the call stack
              (h = tree height: O(log n) if balanced, O(n) if it's a line)

Approach 2 — Iterative (BFS with a queue)
  Visit nodes level by level with a queue; swap each node's children and
  enqueue the non-empty ones. No recursion, so no recursion-depth limit.
  Complexity: O(n) time, O(w) space (w = max width of a level, up to n/2)

Next: try 1 — write both from blank without looking
"""
from collections import deque
from typing import Optional


# Definition for a binary tree node (LeetCode provides this).
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# ---------- Approach 1: Recursion (DFS) ----------
class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:  # self = 這個 Solution 物件本身（Python 自動傳入，用來呼叫 self.invertTree）；root = 要反轉的那棵樹的根 node，可能是 None
        if root is None:
            return None
        root.left, root.right = root.right, root.left
        self.invertTree(root.left)  # 在 class 裡呼叫自己要寫 self.；如果是一般函式或 method 裡的內部函式，直接寫名字就好
        self.invertTree(root.right)
        return root


# ---------- Approach 2: Iterative (BFS with a queue) ----------
class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if root is None:
            return None
        queue = deque([root])
        while queue:
            node = queue.popleft()
            node.left, node.right = node.right, node.left
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        return root
