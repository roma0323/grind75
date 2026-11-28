"""
#238 Product of Array Except Self · Medium · Array · Technique: prefix / suffix product
Problem: https://leetcode.com/problems/product-of-array-except-self/
Editorial: https://leetcode.com/problems/product-of-array-except-self/editorial/

Source: reference solutions written by Claude (not a practice attempt yet)

Approach 1 — Brute force
  For each i, multiply every nums[j] with j != i.
  Complexity: O(n^2) time, O(1) extra space
  Note: n can be 10^5 -> Time Limit Exceeded on LeetCode.

Approach 2 — Better (prefix array + suffix array)
  answer[i] = (product of everything LEFT of i) * (product of everything RIGHT of i).
  Build left[i] in one pass from the left, right[i] in one pass from the right, multiply.
  Complexity: O(n) time, O(n) extra space

Approach 3 — Optimal (prefix into the output, suffix as one variable)
  Same idea, but store the left products directly in answer, then walk from the right
  with a single running variable for the right product.
  Complexity: O(n) time, O(1) extra space (the output array doesn't count)

No try · 2026-11-22 · Roma asked for the answer before attempting (Hint S)
Try 1 · 2026-11-22 · Roma · Division idea (total product / nums[i]) — not allowed by the problem;
  all_product never initialized (NameError); `for i in nums` uses values as indexes;
  a zero → ZeroDivisionError（see "Try 1" below）

Try 2 · 2026-11-28 · Roma · 11/22 複習，在別處寫完（沒貼 code），自評 AC · Hint N

Next: try 3 — 2026-12-02
"""
from typing import List


# ---------- Approach 1: Brute force ----------
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        answer = []
        for i in range(n):
            product = 1
            for j in range(n):
                if j != i:                       # 跳過自己
                    product *= nums[j]
            answer.append(product)
        return answer


# ---------- Approach 2: Prefix array + suffix array ----------
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        left = [1] * n                           # left[i] = nums[0] * ... * nums[i-1]（i 左邊全部乘起來）
        right = [1] * n                          # right[i] = nums[i+1] * ... * nums[n-1]（i 右邊全部乘起來）
        for i in range(1, n):
            left[i] = left[i - 1] * nums[i - 1]  # 左邊乘積 = 再左一格的左邊乘積 × 左邊那一個數
        for i in range(n - 2, -1, -1):           # 從倒數第 2 個走回 index 0；range(start, stop, step)：從 n-2 開始、停在 -1 之前（不含 -1 → 最後一個是 0）、每次 -1（倒著走）
            right[i] = right[i + 1] * nums[i + 1]
        return [left[i] * right[i] for i in range(n)]


# ---------- Approach 3: Optimal (O(1) extra space) ----------
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        answer = [1] * n                         # 先拿來存「左邊乘積」；index 0 左邊沒東西 → 1
        for i in range(1, n):
            answer[i] = answer[i - 1] * nums[i - 1]  # 左邊乘積：前一格的左邊乘積 × 前一個數
        right = 1                                # 目前這格「右邊全部」的乘積；最後一格右邊沒東西 → 1
        for i in range(n - 1, -1, -1):           # 從最後一格走回 index 0；range(n-1, -1, -1)：start=n-1、stop=-1（不含，所以走到 0 為止）、step=-1（每次往左一格）
            answer[i] *= right                   # 左邊乘積 × 右邊乘積 = 除了自己以外的乘積
            right *= nums[i]                     # 把自己乘進 right，給左邊那一格用
        return answer


# ---------- Try 1 · 2026-11-22 · Roma 看過答案後自己寫（原樣保留，# ❌ 是要改的地方） ----------
# 存成字串：雖然語法 parse 得過，但不想蓋掉上面的 Solution
TRY_1 = r"""
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
       for i in nums:                           # ❌ 縮排 7 格（Python 接受，但請固定用 4 的倍數：8 格）
           all_product = i * all_product        # ❌ all_product 沒有先設 = 1 → NameError；✅ 「全部乘起來」的想法對
       answer = [all_product] *len(nums)        # ✅ 先每格都放總乘積，再各自除掉自己
       for i in nums:                           # ❌ i 是「值」不是 index → 要 for i in range(len(nums))
            answer[i] = answer[i] // i          # ❌ 題目規定不能用除法；遇到 0 → ZeroDivisionError；應該除 nums[i]
       return answer
"""


