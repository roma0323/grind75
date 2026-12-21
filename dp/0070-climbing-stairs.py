"""
#70 Climbing Stairs · Easy · DP · Technique: 1D DP (dp[i] = dp[i-1] + dp[i-2]), compressed to two variables
Problem: https://leetcode.com/problems/climbing-stairs/
Editorial: https://leetcode.com/problems/climbing-stairs/editorial/

You are climbing a staircase. It takes n steps to reach the top. Each time you can either climb
1 or 2 steps. In how many distinct ways can you climb to the top?
  （白話：每次可以跨 1 階或 2 階，爬到第 n 階總共有幾種不同的爬法？順序不同算不同種。）
Example 1: n = 2 → 2   (1+1, 2)
Example 2: n = 3 → 3   (1+1+1, 1+2, 2+1)
Constraints: 1 <= n <= 45

Source: reference solutions written by Claude (not a practice attempt yet)

Key insight (the DP "transition"):
  The LAST move onto step n is either a 1-step (from step n-1) or a 2-step (from step n-2).
  Those two groups never overlap, so
      ways(n) = ways(n-1) + ways(n-2)
  （最後一步不是從 n-1 跨 1 階上來，就是從 n-2 跨 2 階上來，兩種不會重複 → 加起來。）
  Base cases: ways(1) = 1, ways(2) = 2  (or ways(0) = 1: "standing at the bottom" is 1 way)
  This is the Fibonacci sequence: 1, 2, 3, 5, 8, 13, ...

Approach 1 — Brute force: plain recursion
  Directly code ways(n) = ways(n-1) + ways(n-2).
  Problem: the same subproblem is recomputed again and again (ways(3) is computed inside
  ways(5) AND inside ways(4)...). The call tree doubles each level.
  Complexity: O(2^n) time, O(n) space (recursion depth). n = 45 → ~10^9 calls → TLE.

Approach 2 — DP: remember each answer (top-down memo OR bottom-up table)
  Each ways(i) only depends on i, so compute it ONCE and store it.
  - Top-down: same recursion + a cache (@cache / dict). Easy to derive from Approach 1.
  - Bottom-up: fill dp[0..n] from small to large; dp[i] = dp[i-1] + dp[i-2]. No recursion.
  Complexity: O(n) time, O(n) space

Approach 3 — Best: bottom-up with two variables
  dp[i] only looks at the previous TWO cells, so keep just those two numbers.
  Complexity: O(n) time, O(1) space

No try · 2026-12-21 · Roma asked for the answer before attempting (Hint S)
"""
from functools import cache


# ---------- Approach 1: Brute force — plain recursion (TLE) ----------
class Solution:
    def climbStairs(self, n: int) -> int:
        if n <= 2:  # 起始值：1 階 → 1 種、2 階 → 2 種
            return n
        return self.climbStairs(n - 1) + self.climbStairs(n - 2)  # 最後一步從 n-1 跨 1 階 + 從 n-2 跨 2 階


# ---------- Approach 2a: DP top-down — recursion + memo ----------
class Solution:
    def climbStairs(self, n: int) -> int:
        @cache  # 同一個 i 算過就記住，第二次直接拿答案 → 每個 i 只算一次
        def ways(i):
            if i <= 2:
                return i
            return ways(i - 1) + ways(i - 2)

        return ways(n)


# ---------- Approach 2b: DP bottom-up — fill a table ----------
class Solution:
    def climbStairs(self, n: int) -> int:
        if n <= 2:
            return n
        dp = [0] * (n + 1)  # dp[i] = 爬到第 i 階的方法數；長度 n+1 才有 dp[n]
        dp[1], dp[2] = 1, 2
        for i in range(3, n + 1):
            dp[i] = dp[i - 1] + dp[i - 2]  # 從小算到大，算 dp[i] 時 dp[i-1]、dp[i-2] 已經填好了
        return dp[n]


# ---------- Approach 3: Best — two variables, O(1) space ----------
class Solution:
    def climbStairs(self, n: int) -> int:
        if n <= 2:
            return n
        prev2, prev1 = 1, 2  # prev2 = 到 i-2 階的方法數、prev1 = 到 i-1 階的方法數（一開始 i = 3）
        for _ in range(3, n + 1):
            prev2, prev1 = prev1, prev1 + prev2  # 同時更新：舊的 prev1 變成新的 prev2，新的 prev1 = 兩個相加
        return prev1


