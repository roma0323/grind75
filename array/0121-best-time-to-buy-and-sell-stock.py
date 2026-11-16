"""
#121 Best Time to Buy and Sell Stock · Easy · Array · Technique: one pass (track min)
Problem: https://leetcode.com/problems/best-time-to-buy-and-sell-stock/
Editorial: https://leetcode.com/problems/best-time-to-buy-and-sell-stock/editorial/

Source: reference solutions written by Claude (not a practice attempt yet)

Approach 1 — Brute force
  Try every (buy day i, sell day j) pair with j > i and keep the best profit.
  Complexity: O(n^2) time, O(1) space
  Note: n can be 10^5 -> ~5 * 10^9 pairs, Time Limit Exceeded on LeetCode.

Approach 2 — Better solution (one pass, track lowest price so far)
  For each day, the best sale today is "today's price - lowest price before
  today". Keep that lowest price as you scan, and keep the best profit.
  Complexity: O(n) time, O(1) space

Next: try 1 — write both from blank without looking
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


# ---------- Approach 2: Better solution (one pass) ----------
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price = prices[0]  # lowest price seen so far
        best = 0
        for price in prices:  # day 0 gives profit 0, harmless; avoids prices[1:] copy (O(n) space)
            best = max(best, price - min_price)  # sell today
            min_price = min(min_price, price)    # update after selling
        return best
