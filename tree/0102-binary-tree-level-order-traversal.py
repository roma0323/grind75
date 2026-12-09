r"""
#102 Binary Tree Level Order Traversal · Medium · Tree · Technique: BFS with a queue, one level per round (for _ in range(len(queue)))
Problem: https://leetcode.com/problems/binary-tree-level-order-traversal/
Editorial: https://leetcode.com/problems/binary-tree-level-order-traversal/editorial/

Given the root of a binary tree, return the level order traversal of its nodes' values.
(i.e., from left to right, level by level).
  （白話：一層一層由上往下、每層由左到右，把值收起來；每一層是一個 list。）
Example 1: root = [3,9,20,null,null,15,7] → [[3],[9,20],[15,7]]
        3          ← 第 0 層：[3]
       / \
      9   20       ← 第 1 層：[9, 20]
         /  \
        15   7     ← 第 2 層：[15, 7]
Example 2: root = [1] → [[1]]
Example 3: root = [] → []
Constraints: number of nodes in [0, 2000]; -1000 <= Node.val <= 1000

Source: reference solutions written by Claude (not a practice attempt yet)

Approach 1 — Brute force: one DFS per level
  First get the height h (like #104). Then for each level d = 0 .. h-1, run a DFS from the root that
  only collects nodes at depth d (left before right → left-to-right order).
  Complexity: O(n·h) time (every level re-walks the tree from the top; a line-shaped tree → O(n²)),
              O(h) space for the recursion (not counting the output)

Approach 2 — Best: BFS with a queue, process one whole level per round
  Put root in a deque. Each round: size = len(queue) is exactly how many nodes are on this level.
  Pop that many nodes, record their values into one list, push their non-None children (left, then right).
  The children pushed this round are exactly the next level.
  Complexity: O(n) time (each node pushed and popped once),
              O(w) space for the queue (w = widest level, up to ~n/2 in a full tree)

No try · 2026-12-09 · Roma asked for the answer before attempting (Hint S)
"""
from collections import deque
from typing import List, Optional


# Definition for a binary tree node (LeetCode provides this).
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# ---------- Approach 1: Brute force — one DFS per level ----------
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        def height(node):                                   # 跟 #104 一樣：這棵樹有幾層
            if node is None:
                return 0
            return 1 + max(height(node.left), height(node.right))

        def collect(node, depth, target, level):           # 只收「深度 == target」的 node
            if node is None:
                return
            if depth == target:                             # 到了要的那層 → 收下，不用再往下
                level.append(node.val)
                return
            collect(node.left, depth + 1, target, level)    # 先左再右 → 同一層是由左到右
            collect(node.right, depth + 1, target, level)

        result = []
        for d in range(height(root)):                       # 每一層都從 root 重走一次 → 重複走很多次
            level = []
            collect(root, 0, d, level)
            result.append(level)
        return result                                       # 空樹：height = 0 → 迴圈不跑 → []


# ---------- Approach 2: Best — BFS, one level per round ----------
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if root is None:                                    # 空樹 → []（不然會把 None 放進 queue）
            return []
        result = []
        queue = deque([root])                               # 建一個 queue，裡面先放 root（= 第 0 層）；例 1 一開始 = [node 3]，只有 1 個 TreeNode，不是整個陣列 [3,9,20,...]；deque([...]) 要給 list，寫 deque(root) 會錯；之後右邊 append、左邊 popleft 都是 O(1)
        while queue:                                        # 還有 node 沒處理 → 還有下一層
            level = []
            for _ in range(len(queue)):                     # 先記住「這一層有幾個」；迴圈中新加的小孩不算這層
                node = queue.popleft()                      # 從左邊拿 → 先進先出 → 由左到右
                level.append(node.val)
                if node.left:                               # 有小孩才放；先左再右
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            result.append(level)                            # 這層收完 → 放進答案
        return result


# ---------- Interview walkthrough（照面試流程，全英文） ----------
# 流程：1 Clarify → 2 Approach → 3 Code (say it out loud) → 4 Test → 5 Complexity → 6 Follow-up
# 只用最佳解（Approach 2, BFS one level per round）。

