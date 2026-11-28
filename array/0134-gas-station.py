"""
#134 Gas Station · Medium · Array · Technique: greedy (one pass, reset start)
Problem: https://leetcode.com/problems/gas-station/
Editorial: https://leetcode.com/problems/gas-station/editorial/

Source: reference solutions written by Claude (not a practice attempt yet)

Approach 1 — Brute force
  Try every station as the start and simulate the whole loop; stop as soon as
  the tank goes negative.
  Complexity: O(n^2) time, O(1) space
  Note: n can be 10^5 -> ~10^10 steps, Time Limit Exceeded on LeetCode.

Approach 2 — Optimal (greedy, one pass)
  Two facts:
  1. If total gas < total cost, no start works -> return -1.
     Otherwise an answer exists (and it's unique).
  2. If I start at s and the tank first goes negative after station i, then
     no station between s and i can be the start either (each of them would
     arrive at i with even less gas). So jump the start to i + 1 and reset
     the tank to 0.
  Complexity: O(n) time, O(1) space

No try · 2026-11-24 · Roma asked for the answer before attempting (Hint S)

Try 1 · 2026-11-28 · Roma · 11/22 複習，在別處寫完（沒貼 code），自評 AC · Hint N

Next: try 2 — 2026-11-30
"""
from typing import List


# ---------- Approach 1: Brute force ----------
class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        n = len(gas)
        for start in range(n):                    # 每個加油站都試著當起點
            tank = 0
            for step in range(n):                 # 繞一整圈，共 n 段路
                i = (start + step) % n            # % n → 走到最後一站後繞回 0
                tank += gas[i] - cost[i]          # 在 i 加油，再開到下一站
                if tank < 0:                      # 油不夠 → 這個起點失敗
                    break
            else:                                 # for 沒被 break → 繞完一圈
                return start
        return -1


# ---------- Approach 2: Optimal (greedy, one pass) ----------
class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        if sum(gas) < sum(cost):                  # 總油量 < 總花費 → 不管從哪出發都不可能；兩邊總和不一定相等，gas 多也可以（多的油剩在油箱）
            return -1
        start = 0                                 # 目前的候選起點
        tank = 0                                  # 從 start 出發到現在，油箱剩多少
        for i in range(len(gas)):
            tank += gas[i] - cost[i]              # 在 i 加油，開到 i+1
            if tank < 0:                          # 從 start 出發到不了 i+1
                start = i + 1                     # start..i 全部都不行 → 改從 i+1 開始（中間任一站 k：原本到 k 時 tank≥0，從 k 重新出發是 0 油，只會更早沒油）
                tank = 0                          # 重新出發，油箱歸零；之後沒再變負的 start，前面每段都是 ≥0 的存糧，越早出發油越多 → 留第一個
        return start                              # 總量夠 → 最後留下的 start 一定是答案；start 只在失敗時才往後跳，3 沒失敗所以不會跳到 4


# ---------- Interview walkthrough（照面試流程，全英文） ----------
# 流程：1 Clarify → 2 Approach → 3 Code (say it out loud) → 4 Test → 5 Complexity → 6 Follow-up
# 只用正確版本（Approach 2）。

# ── 1. Clarify ──
# Restate: "There are n stations in a circle. At station i I get gas[i], and driving to the
#           next station costs cost[i]. I start with an empty tank. Return the start index that
#           lets me go all the way around once, or -1."
# Ask:
#   "Is the route clockwise only, and do I need to come back to the start?" → Yes, one full loop.
#   "If there's an answer, is it unique?"   → Yes, guaranteed unique.
#   "Can gas or cost be zero?"               → Yes, 0 to 10^4.
#   "How large is n?"                        → Up to 10^5, so O(n^2) is too slow.

# ── 2. Approach ──
# "Brute force: try every station as the start and simulate the loop. That's O of n squared."
# "Better, two observations. First, if the total gas is less than the total cost, it's impossible,
#  so I return minus one. If the total is enough, an answer exists.
#  Second, if I start at s and run out of gas right after station i, then none of the stations
#  between s and i can work either — each of them would reach i with no more gas than I had,
#  because I arrived at each of them with a non-negative tank. So I can skip straight to i plus
#  one and reset the tank. That's one pass: O of n time, O of one space. Does that sound good?"

# ── 3. Code — say it out loud（literal = 照字面唸 / natural = 面試時講） ──
# if sum(gas) < sum(cost): return -1
#     literal: "if sum of gas is less than sum of cost, return minus one"
#     natural: "If there isn't enough gas in total, no start can work."
# start = 0
#     literal: "start equals zero"
#     natural: "My candidate start is station zero."
# tank = 0
#     literal: "tank equals zero"
#     natural: "The tank is the gas left since I left the current start."
# for i in range(len(gas)):
#     literal: "for i in range of length of gas"
#     natural: "I go through each station once."
#     tank += gas[i] - cost[i]
#     literal: "tank plus-equals gas at i minus cost at i"
#     natural: "I fill up at station i and drive to the next one."
#     if tank < 0:
#     literal: "if tank is less than zero"
#     natural: "If I can't reach the next station..."
#         start = i + 1
#         literal: "start equals i plus one"
#         natural: "...then no station from start to i works, so the next candidate is i plus one."
#         tank = 0
#         literal: "tank equals zero"
#         natural: "And I start over with an empty tank."
# return start
#     natural: "Since the total is enough, the last candidate is the answer."

# ── 4. Test ──
# Example 1: gas = [1,2,3,4,5], cost = [3,4,5,1,2]
#   sum(gas)=15 >= sum(cost)=15 → continue   # 這題剛好相等，不是規定；Example 2 是 9 vs 10
#   i=0: tank=0+1-3=-2 <0 → start=1, tank=0
#   i=1: tank=0+2-4=-2 <0 → start=2, tank=0
#   i=2: tank=0+3-5=-2 <0 → start=3, tank=0
#   i=3: tank=0+4-1=3
#   i=4: tank=3+5-2=6   # 這裡是正的，是因為帶著從 3 出發多出來的 3 單位油；若從 4 出發：5-2=3 → 3+1-3=1 → 1+2-4=-1 ❌ 到不了 station 2
#   return 3  ✓
# Example 2: gas = [2,3,4], cost = [3,4,3] → sum 9 < 10 → return -1  ✓
# Edge case — one station: gas=[5], cost=[4] → sum ok, tank=1 → return 0  ✓
# Edge case — gas=[0], cost=[0] → 0 >= 0, tank=0 (not < 0) → return 0  ✓

# ── 5. Complexity ──
# "Time is O of n: the two sums are O of n each, and the loop is one pass.
#  Space is O of one: just start and tank."

# ── 6. Follow-up ──
# Q: "Why don't you need to check the part from 0 back to start after the loop?"
#    "Because the total gas minus total cost is non-negative. The part before start had a
#     negative sum, so the part from start to the end must have enough surplus to cover it."
# Q: "Can you do it without the separate sum calls?"
#    "Yes, keep a running total of gas[i] - cost[i] inside the same loop, and at the end
#     return -1 if the total is negative, otherwise start."
# Q: "Why is this greedy correct — couldn't a station between start and i be better?"
#    "Every station k between them was reached with tank >= 0. Starting at k means starting
#     with 0 instead, so you'd reach i with even less gas — it fails too."
