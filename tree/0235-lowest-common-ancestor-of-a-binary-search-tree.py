r"""
#235 Lowest Common Ancestor of a Binary Search Tree · Medium · Tree · Technique: BST property — walk down from root until p and q split to different sides
Problem: https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/
Editorial: https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/editorial/

Given a binary search tree (BST), find the lowest common ancestor (LCA) node of two given nodes in the BST.
"The lowest common ancestor is defined between two nodes p and q as the lowest node in T that has both
p and q as descendants (where we allow a node to be a descendant of itself)."
  （白話：從 root 往下走，p 和 q 都在「我底下」的 node 裡，最下面（最靠近它們）的那一個。
    自己也算自己的後代 → 如果 p 就在 q 的上面，答案就是 p。）
  BST：每個 node 左邊整棵都比它小、右邊整棵都比它大。
Example 1: root = [6,2,8,0,4,7,9,null,null,3,5], p = 2, q = 8 → 6
            6            ← 2 在左邊、8 在右邊 → 在 6 分開 → 答案 6
          /   \
         2     8
        / \   / \
       0   4 7   9
          / \
         3   5
Example 2: same tree, p = 2, q = 4 → 2   （4 在 2 底下，2 自己也算 → 答案 2）
Example 3: root = [2,1], p = 2, q = 1 → 2
Constraints: number of nodes in [2, 10^5]; -10^9 <= Node.val <= 10^9; all values unique;
             p != q; p and q exist in the BST

Source: reference solutions written by Claude (not a practice attempt yet)

Approach 1 — Brute force: ignore the BST, compare the two root-to-node paths
  Treat it as a plain binary tree. DFS to find the path root → p, and the path root → q.
  Walk both paths together from the root; the last node they share is the LCA.
  Complexity: O(n) time (DFS may visit every node), O(n) space (paths + call stack in a line-shaped tree)

Approach 2 — Best: use the BST order, walk down once
  Start at root. Compare p and q with the current node:
    - both smaller → both are in the left subtree → go left
    - both bigger  → both are in the right subtree → go right
    - otherwise (one on each side, or one of them IS this node) → this is the split point → answer
  Complexity: O(h) time (one path from the root down), O(1) space (a loop, no recursion)
              (h = height: O(log n) if balanced, O(n) if it's a line)

No try · 2026-12-09 · Roma asked for the answer before attempting (Hint S)
"""


# Definition for a binary tree node (LeetCode provides this).
class TreeNode:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None


# ---------- Approach 1: Brute force — compare the two root-to-node paths ----------
class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        def find_path(node, target, path):                 # 找 root → target 的路，存進 path
            if node is None:
                return False                                # 空的 → 告訴爸爸「這邊沒找到」
            path.append(node)                               # 先把自己放進路徑
            if node is target:                              # 找到了
                return True                                 # 告訴爸爸「找到了」→ 爸爸就不會把自己 pop 掉
            if find_path(node.left, target, path) or find_path(node.right, target, path):
                return True                                 # 在左邊或右邊找到 → 自己留在路徑上，並往上傳「找到了」
            path.pop()                                      # 兩邊都沒有 → 自己不在路上，拿掉
            return False                                    # 告訴爸爸「我這整棵都沒有」→ 爸爸繼續找另一邊

        path_p, path_q = [], []
        find_path(root, p, path_p)                          # 最外層的 True/False 沒用到；真正要的是填好的 path_p
        find_path(root, q, path_q)
        lca = None
        for a, b in zip(path_p, path_q):                    # zip = 把兩個 list 同一位置的配成一對：(p路第0個, q路第0個), (第1個, 第1個)…；短的用完就停
            if a is b:                                      # 還是同一個 node → 目前的共同祖先
                lca = a
            else:                                           # 開始分岔 → 上一個就是答案
                break
        return lca


