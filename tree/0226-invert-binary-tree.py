r"""
#226 Invert Binary Tree · Easy · Tree · Technique: DFS (recursion) — swap left / right at every node (BFS also works)
Problem: https://leetcode.com/problems/invert-binary-tree/
Editorial: https://leetcode.com/problems/invert-binary-tree/editorial/

Given the root of a binary tree, invert the tree, and return its root.
  （白話：照鏡子。每個 node 的左小孩和右小孩互換，而且每一層都要換，不是只換 root 底下那兩個。）
Example 1: [4,2,7,1,3,6,9] → [4,7,2,9,6,3,1]
         4                4
       /   \            /   \
      2     7   →      7     2
     / \   / \        / \   / \
    1   3 6   9      9   6 3   1
Example 2: [2,1,3] → [2,3,1]
Example 3: [] → []
Constraints: number of nodes in [0, 100]; -100 <= Node.val <= 100

Source: reference solutions written by Claude (not a practice attempt yet)

Note: this problem has no slower "brute force" — every node must be visited
once, so O(n) is already optimal. The two approaches differ in HOW we visit.

Approach 1 — Iterative (BFS with a queue)
  Visit nodes level by level with a queue; swap each node's children and
  enqueue the non-empty ones. No recursion, so no recursion-depth limit.
  Complexity: O(n) time, O(w) space (w = max width of a level, up to n/2)

Approach 2 — Best: Recursion (DFS)
  Inverting a tree = swap root's left and right children, then invert each
  subtree. An empty tree (None) is already inverted.
  Complexity: O(n) time, O(h) space for the call stack
              (h = tree height: O(log n) if balanced, O(n) if it's a line)

No try · 2026-12-07 · Roma asked for the answer before attempting (Hint S)

Next: try 1 — 2026-12-09, write the recursion from blank
"""
from collections import deque  # deque 唸 "deck" /dɛk/（同撲克牌 deck），不是 "dee-queue"
from typing import Optional


# Definition for a binary tree node (LeetCode provides this).
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# ---------- Approach 1: Iterative (BFS with a queue) ----------
class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if root is None:
            return None
        queue = deque([root])                       # deque（唸 "deck"）= 兩頭都能 O(1) 進出的 list；[root] 讓隊伍一開始只有 root 一個人排隊
        while queue:
            node = queue.popleft()                  # 從前面拿出最早排隊的 node
            node.left, node.right = node.right, node.left   # 換它的兩個小孩
            if node.left:
                queue.append(node.left)             # 小孩排進隊伍，等一下也要換
            if node.right:
                queue.append(node.right)
        return root


# ---------- Approach 2: Best — Recursion (DFS) ----------
class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:  # self = 這個 Solution 物件本身（Python 自動傳入，用來呼叫 self.invertTree）；root = 要反轉的那棵樹的根 node，可能是 None
        if root is None:                    # 空樹：沒東西可換，直接回傳 None（遞迴停下來的地方）
            return None
        root.left, root.right = root.right, root.left   # 同時換：右邊先算好再一起指定，不用 temp
        self.invertTree(root.left)  # 在 class 裡呼叫自己要寫 self.；如果是一般函式或 method 裡的內部函式，直接寫名字就好
        self.invertTree(root.right)
        return root                         # 回傳同一個 root（樹是原地改的）


# ---------- Interview walkthrough（照面試流程，全英文） ----------
# 流程：1 Clarify → 2 Approach → 3 Code (say it out loud) → 4 Test → 5 Complexity → 6 Follow-up
# 只用最佳解（Approach 2, recursion）。

# ── 1. Clarify ──
# Restate: "I'm given the root of a binary tree. I mirror it — swap every node's left and right child —
#  and return the root."
# Ask:
#   "Can the tree be empty?"                    → Yes, return None.
#   "Should I modify it in place or build a new tree?" → In place is fine.
#   "How big can it be?"                        → Up to 100 nodes, so recursion depth is no problem.

# ── 2. Approach ──
# "There's no real brute force here: I have to touch every node once, so O of n is the floor."
# "I could do it level by level with a queue — BFS — swapping each node's children."
# "Simplest is recursion: inverting a tree means swapping the root's two children, then inverting
#  each subtree the same way. The base case is an empty tree, which is already inverted.
#  O of n time, O of h space for the call stack. Does that sound good?"

# ── 3. Code — say it out loud（literal = 照字面唸 / natural = 面試時講） ──
# if root is None: return None
#     literal: "if root is None, return None"
#     natural: "Base case: an empty tree is already inverted."
# root.left, root.right = root.right, root.left
#     literal: "root dot left, root dot right equals root dot right, root dot left"
#     natural: "Swap the two children. Python evaluates the right side first, so I don't need a temp."
# self.invertTree(root.left)
#     literal: "self dot invert-tree of root dot left"
#     natural: "Invert the new left subtree —"
# self.invertTree(root.right)
#     literal: "self dot invert-tree of root dot right"
#     natural: "— and the new right subtree."
# return root
#     literal: "return root"
#     natural: "The tree was changed in place, so I return the same root."

# ── 4. Test ──
# Example: [2,1,3]
#   invert(2): swap → 2.left = 3, 2.right = 1
#     invert(3): swap None, None; invert(None) ×2 → return 3
#     invert(1): same → return 1
#   return 2 → [2,3,1]  ✓
# Example 1 [4,2,7,1,3,6,9]: root swap → 4 has 7 on the left, 2 on the right;
#   invert(7) → 9, 6; invert(2) → 3, 1 → [4,7,2,9,6,3,1]  ✓
# Edge — empty tree: returns None  ✓
# Edge — one node [1]: swaps None with None, returns 1  ✓
# Edge — a line (every node only has a left child): becomes a line of right children  ✓

# ── 5. Complexity ──
# "O of n time, each node is visited once. O of h space for the recursion stack — O of log n if the tree is
#  balanced, O of n in the worst case when it's a straight line."

# ── 6. Follow-up ──
# Q: "Can you do it without recursion?"
#    "Yes, BFS with a queue: pop a node, swap its children, push the non-empty children. Or DFS with a stack —
#     same idea."
# Q: "Does the order matter — swap first or recurse first?"
#    "Swap-then-recurse (preorder) and recurse-then-swap (postorder) both work. Inorder is the trap: after
#     swapping, the old left is now on the right, so you'd invert one side twice."
# Q: "What if the tree is very deep, like 10 to the 5 nodes in a line?"
#    "Python's recursion limit is about 1000, so I'd switch to the iterative version."
# Q: "How would you check whether two trees are mirrors of each other?" (Symmetric Tree, LeetCode 101)
#    "Compare a.left with b.right and a.right with b.left recursively."
