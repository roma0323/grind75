"""
#198 House Robber · Medium · DP · Technique: 1D DP, rob or skip (dp[i] = max(dp[i-1], dp[i-2] + nums[i])), compressed to two variables
Problem: https://leetcode.com/problems/house-robber/
Editorial: https://leetcode.com/problems/house-robber/editorial/

You are a professional robber planning to rob houses along a street. Each house has a certain amount
of money stashed. Adjacent houses have security systems connected, and the police are called if two
adjacent houses are broken into on the same night. Given an integer array nums (money in each house),
return the maximum amount of money you can rob tonight without alerting the police.
  （白話：一排房子，每間有錢。不能偷「相鄰」的兩間。最多能偷多少錢？）
Example 1: nums = [1,2,3,1]   → 4   (rob house 0 and 2: 1 + 3)
Example 2: nums = [2,7,9,3,1] → 12  (rob house 0, 2, 4: 2 + 9 + 1)
Constraints: 1 <= nums.length <= 100; 0 <= nums[i] <= 400

Source: reference solutions written by Claude (not a practice attempt yet)

Key insight (the DP "transition") — look at the LAST house i, there are only two choices:
  - Skip house i  → best is whatever we could get from houses 0..i-1          = best(i-1)
  - Rob  house i  → can't rob i-1, so take best from houses 0..i-2, plus nums[i] = best(i-2) + nums[i]
  Take the bigger one:
      best(i) = max(best(i-1), best(i-2) + nums[i])
  （最後一間只有兩種選擇：不偷 → 前面 i-1 間的最好結果；偷 → 不能碰 i-1，所以拿 i-2 間的最好結果 + 這間的錢。兩個取大的。）
  Base case: best(-1) = best(-2) = 0  (no houses → 0 money)
  Same shape as #70 Climbing Stairs: "+" became "max", and one side adds nums[i].

Why not greedy (e.g. rob all even or all odd indices)?
  [2,1,1,2] → even = 2+1 = 3, odd = 1+2 = 3, but best is house 0 + house 3 = 4.
  Skipping TWO houses in a row can be better, so we must compare choices → DP.

Approach 1 — Brute force: plain recursion (rob or skip)
  Code best(i) directly. Each call branches into best(i-1) and best(i-2) → same subproblems
  recomputed over and over.
  Complexity: O(2^n) time, O(n) space (recursion depth). n = 100 → never finishes.

Approach 2 — DP: remember each answer (top-down memo OR bottom-up table)
  best(i) only depends on i → compute once, store it.
  - Top-down: same recursion + @cache.
  - Bottom-up: dp[i] = best money from houses 0..i, filled left to right.
      dp[0] = nums[0]; dp[1] = max(nums[0], nums[1]); dp[i] = max(dp[i-1], dp[i-2] + nums[i])
  Complexity: O(n) time, O(n) space

Approach 3 — Best: two variables
  dp[i] only looks at dp[i-1] and dp[i-2] → keep just those two numbers.
  Complexity: O(n) time, O(1) space

No try · 2026-12-21 · Roma asked for the answer before attempting (Hint S)
"""
from functools import cache
from typing import List


# ---------- Approach 1: Brute force — plain recursion (TLE) ----------
class Solution:
    def rob(self, nums: List[int]) -> int:
        def best(i):  # best(i) = 只看第 0 ~ i 間，最多能偷多少
            if i < 0:  # 起始值：沒有房子 → 0 元
                return 0
            skip = best(i - 1)  # 不偷第 i 間 → 前面 0 ~ i-1 間的最好結果
            take = best(i - 2) + nums[i]  # 偷第 i 間 → 不能碰 i-1，拿 0 ~ i-2 的最好結果 + 這間的錢
            return max(skip, take)  # 兩種選擇取大的

        return best(len(nums) - 1)  # 答案 = 看完全部房子（最後一間的 index 是 n-1）


# ---------- Approach 2a: DP top-down — recursion + memo ----------
class Solution:
    def rob(self, nums: List[int]) -> int:
        @cache  # 同一個 i 算過就記住 → 每個 i 只算一次
        def best(i):
            if i < 0:
                return 0
            return max(best(i - 1), best(i - 2) + nums[i])

        return best(len(nums) - 1)


# ---------- Approach 2b: DP bottom-up — fill a table ----------
class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 1:  # 只有一間 → 直接偷它（不然下面 dp[1] 會用到不存在的 nums[1]）
            return nums[0]
        dp = [0] * n  # dp[i] = 只看第 0 ~ i 間，最多能偷多少
        dp[0] = nums[0]  # 只有第 0 間 → 偷它
        dp[1] = max(nums[0], nums[1])  # 前兩間只能偷一間 → 挑錢多的
        for i in range(2, n):
            dp[i] = max(dp[i - 1], dp[i - 2] + nums[i])  # 不偷 i vs 偷 i
        return dp[n - 1]


