"""
#322 Coin Change · Medium · DP · Technique: 1D DP over amounts, try every coin (dp[a] = min(dp[a - coin] + 1))
Problem: https://leetcode.com/problems/coin-change/
Editorial: https://leetcode.com/problems/coin-change/editorial/

You are given an integer array coins (coin denominations) and an integer amount. Return the fewest
number of coins that you need to make up that amount. If it cannot be made up by any combination
of the coins, return -1. You have an infinite number of each kind of coin.
  （白話：每種硬幣無限多個，湊出 amount 元最少要幾枚？湊不出來回傳 -1。）
Example 1: coins = [1,2,5], amount = 11 → 3   (5 + 5 + 1)
Example 2: coins = [2],     amount = 3  → -1
Example 3: coins = [1],     amount = 0  → 0
Constraints: 1 <= coins.length <= 12; 1 <= coins[i] <= 2^31 - 1; 0 <= amount <= 10^4

Source: reference solutions written by Claude (not a practice attempt yet)

Why not greedy (always take the biggest coin)?
  coins = [1,3,4], amount = 6 → greedy 4 + 1 + 1 = 3 coins, but 3 + 3 = 2 coins.
  Taking the biggest coin first can be wrong → we must try every coin → DP.

Key insight (the DP "transition") — look at the LAST coin used:
  It could be ANY coin c. If the last coin is c, the rest must make amount - c, as cheaply as possible.
      fewest(a) = min over every coin c (with c <= a) of  fewest(a - c) + 1
  （最後一枚可以是任何一種硬幣 c；用了 c 之後，剩下 a - c 元要用最少枚湊 → fewest(a - c) + 1。每種都試，取最小。）
  Base case: fewest(0) = 0 (0 元不用硬幣). Can't make a → infinity.
  Same "look at the last step" as #70 / #198, but the number of choices = number of coins,
  and they reach back a - c, which can be FAR (a - 5, a - 100...) → we need the whole table,
  can't shrink to a few variables.

Approach 1 — Brute force: plain recursion
  Try every coin as the last coin, recurse on the rest.
  Same amounts are recomputed again and again (11 → 10 → 9 ... and 11 → 9 again).
  Complexity: O(k^(amount / min_coin)) time — exponential (k = number of coins); O(amount) space

Approach 2 — Top-down DP: recursion + memo
  fewest(a) only depends on a → compute each amount once.
  Complexity: O(amount * k) time, O(amount) space (memo + recursion depth).
  Caveat: amount up to 10^4 with coin 1 → recursion depth 10^4 > Python's limit (~1000).

Approach 3 — Best: bottom-up table
  dp[a] = fewest coins for amount a, filled from 0 up to amount.
  Every dp[a - c] is already filled when we compute dp[a]. No recursion.
  Complexity: O(amount * k) time, O(amount) space.
  (Can't go to O(1) space like #70: dp[a] looks back by every coin value, not just 1–2 cells.)

No try · 2026-12-21 · Roma asked for the answer before attempting (Hint S)
"""
from functools import cache
from math import inf
from typing import List


# ---------- Approach 1: Brute force — plain recursion (TLE) ----------
class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        def fewest(a):  # fewest(a) = 湊出 a 元最少要幾枚
            if a == 0:  # 起始值：0 元 → 0 枚
                return 0
            if a < 0:  # 湊過頭了 → 這條路不行，回傳無限大（取 min 時自然被淘汰）
                return inf
            best = inf
            for c in coins:  # 最後一枚可以是任何一種硬幣，每種都試
                best = min(best, fewest(a - c) + 1)  # 用了 c → 剩下 a - c 元最少幾枚，再 +1（這枚 c）
            return best

        result = fewest(amount)
        return -1 if result == inf else result  # 還是無限大 = 湊不出來


# ---------- Approach 2: Top-down DP — recursion + memo ----------
class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        @cache  # 同一個金額算過就記住 → 每個金額只算一次
        def fewest(a):
            if a == 0:
                return 0
            if a < 0:
                return inf
            return min(fewest(a - c) + 1 for c in coins)

        result = fewest(amount)
        return -1 if result == inf else result


# ---------- Approach 3: Best — bottom-up table ----------
class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = [0] + [inf] * amount  # dp[a] = 湊出 a 元最少幾枚；dp[0] = 0，其他先設成「湊不出來」= 無限大；長度 amount + 1
        for a in range(1, amount + 1):  # 從 1 元算到 amount 元
            for c in coins:  # 最後一枚試每一種硬幣
                if c <= a:  # 硬幣比金額大就不能用（a - c 會變負的）
                    dp[a] = min(dp[a], dp[a - c] + 1)  # dp[a - c] 一定已經算好了（比 a 小）
        return dp[amount] if dp[amount] != inf else -1  # 還是無限大 = 湊不出來