# ---------- Interview walkthrough（照面試流程，全英文） ----------
# 流程：1 Clarify → 2 Approach → 3 Code (say it out loud) → 4 Test → 5 Complexity → 6 Follow-up
# 只用最佳解（Approach 3, two variables）。

# ── 1. Clarify ──
# Restate: "I start at the bottom, each move is 1 or 2 steps, and I count how many different
#  sequences of moves reach exactly step n."
# Ask:
#   "Does order matter — is 1+2 different from 2+1?"  → Yes, they are different ways.
#   "What's the range of n?"                           → 1 to 45, so the answer fits in an int.
#   "Can n be 0?"                                      → No, n >= 1.

# ── 2. Approach ──
# "Think about the last move. To land on step n, I either came from n minus 1 with a 1-step,
#  or from n minus 2 with a 2-step. Those cases don't overlap, so ways of n equals ways of
#  n minus 1 plus ways of n minus 2 — it's Fibonacci."
# "Brute force: code that recursion directly. But it recomputes the same steps over and over,
#  so it's O of 2 to the n — too slow for n equals 45."
# "Better: store each answer once — memoization or a dp table — O of n time and space."
# "Best: each value only needs the previous two, so I keep two variables and roll them forward.
#  O of n time, O of 1 space. Does that sound good?"

# ── 3. Code — say it out loud（literal = 照字面唸 / natural = 面試時講） ──
# if n <= 2: return n
#     literal: "if n is less than or equal to two, return n"
#     natural: "Base cases: one step has one way, two steps have two ways."
# prev2, prev1 = 1, 2
#     literal: "prev-two, prev-one equals one, two"
#     natural: "prev2 is the ways to reach i minus 2, prev1 is the ways to reach i minus 1, starting at i equals 3."
# for _ in range(3, n + 1):
#     literal: "for underscore in range three to n plus one"
#     natural: "Build up from step 3 to step n."
# prev2, prev1 = prev1, prev1 + prev2
#     literal: "prev-two, prev-one equals prev-one, prev-one plus prev-two"
#     natural: "Shift the window: the old prev1 becomes prev2, and the new prev1 is the sum —
#              Python evaluates the right side first, so no temp variable is needed."
# return prev1
#     natural: "After the loop, prev1 is the ways to reach step n."

# ── 4. Test ──
# n = 5:
#   start      prev2=1 (step 1), prev1=2 (step 2)
#   i=3        prev2=2, prev1=3
#   i=4        prev2=3, prev1=5
#   i=5        prev2=5, prev1=8   → return 8
#   check: 1,2,3,5,8 ✓ (Fibonacci)
# n = 3 (Example 2): one loop → prev1 = 2 + 1 = 3 ✓
# Edge — n = 1: base case → 1 ✓
# Edge — n = 2: base case → 2 ✓
# Edge — n = 45: 45 iterations, answer 1,836,311,903 (fits in 32-bit int) ✓

# ── 5. Complexity ──
# "O of n time — one loop from 3 to n. O of 1 space — just two variables."

# ── 6. Follow-up ──
# Q: "What if you can climb 1, 2, or 3 steps?"
#    "Same idea with one more term: ways of n equals the sum of the previous three. Keep three variables."
# Q: "What if the allowed step sizes are a list, like [1, 3, 5]?"
#    "dp of i equals the sum of dp of i minus s for each step size s with i minus s at least 0. O of n times k."
# Q: "What if some steps are broken and you can't land on them?"
#    "Set dp of a broken step to 0; everything else is the same."
# Q: "Can it be faster than O(n)?"
#    "Yes — Fibonacci can be computed in O of log n with matrix exponentiation, but O of n is
#     what interviewers expect here."
# Q: "Why not just write the recursion?"
#    "It recomputes overlapping subproblems — O of 2 to the n. Overlapping subproblems plus
#     building the answer from smaller answers is exactly when DP applies."
