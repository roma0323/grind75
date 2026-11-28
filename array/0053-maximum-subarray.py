"""
#53 Maximum Subarray · Medium · Array · Technique: Kadane (one pass)
Problem: https://leetcode.com/problems/maximum-subarray/
Editorial: https://leetcode.com/problems/maximum-subarray/editorial/

Source: reference solutions written by Claude (not a practice attempt yet)

Approach 1 — Brute force
  Try every start i, extend the end j one step at a time, keep a running sum,
  and keep the best sum seen.
  Complexity: O(n^2) time, O(1) space
  Note: n can be 10^5 -> ~5 * 10^9 pairs, Time Limit Exceeded on LeetCode.

Approach 2 — Optimal (Kadane's algorithm)
  For each index, ask: "What is the best sum of a subarray that ENDS here?"
  Either extend the previous one (cur + x) or start fresh at x — whichever is bigger.
  If the previous sum is negative, it only hurts, so start fresh.
  Complexity: O(n) time, O(1) space

No try · 2026-11-22 · Roma asked for the answer before attempting (Hint S)

Try 1 · 2026-11-28 · Roma · 11/22 複習，在別處寫完（沒貼 code），自評 AC · Hint N

Next: try 2 — 2026-11-30
"""
from typing import List


# ---------- Approach 1: Brute force ----------
class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        best = nums[0]
        for i in range(len(nums)):               # subarray 起點
            total = 0
            for j in range(i, len(nums)):        # subarray 終點，一格一格往右延伸
                total += nums[j]                 # 不用重算，直接加上新的一格
                best = max(best, total)
        return best


# ---------- Approach 2: Optimal (Kadane) ----------
class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        cur = nums[0]                            # 「以目前這格結尾」的最大 subarray 和
        best = nums[0]                           # 到目前為止看過的最大和；用 nums[0] 而不是 0，因為可能全是負數
        for x in nums[1:]:                       # 從第 2 個開始（第 1 個已經算進去了）
            cur = max(x, cur + x)                # 接在前面那段後面，或從 x 重新開始；前面是負的就重新開始
            best = max(best, cur)                # 更新全域最大；cur 被負數拉低（例如最後一格 -2）也沒關係，best 已經記住之前最大的
        return best


# ---------- Interview walkthrough（照面試流程，全英文） ----------
# 流程：1 Clarify → 2 Approach → 3 Code (say it out loud) → 4 Test → 5 Complexity → 6 Follow-up
# 只用正確版本（Approach 2）。

# ── 1. Clarify ──
# Restate: "I need the largest sum of a contiguous, non-empty subarray, and I return the sum."
# Ask:
#   "Can the subarray be empty?"                → No, at least one element.
#   "Can all numbers be negative?"              → Yes. Then the answer is the largest single number.
#   "Do I return the sum or the subarray?"      → Just the sum.
#   "How big is the array?"                     → Up to 10^5, so O(n^2) is too slow.

# ── 2. Approach ──
# "Brute force: try every start, extend the end, and keep a running sum.
#  That's O of n squared — too slow for 10 to the 5."
# "Better: Kadane's algorithm. At each index I track the best sum of a subarray ending there.
#  It's either the current number alone, or the current number added to the best sum ending
#  at the previous index. If the previous sum is negative, I drop it and start fresh.
#  I also keep the best value seen overall. O of n time, O of one space. Does that sound good?"

# ── 3. Code — say it out loud（literal = 照字面唸 / natural = 面試時講） ──
# cur = nums[0]
#     literal: "cur equals nums at zero"
#     natural: "cur is the best sum of a subarray ending at the current index. I start with the first number."
# best = nums[0]
#     literal: "best equals nums at zero"
#     natural: "best is the answer so far. I start with the first number, not zero,
#               because everything could be negative."
# for x in nums[1:]:
#     literal: "for x in nums from one"
#     natural: "I go through the rest of the numbers."
#     cur = max(x, cur + x)
#     literal: "cur equals max of x and cur plus x"
#     natural: "Either I extend the previous subarray, or I start a new one at x — whichever is bigger."
#     best = max(best, cur)
#     literal: "best equals max of best and cur"
#     natural: "And I update the overall best."
# return best
#     natural: "At the end, best is the largest subarray sum."

# ── 4. Test ──
# Example 1: nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
#   start: cur=-2, best=-2
#   x=1:  cur=max(1, -2+1)=1     best=1
#   x=-3: cur=max(-3, 1-3)=-2    best=1
#   x=4:  cur=max(4, -2+4)=4     best=4
#   x=-1: cur=max(-1, 4-1)=3     best=4
#   x=2:  cur=max(2, 3+2)=5      best=5
#   x=1:  cur=max(1, 5+1)=6      best=6
#   x=-5: cur=max(-5, 6-5)=1     best=6
#   x=4:  cur=max(4, 1+4)=5      best=6
#   return 6  ✓  (subarray [4, -1, 2, 1])
# Example 3: [5, 4, -1, 7, 8] → cur never resets → 23  ✓
# Edge case — one element: [1] → 1  ✓
# Edge case — all negative: [-3, -1, -2] → -1  ✓ (this is why best starts at nums[0], not 0)

# ── 5. Complexity ──
# "Time is O of n, one pass. Space is O of one, just two variables."

# ── 6. Follow-up ──
# Q: "Can you return the subarray itself, not just the sum?"
#    "Track a start index: when I start fresh, set start = i. When best updates,
#     save (start, i). Return nums[start : end + 1]."
# Q: "Why start best at nums[0] and not 0?"
#    "If every number is negative, 0 would be wrong — the subarray can't be empty."
# Q: "Divide and conquer?"
#    "Split in half. The answer is the best of: left half, right half, or a subarray crossing
#     the middle (best suffix of left + best prefix of right). That's O(n log n)."
# Q: "How is this related to Best Time to Buy and Sell Stock?"
#    "Stock profit is the max subarray sum of the daily price differences."
