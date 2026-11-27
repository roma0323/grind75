"""
#75 Sort Colors · Medium · Array · Technique: three pointers (Dutch National Flag)
Problem: https://leetcode.com/problems/sort-colors/
Editorial: https://leetcode.com/problems/sort-colors/editorial/

Given nums containing only 0, 1, 2 (red, white, blue), sort it in-place so the
order is all 0s, then 1s, then 2s, without the library sort.
Follow-up: one pass, O(1) extra space.

Source: reference solutions written by Claude (not a practice attempt yet)

Approach 1 — Brute force (counting, two passes)
  Count how many 0s, 1s, 2s, then overwrite nums with that many of each.
  Complexity: O(n) time, O(1) space — but two passes (fails the follow-up)

Approach 2 — Optimal (Dutch National Flag, one pass)
  Three pointers split the array into four regions:
    [0 .. low-1]    all 0
    [low .. mid-1]  all 1
    [mid .. high]   unknown (still to check)
    [high+1 .. end] all 2
  Look at nums[mid]:
    0 -> swap with low,  low += 1, mid += 1
    1 -> already in place, mid += 1
    2 -> swap with high, high -= 1  (do NOT move mid: the swapped-in value is unchecked)
  Stop when mid > high (no unknown left).
  Complexity: O(n) time, O(1) space, one pass

No try · 2026-11-27 · Roma asked for the answer before attempting (Hint S)

Next: try 1 — 2026-11-29, redo from blank
"""
from typing import List


# ---------- Approach 1: Brute force (counting, two passes) ----------
class Solution:
    def sortColors(self, nums: List[int]) -> None:
        count = [0, 0, 0]                          # count[c] = 顏色 c 出現幾次
        for x in nums:                             # 第一趟：數
            count[x] += 1
        i = 0
        for color in range(3):                     # 第二趟：照數量依序寫回 0、1、2
            for _ in range(count[color]):
                nums[i] = color
                i += 1


# ---------- Approach 2: Optimal (Dutch National Flag, one pass) ----------
class Solution:
    def sortColors(self, nums: List[int]) -> None:
        low, mid, high = 0, 0, len(nums) - 1       # low 左邊全是 0；high 右邊全是 2；mid 是正在看的
        while mid <= high:                         # mid..high 是還沒看過的區域，空了就結束
            if nums[mid] == 0:
                nums[low], nums[mid] = nums[mid], nums[low]    # 0 丟到前面的 0 區
                low += 1
                mid += 1                           # 換回來的一定是 1（low..mid-1 都是 1）→ 可以直接往前
            elif nums[mid] == 1:
                mid += 1                           # 1 本來就該在中間，不用動
            else:
                nums[mid], nums[high] = nums[high], nums[mid]  # 2 丟到後面的 2 區
                high -= 1                          # mid 不動！換回來的數還沒檢查過


# ---------- Interview walkthrough（照面試流程，全英文） ----------
# 流程：1 Clarify → 2 Approach → 3 Code (say it out loud) → 4 Test → 5 Complexity → 6 Follow-up
# 只用正確版本（Approach 2）。

# ── 1. Clarify ──
# Restate: "The array only has 0, 1 and 2. I need to sort it in place so all 0s come first,
#           then 1s, then 2s, without using the built-in sort."
# Ask:
#   "Only the values 0, 1, 2?"                 → Yes.
#   "Do I return anything?"                    → No, modify nums in place.
#   "Can the array have length 1?"             → Yes, 1 to 300.
#   "Is one pass with O(1) space expected?"    → That's the follow-up, yes.

# ── 2. Approach ──
# "Simple way: count the 0s, 1s and 2s, then overwrite the array. That's O of n but two passes."
# "One pass: the Dutch National Flag algorithm with three pointers. Everything left of low is 0,
#  everything right of high is 2, and mid scans the unknown part in between. If nums at mid is 0,
#  I swap it to low and move both forward. If it's 1, I just move mid. If it's 2, I swap it to
#  high and move high back, but I don't move mid, because the value I swapped in hasn't been
#  checked yet. O of n time, O of one space. Does that sound good?"

# ── 3. Code — say it out loud（literal = 照字面唸 / natural = 面試時講） ──
# low, mid, high = 0, 0, len(nums) - 1
#     literal: "low, mid, high equals zero, zero, length of nums minus one"
#     natural: "low is where the next 0 goes, high is where the next 2 goes, mid scans."
# while mid <= high:
#     literal: "while mid is less than or equal to high"
#     natural: "While there are still unchecked elements."
#     if nums[mid] == 0:
#     literal: "if nums at mid equals zero"
#         nums[low], nums[mid] = nums[mid], nums[low]
#         literal: "swap nums at low and nums at mid"
#         natural: "Move the 0 to the front region."
#         low += 1; mid += 1
#         natural: "Both move forward; what came back from low is a 1, already checked."
#     elif nums[mid] == 1:
#     literal: "else if nums at mid equals one"
#         mid += 1
#         natural: "A 1 is already in the middle region, just move on."
#     else:
#         nums[mid], nums[high] = nums[high], nums[mid]
#         literal: "swap nums at mid and nums at high"
#         natural: "Move the 2 to the back region."
#         high -= 1
#         natural: "Shrink the back region, but keep mid, because the new value at mid is unchecked."

# ── 4. Test ──
# Example 1: nums = [2,0,2,1,1,0]
#   L=0 M=0 H=5: nums[0]=2 → swap(0,5) → [0,0,2,1,1,2], H=4
#   L=0 M=0 H=4: nums[0]=0 → swap(0,0), L=1 M=1
#   L=1 M=1 H=4: nums[1]=0 → swap(1,1), L=2 M=2
#   L=2 M=2 H=4: nums[2]=2 → swap(2,4) → [0,0,1,1,2,2], H=3
#   L=2 M=2 H=3: nums[2]=1 → M=3
#   L=2 M=3 H=3: nums[3]=1 → M=4 > H stop
#   result [0,0,1,1,2,2]  ✓
# Example 2: [2,0,1]
#   M=0: 2 → swap(0,2) → [1,0,2], H=1
#   M=0: 1 → M=1
#   M=1: 0 → swap(0,1) → [0,1,2], L=1 M=2 > H stop  ✓
# Edge case — single element [1] → M=1 > H=0 after one step  ✓
# Edge case — all 2s [2,2,2] → H goes 1, 0, -1; mid stays 0; stop  ✓

# ── 5. Complexity ──
# "Every step either moves mid forward or high back, so the gap shrinks by one each time:
#  at most n steps, O of n time. Only three pointers: O of one space."

# ── 6. Follow-up ──
# Q: "Why don't you move mid after swapping with high?"
#    "The value that came from high is unknown — it could be 0, 1 or 2 — so I have to check it
#     on the next loop."
# Q: "Then why is it safe to move mid after swapping with low?"
#    "Everything between low and mid has already been checked and is 1 (or low equals mid),
#     so the value coming back is a 1 and is in the right place."
# Q: "Why mid <= high and not mid < high?"
#    "When mid equals high, that element is still unchecked; if it's a 0 it must move to low."
# Q: "What if there were k colors?"
#    "Counting sort works for any k in O(n + k). Three pointers only handles three groups."
