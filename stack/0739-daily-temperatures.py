"""
#739 Daily Temperatures · Medium · Stack · Technique: monotonic stack — indices of days still waiting (temps decreasing)
Problem: https://leetcode.com/problems/daily-temperatures/
Editorial: https://leetcode.com/problems/daily-temperatures/editorial/

Given an array of integers temperatures representing the daily temperatures, return an array answer such that
answer[i] is the number of days you have to wait after the i-th day to get a warmer temperature.
If there is no future day for which this is possible, keep answer[i] == 0.
  （白話：每一天問「要再等幾天，才會遇到比今天『更熱』的一天？」一樣熱不算。
    之後都沒有更熱的 → 0。答案是「天數差」= 那一天的 index − 今天的 index。）
Example 1: [73,74,75,71,69,72,76,73] → [1,1,4,2,1,1,0,0]
Example 2: [30,40,50,60] → [1,1,1,0]
Example 3: [30,60,90] → [1,1,0]
Constraints: 1 <= temperatures.length <= 10^5; 30 <= temperatures[i] <= 100

Source: reference solutions written by Claude (not a practice attempt yet)

Approach 1 — Brute force (scan forward from each day)
  For each day i, walk j = i+1, i+2, ... until temperatures[j] > temperatures[i]; answer[i] = j - i.
  If the walk reaches the end, answer[i] stays 0.
  Complexity: O(n^2) time (e.g. a strictly decreasing list scans to the end every time); O(1) extra space
  Note: n = 10^5 → up to about 5 * 10^9 steps → Time Limit Exceeded.

Approach 2 — Optimal (monotonic stack of indices)
  Keep a stack of indices of days that are still waiting for a warmer day.
  Their temperatures are decreasing from bottom to top: if a later day were warmer than an earlier one,
  it would already have answered and popped the earlier one.
  For each new day i with temperature t: while the day on top is colder than t, pop it (j) and set
  answer[j] = i - j. Then push i. Indices left on the stack never found a warmer day → answer stays 0.
  （白話：stack = 一份「還在等更熱那天」的等待名單。每天來的時候先做兩件事：
    ① 從名單最上面（最近、也最冷的）開始看，比今天冷的 → 今天就是他在等的那天，記下 i - j，把他移出名單；
       遇到不比今天冷的就停，因為名單由底到頂越來越冷，下面的只會更熱，今天幫不到他們。
    ② 今天自己加到名單最上面，開始等。
    例 [75,71,69,72,76]：day 3（72）來時名單是 75/71/69 → 69、71 結案（等 1、2 天），75 停；
    day 4（76）→ 72、75 結案（等 1、4 天）；76 留在名單 → 0。答案 [4,2,1,1,0]。）
  Complexity: O(n) time (each index is pushed once and popped at most once); O(n) space for the stack

No try · 2026-12-02 · Roma asked for the answer before attempting (Hint S)

Next: try 1 — 2026-12-04, redo from blank
"""
from typing import List


# ---------- Approach 1: Brute force (scan forward from each day) ----------
class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        answer = [0] * n                                    # 先全部設 0（找不到更熱的就是 0）
        for i in range(n):                                  # 每一天 i
            for j in range(i + 1, n):                       # 從隔天開始往後找
                if temperatures[j] > temperatures[i]:       # 第一個「更熱」的（一樣熱不算）
                    answer[i] = j - i                       # 等了 j - i 天
                    break                                   # 找到第一個就停
        return answer


# ---------- Approach 2: Optimal (monotonic stack of indices) ----------
class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        answer = [0] * len(temperatures)                    # 先全部設 0：最後還留在 stack 裡的就是 0
        stack = []                                          # 存「還在等更熱那天」的 index；溫度由底到頂遞減
        for i, t in enumerate(temperatures):                # i = 今天的 index，t = 今天的溫度
            while stack and temperatures[stack[-1]] < t:    # 頂端那天比今天冷 → 今天就是它在等的那天
                j = stack.pop()                             # 拿出那天的 index
                answer[j] = i - j                           # 它等了 i - j 天
            stack.append(i)                                 # 今天也開始等更熱的一天
        return answer


# ---------- Interview walkthrough（照面試流程，全英文） ----------
# 流程：1 Clarify → 2 Approach → 3 Code (say it out loud) → 4 Test → 5 Complexity → 6 Follow-up
# 只用最佳解（Approach 2）。

# ── 1. Clarify ──
# Restate: "For each day, I return how many days I have to wait until a strictly warmer day.
#  If no warmer day comes later, the answer for that day is zero."
# Ask:
#   "Does an equal temperature count as warmer?"   → No, it must be strictly warmer.
#   "Can the input be empty?"                      → No, at least one day.
#   "How big can the input be?"                    → Up to 10^5 days, temperatures 30 to 100,
#                                                     so O of n squared is too slow.

