"""
#11 Container With Most Water · Medium · Array · Technique: two pointers (move the shorter side)
Problem: https://leetcode.com/problems/container-with-most-water/
Editorial: https://leetcode.com/problems/container-with-most-water/editorial/

Given heights of n vertical lines at x = 0..n-1, pick two lines that, with the
x-axis, hold the most water. Area = min(height[l], height[r]) * (r - l).

Source: reference solutions written by Claude (not a practice attempt yet)

Approach 1 — Brute force
  Try every pair (i, j), compute the area, keep the max.
  Complexity: O(n^2) time, O(1) space
  Note: n can be 10^5 -> ~5 * 10^9 pairs, Time Limit Exceeded.

Approach 2 — Optimal (two pointers)
  Start with the widest container: left = 0, right = n - 1.
  The area is limited by the SHORTER line. Moving the taller line inward can
  never help: width shrinks and the height is still capped by the shorter one.
  So always move the shorter side inward, and track the max area.
  Complexity: O(n) time, O(1) space

No try · 2026-11-27 · Roma asked for the answer before attempting (Hint S)

Next: try 1 — 2026-11-29, redo from blank
"""
from typing import List


# ---------- Approach 1: Brute force ----------
class Solution:
    def maxArea(self, height: List[int]) -> int:
        best = 0
        n = len(height)
        for i in range(n):
            for j in range(i + 1, n):                                  # 每一對 (i, j) 都試
                area = min(height[i], height[j]) * (j - i)              # 水位被短的那根卡住 × 寬度
                best = max(best, area)
        return best


# ---------- Approach 2: Optimal (two pointers) ----------
class Solution:
    def maxArea(self, height: List[int]) -> int:
        left, right = 0, len(height) - 1                               # 從最寬的容器開始
        best = 0
        while left < right:
            area = min(height[left], height[right]) * (right - left)    # 高度取短的那根
            best = max(best, area)
            if height[left] < height[right]:                           # 左邊比較短 → 移左邊才有機會變高
                left += 1
            else:                                                      # 右邊比較短（或一樣高）→ 移右邊；移高的那根只會更窄、高度還是被短的卡住
                right -= 1
        return best


# ---------- Interview walkthrough（照面試流程，全英文） ----------
# 流程：1 Clarify → 2 Approach → 3 Code (say it out loud) → 4 Test → 5 Complexity → 6 Follow-up
# 只用正確版本（Approach 2）。

# ── 1. Clarify ──
# Restate: "Each element is the height of a vertical line at that index. I pick two lines;
#           the water they hold is the shorter height times the distance between them.
#           Return the maximum."
# Ask:
#   "Do lines between the two chosen ones block the water?" → No, only the two chosen lines matter.
#   "Can heights be zero?"                                  → Yes, 0 to 10^4.
#   "How many lines?"                                       → 2 to 10^5, so O(n^2) is too slow.

# ── 2. Approach ──
# "Brute force: check every pair and keep the max area. O of n squared time."
# "Better: start with the two ends, the widest container. The area is limited by the shorter
#  line. If I move the taller line inward, the width shrinks and the height is still capped by
#  the shorter line, so the area can only get smaller. So the only move that might help is
#  moving the shorter line. I repeat until the pointers meet and keep the best area.
#  O of n time, O of one space. Does that sound good?"

# ── 3. Code — say it out loud（literal = 照字面唸 / natural = 面試時講） ──
# left, right = 0, len(height) - 1
#     literal: "left, right equals zero, length of height minus one"
#     natural: "I start with the widest container, the two ends."
# best = 0
#     literal: "best equals zero"
#     natural: "Best area so far."
# while left < right:
#     literal: "while left is less than right"
#     natural: "Keep going until the pointers meet."
#     area = min(height[left], height[right]) * (right - left)
#     literal: "area equals min of height at left and height at right, times right minus left"
#     natural: "The water level is the shorter line, times the width."
#     best = max(best, area)
#     literal: "best equals max of best and area"
#     natural: "Update the best."
#     if height[left] < height[right]: left += 1
#     literal: "if height at left is less than height at right, left plus-equals one"
#     natural: "The left line is the bottleneck, so I move it inward hoping for a taller one."
#     else: right -= 1
#     literal: "else, right minus-equals one"
#     natural: "Otherwise the right line is the bottleneck, so I move it."
# return best

# ── 4. Test ──
# Example 1: height = [1,8,6,2,5,4,8,3,7]
#   L=0(1), R=8(7): min 1 × 8 = 8,   best=8,  1<7 → L=1
#   L=1(8), R=8(7): min 7 × 7 = 49,  best=49, 8>=7 → R=7
#   L=1(8), R=7(3): 3 × 6 = 18,      best=49, → R=6
#   L=1(8), R=6(8): 8 × 5 = 40,      best=49, equal → R=5
#   L=1(8), R=5(4): 4 × 4 = 16 → R=4
#   L=1(8), R=4(5): 5 × 3 = 15 → R=3
#   L=1(8), R=3(2): 2 × 2 = 4  → R=2
#   L=1(8), R=2(6): 6 × 1 = 6  → R=1, stop
#   return 49  ✓
# Example 2: [1,1] → 1 × 1 = 1 → return 1  ✓
# Edge case — zeros: [0,0] → 0  ✓
# Edge case — increasing [1,2,3,4,5]: L always shorter, moves right;
#   areas 1×4=4, 2×3=6, 3×2=6, 4×1=4 → best 6  ✓

# ── 5. Complexity ──
# "Each step moves one pointer inward by one, so at most n minus one steps: O of n time.
#  Only a few variables: O of one space."

# ── 6. Follow-up ──
# Q: "Why is it safe to drop the shorter line? Couldn't it pair with something better?"
#    "The shorter line is already paired with the farthest possible partner. Any other partner
#     is closer, and the height is still at most the shorter line, so its area is smaller.
#     So that line is done — I never miss the optimum."
# Q: "When heights are equal, which one do you move?"
#    "Either. Neither line can do better with a closer partner, so moving either is safe."
# Q: "How is this different from Trapping Rain Water?"
#    "Here only two lines hold the water and the lines in between don't matter. In Trapping
#     Rain Water every bar holds water above it, based on the max to its left and right."
