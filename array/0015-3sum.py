"""
#15 3Sum · Medium · Array · Technique: sort + two pointers
Problem: https://leetcode.com/problems/3sum/
Editorial: https://leetcode.com/problems/3sum/editorial/

Given an integer array nums, return all unique triplets [a, b, c] (different
indices) with a + b + c == 0. No duplicate triplets in the answer.

Source: reference solutions written by Claude (not a practice attempt yet)

Approach 1 — Brute force
  Three nested loops over i < j < k; store each sorted triplet in a set to
  remove duplicates.
  Complexity: O(n^3) time, O(n) extra space for the set (besides output)
  Note: n can be 3000 -> ~4.5 * 10^9 steps, Time Limit Exceeded.

Approach 2 — Fix one number + hashset (reuse Two Sum)
  Sort. For each i, run Two Sum on the rest with target -nums[i] using a
  seen set. Skip duplicate values to avoid duplicate triplets.
  Complexity: O(n^2) time, O(n) extra space (the seen set)

Approach 3 — Optimal (sort + two pointers)
  Sort. Fix nums[i] (skip if same as nums[i-1]). Then left = i+1, right = end:
    sum < 0  -> need bigger  -> left += 1
    sum > 0  -> need smaller -> right -= 1
    sum == 0 -> record, move both, skip duplicates of nums[left]
  Early stop: if nums[i] > 0, every number after it is > 0 too -> break.
  Complexity: O(n^2) time, O(1) extra space (O(n) for sort in Python / output)

No try · 2026-11-27 · Roma asked for the answer before attempting (Hint S)

Next: try 1 — 2026-11-29, redo from blank
"""
from typing import List


# ---------- Approach 1: Brute force ----------
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        found = set()                                         # 存排序後的 tuple，自動去重
        for i in range(n):
            for j in range(i + 1, n):
                for k in range(j + 1, n):
                    if nums[i] + nums[j] + nums[k] == 0:
                        found.add(tuple(sorted((nums[i], nums[j], nums[k]))))  # 排序後 (-1,0,1) 和 (0,-1,1) 變同一個
        return [list(t) for t in found]


# ---------- Approach 2: Fix one + hashset (Two Sum) ----------
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i - 1]:              # 同樣的第一個數已經做過 → 跳過
                continue
            target = -nums[i]
            seen = set()
            j = i + 1
            while j < len(nums):
                if target - nums[j] in seen:                  # 另一半之前看過 → 找到一組
                    res.append([nums[i], target - nums[j], nums[j]])
                    while j + 1 < len(nums) and nums[j] == nums[j + 1]:  # 同樣的第三個數跳過，避免重複
                        j += 1
                seen.add(nums[j])
                j += 1
        return res


# ---------- Approach 3: Optimal (sort + two pointers) ----------
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()                                           # 排序後才能用「太小移左、太大移右」，也方便跳重複
        res = []
        n = len(nums)
        for i in range(n - 2):                                # 至少要留兩個位置給 left / right
            if nums[i] > 0:                                   # 最小的數都 > 0，後面加起來不可能 = 0
                break
            if i > 0 and nums[i] == nums[i - 1]:              # 跟上一個固定值一樣 → 答案會重複，跳過
                continue
            left, right = i + 1, n - 1
            while left < right:
                total = nums[i] + nums[left] + nums[right]
                if total < 0:                                 # 太小 → 左邊換大一點的
                    left += 1
                elif total > 0:                               # 太大 → 右邊換小一點的
                    right -= 1
                else:
                    res.append([nums[i], nums[left], nums[right]])
                    left += 1
                    right -= 1
                    while left < right and nums[left] == nums[left - 1]:  # 新的 left 跟剛用過的一樣 → 繼續跳
                        left += 1
        return res


# ---------- Interview walkthrough（照面試流程，全英文） ----------
# 流程：1 Clarify → 2 Approach → 3 Code (say it out loud) → 4 Test → 5 Complexity → 6 Follow-up
# 只用正確版本（Approach 3）。

# ── 1. Clarify ──
# Restate: "Given an integer array, return every triplet of values at three different indices
#           that sums to zero, with no duplicate triplets."
# Ask:
#   "Can the array have duplicates and negative numbers?" → Yes, both.
#   "Does the order of triplets, or inside a triplet, matter?" → No.
#   "Can I modify the input, e.g. sort it in place?"     → Yes.
#   "How large is n?"                                    → Up to 3000, so O(n^2) is fine, O(n^3) isn't.

