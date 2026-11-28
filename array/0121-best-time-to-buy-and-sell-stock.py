"""
#121 Best Time to Buy and Sell Stock · Easy · Array · Technique: one pass (track min)
Problem: https://leetcode.com/problems/best-time-to-buy-and-sell-stock/
Editorial: https://leetcode.com/problems/best-time-to-buy-and-sell-stock/editorial/

Source: reference solutions written by Claude (not a practice attempt yet)

Approach 1 — Brute force
  Try every (buy day i, sell day j) pair with j > i and keep the best profit.
  Complexity: O(n^2) time, O(1) space
  Note: n can be 10^5 -> ~5 * 10^9 pairs, Time Limit Exceeded on LeetCode.

Approach 2 — Optimal (one pass, track lowest price so far)
  For each day, the best sale today is "today's price - lowest price before
  today". Keep that lowest price as you scan, and keep the best profit.
  Complexity: O(n) time, O(1) space

No try · 2026-11-18 · Roma asked for the answer before attempting (Hint S)

Try 2 · 2026-11-28 · Roma · 11/22 複習，在別處寫完（沒貼 code），自評 AC · Hint N

Next: done
"""
from typing import List


# ---------- Approach 1: Brute force ----------
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        best = 0
        for i in range(len(prices)):              # buy day
            for j in range(i + 1, len(prices)):   # sell day, must be after buy
                best = max(best, prices[j] - prices[i])
        return best


# ---------- Approach 2: Optimal (one pass, track min) ----------
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price = prices[0]                    # 到目前為止最便宜的買入價（先當作第 0 天的價錢）
        best = 0                                 # 目前最大利潤；不交易就是 0
        for price in prices:                     # 每一天都假設「今天賣」；第 0 天利潤 0，沒影響
            best = max(best, price - min_price)  # 今天賣、用之前最低價買 → 利潤；比 best 大就更新
            min_price = min(min_price, price)    # 賣完再更新最低價（今天的價錢可能是新的最低）
        return best


# ---------- Interview walkthrough（照面試流程，全英文） ----------
# 流程：1 Clarify → 2 Approach → 3 Code (say it out loud) → 4 Test → 5 Complexity → 6 Follow-up
# 只用正確版本（Approach 2）。

# ── 1. Clarify ──
# Restate: "So I buy once and sell once, on a later day, and return the max profit.
#           If no profit is possible, I return zero."
# Ask:
#   "Do I have to buy before I sell?"       → Yes, sell day must be after buy day.
#   "Only one transaction?"                 → Yes, one buy and one sell.
#   "Can prices be zero? Can the array have one element?" → Prices 0 to 10^4; length >= 1.
#   "How large can the array be?"           → Up to 10^5, so O(n^2) is too slow.

# ── 2. Approach ──
# "The brute force way: try every buy day and every later sell day, and keep the best.
#  That's O of n squared — too slow for 10 to the 5."
# "Better: if I sell today, the best buy day is the cheapest day before today. So I scan once,
#  keep the lowest price so far, and at each day compute today's price minus that minimum.
#  That's O of n time and O of one space. Does that sound good?"

# ── 3. Code — say it out loud（literal = 照字面唸 / natural = 面試時講） ──
# min_price = prices[0]
#     literal: "min price equals prices at zero"
#     natural: "I keep track of the lowest price so far, starting with the first day."
# best = 0
#     literal: "best equals zero"
#     natural: "The best profit starts at zero, which is also the answer if I never trade."
# for price in prices:
#     literal: "for price in prices"
#     natural: "I go through each day's price."
#     best = max(best, price - min_price)
#     literal: "best equals max of best and price minus min price"
#     natural: "If I sell today, my profit is today's price minus the cheapest price before.
#               I keep it if it's the best so far."
#     min_price = min(min_price, price)
#     literal: "min price equals min of min price and price"
#     natural: "Then I update the lowest price, in case today is the new cheapest day."
# return best
#     natural: "At the end, best is the max profit."

# ── 4. Test ──
# Example 1: prices = [7, 1, 5, 3, 6, 4]
#   price=7: best=max(0, 7-7)=0,  min=7
#   price=1: best=max(0, 1-7)=0,  min=1
#   price=5: best=max(0, 5-1)=4,  min=1
#   price=3: best=max(4, 3-1)=4,  min=1
#   price=6: best=max(4, 6-1)=5,  min=1
#   price=4: best=max(5, 4-1)=5,  min=1
#   return 5  ✓
# Example 2: prices = [7, 6, 4, 3, 1] → price always <= min → best stays 0  ✓
# Edge case — one day: [5] → 0  ✓
# Edge case — all equal: [3, 3, 3] → 0  ✓

# ── 5. Complexity ──
# "Time is O of n, because I look at each price once.
#  Space is O of one, because I only keep two variables."

# ── 6. Follow-up ──
# Q: "Why update min_price after computing the profit, not before?"
#    "Either order works here, because selling on the same day you buy gives zero profit.
#     Computing profit first just makes 'buy before sell' obvious."
# Q: "What if you can make as many transactions as you want?" (Stock II, #122)
#    "Add up every price increase: whenever today is higher than yesterday, add the difference."
# Q: "How is this related to Maximum Subarray?"
#    "Profit is the sum of daily changes between buy and sell, so it's Kadane's algorithm on
#     the array of differences."
