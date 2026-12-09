r"""
#199 Binary Tree Right Side View · Medium · Tree · Technique: BFS level order — keep the last node of each level
Problem: https://leetcode.com/problems/binary-tree-right-side-view/
Editorial: https://leetcode.com/problems/binary-tree-right-side-view/editorial/

Given the root of a binary tree, imagine yourself standing on the right side of it,
return the values of the nodes you can see ordered from top to bottom.
  （白話：每一層只看得到「最右邊」那個 node；由上往下把它們的值收起來。
    注意：最右邊不一定在右子樹！右邊比較短時，下面那層會看到左子樹的 node。）
Example 1: root = [1,2,3,null,5,null,4] → [1,3,4]
        1        ← 看到 1
       / \
      2   3      ← 看到 3
       \   \
        5   4    ← 看到 4（5 被 4 擋住）
Example 2: root = [1,2,3,4,null,null,null,5] → [1,3,4,5]
          1      ← 1
         / \
        2   3    ← 3
       /
      4          ← 4（右邊這層沒東西了，所以看得到左邊的 4）
     /
    5            ← 5
Example 3: root = [1,null,3] → [1,3]
Example 4: root = [] → []
Constraints: number of nodes in [0, 100]; -100 <= Node.val <= 100

Source: reference solutions written by Claude (not a practice attempt yet)

Approach 1 — Brute force: full level order (#102), then take the last value of each level
  Build every level as a list exactly like #102, then answer = [level[-1] for level in levels].
  Complexity: O(n) time, O(n) extra space (stores every value of every level, though we only need one per level)

Approach 2 — Best: same BFS, but only keep the last node popped in each round
  Each round processes one whole level (for _ in range(len(queue))). The node popped at the last
  iteration (i == size - 1) is the rightmost of that level → append its value. No per-level lists.
  Complexity: O(n) time (each node in/out of the queue once), O(w) space for the queue (w = widest level)
  (DFS alternative: visit right before left with a depth; the first node reached at a new depth
   (depth == len(result)) is the rightmost → O(n) time, O(h) space.)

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


# ---------- Approach 1: Brute force — level order, then last of each level ----------
class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if root is None:
            return []
        levels = []                                         # 跟 #102 一模一樣：先把每一層全部收起來
        queue = deque([root])
        while queue:
            level = []
            for _ in range(len(queue)):
                node = queue.popleft()
                level.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            levels.append(level)
        return [level[-1] for level in levels]              # 每層最後一個 = 最右邊；但前面的值都白存了


# ---------- Approach 2: Best — BFS, keep only the last node of each round ----------
class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if root is None:                                    # 空樹 → 什麼都看不到
            return []
        result = []
        queue = deque([root])                               # 第 0 層只有 root
        while queue:
            size = len(queue)                               # 這一層有幾個 node（先固定，等一下會加小孩）
            for i in range(size):
                node = queue.popleft()                      # 由左到右拿
                if i == size - 1:                           # 這層最後一個 = 最右邊 → 從右邊看得到它
                    result.append(node.val)
                if node.left:                               # 左小孩也要放！右邊短時，下一層最右邊可能是它
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
        return result


# ---------- Interview walkthrough（照面試流程，全英文） ----------
# 流程：1 Clarify → 2 Approach → 3 Code (say it out loud) → 4 Test → 5 Complexity → 6 Follow-up
# 只用最佳解（Approach 2, BFS keep the last node of each level）。

# ── 1. Clarify ──
# Restate: "Looking at the tree from the right side, I see one node per level — the rightmost one.
#  I return those values from top to bottom."
# Ask:
#   "If the right subtree is shorter, do I see nodes from the left subtree below it?" → Yes, e.g.
#    [1,2,3,4] gives [1,3,4]. So it's not just walking down the right edge.
#   "Can the tree be empty?"                → Yes, return an empty list.
#   "How big?"                              → Up to 100 nodes.

# ── 2. Approach ──
# "The brute force is to do a full level order traversal, store every level, then take the last value
#  of each. That's O of n time, but it stores every value when I only need one per level."
# "Better: the same BFS, processing one level per round. Since I pop left to right, the last node I pop
#  in a round is the rightmost of that level, so I only record that one. O of n time, O of width space.
#  Does that sound good?"

# ── 3. Code — say it out loud（literal = 照字面唸 / natural = 面試時講） ──
# if root is None: return []
#     literal: "if root is None, return empty list"
#     natural: "Empty tree, nothing to see."
# result = []
#     literal: "result equals empty list"
#     natural: "One value per level goes here."
# queue = deque([root])
#     literal: "queue equals deque of list containing root"
#     natural: "Start BFS with the root as level zero."
# while queue:
#     literal: "while queue"
#     natural: "While there's another level."
# size = len(queue)
#     literal: "size equals length of queue"
#     natural: "The queue holds exactly this level right now; lock in its size."
# for i in range(size):
#     literal: "for i in range of size"
#     natural: "Go through this level left to right."
# node = queue.popleft()
#     literal: "node equals queue dot pop left"
#     natural: "Take the next node of this level."
# if i == size - 1: result.append(node.val)
#     literal: "if i equals size minus one, result dot append node dot val"
#     natural: "If it's the last one in the level, it's the rightmost — that's the one I see."
# if node.left: queue.append(node.left)
#     literal: "if node dot left, queue dot append node dot left"
#     natural: "Push the left child — it could be the rightmost of the next level."
# if node.right: queue.append(node.right)
#     literal: "if node dot right, queue dot append node dot right"
#     natural: "Then the right child."
# return result
#     literal: "return result"
#     natural: "The right side view, top to bottom."

# ── 4. Test ──
# Example 1: [1,2,3,null,5,null,4]
#   queue = [1]
#   level size 1: i=0 pop 1 (last) → result [1];       push 2, 3   queue = [2, 3]
#   level size 2: i=0 pop 2 → push 5; i=1 pop 3 (last) → result [1, 3]; push 4   queue = [5, 4]
#   level size 2: i=0 pop 5; i=1 pop 4 (last) → result [1, 3, 4]               queue = []
#   → [1, 3, 4]  ✓
# Example 2: [1,2,3,4,null,null,null,5]
#   levels: [1] → [2, 3] → [4] → [5]; last of each → [1, 3, 4, 5]  ✓  (4 and 5 come from the left side)
# Edge — empty tree → []  ✓
# Edge — [1,null,3] → [1, 3]  ✓

# ── 5. Complexity ──
# "O of n time: every node is pushed and popped once. O of w space for the queue, w being the widest
#  level — up to about n over 2 in a full tree."

# ── 6. Follow-up ──
# Q: "Can you do it with DFS?"
#    "Yes: recurse with a depth, visiting the right child before the left. The first node I reach at
#     each new depth — when depth equals len(result) — is the rightmost, so I append it. O of n time,
#     O of h stack space, which beats BFS on wide, short trees."
# Q: "Left side view?"
#    "Same BFS, record i == 0 instead of the last one; or DFS visiting left before right."
# Q: "Why not just follow root.right down?"
#    "If the right subtree is shorter, deeper levels are only visible from the left subtree —
#     Example 2 sees 4 and 5, which are on the left."
