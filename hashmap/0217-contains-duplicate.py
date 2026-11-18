"""
#217 Contains Duplicate · Easy · Hashmap · Technique: seen set
Problem: https://leetcode.com/problems/contains-duplicate/
Editorial: https://leetcode.com/problems/contains-duplicate/editorial/

Source: Approach 1 & 2 are reference solutions written by Claude

Approach 1 — Brute force (sort, then compare neighbors)
  After sorting, equal values sit next to each other. Check nums[i] == nums[i - 1].
  Complexity: O(n log n) time, O(1) extra space if sorting in place (O(n) with sorted())
  (Even more brute: compare every pair → O(n^2) time.)

Approach 2 — Better solution (seen set)
  Walk through nums with a set of values seen so far. If the current value is
  already in the set, it's a duplicate → return True early.
  Complexity: O(n) time, O(n) space

Try 1 · 2026-11-18 · Roma · Logic correct (count with dict, return True at 2), but
  IndentationError: `return False` 縮排 9 格，函式內是 8 格（see "Try 1" below）

Next: try 2 — 2026-11-20, redo from blank
"""


# ---------- Approach 1: Brute force (sort, then compare neighbors) ----------
class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        nums = sorted(nums)
        for i in range(1, len(nums)):
            if nums[i] == nums[i - 1]:
                return True
        return False


# ---------- Approach 2: Better solution (seen set) ----------
class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        seen = set()
        for x in nums:
            if x in seen:
                return True
            seen.add(x)
        return False


# ---------- Try 1 · 2026-11-18 · Roma 從空白寫（原樣保留，# ❌ 是要改的地方） ----------
# 這段縮排不合法，放在字串裡讓檔案還能執行。
TRY_1 = r"""
class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        hashmap = {}                                # 只需要知道「看過沒」，不需要次數 → 用 set() 更直接
        for i in range(len(nums)):                  # 不需要 index 的話，寫 for x in nums: 更簡潔
           hashmap[nums[i]] = hashmap.get(nums[i],0)+1   # ✅ 計數寫對了
           if hashmap[nums[i]] == 2:                # ✅ 第二次出現就馬上 return，不用跑完整個 array
              return True
         return False                               # ❌ 縮排 9 格，函式內是 8 格 → IndentationError；要跟 for 對齊（8 格）
"""
# ✅ 邏輯正確，修好縮排後跑過：[1,2,3,1]→True、[1,2,3,4]→False、[5]→False、[-1,-1]→True。
# ❌ 這是連續第 3 題縮排錯（383、409、217）。for 迴圈裡你常用 3 格，跟外層的 4 / 8 格混在一起就會對不上。
#    → 規定自己：每一層固定 +4 格。寫完由上往下看：每個 return 跟誰對齊？
# Complexity：你說 O(n) time、O(n) space —— ✅ 正確。


# ---------- Interview walkthrough（照面試流程，全英文） ----------
# 流程：1 Clarify → 2 Approach → 3 Code (say it out loud) → 4 Test → 5 Complexity → 6 Follow-up
# 只用正確版本（Approach 2）。

# ── 1. Clarify ──
# Restate: "So I return true if any value appears at least twice, and false if every value
#           is distinct."
# Ask:
#   "Can the array be empty?"                       → No, length is at least 1.
#   "Can numbers be negative?"                      → Yes, -10^9 to 10^9.
#   "How large can the array be?"                   → Up to 10^5.
#   "Can I modify the input, like sort it in place?" → Ask! It decides whether sorting is O(1) space.

# ── 2. Approach ──
# "The brute force way is to compare every pair, O of n squared."
# "I could sort the array, then duplicates are next to each other. That's O of n log n time,
#  and O of one extra space if I'm allowed to sort in place."
# "Better: keep a set of the numbers I've seen. For each number, if it's already in the set,
#  I return true right away. That's O of n time and O of n space. Does that sound good?"

# ── 3. Code — say it out loud（literal = 照字面唸 / natural = 面試時講） ──
# seen = set()
#     literal: "seen equals an empty set"
#     natural: "I'll keep a set of the numbers I've seen so far."
# for x in nums:
#     literal: "for x in nums"
#     natural: "I go through each number."
#     if x in seen:
#     literal: "if x is in seen"
#     natural: "I add a check: if I've already seen x,"
#         return True
#         natural: "it's a duplicate, so I return true early."
#     seen.add(x)
#     literal: "seen dot add x"
#     natural: "Otherwise I add x to the set."
# return False
#     natural: "If I finish the loop, every number was distinct, so I return false."

# ── 4. Test ──
# Example 1: nums = [1, 2, 3, 1]
#   x=1: seen={} → add → {1};  x=2 → {1,2};  x=3 → {1,2,3};  x=1: 1 in seen → True  ✓
# Example 2: nums = [1, 2, 3, 4] → never found → False  ✓
# Edge case — single element: [5] → False  ✓
# Edge case — negatives / duplicates at the start: [-1, -1] → True at the second element  ✓

# ── 5. Complexity ──
# "Time is O of n, because I visit each number once and each set lookup is O of one on average.
#  Space is O of n, because in the worst case, when there are no duplicates, I store every number."

# ── 6. Follow-up ──
# Q: "Can you do it with O of one extra space?"
#    "Sort in place and compare neighbors: O of n log n time, O of one extra space.
#     It's a trade-off: less memory, more time, and it modifies the input."
# Q: "One-liner in Python?"
#    "return len(set(nums)) != len(nums) — same O of n, but it can't return early."
# Q: "What if duplicates only count within distance k?" (Contains Duplicate II)
#    "Keep a sliding window: a set of the last k numbers, removing the oldest as I move."
