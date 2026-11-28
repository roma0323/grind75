"""
#876 Middle of the Linked List · Easy · Linked List · Technique: fast / slow pointers
Problem: https://leetcode.com/problems/middle-of-the-linked-list/
Editorial: https://leetcode.com/problems/middle-of-the-linked-list/editorial/

Given head of a singly linked list, return the middle node.
If there are two middle nodes, return the second one.
Constraints: 1..100 nodes, 1 <= val <= 100.

Source: reference solutions written by Claude (not a practice attempt yet)

Approach 1 — Brute force (copy nodes into an array)
  Put every node into a Python list, then return nodes[len(nodes) // 2].
  len // 2 already picks the second middle when the length is even.
  Complexity: O(n) time, O(n) space
  (Variant: count the length first, then walk n // 2 steps — O(1) space but two passes.)

Approach 2 — Optimal (fast / slow pointers, one pass)
  slow moves 1 step, fast moves 2 steps. When fast reaches the end, slow has
  walked half as far, so it is at the middle.
  Complexity: O(n) time, O(1) space, one pass

No try · 2026-11-28 · Roma asked for the answer before attempting (Hint S)

Next: try 1 — 2026-11-30, redo from blank
"""
from typing import Optional


# Definition for singly-linked list (LeetCode provides this).
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# ---------- Approach 1: Brute force (copy nodes into an array) ----------
class Solution:
    def middleNode(self, head: Optional[ListNode]) -> Optional[ListNode]:
        nodes = []                      # Python list（array），放盒子本身
        cur = head
        while cur:
            nodes.append(cur)
            cur = cur.next
        return nodes[len(nodes) // 2]   # 5 個 → index 2（第 3 個）；6 個 → index 3（第 4 個 = 第二個中點）


# ---------- Approach 2: Optimal (fast / slow pointers) ----------
class Solution:
    def middleNode(self, head: Optional[ListNode]) -> Optional[ListNode]:
        slow = fast = head              # 兩個都從 head 出發
        while fast and fast.next:       # fast 還能再走兩步才繼續；奇數個停在最後一個，偶數個停在 None
            slow = slow.next            # 慢的走 1 步
            fast = fast.next.next       # 快的走 2 步 → fast 走的距離永遠是 slow 的兩倍
        return slow                     # fast 到底時 slow 剛好走一半 = 中間


# ---------- Interview walkthrough（照面試流程，全英文） ----------
# 流程：1 Clarify → 2 Approach → 3 Code (say it out loud) → 4 Test → 5 Complexity → 6 Follow-up
# 只用正確版本（Approach 2）。

# ── 1. Clarify ──
# Restate: "Given the head of a singly linked list, return the middle node.
#           If the length is even, there are two middles and I return the second one."
# Ask:
#   "Can the list be empty?"                 → No, at least 1 node.
#   "Return the node or its value?"          → The node.
#   "Even length — first or second middle?"  → Second.
#   "Do I know the length?"                  → No.

# ── 2. Approach ──
# "Simple way: copy the nodes into an array and return the one at index length over 2.
#  That's O of n time and O of n space. Or count the length first and walk half — O of one
#  space but two passes."
# "One pass with O of one space: fast and slow pointers. Slow moves one step, fast moves two.
#  When fast reaches the end, slow has gone half the distance, so it's at the middle.
#  Does that sound good?"

# ── 3. Code — say it out loud（literal = 照字面唸 / natural = 面試時講） ──
# slow = fast = head
#     literal: "slow equals fast equals head"
#     natural: "Both start at the head."
# while fast and fast.next:
#     literal: "while fast and fast dot next"
#     natural: "Keep going while fast can take two more steps."
#     slow = slow.next
#     literal: "slow equals slow dot next"
#     natural: "Slow moves one step."
#     fast = fast.next.next
#     literal: "fast equals fast dot next dot next"
#     natural: "Fast moves two steps, so it's always twice as far as slow."
# return slow
#     literal: "return slow"
#     natural: "Fast is at the end, so slow is in the middle."

# ── 4. Test ──
# Example 1 (odd): 1 → 2 → 3 → 4 → 5
#   start  slow=1 fast=1
#   round1 slow=2 fast=3
#   round2 slow=3 fast=5   fast.next is None → stop
#   return 3  ✓
# Example 2 (even): 1 → 2 → 3 → 4 → 5 → 6
#   start  slow=1 fast=1
#   round1 slow=2 fast=3
#   round2 slow=3 fast=5
#   round3 slow=4 fast=None → stop
#   return 4 (second middle)  ✓
# Edge case — one node [1]: fast.next is None, loop skipped → return 1  ✓
# Edge case — two nodes [1,2]: round1 slow=2 fast=None → return 2 (second middle)  ✓

# ── 5. Complexity ──
# "Fast moves two steps per round, so about n over 2 rounds: O of n time.
#  Only two pointers: O of one space."

# ── 6. Follow-up ──
# Q: "What if I want the FIRST middle for even length?"
#    "Change the condition to `while fast.next and fast.next.next`, so fast stops one step
#     earlier and slow stays on the first middle."
# Q: "Why does the loop condition check both fast and fast.next?"
#    "Odd length: fast stops on the last node, so fast.next is None.
#     Even length: fast steps past the end and becomes None. I need to stop in both cases."
# Q: "Where is this used?"
#    "Splitting a list in half — merge sort on a linked list, or checking if a list is a
#     palindrome (find the middle, reverse the second half, compare)."
