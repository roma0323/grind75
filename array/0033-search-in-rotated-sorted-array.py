"""
#33 Search in Rotated Sorted Array · Medium · Array · Technique: binary search (pick the sorted half)
Problem: https://leetcode.com/problems/search-in-rotated-sorted-array/
Editorial: https://leetcode.com/problems/search-in-rotated-sorted-array/editorial/

An ascending array of distinct integers was possibly rotated at an unknown pivot k,
e.g. [0,1,2,4,5,6,7] → [4,5,6,7,0,1,2].
  （旋轉 = 從 index k 剪開，前段 nums[0..k-1] 整段搬到最後面，兩段內部順序不變；
    k = 3：[0,1,2 | 4,5,6,7] → [4,5,6,7 | 0,1,2]。結果 = 兩段各自排好、只有一個「掉下來」的斷點）
Given the rotated nums and a target,
return the index of target, or -1 if it is not there. You must use O(log n) time.
Examples: nums = [4,5,6,7,0,1,2], target = 0 → 4 · target = 3 → -1 · nums = [1], target = 0 → -1
Constraints: 1 <= nums.length <= 5000; -10^4 <= nums[i], target <= 10^4;
             all values are unique; nums is ascending and possibly rotated.

Source: reference solutions written by Claude (not a practice attempt yet)

Approach 1 — Brute force (linear scan)
  Check every element.
  Complexity: O(n) time, O(1) space
  Note: works, but the problem requires O(log n).

Approach 2 — Better (find the rotation point, then a normal binary search)
  A rotated array is two sorted pieces: [4,5,6,7] + [0,1,2].
  Step 1: binary search for the smallest element (the start of the second piece).
          Same idea as #278: compare nums[mid] with nums[right] —
          nums[mid] > nums[right] → mid is in the first piece, the minimum is after mid → left = mid + 1;
          otherwise → the minimum is mid or before it → right = mid.
  Step 2: target is in exactly one piece; run #704's binary search on that piece.
  Complexity: O(log n) time (two binary searches), O(1) space

Approach 3 — Optimal (one binary search, pick the sorted half)
  Cut at mid: at least one of the halves [left..mid] / [mid..right] is fully sorted
  (the "drop" from 7 to 0 can only be in one of them).
    - nums[left] <= nums[mid] → the left half is sorted:
        target in [nums[left], nums[mid]) → go left, else go right.
    - otherwise the right half is sorted:
        target in (nums[mid], nums[right]] → go right, else go left.
  Only for a sorted half can we tell for sure whether target is inside it (compare with its two ends).
  If target is not there, we move into the other half — itself a smaller rotated array — and the
  same loop handles it next iteration. Still one loop, each step halves the range → ~log n steps.
  Everything else is the #704 template (left <= right, mid ± 1).
  Complexity: O(log n) time, O(1) space

No try · 2026-11-30 · Roma asked for the answer before attempting (Hint S)

Next: try 1 — 2026-12-02, redo from blank
"""
from typing import List


# ---------- Approach 1: Brute force (linear scan) ----------
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        for i in range(len(nums)):          # 每一格都看
            if nums[i] == target:
                return i
        return -1                           # 全部看完都沒有


# ---------- Approach 2: Better (find the rotation point, then binary search) ----------
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        n = len(nums)

        # Step 1：找最小值的 index（第二段的開頭）── 跟 #278 一樣是「找分界」
        left, right = 0, n - 1
        while left < right:
            mid = (left + right) // 2
            if nums[mid] > nums[right]:     # mid 在前面那段（大的那段）→ 最小值在 mid 右邊
                left = mid + 1
            else:                           # mid 在後面那段（小的那段）→ 最小值是 mid 或在 mid 左邊
                right = mid                 # mid 可能就是最小值，不能丟
        pivot = left                        # nums[pivot] 是最小值；沒旋轉時 pivot = 0

        # Step 2：判斷 target 在哪一段，在那一段做 #704 的 binary search
        if nums[pivot] <= target <= nums[n - 1]:
            left, right = pivot, n - 1      # target 在後面那段 [pivot .. n-1]
        else:
            left, right = 0, pivot - 1      # target 在前面那段 [0 .. pivot-1]（沒旋轉時這段是空的）
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        return -1


# ---------- Approach 3: Optimal (one binary search, pick the sorted half) ----------
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left, right = 0, len(nums) - 1          # 跟 #704 一樣：閉區間 [left, right]
        while left <= right:                    # 範圍裡還有至少 1 個數
            mid = (left + right) // 2
            if nums[mid] == target:             # 找到了
                return mid
            if nums[left] <= nums[mid]:         # 左半 [left..mid] 是排好的（要有 =：left == mid 時左半只有 1 個，也算排好）
                if nums[left] <= target < nums[mid]:    # target 落在左半的範圍裡
                    right = mid - 1             # → 往左找
                else:
                    left = mid + 1              # → 不在左半，往右找（右半沒排好也沒關係：它是更小的旋轉陣列，下一輪同一個 while 照同樣規則再切）
            else:                               # 不然右半 [mid..right] 一定是排好的
                if nums[mid] < target <= nums[right]:   # target 落在右半的範圍裡
                    left = mid + 1              # → 往右找
                else:
                    right = mid - 1             # → 不在右半，往左找（左半沒排好也一樣：下一輪再切，不用另開一次搜尋）
        return -1                               # 範圍空了還沒找到 → 不存在


# ---------- Interview walkthrough（照面試流程，全英文） ----------
# 流程：1 Clarify → 2 Approach → 3 Code (say it out loud) → 4 Test → 5 Complexity → 6 Follow-up
# 只用最佳解（Approach 3）。

