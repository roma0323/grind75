"""
#704 Binary Search · Easy · Array · Technique: binary search (closed interval [left, right])
Problem: https://leetcode.com/problems/binary-search/
Editorial: https://leetcode.com/problems/binary-search/editorial/

Given an array of integers nums sorted in ascending order and an integer target, return the
index of target if it exists, otherwise -1. You must write an algorithm with O(log n) runtime.
Examples: nums = [-1,0,3,5,9,12], target = 9 → 4 · target = 2 → -1
Constraints: 1 <= nums.length <= 10^4; -10^4 < nums[i], target < 10^4;
             all integers in nums are unique; nums is sorted in ascending order.

Source: reference solutions written by Claude (not a practice attempt yet)

Approach 1 — Brute force (linear scan)
  Check every element from left to right.
  Complexity: O(n) time, O(1) space
  Note: works, but the problem requires O(log n), so it would not be accepted
  in an interview.

Approach 2 — Optimal (binary search)
  nums is sorted, so compare target with the middle element and throw away
  the half that cannot contain it. The search range is the closed interval
  [left, right]; loop while it still has at least one element (left <= right).
  mid itself is already checked, so the next range is [mid + 1, right] or [left, mid - 1].
  Each step halves the range.
  Complexity: O(log n) time, O(1) space

No try · 2026-11-29 · Roma asked for the answer before attempting (Hint S)

Next: try 1 — 2026-12-01, redo from blank
"""
from typing import List


# ---------- Approach 1: Brute force (linear scan) ----------
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        for i in range(len(nums)):      # 從左到右一個一個看
            if nums[i] == target:
                return i
        return -1                       # 全部看完都沒有


# ---------- Approach 2: Optimal (binary search) ----------
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left, right = 0, len(nums) - 1  # 搜尋範圍 = 閉區間 [left, right]，一開始是整個陣列
        while left <= right:            # 範圍裡還有至少 1 個數（left == right 時還剩 1 個沒檢查，所以要 <=）
            mid = (left + right) // 2   # 中間的 index；// 是整數除法（無條件捨去）
            if nums[mid] == target:     # 找到了
                return mid
            elif nums[mid] < target:    # 中間太小 → target 只可能在右半邊
                left = mid + 1          # mid 已經檢查過，從 mid 的下一格開始
            else:                       # 中間太大 → target 只可能在左半邊
                right = mid - 1         # mid 已經檢查過，到 mid 的前一格為止
        return -1                       # 範圍空了（left > right）還沒找到 → 不存在


# ---------- Interview walkthrough（照面試流程，全英文） ----------
# 流程：1 Clarify → 2 Approach → 3 Code (say it out loud) → 4 Test → 5 Complexity → 6 Follow-up
# 只用正確版本（Approach 2）。

# ── 1. Clarify ──
# Restate: "Given a sorted array and a target, return the target's index, or -1 if it's not there,
#           in O of log n time."
# Ask:
#   "Sorted ascending?"                         → Yes.
#   "Can there be duplicates?"                  → No, all values are unique.
#   "Can the array be empty?"                   → No, at least one element.
#   "Return -1 when it's missing?"              → Yes.

# ── 2. Approach ──
# "A linear scan is O of n, but the problem asks for O of log n, so I'll use binary search."
# "I keep a search range from left to right, both inclusive. I look at the middle element:
#  if it equals the target I return it; if it's smaller, the target can only be on the right,
#  so left becomes mid plus one; if it's bigger, right becomes mid minus one.
#  Each step halves the range, so O of log n time and O of one space. Does that sound good?"

# ── 3. Code — say it out loud（literal = 照字面唸 / natural = 面試時講） ──
# left, right = 0, len(nums) - 1
#     literal: "left comma right equals zero comma length of nums minus one"
#     natural: "The search range starts as the whole array, both ends inclusive."
# while left <= right:
#     literal: "while left is less than or equal to right"
#     natural: "While the range still has at least one element —"
#     mid = (left + right) // 2
#         literal: "mid equals left plus right, floor-divided by two"
#         natural: "take the middle index."
#     if nums[mid] == target: return mid
#         literal: "if nums at mid equals target, return mid"
#         natural: "Found it."
#     elif nums[mid] < target: left = mid + 1
#         literal: "else if nums at mid is less than target, left equals mid plus one"
#         natural: "Middle is too small, so the target is to the right; drop mid and everything left of it."
#     else: right = mid - 1
#         literal: "else, right equals mid minus one"
#         natural: "Middle is too big, so drop mid and everything right of it."
# return -1
#     literal: "return negative one"
#     natural: "The range is empty, so the target isn't in the array."

# ── 4. Test ──
# Example 1: nums = [-1, 0, 3, 5, 9, 12], target = 9
#   left right | mid nums[mid] | action
#   0    5     | 2   3         | 3 < 9 → left = 3
#   3    5     | 4   9         | found → return 4  ✓
# Example 2: same nums, target = 2
#   0    5     | 2   3         | 3 > 2 → right = 1
#   0    1     | 0   -1        | -1 < 2 → left = 1
#   1    1     | 1   0         | 0 < 2 → left = 2
#   2    1     | left > right → stop, return -1  ✓
# Edge — one element: [5], target 5 → mid 0 → return 0  ✓; target 1 → right = -1 → -1  ✓
# Edge — target at either end: [1,2,3], target 1 → mid 1 (2 > 1) → right 0 → mid 0 → 0  ✓
# Edge — target smaller / larger than everything → range shrinks to empty → -1  ✓

# ── 5. Complexity ──
# "Each iteration halves the range, so at most about log base 2 of n plus one iterations:
#  O of log n time. Only three integer variables: O of one space."

# ── 6. Follow-up ──
# Q: "Why left <= right and not left < right?"
#    "The range is inclusive. When left equals right there's still one element to check;
#     with a strict less-than, an array like [5] with target 5 would never be checked."
# Q: "Why mid + 1 and mid - 1, not mid?"
#    "Mid is already checked. Keeping it can loop forever: with left 0 and right 1, mid is 0,
#     and left = mid would never move."
# Q: "Could (left + right) overflow?"
#    "Not in Python — integers are unbounded. In Java or C++ I'd write left + (right - left) / 2."
# Q: "What if there are duplicates and you need the FIRST occurrence?"
#    "When nums[mid] equals target, record mid and keep searching left with right = mid - 1.
#     Python's bisect.bisect_left does this."
# Q: "If the target is missing, where would it be inserted?" (LeetCode 35 Search Insert Position)
#    "When the loop ends, left is the insertion index — every element before left is smaller."
# Q: "Recursive version?"
#    "Same logic passing left and right as arguments; O of log n call-stack space instead of O of one."
