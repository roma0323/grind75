"""
#1 Two Sum · Easy · Hashmap · Technique: complement lookup
Problem: https://leetcode.com/problems/two-sum/
Editorial: https://leetcode.com/problems/two-sum/editorial/

Approach 1 — Brute force
  Try 1 · 2026-11-09 · Accepted (after 1 runtime error)
  Check every pair (i, j) with j > i
  Complexity: O(n^2) time, O(1) space

Approach 2 — Better solution
  Try 2 · 2026-11-10 · Accepted
  One pass with a hashmap {value: index}; for each nums[i], check whether
  target - nums[i] was already seen
  Complexity: O(n) time, O(n) space

  Try 3 · 2026-11-16 · Not accepted — idea right, Python syntax + 2 logic bugs
  (see "Try 3" at the bottom; mistakes marked with # ❌)

Next: try 4 — 2026-11-18, redo from blank, no hints
"""


# ---------- Approach 1: Brute force ----------
class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        for i in range(len(nums)) :
            for j in range(i + 1, len(nums)):#从当前元素的下一个位置开始
                if (nums[i]+ nums[j]== target):
                    return[i,j] #return insted of print
                    
        return[]#return in outer layer


# ---------- Approach 2: Better solution ----------
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}  # 不是宣告，是先建立一個空 dict：迴圈裡要 in 查詢和存值，物件必須先存在；放在迴圈外才能跨回合記住
        for i in range(len(nums)):
            complement = target - nums[i]  # 賦值時就直接產生變數；每回合重新算，不需要事先建立
            if complement in hashmap:
                return [i, hashmap[complement]]
            hashmap[nums[i]] = i
        # Return an empty list if no solution is found
        return []


# ---------- Try 3 · 2026-11-16 · Roma 從空白寫（原樣保留，# ❌ 是要改的地方） ----------
# 這段不是合法的 Python，放在字串裡讓檔案還能執行。
TRY_3 = r"""
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
      int complement                                # ❌ Python 不用宣告型別，直接 complement = ... 就好；這行要刪
      hash                                          # ❌ 要建立空 dict：seen = {}；另外 hash 是內建函式名稱，別拿來當變數
      for i in range(len(nums)):
          complement = targe - nums[i]              # ❌ typo：targe → target
          if hash contain complement:               # ❌ Python 寫法是 if complement in seen:
             return (complement[] , nums[i])        # ❌ 題目要回傳 index 不是值 → return [seen[complement], i]
          hash+= complement                         # ❌ 要存「現在這個數 → 它的 index」：seen[nums[i]] = i（存 complement 的話，下一行查的東西就對不上）
"""
# ✅ 思路是對的：one pass，邊走邊查 complement 有沒有看過。
# 改好的版本：
#     seen = {}
#     for i in range(len(nums)):
#         complement = target - nums[i]
#         if complement in seen:
#             return [seen[complement], i]
#         seen[nums[i]] = i

# ---------- Say it out loud（面試時邊寫邊講的英文） ----------
# 只唸正確版本（Approach 2）。格式：code → literal（照字面唸） / natural（面試時自然的講法）
#
# hashmap = {}
#     literal: "hashmap equals an empty dict"
#     natural: "I'll keep a hash map from each number I've seen to its index."
#
# for i in range(len(nums)):
#     literal: "for i in range of length of nums"
#     natural: "I go through the array once, by index."
#
# complement = target - nums[i]
#     literal: "complement equals target minus nums of i"  (nums[i] = "nums at index i" / "nums of i")
#     natural: "The number I need to pair with the current one is target minus nums of i."
#
# if complement in hashmap:
#     literal: "if complement in hashmap"
#     natural: "If I've already seen the complement, I found the pair."
#
# return [i, hashmap[complement]]
#     literal: "return a list of i and hashmap of complement"  (hashmap[x] = "hashmap at key x")
#     natural: "Return the current index and the index where the complement appeared."
#
# hashmap[nums[i]] = i
#     literal: "hashmap at nums of i equals i"
#     natural: "Otherwise, store the current number with its index, so later numbers can find it."
#
# return []
#     natural: "The problem guarantees an answer, so this line is never reached."
#
# Complexity
#     natural: "One pass, so O of n time; the hash map can hold up to n numbers, so O of n space.
#               Compared to brute force, I trade space for time: O of n squared down to O of n."