# ---------- Interview walkthrough（照面試流程，全英文） ----------
# 流程：1 Clarify → 2 Approach → 3 Code (say it out loud) → 4 Test → 5 Complexity → 6 Follow-up
# 只用最佳解（Approach 3）。

# ── 1. Clarify ──
# Restate: "For each index, I return the product of all the other numbers, without using division."
# Ask:
#   "Can I use division?"                  → No.
#   "Can there be zeros?"                  → Yes. (That's one reason division is tricky anyway.)
#   "Can there be negatives?"              → Yes, -30 to 30.
#   "Will the products overflow?"          → No, guaranteed to fit in 32 bits.
#   "Minimum length?"                      → At least 2.

# ── 2. Approach ──
# "Brute force: for each index, multiply all the others. O of n squared."
# "Better: the answer at i is the product of everything to its left times everything to its right.
#  I can build a left-products array in one pass and a right-products array in one pass,
#  then multiply them. O of n time, O of n space."
# "Best: I store the left products directly in the answer array, then walk back from the right
#  with one variable holding the right product, and multiply it in. O of n time and O of one
#  extra space, since the output doesn't count. Does that sound good?"

# ── 3. Code — say it out loud（literal = 照字面唸 / natural = 面試時講） ──
# n = len(nums)
#     literal: "n equals length of nums"
#     natural: "Let n be the length."
# answer = [1] * n
#     literal: "answer equals a list of one, times n"
#     natural: "I make the answer array filled with ones. First it will hold the left products."
# for i in range(1, n):
#     literal: "for i in range one to n"
#     natural: "Going left to right, starting at index one, because index zero has nothing on its left."
#     answer[i] = answer[i - 1] * nums[i - 1]
#     literal: "answer at i equals answer at i minus one, times nums at i minus one"
#     natural: "The product left of i is the product left of i minus one, times the number just before i."
# right = 1
#     literal: "right equals one"
#     natural: "Now right holds the product of everything to the right. The last index has nothing there, so one."
# for i in range(n - 1, -1, -1):
#     literal: "for i in range n minus one down to zero"
#     natural: "Going right to left."
#     answer[i] *= right
#     literal: "answer at i times equals right"
#     natural: "Multiply the left product by the right product — that's everything except nums at i."
#     right *= nums[i]
#     literal: "right times equals nums at i"
#     natural: "Then include nums at i in right, for the next index on the left."
# return answer
#     natural: "Return the answer."

# ── 4. Test ──
# Example 1: nums = [1, 2, 3, 4]
#   Left pass (answer = left products):
#     start   answer = [1, 1, 1, 1]
#     i=1: answer[1] = answer[0]*nums[0] = 1*1 = 1   → [1, 1, 1, 1]
#     i=2: answer[2] = answer[1]*nums[1] = 1*2 = 2   → [1, 1, 2, 1]
#     i=3: answer[3] = answer[2]*nums[2] = 2*3 = 6   → [1, 1, 2, 6]
#   Right pass (right starts at 1):
#     i=3: answer[3] = 6*1  = 6,  right = 1*4  = 4
#     i=2: answer[2] = 2*4  = 8,  right = 4*3  = 12
#     i=1: answer[1] = 1*12 = 12, right = 12*2 = 24
#     i=0: answer[0] = 1*24 = 24, right = 24*1 = 24
#   return [24, 12, 8, 6]  ✓
# Example 2: [-1, 1, 0, -3, 3] → [0, 0, 9, 0, 0]  ✓ (only index 2 skips the zero)
# Edge case — two elements: [a, b] → [b, a]  ✓

# ── 5. Complexity ──
# "Time is O of n — two passes. Extra space is O of one, just the variable right;
#  the output array doesn't count."

# ── 6. Follow-up ──
# Q: "Why not just divide the total product by nums[i]?"
#    "It's not allowed, and it breaks with zeros: dividing by zero, or one zero makes every total zero."
# Q: "If division were allowed, how would you handle zeros?"
#    "Count zeros. Two or more → all zeros. Exactly one → only that index gets the product of the
#     non-zero numbers. None → total divided by nums[i]."
# Q: "Why start answer and right at 1?"
#    "One is the identity for multiplication — an empty product is one."
