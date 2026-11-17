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

# ---------- Interview walkthrough（照面試流程，全英文） ----------
# 流程：1 Clarify → 2 Approach → 3 Code (say it out loud) → 4 Test → 5 Complexity → 6 Follow-up
# 只用正確版本（Approach 2）。

# ── 1. Clarify（先用自己的話重述題目，再問問題；面試官只回答你問到的） ──
# Restate: "So I need to find two numbers that add up to target, and return their
#           indices, not the values. In the example, 2 plus 7 is 9, at index 0 and 1. Right?"
# Ask:
#   "Is the array sorted?"                                   → No.
#   "Can I use the same element twice?"                      → No, two different indices.
#   "Can the same value appear twice, like [3, 3]?"          → Yes → answer [0, 1].
#   "Is there always exactly one answer?"                    → Yes.
#   "Does the order of the two indices matter?"              → No.
#   "Can numbers be negative? How long can the array be?"    → Yes; up to 10^4.
#   "What should I return if there's no pair?"               → (guaranteed, but ask anyway)
# 注意："same element twice" 和 "same value twice" 是兩個不同的問題，bug 常常就出在這。

# ── 2. Approach（每個做法一兩句：idea + complexity + drawback，最後自己下結論並確認） ──
# "The simplest way is to check every pair with two nested loops.
#  That's O of n squared time and O of one space. With ten thousand elements that's
#  about fifty million pairs, so let me look for something better."
# "I could sort and use two pointers, O of n log n, but sorting loses the original
#  indices, so I'd have to sort value-index pairs. It works, but it's more code."
# "Better: for each number x, the number I need is target minus x. If I keep a hash map
#  from value to index of the numbers I've seen, I can check that in O of one.
#  One pass, O of n time, O of n space. I think that's the best trade-off. Does that sound good?"

# ── 3. Code — say it out loud（一行對一行；literal = 照字面唸 / natural = 面試時講） ──
# hashmap = {}
#     literal: "hashmap equals an empty dict"
#     natural: "I'll keep a hash map from each number I've seen to its index."
# for i in range(len(nums)):
#     literal: "for i in range of length of nums"
#     natural: "I go through the array once, by index."
# complement = target - nums[i]
#     literal: "complement equals target minus nums of i"  (nums[i] = "nums at index i")
#     natural: "The number I need to pair with the current one is target minus nums of i."
# if complement in hashmap:
#     literal: "if complement in hashmap"
#     natural: "If I've already seen the complement, I found the pair,"
# return [i, hashmap[complement]]
#     literal: "return a list of i and hashmap of complement"  (hashmap[x] = "hashmap at key x")
#     natural: "so I return the current index and the index where the complement appeared."
# hashmap[nums[i]] = i
#     literal: "hashmap at nums of i equals i"
#     natural: "Otherwise, I store the current number with its index. I look up first and
#               insert after, so an element can never match itself."
# return []
#     natural: "The problem guarantees an answer, so we never get here, but I'd rather
#               return something explicit than fall off the end."

# ── 4. Test（唸出每一步的變數和 hashmap 內容；先跑題目的例子，再自己提 edge case） ──
# Example: nums = [2, 7, 11, 15], target = 9
#   i=0, x=2, complement=7, hashmap={}      → not found, store {2: 0}
#   i=1, x=7, complement=2, hashmap={2: 0}  → found → return [1, 0]  ✓
# Edge case — self match: nums = [3, 2, 4], target = 6
#   i=0, x=3, complement=3, hashmap={}      → not found（先查再存，所以不會配到自己）, store {3: 0}
#   i=1, x=2, complement=4                  → not found, store {3: 0, 2: 1}
#   i=2, x=4, complement=2                  → found at 1 → return [2, 1]  ✓
# Edge case — duplicates: nums = [3, 3], target = 6 → i=1 finds 3 at 0 → [1, 0]  ✓
# Edge case — negatives: nums = [-1, -2, -3, -4, -5], target = -8 → [4, 2]  ✓
# "I'd say these cases out loud before the interviewer asks — that's what moves Testing from a 3 to a 4."

# ── 5. Complexity ──
# "Time is O of n: one pass, and each hash map lookup is O of one on average.
#  Space is O of n for the hash map. Compared to brute force, I trade space for time."

# ── 6. Follow-up（每個回答一分鐘內：做法 + 複雜度） ──
# Q: "What if the array is sorted and you can't use extra memory?"
#    "Two pointers, one at each end. If the sum is too small, move left right;
#     if it's too big, move right left. O of n time, O of one space."
# Q: "What if there's no guarantee a pair exists?"
#    "My code returns an empty list. I'd confirm what the caller expects:
#     an empty list, None, or an exception."
# Q: "What if you need all pairs?"
#    "Store a list of indices per value instead of one index, and collect every match
#     instead of returning early."
