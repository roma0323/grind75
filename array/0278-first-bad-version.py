"""
#278 First Bad Version · Easy · Array · Technique: binary search (find the first true / lower bound)
Problem: https://leetcode.com/problems/first-bad-version/
Editorial: https://leetcode.com/problems/first-bad-version/editorial/

You have n versions [1, 2, ..., n]. Once a version is bad, every version after it is also bad.
Given an API isBadVersion(version) -> bool, find the first bad version.
You should minimize the number of calls to the API.
Examples: n = 5, bad = 4 → 4 (isBadVersion(3) false, (5) true, (4) true) · n = 1, bad = 1 → 1
Constraints: 1 <= bad <= n <= 2^31 - 1

Source: reference solutions written by Claude (not a practice attempt yet)

Approach 1 — Brute force (linear scan)
  Ask isBadVersion(1), (2), ... in order; the first true is the answer.
  Complexity: O(n) time (up to n API calls), O(1) space
  Note: n can be 2^31 - 1, about 2 billion calls → Time Limit Exceeded.

Approach 2 — Optimal (binary search for the first true)
  The versions look like [good, good, ..., good, bad, bad, ..., bad]: sorted by
  "isBad" (False < True). We are not looking for a value, we are looking for the
  boundary — the first True. Keep the range [left, right] that must contain the answer:
    - mid is bad  → the first bad is mid or to its left  → right = mid (keep mid!)
    - mid is good → the first bad is to the right of mid → left = mid + 1
  Stop when left == right: one candidate left, and it must be the answer.
  Complexity: O(log n) time (about 31 API calls for n = 2^31), O(1) space

No try · 2026-11-30 · Roma asked for the answer before attempting (Hint S)

Next: try 1 — 2026-12-02, redo from blank
"""


# isBadVersion is already defined on LeetCode. This stub is only for running the file locally:
BAD = 4                                 # 本地測試用：假設第 4 版開始壞


def isBadVersion(version: int) -> bool:
    return version >= BAD


# ---------- Approach 1: Brute force (linear scan) ----------
class Solution:
    def firstBadVersion(self, n: int) -> int:
        for version in range(1, n + 1):     # 從第 1 版一路往後問（版本從 1 開始，到 n 為止）
            if isBadVersion(version):       # 第一個壞的就是答案
                return version
        return n                            # 題目保證 bad <= n，實際上走不到這行


# ---------- Approach 2: Optimal (binary search for the first true) ----------
class Solution:
    def firstBadVersion(self, n: int) -> int:
        left, right = 1, n                  # 答案一定在 [left, right] 裡；版本從 1 開始，不是 0
        while left < right:                 # 還有 2 個以上候選人才要問；剩 1 個時它就是答案
            mid = (left + right) // 2       # 中間的版本（// 無條件捨去，所以 mid 一定 < right）
            if isBadVersion(mid):           # mid 壞了 → 第一個壞的是 mid 本身或在 mid 左邊
                right = mid                 # mid 可能就是答案，不能丟掉（不是 mid - 1）
            else:                           # mid 是好的 → 第一個壞的一定在 mid 右邊
                left = mid + 1              # mid 確定不是答案，連同左邊一起丟掉
        return left                         # left == right，只剩一個候選人 → 第一個壞的版本


# ---------- Interview walkthrough（照面試流程，全英文） ----------
# 流程：1 Clarify → 2 Approach → 3 Code (say it out loud) → 4 Test → 5 Complexity → 6 Follow-up
# 只用正確版本（Approach 2）。

# ── 1. Clarify ──
# Restate: "Versions go from 1 to n. Once a version is bad, every later one is bad too.
#           I need to find the first bad version while calling isBadVersion as few times as possible."
# Ask:
#   "Is there always at least one bad version?"          → Yes, 1 <= bad <= n.
#   "Versions start at 1, not 0?"                        → Yes, 1 to n.
#   "How big can n be?"                                  → Up to 2^31 - 1, so a linear scan is too slow.
#   "Is the API call the expensive part I should minimize?" → Yes.