# ---------- Approach 2: Best — use the BST order, walk down once ----------
class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        node = root                                         # 從 root 開始往下走
        while node:
            if p.val < node.val and q.val < node.val:       # 兩個都比我小 → 都在左邊
                node = node.left
            elif p.val > node.val and q.val > node.val:     # 兩個都比我大 → 都在右邊
                node = node.right
            else:                                           # 一左一右，或其中一個就是我 → 在這裡分開
                return node
        return None                                         # 題目保證 p、q 存在，不會走到這


# ---------- Interview walkthrough（照面試流程，全英文） ----------
# 流程：1 Clarify → 2 Approach → 3 Code (say it out loud) → 4 Test → 5 Complexity → 6 Follow-up
# 只用最佳解（Approach 2, walk down using the BST order）。

# ── 1. Clarify ──
# Restate: "I'm given the root of a BST and two nodes p and q. I return the lowest node that has both
#  p and q in its subtree, where a node counts as its own descendant."
# Ask:
#   "Are p and q guaranteed to be in the tree?"      → Yes.
#   "Can p equal q? Are values unique?"              → p != q, and all values are unique.
#   "If p is an ancestor of q, is the answer p?"     → Yes, a node is a descendant of itself.
#   "How big can it be?"                             → Up to 10^5 nodes.

# ── 2. Approach ──
# "The brute force ignores the BST: DFS to find the path from the root to p and to q, then the last node
#  the two paths share is the LCA. That's O of n time and O of n space."
# "But it's a BST, so I know which side each value is on. Starting at the root: if both p and q are
#  smaller than the current node, the LCA must be in the left subtree; if both are bigger, it's in the
#  right subtree. Otherwise they split here — or one of them is this node — so this node is the LCA.
#  That's one path down: O of h time, O of 1 space with a loop. Does that sound good?"

# ── 3. Code — say it out loud（literal = 照字面唸 / natural = 面試時講） ──
# node = root
#     literal: "node equals root"
#     natural: "I start at the root."
# while node:
#     literal: "while node"
#     natural: "Walk down while there's a node."
# if p.val < node.val and q.val < node.val: node = node.left
#     literal: "if p dot val is less than node dot val and q dot val is less than node dot val,
#               node equals node dot left"
#     natural: "If both values are smaller, they're both in the left subtree, so go left."
# elif p.val > node.val and q.val > node.val: node = node.right
#     literal: "else if p dot val is greater than node dot val and q dot val is greater than node dot val,
#               node equals node dot right"
#     natural: "If both are bigger, go right."
# else: return node
#     literal: "else, return node"
#     natural: "Otherwise they split here, or one of them is this node — this is the LCA."

# ── 4. Test ──
# Tree: [6,2,8,0,4,7,9,null,null,3,5]
# Example 1: p = 2, q = 8
#   node 6: 2 < 6 but 8 > 6 → split → return 6  ✓
# Example 2: p = 2, q = 4
#   node 6: 2 < 6 and 4 < 6 → go left
#   node 2: p.val == 2, not both smaller, not both bigger → return 2  ✓
# Edge — p = 3, q = 5: 6 → left to 2 → both bigger → right to 4 → split → return 4  ✓
# Edge — Example 3 [2,1], p = 2, q = 1: node 2 is p → return 2  ✓

# ── 5. Complexity ──
# "O of h time: I only walk one path from the root down — O of log n if the tree is balanced, O of n if
#  it's a line. O of 1 extra space, since it's a loop with one pointer."

# ── 6. Follow-up ──
# Q: "What if it's a normal binary tree, not a BST?" (LeetCode 236)
#    "Then I can't tell which side to go. I'd recurse into both sides: if p and q are found on different
#     sides, the current node is the LCA; otherwise pass up whichever side found something. O of n."
# Q: "Could you write it recursively?"
#    "Yes, same three cases: recurse left, recurse right, or return the node. But that uses O of h stack
#     space, so the loop is better."
# Q: "What if p or q might not be in the tree?"
#    "Walking down only tells me where they would be. I'd first check both exist with two BST searches,
#     O of h each, and return None if either is missing."
