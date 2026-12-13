r"""
#105 Construct Binary Tree from Preorder and Inorder Traversal · Medium · Tree · Technique: Build tree — preorder gives the root, inorder index splits left / right (hashmap for O(1) lookup)
Problem: https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/
Editorial: https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/editorial/

Given two integer arrays preorder and inorder where preorder is the preorder traversal of a binary tree
and inorder is the inorder traversal of the same tree, construct and return the binary tree.
（白話：給你同一棵樹的兩種走法，把樹還原出來。
  preorder = 自己 → 左 → 右：第一個一定是 root。
  inorder  = 左 → 自己 → 右：root 左邊的都在左子樹、右邊的都在右子樹。）
Example 1: preorder = [3,9,20,15,7], inorder = [9,3,15,20,7] → [3,9,20,null,null,15,7]
    3
   / \
  9   20
     /  \
    15   7
  preorder[0] = 3 → root；inorder 裡 3 的左邊 [9] = 左子樹、右邊 [15,20,7] = 右子樹
Example 2: preorder = [-1], inorder = [-1] → [-1]
Constraints: 1 <= preorder.length <= 3000; inorder.length == preorder.length;
-3000 <= values <= 3000; all values unique; inorder / preorder are guaranteed valid.

Source: reference solutions written by Claude (not a practice attempt yet)

Approach 1 — Brute force: recursion with list slicing and inorder.index()
  root = preorder[0]; mid = inorder.index(root) = size of the left subtree.
  Left subtree:  preorder[1 : mid + 1], inorder[:mid]
  Right subtree: preorder[mid + 1 :],   inorder[mid + 1 :]
  Easy to write, but every call does an O(n) index() search and O(n) slice copies.
  Complexity: O(n²) time (a line-shaped tree), O(n²) space for the slices in the worst case

Approach 2 — Best: hashmap value → inorder index + a moving preorder pointer + (left, right) bounds
  Precompute index_of[value] = position in inorder → finding the root's position is O(1).
  Instead of slicing, pass the inorder range (left, right) this subtree covers.
  Preorder is consumed in order: a single pointer pre_i; each call takes preorder[pre_i] as its root,
  then builds the LEFT subtree first (preorder is root → left → right), then the right.
  Empty range (left > right) → None.
  Complexity: O(n) time (each node built once, O(1) work), O(n) space (hashmap) + O(h) recursion

No try · 2026-12-12 · Roma asked for the answer before attempting (Hint S)
"""
from typing import List, Optional


# Definition for a binary tree node (LeetCode provides this).
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# ---------- Approach 1: Brute force — slicing + index() ----------
class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        if not preorder:                                    # 切到空的 list → 這裡沒有 node
            return None                                     # 交回「沒東西」→ 上一層的手接到 None

        root_val = preorder[0]                              # preorder 第一個 = 這棵樹的 root 的值（例：3）
        root = TreeNode(root_val)                           # 做出一個 node，值是 3，左右手先空著（None）
        mid = inorder.index(root_val)                       # 在 inorder 找 3 的位置（例：1）= 左子樹有 mid 個 node（O(n) 搜尋）

        left_pre = preorder[1:mid + 1]                      # preorder 左塊：位置 1 ~ mid（結束不含 → 寫 mid+1）例：[9]
        left_in = inorder[:mid]                             # inorder 左塊：位置 0 ~ mid-1 例：[9]
        right_pre = preorder[mid + 1:]                      # preorder 右塊：位置 mid+1 ~ 最後 例：[20,15,7]
        right_in = inorder[mid + 1:]                        # inorder 右塊：位置 mid+1 ~ 最後 例：[15,20,7]

        root.left = self.buildTree(left_pre, left_in)       # 左塊丟回同一個函式 → 它建好交回一個 node → 接到左手
        root.right = self.buildTree(right_pre, right_in)    # 右塊也一樣 → 接到右手
        return root                                         # 兩隻手都接好了 → 把自己交回給上一層


# ---------- Approach 2: Best — hashmap + preorder pointer + inorder bounds ----------
class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        index_of = {val: i for i, val in enumerate(inorder)}   # 事先記好「值 → 在 inorder 第幾格」例：{9:0, 3:1, 15:2, 20:3, 7:4}；取代 index() 每次掃一遍
        self.pre_i = 0                                      # 指著 preorder「下一個要當 root」的格子；取代暴力法每次拿切片的 [0]；用 self. 是因為內層 build 要「改」它，寫成普通變數 pre_i 就要在 build 裡加 nonlocal pre_i，不然 UnboundLocalError；self = 這個 Solution 物件，pre_i 存在物件身上 → buildTree 和 build 都能讀能改

        def build(left, right):                             # 這一塊 = inorder 的第 left ~ right 格（含兩端）；只傳兩個數字，不切 list
            if left > right:                                # 範圍是空的（例：0 ~ -1）→ 沒有 node；= 暴力法的 if not preorder
                return None                                 # 交回「沒東西」→ 上一層的手接到 None
            root_val = preorder[self.pre_i]                 # 拿 preorder 下一個 = 這一塊的 root；= 暴力法的 preorder[0]
            self.pre_i += 1                                 # 用掉了 → 指標往後一格，下一次呼叫拿下一個；self 是 buildTree 層的變數（build 往外借），改的是 self 裡面的 pre_i，不是改變數 → 不用 nonlocal
            root = TreeNode(root_val)                       # 做出 node，左右手先空著
            mid = index_of[root_val]                        # 查表 O(1) 拿 root 在 inorder 的位置；= 暴力法的 inorder.index()
            root.left = build(left, mid - 1)                # 左塊 = root 左邊那段 → 建好接左手；一定要先建左（preorder 是 自己→左→右）
            root.right = build(mid + 1, right)              # 右塊 = root 右邊那段 → 建好接右手
            return root                                     # 兩隻手接好 → 交回上一層

        return build(0, len(inorder) - 1)                   # 一開始這一塊 = 整個 inorder（第 0 ~ 最後一格）


