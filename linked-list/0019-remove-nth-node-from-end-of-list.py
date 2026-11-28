"""
#19 Remove Nth Node From End of List · Medium · Linked List · Technique: dummy node + gap pointers
Problem: https://leetcode.com/problems/remove-nth-node-from-end-of-list/
Editorial: https://leetcode.com/problems/remove-nth-node-from-end-of-list/editorial/

Given head of a linked list, remove the n-th node from the end and return the head.
Constraints: sz nodes, 1 <= sz <= 30, 0 <= val <= 100, 1 <= n <= sz.
Follow-up: one pass.

Source: reference solutions written by Claude (not a practice attempt yet)

Approach 1 — Brute force (two passes: count, then walk)
  Pass 1: count the length L. The n-th from the end is the (L - n)-th from the
  front (0-indexed), so its previous node is L - n steps from a dummy node.
  Pass 2: walk L - n steps from dummy, then skip the next node.
  Complexity: O(L) time, O(1) space — but two passes (fails the follow-up)

Approach 2 — Optimal (gap pointers, one pass)
  Start fast and slow at a dummy. Move fast n + 1 steps ahead, so the gap between
  them is n + 1. Then move both together until fast is None. Now slow is right
  BEFORE the node to delete: slow.next = slow.next.next.
  The dummy handles deleting the head (n == L) with no special case.
  Complexity: O(L) time, O(1) space, one pass

No try · 2026-11-28 · Roma asked for the answer before attempting (Hint S)

Next: try 1 — 2026-11-30, redo from blank
"""
from typing import Optional


# Definition for singly-linked list (LeetCode provides this).
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# ---------- Approach 1: Brute force (two passes) ----------
class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        length = 0
        cur = head
        while cur:                      # 第一趟：數總共幾個
            length += 1
            cur = cur.next
        dummy = ListNode(0, head)       # 假頭接在 head 前面；要刪的是 head 時也能用同一套
        prev = dummy
        for _ in range(length - n):     # 第二趟：走到「要刪的那個」的前一個
            prev = prev.next
        prev.next = prev.next.next      # 跳過要刪的那個 = 刪掉
        return dummy.next               # head 可能被刪，所以回傳 dummy.next 不是 head


# ---------- Approach 2: Optimal (gap pointers, one pass) ----------
class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)       # 假頭：要刪的是 head 時，slow 停在 dummy 就好；ListNode(val, next)：第 1 個參數 0 = val（隨便填，不會用到），第 2 個 head = next（箭頭指向 head）→ D → head → ...
        slow = fast = dummy
        for _ in range(n + 1):          # fast 先走 n+1 步 → 兩者距離 n+1
            fast = fast.next
        while fast:                     # 一起走，fast 走出尾巴（None）就停
            slow = slow.next
            fast = fast.next
        slow.next = slow.next.next      # slow 在要刪的那個前一個 → 跳過它
        return dummy.next               # 不能回傳 head：head 可能剛被刪掉


# ---------- Interview walkthrough（照面試流程，全英文） ----------
# 流程：1 Clarify → 2 Approach → 3 Code (say it out loud) → 4 Test → 5 Complexity → 6 Follow-up
# 只用正確版本（Approach 2）。

# ── 1. Clarify ──
# Restate: "Given the head of a linked list and n, remove the n-th node counting from the end,
#           and return the head of the resulting list."
# Ask:
#   "Is n always valid?"                         → Yes, 1 <= n <= length.
#   "Can the list have one node?"                → Yes; removing it returns an empty list.
#   "If n equals the length, I remove the head?" → Yes.
#   "Is one pass expected?"                      → That's the follow-up, yes.

# ── 2. Approach ──
# "Simple way: two passes. First count the length L, then walk L minus n steps from a dummy
#  node to reach the node before the target, and skip it. O of L time, O of one space."
# "One pass: two pointers with a fixed gap. Both start at a dummy node. I move fast n plus one
#  steps ahead, then move both together until fast falls off the end. The gap stays n plus one,
#  so slow ends right before the node to remove, and I set slow dot next to slow dot next dot next.
#  The dummy means removing the head needs no special case. Does that sound good?"

# ── 3. Code — say it out loud（literal = 照字面唸 / natural = 面試時講） ──
# dummy = ListNode(0, head)
#     literal: "dummy equals ListNode zero, head"
#     natural: "A fake node in front of head, so removing head is just like any other node."
# slow = fast = dummy
#     literal: "slow equals fast equals dummy"
#     natural: "Both start at the dummy."
# for _ in range(n + 1):
#     literal: "for underscore in range n plus one"
#     natural: "Move fast n plus one steps ahead,"
#     fast = fast.next
#     literal: "fast equals fast dot next"
# while fast:
#     literal: "while fast"
#     natural: "then move both together until fast goes past the last node."
#     slow = slow.next; fast = fast.next
# slow.next = slow.next.next
#     literal: "slow dot next equals slow dot next dot next"
#     natural: "Slow is right before the target, so skip over it."
# return dummy.next
#     literal: "return dummy dot next"
#     natural: "The real head is after the dummy — it might be a new head if I removed the old one."

# ── 4. Test ──
# Example 1: 1 → 2 → 3 → 4 → 5, n = 2 (remove 4)
#   D → 1 → 2 → 3 → 4 → 5 → None
#   fast moves 3 steps: fast = 3, slow = D
#   together: (slow, fast) = (1,4) → (2,5) → (3,None) stop
#   slow = 3, slow.next = 4 → set 3.next = 5
#   result 1 → 2 → 3 → 5  ✓
# Example 2: [1], n = 1 (remove the head)
#   D → 1 → None; fast moves 2 steps: fast = None; loop skipped; slow = D
#   D.next = 1.next = None → return None (empty)  ✓
# Example 3: [1,2], n = 1 (remove 2)
#   fast moves 2: fast = 2; together: (1, None) stop; slow = 1
#   1.next = None → [1]  ✓

# ── 5. Complexity ──
# "Fast walks the whole list once and slow follows: O of L time, one pass.
#  Only a dummy and two pointers: O of one space."

# ── 6. Follow-up ──
# Q: "Why n plus one steps and not n?"
#    "To delete a node I need the node BEFORE it. A gap of n plus one leaves slow one node
#     before the target when fast reaches None."
# Q: "Why the dummy node?"
#    "When n equals the length, the head is removed and there is no node before it.
#     The dummy is that node, so the same line slow.next = slow.next.next works."
# Q: "What if n could be larger than the length?"
#    "fast would hit None during the first loop; I'd check for that and return head unchanged."
# Q: "Is it really one pass — fast and slow together walk more than L?"
#    "Each node is visited by fast once; slow trails behind. It's a single traversal, which is
#     what the follow-up means, though total pointer moves are about 2L."
