"""
#31 Next Permutation · Medium · Array · Technique: scan from right (find pivot, swap, reverse suffix)
Problem: https://leetcode.com/problems/next-permutation/
Editorial: https://leetcode.com/problems/next-permutation/editorial/

Source: reference solutions written by Claude (not a practice attempt yet)

Approach 1 — Brute force
  Generate every permutation, sort them, find the current one and take the
  next (wrap around to the first if it's the last).
  Complexity: O(n! * n) time, O(n! * n) space
  Note: n can be 100 -> 100! permutations, impossible. Also breaks the
  "constant extra memory" rule. Only worth mentioning in the interview.

Approach 2 — Optimal (find pivot, swap, reverse suffix)
  Think of the array as a number, like 1 2 7 4 3 1. To get the next bigger
  number, change the rightmost digit possible, by as little as possible.
  1. From the right, find the first i with nums[i] < nums[i + 1] (the pivot).
     Everything right of i is non-increasing = already the biggest order,
     so it can't grow by itself.
     No pivot -> whole array is the largest permutation -> reverse it all.
  2. From the right, find the first j with nums[j] > nums[i] (the smallest
     number in the suffix that is still bigger than the pivot). Swap i, j.
  3. The suffix is still non-increasing; reverse it to make it the smallest
     (increasing) order.
  Complexity: O(n) time, O(1) space

No try · 2026-11-24 · Roma asked for the answer before attempting (Hint S)

Next: try 1 — 2026-11-26, redo from blank
"""
from itertools import permutations
from typing import List


# ---------- Approach 1: Brute force ----------
class Solution:
    def nextPermutation(self, nums: List[int]) -> None:
        perms = sorted(set(permutations(nums)))   # 所有排列，去重後照字典序排好；例 [1,1,5] → [(1,1,5),(1,5,1),(5,1,1)]（set 去掉兩個 1 交換造成的重複）
        idx = perms.index(tuple(nums))            # 目前這個排列在第幾個；list 不能跟 tuple 比，要先轉 tuple；例 (1,1,5) → idx=0
        nxt = perms[(idx + 1) % len(perms)]       # 下一個；最後一個就繞回第一個（最小）；例 [3,2,1] 是最後一個 idx=5 → (5+1)%6=0 → (1,2,3)
        nums[:] = nxt                             # 原地改 nums（nums[:] = 改內容，不是換新 list）；nums = nxt 只改本地名字，LeetCode 看到的 nums 不變


# ---------- Approach 2: Optimal (pivot, swap, reverse) ----------
class Solution:
    def nextPermutation(self, nums: List[int]) -> None:
        n = len(nums)
        i = n - 2                                 # 從倒數第二個開始：每次要跟右邊鄰居 nums[i+1] 比，最後一個沒有右邊可比；若從 n-1 開始，nums[i+1] 會 IndexError
        while i >= 0 and nums[i] >= nums[i + 1]:  # 從右往左，跳過「一路往左變大」的那段；用 while 不用 for range(n-2,-1,-1)：停點由資料決定，且迴圈結束後要用 i（找不到時 i 自然變 -1）
            i -= 1                                # 停下來時 nums[i] < nums[i+1] → i 是 pivot

        if i >= 0:                                # 有 pivot（否則整個是最大排列，直接整段反轉）；不檢查的話 i=-1 時 nums[-1] 是「最後一個」不會報錯，會默默換錯：[3,2,1] → [2,1,3] ❌
            j = n - 1                                 # j 從最後一個開始往左找；右段是由大到小，所以碰到的第一個比 pivot 大的就是「大一點點」那個
            while nums[j] <= nums[i]:             # 從右往左，找第一個比 pivot 大的數
                j -= 1
            nums[i], nums[j] = nums[j], nums[i]   # 交換：pivot 換成「剛好大一點」的數

        left, right = i + 1, n - 1                # 反轉 pivot 右邊那段：由大到小 → 由小到大
        while left < right:
            nums[left], nums[right] = nums[right], nums[left]  # 頭尾交換、往中間夾；例 [5,3,2] → [2,3,5]
            left += 1
            right -= 1


# ---------- Interview walkthrough（照面試流程，全英文） ----------
# 流程：1 Clarify → 2 Approach → 3 Code (say it out loud) → 4 Test → 5 Complexity → 6 Follow-up
# 只用正確版本（Approach 2）。