# ---------- Interview walkthrough（照面試流程，全英文） ----------
# 流程：1 Clarify → 2 Approach → 3 Code (say it out loud) → 4 Test → 5 Complexity → 6 Follow-up
# 只用最佳解（Approach 2, hashmap + preorder pointer + inorder bounds）。

# ── 1. Clarify ──
# Restate: "I'm given the preorder and inorder traversals of the same binary tree, and I rebuild the
#  tree and return its root."
# Ask:
#   "Are values unique?"               → Yes. That's what lets me locate the root in inorder.
#   "Are both arrays valid and the same length?" → Yes, guaranteed.
#   "Can they be empty?"               → At least 1 node, but empty would return None.

# ── 2. Approach ──
# "Key facts: preorder is root, left, right — so the first element is the root. Inorder is left,
#  root, right — so everything before the root in inorder is the left subtree, everything after is
#  the right subtree."
# "Brute force: take preorder[0], find it in inorder with index(), slice both arrays into left and
#  right parts, and recurse. The index search and slicing are O of n per call, so O of n squared."
# "Better: build a hashmap from value to inorder index so finding the root is O of 1. Instead of
#  slicing, pass the inorder bounds of the current subtree, and walk preorder with one pointer —
#  because preorder visits root, then the whole left subtree, then the right, I must build the left
#  subtree first. That's O of n time and O of n space. Does that sound good?"

# ── 3. Code — say it out loud（literal = 照字面唸 / natural = 面試時講） ──
# index_of = {val: i for i, val in enumerate(inorder)}
#     literal: "index of equals a dict of val to i, for i, val in enumerate inorder"
#     natural: "Map each value to its position in inorder, so I can split in O of 1."
# self.pre_i = 0
#     literal: "self dot pre i equals zero"
#     natural: "Pointer to the next root in preorder."
# def build(left, right):
#     literal: "define build of left, right"
#     natural: "Build the subtree made of inorder from left to right, inclusive."
# if left > right: return None
#     literal: "if left greater than right, return None"
#     natural: "Empty range means no node here."
# root_val = preorder[self.pre_i]; self.pre_i += 1
#     literal: "root val equals preorder at self dot pre i; self dot pre i plus equals one"
#     natural: "The next value in preorder is this subtree's root; consume it."
# mid = index_of[root_val]
#     literal: "mid equals index of at root val"
#     natural: "Where the root sits in inorder — left of it is the left subtree, right of it the right."
# root.left = build(left, mid - 1)
#     literal: "root dot left equals build of left, mid minus one"
#     natural: "Build the left subtree first, since preorder lists it next."
# root.right = build(mid + 1, right)
#     literal: "root dot right equals build of mid plus one, right"
#     natural: "Then the right subtree."
# return build(0, len(inorder) - 1)
#     literal: "return build of zero, len of inorder minus one"
#     natural: "The whole tree covers the whole inorder array."

# ── 4. Test ──
# preorder = [3,9,20,15,7], inorder = [9,3,15,20,7], index_of = {9:0, 3:1, 15:2, 20:3, 7:4}
#   build(0,4): root 3 (pre_i → 1), mid 1
#     left  = build(0,0): root 9 (pre_i → 2), mid 0
#               build(0,-1) None, build(1,0) None → 9
#     right = build(2,4): root 20 (pre_i → 3), mid 3
#               left  = build(2,2): root 15 (pre_i → 4) → 15
#               right = build(4,4): root 7  (pre_i → 5) → 7
#             → 20 with children 15, 7
#   → [3,9,20,null,null,15,7]  ✓
# Edge — single node [-1], [-1]: build(0,0) → root -1, both children None  ✓
# Edge — left-only line: preorder [3,2,1], inorder [1,2,3] → each mid is the right end,
#   right range always empty → 3 → 2 → 1 down the left  ✓

# ── 5. Complexity ──
# "O of n time: every value becomes a node exactly once, and each call does O of 1 work thanks to the
#  hashmap. O of n space for the hashmap, plus O of h for the recursion."

# ── 6. Follow-up ──
# Q: "Why must the left subtree be built before the right?"
#    "Because the preorder pointer is shared: after the root, preorder lists the entire left subtree,
#     then the right. Building right first would grab left-subtree values as roots."
# Q: "What if values could repeat?"
#    "Then the root's position in inorder is ambiguous, and the tree isn't uniquely determined."
# Q: "Postorder + inorder (#106)?"
#    "Same idea, but the root is the LAST element: walk postorder from the end, and build the right
#     subtree first."
# Q: "Preorder + postorder?"
#    "Not unique in general (a single child could be left or right); #889 assumes a full binary tree."
# Q: "Recursion depth for 3000 nodes in a line?"
#    "Could exceed Python's ~1000 default; raise the limit or use an iterative stack-based build."