# ── 2. Approach ──
# "Brute force: three loops, check every triplet, and use a set of sorted tuples to drop
#  duplicates. That's O of n cubed — too slow for 3000."
# "Better: fix the first number, then the problem becomes Two Sum on the rest with target
#  minus nums at i. With a hash set that's O of n squared time and O of n space."
# "Best: sort the array first. Fix nums at i, then put left right after i and right at the end.
#  If the sum is too small, move left to get a bigger number; if it's too big, move right to
#  get a smaller one. Sorting also makes duplicates adjacent, so I skip them easily.
#  O of n squared time, O of one extra space. Does that sound good?"

# ── 3. Code — say it out loud（literal = 照字面唸 / natural = 面試時講） ──
# nums.sort()
#     literal: "nums dot sort"
#     natural: "First I sort, so two pointers work and duplicates sit next to each other."
# res = []
#     literal: "res equals empty list"
#     natural: "This collects the answers."
# for i in range(n - 2):
#     literal: "for i in range of n minus two"
#     natural: "I fix the first number; I leave at least two spots after it."
#     if nums[i] > 0: break
#     literal: "if nums at i is greater than zero, break"
#     natural: "If the smallest number is positive, nothing after it can sum to zero."
#     if i > 0 and nums[i] == nums[i - 1]: continue
#     literal: "if i greater than zero and nums at i equals nums at i minus one, continue"
#     natural: "Same first number as last time would give the same triplets, so skip it."
#     left, right = i + 1, n - 1
#     literal: "left, right equals i plus one, n minus one"
#     natural: "Two pointers on the rest of the array."
#     while left < right:
#     literal: "while left is less than right"
#         total = nums[i] + nums[left] + nums[right]
#         literal: "total equals nums at i plus nums at left plus nums at right"
#         if total < 0: left += 1
#         natural: "Too small, so I need a bigger number — move left forward."
#         elif total > 0: right -= 1
#         natural: "Too big — move right back."
#         else: res.append([nums[i], nums[left], nums[right]])
#         natural: "Found one, record it."
#             left += 1; right -= 1
#             natural: "Move both pointers inward to look for the next pair."
#             while left < right and nums[left] == nums[left - 1]: left += 1
#             literal: "while left less than right and nums at left equals nums at left minus one, left plus-equals one"
#             natural: "Skip repeated values for left so I don't record the same triplet again."
# return res

# ── 4. Test ──
# Example 1: nums = [-1,0,1,2,-1,-4] → sorted [-4,-1,-1,0,1,2], n = 6
#   i=0 (-4): L=1,R=5: -4-1+2=-3 <0 → L=2: -3 → L=3: -2 → L=4: -1 → L=5 stop. none
#   i=1 (-1): L=2,R=5: -1-1+2=0 ✓ record [-1,-1,2]; L=3,R=4: -1+0+1=0 ✓ record [-1,0,1]; L=4,R=3 stop
#   i=2 (-1): same as nums[1] → skip
#   i=3 (0):  L=4,R=5: 0+1+2=3 >0 → R=4 stop
#   return [[-1,-1,2],[-1,0,1]]  ✓
# Example 2: [0,1,1] → i=0: 0+1+1=2 >0 → R-- → stop → []  ✓
# Example 3: [0,0,0] → i=0: 0 ✓ record [0,0,0]; L=2,R=1 stop → [[0,0,0]]  ✓
# Edge case — many duplicates: [-2,0,0,2,2] → i=0: L=1,R=4: 0 ✓ [-2,0,2]; L=2,R=3:
#   nums[2]==nums[1] → L=3 = R stop. Only one triplet  ✓
# Edge case — all positive: [1,2,3] → nums[0] > 0 → break → []  ✓

# ── 5. Complexity ──
# "Sorting is O of n log n. The outer loop runs n times and the two pointers together
#  move at most n steps each time, so O of n squared overall. Extra space is O of one
#  besides the output — Python's sort itself uses up to O of n."

# ── 6. Follow-up ──
# Q: "Why only skip duplicates for left, not right?"
#    "Once left moves past the repeated value, the sum with the old right becomes too big or
#     right moves naturally. Skipping left alone already prevents recording the same triplet."
# Q: "What if you can't modify or sort the input?"
#    "Use the hash set approach on each i, and store sorted tuples in a set to dedupe.
#     Still O of n squared, but O of n extra space."
# Q: "How about 3Sum Closest, or 4Sum?"
#    "3Sum Closest: same two pointers, track the sum with the smallest distance to target.
#     4Sum: add one more outer loop, O of n cubed; in general k-Sum is O of n to the k minus one."