# ---------- Interview walkthrough（照面試流程，全英文） ----------
# 流程：1 Clarify → 2 Approach → 3 Code (say it out loud) → 4 Test → 5 Complexity → 6 Follow-up
# 只用最佳解（Approach 3, bottom-up table）。

# ── 1. Clarify ──
# Restate: "I have unlimited coins of each denomination, and I want the minimum number of coins
#  that add up exactly to amount, or minus one if it's impossible."
# Ask:
#   "Unlimited of each coin?"             → Yes.
#   "Can amount be 0?"                    → Yes → return 0.
#   "Are coin values positive / unique?"  → Positive; duplicates wouldn't change the answer.
#   "How large is amount?"                → Up to 10^4, so an amount-sized table is fine.

# ── 2. Approach ──
# "Greedy — always the biggest coin — fails: with coins 1, 3, 4 and amount 6, greedy gives 4+1+1,
#  three coins, but 3+3 is two. So I need to try every option."
# "Think about the last coin. It can be any coin c, and then the rest is the best way to make
#  amount minus c. So fewest of a equals the min over all coins of fewest of a minus c, plus one."
# "Plain recursion recomputes the same amounts — exponential. Each amount's answer never changes,
#  so I'll build a table from 0 up to amount: O of amount times number of coins.
#  Does that sound good?"

# ── 3. Code — say it out loud（literal = 照字面唸 / natural = 面試時講） ──
# dp = [0] + [inf] * amount
#     literal: "dp equals a list with zero, plus infinity times amount"
#     natural: "dp of a is the fewest coins for amount a. Zero needs zero coins; everything else
#              starts as infinity, meaning not reachable yet."
# for a in range(1, amount + 1):
#     literal: "for a in range one to amount plus one"
#     natural: "Fill amounts from small to large."
# for c in coins:
#     literal: "for c in coins"
#     natural: "Try each coin as the last coin."
# if c <= a:
#     literal: "if c is less than or equal to a"
#     natural: "Only if the coin fits."
# dp[a] = min(dp[a], dp[a - c] + 1)
#     literal: "dp at a equals min of dp at a, and dp at a minus c plus one"
#     natural: "Use this coin plus the best way to make the rest, and keep the smaller count.
#              dp of a minus c is already computed because it's a smaller amount."
# return dp[amount] if dp[amount] != inf else -1
#     literal: "return dp at amount if it's not infinity, else minus one"
#     natural: "Still infinity means it can't be made."

# ── 4. Test ──
# Example 1: coins = [1,2,5], amount = 11
#   a :  0  1  2  3  4  5  6  7  8  9  10 11
#   dp:  0  1  1  2  2  1  2  2  3  3  2  3
#   e.g. dp[11] = min(dp[10]+1, dp[9]+1, dp[6]+1) = min(3, 4, 3) = 3 ✓ (5+5+1)
#        dp[5]  = min(dp[4]+1, dp[3]+1, dp[0]+1) = min(3, 3, 1) = 1   (one 5-coin)
# Example 2: coins = [2], amount = 3
#   dp[1] = inf (2 doesn't fit), dp[2] = dp[0]+1 = 1, dp[3] = dp[1]+1 = inf → -1 ✓
# Example 3: amount = 0 → dp = [0] → 0 ✓
# Edge — greedy trap: coins = [1,3,4], amount = 6 → dp[6] = min(dp[5]+1, dp[3]+1, dp[2]+1) = min(3, 2, 3) = 2 ✓
# Edge — huge coin (2^31 - 1): c <= a is false, just skipped ✓

# ── 5. Complexity ──
# "O of amount times k time, where k is the number of coins — two nested loops.
#  O of amount space for the table."

# ── 6. Follow-up ──
# Q: "Why can't you reduce space to O(1) like Climbing Stairs?"
#    "dp of a looks back by every coin value, which can be far — a minus 5, a minus 100 — so I
#     need to keep the whole table, not just the last two cells."
# Q: "Count the NUMBER of ways to make the amount instead?" (#518 Coin Change II)
#    "Change min to sum, dp of 0 equals 1, and loop coins on the OUTSIDE so 1+2 and 2+1 count once."
# Q: "Any other approach?"
#    "BFS: each amount is a node, each coin is an edge, find the shortest path from 0 to amount.
#     Same complexity; it can stop early when it first reaches amount."
# Q: "Return which coins, not just the count?"
#    "Store which coin gave the best value at each amount, then walk back from amount."
# Q: "Why infinity, not -1, inside the table?"
#    "So min works naturally: an unreachable amount never wins. I only convert to -1 at the end."