# ── 2. Approach ──
# "Brute force: for each day, scan forward until I find a warmer day. That's O of n squared —
#  for a decreasing list every scan goes to the end — about 5 billion steps for 10^5 days."
# "Better: the wasted work is rescanning days that are still waiting. So I keep a stack of the
#  indices of days that haven't found a warmer day yet. Their temperatures go down from bottom to top,
#  because a warmer later day would already have answered the earlier ones.
#  When a new day comes, while it's warmer than the day on top, that day's wait is today's index minus
#  its index, and I pop it. Then I push today. Each index is pushed and popped at most once,
#  so it's O of n. Does that sound good?"

# ── 3. Code — say it out loud（literal = 照字面唸 / natural = 面試時講） ──
# answer = [0] * len(temperatures)
#     literal: "answer equals a list of zero, times len of temperatures"
#     natural: "Start every answer at zero — days that never find a warmer day keep zero."
# stack = []
#     literal: "stack equals an empty list"
#     natural: "The stack holds indices of days still waiting for a warmer day."
# for i, t in enumerate(temperatures):
#     literal: "for i comma t in enumerate temperatures"
#     natural: "Go through each day with its index i and temperature t."
# while stack and temperatures[stack[-1]] < t:
#     literal: "while stack, and temperatures at stack at minus one, is less than t"
#     natural: "While there's a waiting day and the day on top is colder than today —"
# j = stack.pop()
#     literal: "j equals stack dot pop"
#     natural: "today is the warmer day it was waiting for, so pop its index,"
# answer[j] = i - j
#     literal: "answer at j equals i minus j"
#     natural: "and its wait is the distance between the two days."
# stack.append(i)
#     literal: "stack dot append i"
#     natural: "Then today starts waiting too."
# return answer
#     literal: "return answer"
#     natural: "Anything still on the stack never found a warmer day, so it stays zero."

# ── 4. Test ──
# Example 1: [73,74,75,71,69,72,76,73]
# i | t  | pops (answer[j] = i - j)        | stack (indices) → temps
# 0 | 73 | –                               | [0] → [73]
# 1 | 74 | 0 (73 < 74): ans[0] = 1        | [1] → [74]
# 2 | 75 | 1 (74 < 75): ans[1] = 1        | [2] → [75]
# 3 | 71 | –  (75 is not < 71)            | [2,3] → [75,71]
# 4 | 69 | –                               | [2,3,4] → [75,71,69]
# 5 | 72 | 4: ans[4] = 1, 3: ans[3] = 2   | [2,5] → [75,72]
# 6 | 76 | 5: ans[5] = 1, 2: ans[2] = 4   | [6] → [76]
# 7 | 73 | –                               | [6,7] → [76,73]
# end: 6 and 7 stay 0 → [1,1,4,2,1,1,0,0]  ✓
# Edge — one day [30] → [0]  ✓
# Edge — equal temps [50,50,50]: 50 < 50 is false, nothing pops → [0,0,0]  ✓
# Edge — strictly decreasing [90,80,70]: nothing pops, stack ends with all 3 → [0,0,0]  ✓

# ── 5. Complexity ──
# "O of n time: the while loop looks nested, but each index is pushed once and popped at most once,
#  so there are at most n pops in total. O of n space for the stack in the worst case,
#  a strictly decreasing list; the answer array is the output."

# ── 6. Follow-up ──
# Q: "There's a while loop inside the for loop — why isn't it O of n squared?"
#    "Every pop removes an index for good, and there are only n indices, so all the while loops
#     together do at most n pops. Amortized, each day costs O of one."
# Q: "Why store indices instead of temperatures?"
#    "I need the index to compute the distance and to write answer at j. The temperature I can always
#     read back as temperatures at that index."
# Q: "Can you do it with O of one extra space?"
#    "Go from right to left and track the hottest temperature seen so far. If today is at least that hot,
#     the answer is zero. Otherwise start at j = i + 1 and, while temperatures at j isn't warmer, jump
#     j forward by answer at j — the days in between can't be warmer. That's O of n with no stack."
# Q: "What if equal temperatures counted as warmer?"
#    "Change the comparison from less-than to less-than-or-equal, so equal days also pop."
# Q: "Where else does this pattern show up?"
#    "Any 'next greater element' question: Next Greater Element I and II — for the circular one, loop
#     twice using i mod n — Online Stock Span, and Largest Rectangle in Histogram with an increasing stack."