# ---------- Approach 3: Best — two variables, O(1) space ----------
class Solution:
    def rob(self, nums: List[int]) -> int:
        prev2, prev1 = 0, 0  # prev2 = 到「前兩間」為止的最好結果、prev1 = 到「前一間」為止的最好結果；還沒看任何房子 → 都是 0
        for money in nums:
            prev2, prev1 = prev1, max(prev1, prev2 + money)  # 同時更新：不偷 = prev1、偷 = prev2 + money，取大的
        return prev1


# ---------- Interview walkthrough（照面試流程，全英文） ----------
# 流程：1 Clarify → 2 Approach → 3 Code (say it out loud) → 4 Test → 5 Complexity → 6 Follow-up
# 只用最佳解（Approach 3, two variables）。

# ── 1. Clarify ──
# Restate: "I pick a set of houses with no two next to each other, and maximize the total money."
# Ask:
#   "Is the street a line, not a circle?"        → A line. (Circle is House Robber II.)
#   "Can amounts be negative?"                   → No, 0 to 400.
#   "Can the array be empty?"                    → No, at least 1 house.
#   "Do I return the amount or which houses?"    → Just the amount.

# ── 2. Approach ──
# "Greedy like 'all even indices' doesn't work — for 2, 1, 1, 2 the best is the first and last house,
#  which skips two in a row. So I need to compare choices."
# "Look at the last house. Either I skip it, and get the best of the houses before it, or I rob it,
#  so I can't rob the one before, and get the best up to two houses back plus this house's money.
#  best of i equals max of best of i minus 1, and best of i minus 2 plus nums of i."
# "Brute force recursion is O of 2 to the n because subproblems repeat. With memoization or a dp
#  table it's O of n. And since each step only needs the previous two values, I can keep two
#  variables for O of 1 space. Does that sound good?"

# ── 3. Code — say it out loud（literal = 照字面唸 / natural = 面試時講） ──
# prev2, prev1 = 0, 0
#     literal: "prev-two, prev-one equals zero, zero"
#     natural: "prev1 is the best up to the previous house, prev2 the best up to two houses back.
#              Before any house, both are zero."
# for money in nums:
#     literal: "for money in nums"
#     natural: "Go through the houses left to right."
# prev2, prev1 = prev1, max(prev1, prev2 + money)
#     literal: "prev-two, prev-one equals prev-one, max of prev-one and prev-two plus money"
#     natural: "Either skip this house and keep prev1, or rob it and add its money to prev2.
#              Then shift the window by one. Both sides use the old values, so no temp variable."
# return prev1
#     natural: "After the last house, prev1 is the best total."

# ── 4. Test ──
# Example 2: nums = [2,7,9,3,1]
#   start            prev2=0,  prev1=0
#   money=2   max(0, 0+2)=2    → prev2=0,  prev1=2
#   money=7   max(2, 0+7)=7    → prev2=2,  prev1=7
#   money=9   max(7, 2+9)=11   → prev2=7,  prev1=11
#   money=3   max(11, 7+3)=11  → prev2=11, prev1=11   (skip house 3)
#   money=1   max(11, 11+1)=12 → prev2=11, prev1=12
#   return 12 ✓ (2 + 9 + 1)
# Example 1: [1,2,3,1] → 1, 2, 4, 4 → 4 ✓
# Edge — one house [5]: max(0, 0+5) = 5 ✓
# Edge — [2,1,1,2]: 2, 2, 3, 4 → 4 ✓ (greedy even/odd would give 3)
# Edge — all zeros: 0 ✓

# ── 5. Complexity ──
# "O of n time — one pass. O of 1 space — two variables."

# ── 6. Follow-up ──
# Q: "What if the houses are in a circle (first and last are adjacent)?" (#213 House Robber II)
#    "Run the same function twice: once on houses 0 to n minus 2, once on 1 to n minus 1, and take the max."
# Q: "Return which houses to rob, not just the amount?"
#    "Keep the full dp array, then walk back from the end: if dp of i equals dp of i minus 1, house i
#     was skipped; otherwise it was robbed, so jump to i minus 2."
# Q: "Houses are nodes in a binary tree and you can't rob parent and child?" (#337)
#    "Post-order DFS returning two values per node: best if I rob it, best if I skip it."
# Q: "Why is this DP and not greedy?"
#    "The choice at one house changes what's allowed at the next, and the locally bigger house
#     isn't always part of the best answer — so I compare both choices for every prefix."
