"""
#78 Subsets · Medium · Backtracking · Technique: backtracking (choose → recurse → un-choose), record every node
Problem: https://leetcode.com/problems/subsets/
Editorial: https://leetcode.com/problems/subsets/editorial/

Given an integer array nums of unique elements, return all possible subsets (the power set).
The solution set must not contain duplicate subsets. Return the solution in any order.
  （白話：列出所有「挑幾個出來」的組合，包含一個都不挑 [] 和全部都挑。[1,2] 和 [2,1] 算同一個，只能出現一次。）
Example 1: nums = [1,2,3] → [[],[1],[2],[1,2],[3],[1,3],[2,3],[1,2,3]]
Example 2: nums = [0]     → [[],[0]]
Constraints: 1 <= nums.length <= 10; -10 <= nums[i] <= 10; all numbers are unique

Source: reference solutions written by Claude (not a practice attempt yet)

Note: there is no faster solution than O(n * 2^n) — the ANSWER itself has 2^n subsets, and copying
each one costs up to n. All three approaches have the same complexity. They differ in how they
think, and Approach 3 is the one to learn because the same template solves Combination Sum,
Permutations, Letter Combinations, Word Search.

Approach 1 — Build up (iterative, no recursion)
  Start with [[]]. For each number, copy every subset we already have and add the number to the copy.
    []            → [], [1]                      (add 1 to each)
    [], [1]       → [], [1], [2], [1,2]          (add 2 to each)
    ... doubles every time → 2^n subsets
  Complexity: O(n * 2^n) time, O(n * 2^n) for the output

Approach 2 — Backtracking: "take or skip" each number (decision tree)
  At index i, two choices: take nums[i] into path, or skip it. After deciding all n numbers
  (i == n), path is one subset → record a copy.
                         []
              take 1 /        \\ skip 1
               [1]              []
            /      \\         /     \\
        [1,2]      [1]      [2]      []
        /  \\      /  \\     /  \\     /  \\
   [1,2,3][1,2] [1,3][1] [2,3][2]  [3]  []     ← leaves = 2^3 = 8 subsets
  Complexity: O(n * 2^n) time, O(n) extra space (recursion depth + path)

Approach 3 — Best (standard template): backtracking with a for loop
  backtrack(start): every call is one subset → record path. Then for each i from start onward:
  choose nums[i] → backtrack(i + 1) → un-choose (pop).
  Starting the loop at `start` (not 0) means we only pick numbers to the RIGHT of the last one
  → [1,2] is generated, [2,1] never is → no duplicates.
  Complexity: O(n * 2^n) time, O(n) extra space

No try · 2026-12-21 · Roma asked for the answer before attempting (Hint S)
"""
from typing import List


# ---------- Approach 1: Build up (iterative) ----------
class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = [[]]  # 一開始只有空集合
        for num in nums:
            result += [subset + [num] for subset in result]  # 把目前每個 subset 複製一份、加上 num，接在後面 → 數量翻倍
        return result


# ---------- Approach 2: Backtracking — take or skip ----------
class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = []
        path = []  # 目前挑了哪些數字

        def backtrack(i):  # i = 現在要決定第 i 個數字拿不拿
            if i == len(nums):  # 每個數字都決定完了 → path 就是一個 subset
                result.append(path[:])  # 存「複製品」；path 之後還會被改
                return
            path.append(nums[i])  # 選擇 1：拿
            backtrack(i + 1)
            path.pop()  # 撤銷：把剛剛拿的放回去，回到還沒選的狀態
            backtrack(i + 1)  # 選擇 2：不拿

        backtrack(0)
        return result


# ---------- Approach 3: Best — backtracking template (for loop) ----------
class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:  # nums = 題目給的那排數字（Python list），例如 [1, 2, 3]；互動頁面裡的珍珠、椰果、布丁就是 nums 裡的三個東西
        result = []
        path = []

        def backtrack(start):  # start = 下一個數字只能從 index start 開始挑（只往右挑 → 不會重複）
            result.append(path[:])  # path[:] = 把 path 從頭到尾切一段 = 複製一份新的 list；直接存 path 的話，存的是「同一個 list」，之後 pop 會連 result 裡的一起改掉
            for i in range(start, len(nums)):  # 停損點藏在這裡：start == len(nums) 時 range 是空的 → 迴圈一次都不跑 → 函式直接結束、回到上一層
                path.append(nums[i])  # 選：把 nums[i] 放進 path
                backtrack(i + 1)  # 遞迴：下一個只能從 i 的右邊挑；這行會「整個跑完、return 回來」才往下一行走
                path.pop()  # 撤銷：上一行的 backtrack 已經回來了（下面全部走完）→ 把 nums[i] 拿出來，迴圈再換下一個 i 試

        backtrack(0)
        return result


