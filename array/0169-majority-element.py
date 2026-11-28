"""
#169 Majority Element · Easy · Array · Technique: Boyer-Moore voting (one pass)
Problem: https://leetcode.com/problems/majority-element/
Editorial: https://leetcode.com/problems/majority-element/editorial/

Source: reference solutions written by Claude (not a practice attempt yet)

Approach 1 — Brute force
  For each number, count how many times it appears; return the one with count > n // 2.
  Complexity: O(n^2) time, O(1) space

Approach 2 — Better (hashmap count)
  Count each number in a dict; return the first one whose count goes above n // 2.
  Complexity: O(n) time, O(n) space

Approach 3 — Optimal (Boyer-Moore voting)
  Keep a candidate and a count. Same number → count + 1, different → count - 1.
  When count hits 0, the next number becomes the new candidate.
  The majority appears more than half the time, so it can never be fully cancelled out.
  Complexity: O(n) time, O(1) space

No try · 2026-11-22 · Roma asked for the answer before attempting (Hint S)

Try 1 · 2026-11-28 · Roma · 11/22 複習，在別處寫完（沒貼 code），自評 AC · Hint N

Next: try 2 — 2026-11-30
"""
from typing import List


# ---------- Approach 1: Brute force ----------
class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        for x in nums:
            if nums.count(x) > len(nums) // 2:   # count() 本身就是 O(n) → 整體 O(n^2)
                return x


# ---------- Approach 2: Hashmap count ----------
class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        count = {}
        for x in nums:
            count[x] = count.get(x, 0) + 1       # 新 key 用 .get(x, 0) 避免 KeyError
            if count[x] > len(nums) // 2:        # 一超過一半就可以直接回傳
                return x


# ---------- Approach 3: Optimal (Boyer-Moore voting) ----------
class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        candidate = None                         # 目前的候選人
        count = 0                                # 候選人目前「淨票數」
        for x in nums:
            if count == 0:                       # 票數歸零 → 換 x 當新候選人
                candidate = x
            if x == candidate:                   # 同一個數 → 投贊成票
                count += 1
            else:                                # 不同的數 → 互相抵銷一票
                count -= 1
        return candidate                         # 題目保證 majority 一定存在，所以不用再驗證；不保證時（例 [2,3,2,1,1,3,2] 會回 2，但 2 只有 3 次 ≤ 7//2）要再掃一次確認次數 > n//2


# ---------- Interview walkthrough（照面試流程，全英文） ----------
# 流程：1 Clarify → 2 Approach → 3 Code (say it out loud) → 4 Test → 5 Complexity → 6 Follow-up
# 只用最佳解（Approach 3）。

# ── 1. Clarify ──
# Restate: "So I need the number that appears more than n over two times, and I return it."
# Ask:
#   "Is the majority element guaranteed to exist?" → Yes, always exists.
#   "Can the array be empty?"                      → No, length >= 1.
#   "Can numbers be negative?"                     → Yes, -10^9 to 10^9.
#   "Strictly more than half, or at least half?"   → Strictly more than floor(n / 2).

# ── 2. Approach ──
# "Brute force: for each number, count how often it appears. That's O of n squared."
# "Better: a hashmap from number to count, return the one above n over two.
#  O of n time, but O of n space."
# "Best: Boyer-Moore voting. I keep one candidate and a count. A matching number adds one,
#  a different number cancels one. Since the majority has more than half the votes,
#  it survives all the cancelling. O of n time and O of one space. Does that sound good?"

# ── 3. Code — say it out loud（literal = 照字面唸 / natural = 面試時講） ──
# candidate = None
#     literal: "candidate equals None"
#     natural: "I start with no candidate."
# count = 0
#     literal: "count equals zero"
#     natural: "And the candidate's vote count is zero."
# for x in nums:
#     literal: "for x in nums"
#     natural: "I go through each number."
#     if count == 0:
#         literal: "if count equals equals zero"
#         natural: "If the count dropped to zero, the old candidate is cancelled out..."
#         candidate = x
#         literal: "candidate equals x"
#         natural: "...so the current number becomes the new candidate."
#     if x == candidate:
#         literal: "if x equals equals candidate"
#         natural: "If this number matches the candidate,"
#         count += 1
#         literal: "count plus equals one"
#         natural: "it's one more vote for it."
#     else:
#         count -= 1
#         literal: "else, count minus equals one"
#         natural: "Otherwise it cancels one vote."
# return candidate
#     natural: "Since a majority is guaranteed, whoever is left is the answer."

# ── 4. Test ──
# Example 2: nums = [2, 2, 1, 1, 1, 2, 2]
#   x=2: count 0 → cand=2, match → count=1
#   x=2: match → count=2
#   x=1: no    → count=1
#   x=1: no    → count=0
#   x=1: count 0 → cand=1, match → count=1
#   x=2: no    → count=0
#   x=2: count 0 → cand=2, match → count=1
#   return 2  ✓
# Example 1: [3, 2, 3] → cand=3 (1) → 2 cancels (0) → cand=3 (1) → return 3  ✓
# Edge case — one element: [5] → 5  ✓
# Edge case — negatives: [-1, -1, 2] → -1  ✓

# ── 5. Complexity ──
# "Time is O of n, one pass over the array.
#  Space is O of one, just the candidate and the count."

# ── 6. Follow-up ──
# Q: "What if the majority is not guaranteed to exist?"
#    "Do a second pass to count the candidate, and return it only if its count is above n over two."
# Q: "Why does voting work?"
#    "Each cancel removes one majority vote at most together with one non-majority vote.
#     The majority has more votes than everyone else combined, so it can't run out first."
# Q: "Find all elements that appear more than n over three times?" (#229)
#    "Same idea with two candidates and two counts, then verify both in a second pass."
# Q: "Another O(n log n) way?"
#    "Sort the array and return the middle element — the majority must cover the middle."