# ── 1. Clarify ──
# Restate: "I'm given the root of a binary tree. I return a list of lists: one list per level, top to
#  bottom, and inside each level the values go left to right."
# Ask:
#   "Can the tree be empty?"                → Yes, return an empty list.
#   "Should empty levels appear?"           → There are none; a level exists only if it has a node.
#   "How big can it be?"                    → Up to 2000 nodes.

# ── 2. Approach ──
# "The brute force: get the height, then for each level run a DFS from the root that only collects
#  nodes at that depth. That re-walks the tree once per level, so O of n times h — O of n squared if
#  the tree is a line."
# "Better is BFS with a queue. The trick is to know where a level ends: at the start of each round,
#  the queue holds exactly one level, so I read its length, pop that many nodes, collect their values,
#  and push their children — which become the next level. Each node goes in and out once, so O of n.
#  Does that sound good?"

# ── 3. Code — say it out loud（literal = 照字面唸 / natural = 面試時講） ──
# if root is None: return []
#     literal: "if root is None, return empty list"
#     natural: "Empty tree, no levels."
# result = []
#     literal: "result equals empty list"
#     natural: "This collects one list per level."
# queue = deque([root])
#     literal: "queue equals deque of list containing root"
#     natural: "The queue starts with level zero: just the root."
# while queue:
#     literal: "while queue"
#     natural: "While there's still a level to process."
# level = []
#     literal: "level equals empty list"
#     natural: "Values for this level."
# for _ in range(len(queue)):
#     literal: "for underscore in range of length of queue"
#     natural: "Right now the queue holds exactly this level, so I loop that many times —
#               children I add during the loop belong to the next level."
# node = queue.popleft()
#     literal: "node equals queue dot pop left"
#     natural: "Take the oldest node, so I go left to right."
# level.append(node.val)
#     literal: "level dot append node dot val"
#     natural: "Record its value."
# if node.left: queue.append(node.left)
#     literal: "if node dot left, queue dot append node dot left"
#     natural: "Push the left child if it exists."
# if node.right: queue.append(node.right)
#     literal: "if node dot right, queue dot append node dot right"
#     natural: "Then the right child."
# result.append(level)
#     literal: "result dot append level"
#     natural: "This level is done, add it."
# return result
#     literal: "return result"
#     natural: "All levels, top to bottom."

# ── 4. Test ──
# Example 1: [3,9,20,null,null,15,7]
#   start                 queue = [3]
#   round 1: size 1  pop 3 → level [3],        push 9, 20      queue = [9, 20]
#   round 2: size 2  pop 9 → no children; pop 20 → push 15, 7
#                    level [9, 20]                              queue = [15, 7]
#   round 3: size 2  pop 15, pop 7 → level [15, 7]              queue = []
#   result = [[3], [9, 20], [15, 7]]  ✓
# Edge — empty tree: return []  ✓
# Edge — single node [1]: one round → [[1]]  ✓
# Edge — line 1 → 2 → 3 (all right children): each level has one node → [[1], [2], [3]]  ✓

# ── 5. Complexity ──
# "O of n time: every node is pushed and popped once. O of w space for the queue, where w is the widest
#  level — in a full tree the last level has about n over 2 nodes, so O of n in the worst case.
#  The output itself is also O of n."

# ── 6. Follow-up ──
# Q: "Can you do it with DFS?"
#    "Yes: recurse with a depth. If depth equals len(result), append a new empty list; then append the
#     value to result[depth]. Visit left before right, so each level stays left to right. O of n time,
#     O of h stack."
# Q: "Bottom-up order?" (LeetCode 107)
#    "Same BFS, then reverse result at the end."
# Q: "Zigzag order?" (LeetCode 103)
#    "Same BFS; on every other level reverse the level list before adding it, or use a deque and
#     appendleft on odd levels."
# Q: "Only the rightmost node of each level?" (LeetCode 199)
#    "Same loop; keep only the last node popped in each round."
# Q: "Why deque and not a list?"
#    "list.pop(0) shifts every element, O of n each; deque.popleft is O of 1."