# ── 1. Clarify ──
# Restate: "A sorted array was rotated at some unknown point. Given the rotated array and a target,
#           return the target's index or -1, in O of log n time."
# Ask:
#   "Are all values distinct?"                      → Yes.
#   "Could it be not rotated at all?"               → Yes, it's only possibly rotated.
#   "Can the array be empty?"                       → No, at least one element.
#   "Return -1 if the target is missing?"           → Yes.

# ── 2. Approach ──
# "A linear scan is O of n, but we need O of log n, so I'll use binary search."
# "One option is two binary searches: first find the rotation point — the smallest element —
#  then do a normal binary search on the piece that could hold the target. That's O of log n."
# "I can do it in one pass. When I cut the range at mid, at least one half is fully sorted,
#  because the drop from the largest to the smallest value can only be in one half.
#  If nums[left] <= nums[mid], the left half is sorted: if the target is between nums[left]
#  and nums[mid], I go left, otherwise right. Otherwise the right half is sorted, and I check
#  whether the target is between nums[mid] and nums[right].
#  Same O of log n time, O of one space, one pass. Does that sound good?"

# ── 3. Code — say it out loud（literal = 照字面唸 / natural = 面試時講） ──
# left, right = 0, len(nums) - 1
#     literal: "left comma right equals zero comma length of nums minus one"
#     natural: "Search the whole array, both ends inclusive."
# while left <= right:
#     literal: "while left is less than or equal to right"
#     natural: "While the range isn't empty —"
#     mid = (left + right) // 2
#         literal: "mid equals left plus right, floor-divided by two"
#         natural: "take the middle."
#     if nums[mid] == target: return mid
#         literal: "if nums at mid equals target, return mid"
#         natural: "Found it."
#     if nums[left] <= nums[mid]:
#         literal: "if nums at left is less than or equal to nums at mid"
#         natural: "The left half is sorted."
#         if nums[left] <= target < nums[mid]: right = mid - 1
#             literal: "if nums at left is at most target, and target is less than nums at mid, right equals mid minus one"
#             natural: "The target is inside the sorted left half, so search left."
#         else: left = mid + 1
#             literal: "else, left equals mid plus one"
#             natural: "Otherwise it can only be on the right."
#     else:
#         literal: "else"
#         natural: "Otherwise the right half is sorted."
#         if nums[mid] < target <= nums[right]: left = mid + 1
#             literal: "if nums at mid is less than target, and target is at most nums at right, left equals mid plus one"
#             natural: "The target is inside the sorted right half, so search right."
#         else: right = mid - 1
#             literal: "else, right equals mid minus one"
#             natural: "Otherwise search left."
# return -1
#     literal: "return negative one"
#     natural: "The range is empty, so the target isn't there."

# ── 4. Test ──
# Example 1: nums = [4,5,6,7,0,1,2], target = 0
#   left right | mid nums[mid] | sorted half  | action
#   0    6     | 3   7         | left [4..7]  | 0 not in [4,7) → left = 4
#   4    6     | 5   1         | left [0..1]  | 0 in [0,1)     → right = 4
#   4    4     | 4   0         | found → return 4  ✓
# Example 2: same nums, target = 3
#   0    6     | 3   7         | left [4..7]  | 3 not in [4,7) → left = 4
#   4    6     | 5   1         | left [0..1]  | 3 not in [0,1) → left = 6
#   6    6     | 6   2         | left [2]     | 3 not in [2,2) → left = 7
#   7    6     | left > right → return -1  ✓
# Example 3: nums = [1], target = 0 → mid 0, 1 ≠ 0, left half [1], 0 not in it → left = 1 → -1  ✓
# Edge — two elements, needs the "=": nums = [3,1], target = 1
#   0    1     | 0   3         | left [3] (3 <= 3) | 1 not in [3,3) → left = 1
#   1    1     | 1   1         | found → return 1  ✓
# Edge — not rotated: nums = [1,2,3,4,5], target = 4
#   0 4 | mid 2 (3) | left [1..3] | 4 not in [1,3) → left = 3 · 3 4 | mid 3 (4) → found 3  ✓

# ── 5. Complexity ──
# "Each step discards half of the range: O of log n time. A few integer variables: O of one space."

# ── 6. Follow-up ──
# Q: "Why nums[left] <= nums[mid] and not < ?"
#    "When the range has two elements, mid equals left, so the left half is one element —
#     which is sorted. With a strict less-than, [3, 1] with target 1 would wrongly treat
#     the right half as sorted, move right to mid minus one, and return -1."
# Q: "If the target is in the unsorted half, don't you need a second search?"
#    "No. The sorted half is only a quick test using its two ends. If the target isn't in it,
#     I keep the other half, which is just a smaller rotated sorted array, so the next iteration
#     of the same loop applies the same rule. Every iteration halves the range, so it's still
#     one loop of about log n steps."
# Q: "Why is at least one half always sorted?"
#    "There's only one drop point, where the largest value is followed by the smallest.
#     Cutting at mid puts that drop in at most one half, so the other half is sorted."
# Q: "What if there are duplicates?" (LeetCode 81)
#    "When nums[left], nums[mid] and nums[right] are equal, I can't tell which half is sorted,
#     so I shrink with left += 1. The worst case becomes O of n, for example [1,1,1,1,0,1,1]."
# Q: "Find the minimum of a rotated sorted array?" (LeetCode 153)
#    "Binary search comparing nums[mid] with nums[right]: if mid is bigger, the minimum is to the
#     right, so left = mid + 1; otherwise right = mid. When left meets right, that's the minimum —
#     the same find-the-boundary pattern as First Bad Version."
# Q: "How many times was the array rotated?"
#    "The index of the minimum element — the same search as above."