# ---------- Interview walkthrough（照面試流程，全英文） ----------
# 流程：1 Clarify → 2 Approach → 3 Code (say it out loud) → 4 Test → 5 Complexity → 6 Follow-up
# 只用最佳解（Approach 3, backtracking template）。

# ── 1. Clarify ──
# Restate: "Return every subset of nums, including the empty set and the full set, with no duplicates."
# Ask:
#   "Are the numbers unique?"                  → Yes. (If not, that's Subsets II — sort and skip duplicates.)
#   "Does order inside a subset matter?"       → No, [1,2] and [2,1] are the same subset.
#   "Does the order of subsets in the output matter?" → No, any order.
#   "How big is n?"                            → Up to 10, so 2^10 = 1024 subsets is fine.

# ── 2. Approach ──
# "There are 2 to the n subsets, so any solution is at least O of 2 to the n — I can't beat the
#  output size."
# "A simple way: start with the empty set, and for each number, copy every existing subset and add
#  the number. That doubles the list each time."
# "I'll use backtracking instead, since it generalizes to combinations and permutations. I keep a
#  path. Each call records the current path as a subset, then tries adding each remaining number
#  to the right of the last one, recurses, and removes it again. Only moving right avoids
#  duplicates like [2,1]. Does that sound good?"

# ── 3. Code — say it out loud（literal = 照字面唸 / natural = 面試時講） ──
# result = []; path = []
#     literal: "result equals empty list, path equals empty list"
#     natural: "result collects all subsets; path is the subset I'm currently building."
# def backtrack(start):
#     literal: "define backtrack of start"
#     natural: "start is the first index I'm allowed to pick from."
# result.append(path[:])
#     literal: "result dot append a copy of path"
#     natural: "Every state of path is a valid subset, so record a copy — not path itself,
#              because path keeps changing."
# for i in range(start, len(nums)):
#     literal: "for i in range start to len of nums"
#     natural: "Try each number to the right of the last one I picked."
# path.append(nums[i])
#     literal: "path dot append nums at i"
#     natural: "Choose it."
# backtrack(i + 1)
#     literal: "backtrack of i plus one"
#     natural: "Explore subsets that include it; the next pick must come after i."
# path.pop()
#     literal: "path dot pop"
#     natural: "Un-choose it, so I can try the next number in its place."
# backtrack(0); return result
#     natural: "Start from index 0 with an empty path, and return everything collected."

# ── 4. Test ──
# nums = [1,2,3]   (indent = recursion depth)
#   backtrack(0) path=[]       record []
#     i=0 add 1 → backtrack(1) path=[1]       record [1]
#       i=1 add 2 → backtrack(2) path=[1,2]     record [1,2]
#         i=2 add 3 → backtrack(3) path=[1,2,3]   record [1,2,3]   (loop empty) → pop → [1,2]
#       pop → [1]
#       i=2 add 3 → backtrack(3) path=[1,3]     record [1,3]       → pop → [1]
#     pop → []
#     i=1 add 2 → backtrack(2) path=[2]       record [2]
#       i=2 add 3 → backtrack(3) path=[2,3]     record [2,3]       → pop → [2]
#     pop → []
#     i=2 add 3 → backtrack(3) path=[3]       record [3]           → pop → []
#   result = [[],[1],[1,2],[1,2,3],[1,3],[2],[2,3],[3]] → 8 subsets ✓
# Edge — nums = [0]: record [], then [0] → [[],[0]] ✓
# Edge — forgetting the copy: result.append(path) → all 8 entries point to the same list,
#        which ends as [] → [[],[],[],...] ✗  (this is why path[:] matters)

# ── 5. Complexity ──
# "There are 2 to the n subsets and copying each one costs up to n, so O of n times 2 to the n
#  time. Extra space is O of n for the recursion depth and the path, not counting the output."

# ── 6. Follow-up ──
# Q: "What if nums has duplicates?" (#90 Subsets II)
#    "Sort first. In the loop, skip nums[i] if i > start and nums[i] == nums[i - 1] — the same value
#     at the same level would build the same subsets."
# Q: "Only subsets of size k?" (#77 Combinations)
#    "Same template, but only record when len(path) == k, and stop going deeper after that."
# Q: "Can you do it without recursion?"
#    "Yes — the build-up approach, or bitmasks: each number from 0 to 2^n - 1 is a subset, bit j
#     says whether nums[j] is in it."
# Q: "Why path[:] and not path?"
#    "path is one list that I keep modifying. Appending it directly stores a reference, so every
#     entry would change together. path[:] stores a snapshot."
