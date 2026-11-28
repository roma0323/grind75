"""
#141 Linked List Cycle · Easy · Linked List · Technique: fast / slow pointers (Floyd)
Problem: https://leetcode.com/problems/linked-list-cycle/
Editorial: https://leetcode.com/problems/linked-list-cycle/editorial/

Given head of a linked list, return True if some node can be reached again by
following next (there is a cycle), else False. pos (where the tail connects) is
NOT passed in.
Constraints: 0..10^4 nodes, -10^5 <= val <= 10^5.
Follow-up: O(1) memory.

Source: reference solutions written by Claude (not a practice attempt yet)

Approach 1 — Brute force (hash set of visited nodes)
  Walk the list and remember every node (the object, not its val) in a set.
  If we reach a node already in the set, there is a cycle; if we reach None, no cycle.
  Complexity: O(n) time, O(n) space — fails the follow-up

Approach 2 — Optimal (fast / slow pointers, Floyd's cycle detection)
  slow moves 1 step, fast moves 2 steps. No cycle -> fast hits None.
  Cycle -> once both are inside the loop, fast gains 1 step per round on slow,
  so it must land on slow (they meet).
  Complexity: O(n) time, O(1) space

No try · 2026-11-28 · Roma asked for the answer before attempting (Hint S)

Next: try 1 — 2026-11-30, redo from blank
"""
from typing import Optional


# Definition for singly-linked list (LeetCode provides this).
class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None


# ---------- Approach 1: Brute force (hash set of visited nodes) ----------
class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        seen = set()            # 存走過的「盒子本身」，不是 val（不同盒子可能同值）
        cur = head
        while cur:              # 走到 None = 有盡頭 = 沒有環
            if cur in seen:     # 這個盒子之前來過 → 繞回來了 → 有環
                return True
            seen.add(cur)
            cur = cur.next
        return False


# ---------- Approach 2: Optimal (fast / slow pointers) ----------
class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow = fast = head                  # 兩個都從 head 出發
        while fast and fast.next:           # fast 要走兩步，所以 fast 和 fast.next 都不能是 None
            slow = slow.next                # 慢的走 1 步：先算右邊「slow 指的盒子的下一個」，再讓 slow 改指它；盒子本身沒動
            fast = fast.next.next           # 快的走 2 步：由左往右讀 fast → .next（下一個）→ .next（再下一個）；while 已確保 fast.next 不是 None，所以不會 AttributeError
            if slow is fast:                # 同一個盒子（用 is 比物件，不是比 val）→ 追上了 → 有環；沒環時 fast 永遠在 slow 前面、不可能重疊，只有繞回來才會碰到
                return True
        return False                        # fast 走到盡頭 → 沒有環


# ---------- Interview walkthrough（照面試流程，全英文） ----------
# 流程：1 Clarify → 2 Approach → 3 Code (say it out loud) → 4 Test → 5 Complexity → 6 Follow-up
# 只用正確版本（Approach 2）。

# ── 1. Clarify ──
# Restate: "I get the head of a singly linked list. I need to return true if following next
#           pointers ever brings me back to a node I've already visited, otherwise false."
# Ask:
#   "Can the list be empty?"                     → Yes, 0 to 10^4 nodes; empty means false.
#   "Do I get pos?"                              → No, only head.
#   "Can values repeat?"                         → Yes, so I must compare nodes, not values.
#   "Can I modify the list?"                     → Better not to.
#   "Is O(1) extra memory expected?"             → That's the follow-up, yes.

# ── 2. Approach ──
# "Simple way: walk the list and store every node in a hash set. If I see a node twice,
#  there's a cycle; if I reach null, there isn't. O of n time and O of n space."
# "To get O of one space, I'll use two pointers: slow moves one step, fast moves two.
#  If there's no cycle, fast reaches the end. If there is a cycle, both end up looping,
#  and fast closes the gap by one node each round, so it must meet slow.
#  O of n time, O of one space. Does that sound good?"

# ── 3. Code — say it out loud（literal = 照字面唸 / natural = 面試時講） ──
# slow = fast = head
#     literal: "slow equals fast equals head"
#     natural: "Both pointers start at the head."
# while fast and fast.next:
#     literal: "while fast and fast dot next"
#     natural: "Fast takes two steps, so both fast and the node after it must exist."
#     slow = slow.next
#     literal: "slow equals slow dot next"
#     natural: "Slow moves one step."
#     fast = fast.next.next
#     literal: "fast equals fast dot next dot next"
#     natural: "Fast moves two steps."
#     if slow is fast:
#     literal: "if slow is fast"
#     natural: "If they point to the same node, fast caught up, so there's a cycle."
#         return True
# return False
#     literal: "return false"
#     natural: "Fast fell off the end, so the list has an end and no cycle."

# ── 4. Test ──
# Example 1: 3 → 2 → 0 → -4 → (back to 2)
#   start  slow=3  fast=3
#   round1 slow=2  fast=0
#   round2 slow=0  fast=2     (fast: -4 → 2)
#   round3 slow=-4 fast=-4    (fast: 0 → -4)  same node → True  ✓
# Example 2: 1 → 2 → (back to 1)
#   round1 slow=2 fast=1 (2 → 1)
#   round2 slow=1 fast=1 → True  ✓
# Example 3: [1], no cycle → fast.next is None, loop skipped → False  ✓
# Edge case — empty list: fast is None → False  ✓
# Edge case — two nodes, no cycle 1 → 2: round1 fast = None → loop ends → False  ✓

# ── 5. Complexity ──
# "If there's no cycle, fast reaches the end in about n over 2 steps. If there is one,
#  once slow enters the loop, fast catches it within one lap, so less than n more steps.
#  O of n time. Only two pointers: O of one space."

# ── 6. Follow-up ──
# Q: "Why is fast guaranteed to meet slow and not jump over it?"
#    "Inside the loop, the gap between them shrinks by exactly one each round, so it goes
#     ..., 2, 1, 0 — it can't skip zero."
# Q: "Why compare with `is` instead of values?"
#    "Different nodes can have the same value; I need the same node object."
# Q: "How would you find where the cycle starts? (LeetCode 142)"
#    "After they meet, move one pointer back to head and step both one at a time;
#     where they meet again is the start of the cycle."
# Q: "How would you get the cycle length?"
#    "After they meet, keep one still and walk the other until it comes back, counting steps."
# Q: "What if fast moved 3 steps instead of 2?"
#    "It still works, because both start at the head: after t rounds they're in the same spot
#     when 2t is a multiple of the cycle length, which eventually happens. But the gap shrinks
#     by 2 per round, so fast can jump over slow and need extra laps, and I'd need one more
#     null check. Speed 2 is the simplest choice that is guaranteed to meet within slow's first lap."