# ── 1. Clarify ──
# Restate: "I need to rearrange nums into the next bigger arrangement in dictionary order.
#           If it's already the biggest, I wrap around to the smallest, which is sorted ascending.
#           I modify the array in place with O(1) extra memory."
# Ask:
#   "Can there be duplicates?"            → Yes, e.g. [1,1,5] → [1,5,1].
#   "Do I return anything?"               → No, modify nums in place.
#   "How long is the array?"              → 1 to 100, values 0 to 100.

# ── 2. Approach ──
# "Brute force: list all permutations, sort them, and pick the one after the current one.
#  That's O of n factorial — way too slow, and it uses lots of memory."
# "Better: think of the array like a number. To get the next bigger number, I want to change
#  the rightmost position I can, by the smallest amount.
#  Step one, scan from the right to find the first index i where nums[i] < nums[i + 1].
#  Everything to its right is decreasing, so that part is already as big as it can be.
#  Step two, from the right, find the first number bigger than nums[i], and swap them.
#  Step three, reverse the part after i, so it becomes the smallest order.
#  If there's no such i, the whole array is decreasing, and I just reverse all of it.
#  That's O of n time and O of one space. Does that sound good?"

# ── 3. Code — say it out loud（literal = 照字面唸 / natural = 面試時講） ──
# i = n - 2
#     literal: "i equals n minus two"
#     natural: "I start from the second-to-last element, so I can compare it with the one after it."
# while i >= 0 and nums[i] >= nums[i + 1]: i -= 1
#     literal: "while i is at least zero and nums at i is at least nums at i plus one, decrement i"
#     natural: "I move left while the numbers keep going up from right to left."
# if i >= 0:
#     literal: "if i is at least zero"
#     natural: "If I found a pivot..."
#     j = n - 1
#     literal: "j equals n minus one"
#     natural: "...I start j from the end..."
#     while nums[j] <= nums[i]: j -= 1
#     literal: "while nums at j is at most nums at i, decrement j"
#     natural: "...and move left until I find a number bigger than the pivot."
#     nums[i], nums[j] = nums[j], nums[i]
#     literal: "swap nums at i and nums at j"
#     natural: "I swap them, so the pivot position grows by the smallest step."
# left, right = i + 1, n - 1
#     literal: "left equals i plus one, right equals n minus one"
#     natural: "Then I reverse everything after the pivot..."
# while left < right: swap, left += 1, right -= 1
#     natural: "...with two pointers, turning that decreasing part into increasing, the smallest order."
#     (If there was no pivot, i is -1, so this reverses the whole array.)

# ── 4. Test ──
# Example: nums = [1, 2, 7, 4, 3, 1]
#   find pivot: i=4: 3>=1 → i=3: 4>=3 → i=2: 7>=4 → i=1: 2<7 stop → pivot i=1 (value 2)
#   find j: j=5: 1<=2 → j=4: 3>2 stop → j=4 (value 3)
#   swap → [1, 3, 7, 4, 2, 1]
#   reverse index 2..5: [7,4,2,1] → [1,2,4,7] → [1, 3, 1, 2, 4, 7]  ✓
# Example 1: [1,2,3] → pivot i=1 (2<3), j=2, swap → [1,3,2], reverse [2] → [1,3,2]  ✓
# Example 2: [3,2,1] → no pivot, i=-1 → reverse all → [1,2,3]  ✓
# Example 3: [1,1,5] → pivot i=1 (1<5), j=2, swap → [1,5,1], reverse [1] → [1,5,1]  ✓
# Edge case — one element: [1] → i=-1, reverse nothing → [1]  ✓

# ── 5. Complexity ──
# "Time is O of n: each of the three steps scans at most the whole array once.
#  Space is O of one: only a few index variables, everything is in place."

# ── 6. Follow-up ──
# Q: "Why >= and <= instead of > and < in the while loops?"
#    "Because of duplicates. Equal numbers don't make the suffix bigger, so I skip them;
#     with [1,1,5] using > would stop at the wrong place."
# Q: "Why is the suffix still decreasing after the swap?"
#    "nums[j] was the rightmost number bigger than the pivot, so everything right of j is
#     at most the pivot, and everything left of j is at least nums[j]. The order stays decreasing."
# Q: "How would you get the previous permutation?"
#    "Mirror it: find the first i from the right with nums[i] > nums[i + 1], swap with the
#     rightmost number smaller than it, then reverse the suffix."