# ── 2. Approach ──
# "The brute force asks every version from 1 upward and returns the first bad one.
#  That's O of n calls, and n can be about two billion, so it's too slow."
# "But the answers form a sorted pattern: all good, then all bad. So I can binary search
#  for the boundary. I keep a range from left to right that always contains the answer.
#  If mid is bad, the first bad version is mid or earlier, so right becomes mid — I keep mid
#  because it might be the answer. If mid is good, the answer is after mid, so left becomes
#  mid plus one. When left equals right, that's the answer.
#  O of log n calls and O of one space. Does that sound good?"

# ── 3. Code — say it out loud（literal = 照字面唸 / natural = 面試時講） ──
# left, right = 1, n
#     literal: "left comma right equals one comma n"
#     natural: "The answer is somewhere between version one and version n."
# while left < right:
#     literal: "while left is less than right"
#     natural: "While there's more than one candidate —"
#     mid = (left + right) // 2
#         literal: "mid equals left plus right, floor-divided by two"
#         natural: "pick the middle version."
#     if isBadVersion(mid): right = mid
#         literal: "if is-bad-version of mid, right equals mid"
#         natural: "Mid is bad, so the first bad one is mid or before it. I keep mid in the range."
#     else: left = mid + 1
#         literal: "else, left equals mid plus one"
#         natural: "Mid is good, so the first bad one must be after mid."
# return left
#     literal: "return left"
#     natural: "Left and right have met on one version, and that's the first bad one."

# ── 4. Test ──
# Example 1: n = 5, bad = 4  →  versions: G G G B B
#   left right | mid isBad | action
#   1    5     | 3   False | left = 4
#   4    5     | 4   True  | right = 4
#   4    4     | left == right → stop, return 4  ✓   (2 API calls)
# Example 2: n = 1, bad = 1 → left == right == 1 → no loop, return 1  ✓
# Edge — first version is bad: n = 5, bad = 1
#   1 5 | mid 3 True → right 3 · 1 3 | mid 2 True → right 2 · 1 2 | mid 1 True → right 1 → return 1  ✓
# Edge — only the last version is bad: n = 5, bad = 5
#   1 5 | mid 3 False → left 4 · 4 5 | mid 4 False → left 5 → return 5  ✓

# ── 5. Complexity ──
# "Each call halves the range, so about log base 2 of n calls: O of log n time,
#  around 31 calls even when n is two billion. Only two integer variables: O of one space."

# ── 6. Follow-up ──
# Q: "Why right = mid and not mid - 1?"
#    "Mid is bad, so it could be the first bad version. Dropping it could skip the answer."
# Q: "Why left < right and not left <= right?"
#    "With right = mid, when left equals right, mid equals left and right never changes —
#     an infinite loop. And when they're equal there's only one candidate, which must be the answer,
#     so I don't need to check it."
# Q: "Can this loop forever?"
#    "No. Floor division makes mid strictly less than right while left < right,
#     so right = mid always shrinks the range, and left = mid + 1 does too."
# Q: "Could (left + right) overflow?"
#    "Not in Python. But n can be 2^31 - 1, so in Java or C++ left + right can overflow an int.
#     There I'd write left + (right - left) / 2. This is the classic bug in this problem."
# Q: "Can you write it with the same template as classic binary search (left <= right)?"
#    "Yes — record the answer whenever mid is bad, then keep searching to the left:"
#        left, right = 1, n
#        while left <= right:
#            mid = (left + right) // 2
#            if isBadVersion(mid):
#                answer = mid          # 先記下來，再往左找有沒有更早的
#                right = mid - 1
#            else:
#                left = mid + 1
#        return answer                 # 其實 left 也會停在答案上
# Q: "What if there might be no bad version at all?"
#    "After the loop, check isBadVersion(left) once; if it's false, return -1."
# Q: "Is there a library for this in Python?"
#    "bisect does this boundary search. With Python 3.10+:
#     bisect.bisect_left(range(1, n + 1), True, key=isBadVersion) + 1 —
#     the index of the first True, plus one because versions start at 1."
