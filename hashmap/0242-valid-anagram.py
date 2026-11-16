"""
#242 Valid Anagram · Easy · Hashmap · Technique: counting
Problem: https://leetcode.com/problems/valid-anagram/
Editorial: https://leetcode.com/problems/valid-anagram/editorial/

Source: Approach 1 & 2 are reference solutions written by Claude

Approach 1 — Brute force (sort)
  Anagrams contain exactly the same letters, so after sorting they become the
  same string.
  Complexity: O(n log n) time, O(n) space (sorted() builds new lists)

Approach 2 — Better solution (count with a hashmap)
  Count each character in s (+1), then in t (-1). Anagram iff every count
  ends at 0. Check lengths first: different lengths can never match.
  Complexity: O(n) time, O(k) space, k = number of distinct characters
              (at most 26 for lowercase English -> O(1))

Follow-up (Unicode): Approach 2 already works — a dict accepts any character
  as a key. A fixed array of 26 slots (count[ord(ch) - ord('a')]) would NOT.

Try 1 · 2026-11-16 · Roma · Not accepted — idea right (two dicts + compare),
  3 bugs: false/true 大小寫、+= 1 遇到新 key 會 KeyError、第二個迴圈用錯變數
  (see "Try 1" at the bottom; mistakes marked with # ❌)

Next: try 2 — 2026-11-18, redo from blank
"""


# ---------- Approach 1: Brute force (sort) ----------
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        return sorted(s) == sorted(t)


# ---------- Approach 2: Better solution (count with a hashmap) ----------
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        count = {}
        for ch in s:
            count[ch] = count.get(ch, 0) + 1  # get(ch, 0)：ch 已在 dict 就拿它的次數，不在就當 0；再 +1 存回去。直接寫 count[ch] += 1 第一次遇到 ch 會 KeyError
        for ch in t:
            count[ch] = count.get(ch, 0) - 1
            if count[ch] < 0:  # t has more of ch than s
                return False
        return True


# ---------- Try 1 · 2026-11-16 · Roma 從空白寫（原樣保留，# ❌ 是要改的地方） ----------
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
      hashmap1= {}
      hashmap2 = {}
      if len(s)!= len(t):
        return false                                # ❌ Python 是 False（大寫 F）；false 會 NameError
      else:
        for i in range(len(s)):                     # 走 index：i = 0,1,2…，再用 s[i] 拿字元。可以用，但下面的 for ch in s 更簡潔
            hashmap1[s[i]] += 1                     # ❌ 第一次遇到這個字元時 key 不存在 → KeyError；改成 hashmap1[s[i]] = hashmap1.get(s[i], 0) + 1
        for ch in t:                                # 直接走字元：ch 依序是 t 的每個字元，不需要 index
            hashmap2 [s[i]] += 1                    # ❌ 用錯變數：這圈的字元是 ch，s[i] 是上個迴圈留下的最後一個字元 → 改成 hashmap2[ch]；同樣要用 .get(ch, 0) + 1
        if  hashmap1!= hashmap2:                    # ✅ 兩個 dict 可以直接用 == / != 比較：key 和 value 全部一樣才相等
           return false                             # ❌ False
      return true                                   # ❌ True

# 改好的版本（同樣的思路）：
#     if len(s) != len(t):
#         return False
#     count1, count2 = {}, {}
#     for ch in s:
#         count1[ch] = count1.get(ch, 0) + 1
#     for ch in t:
#         count2[ch] = count2.get(ch, 0) + 1
#     return count1 == count2
#
# 更短：from collections import Counter → return Counter(s) == Counter(t)

# ---------- Say it out loud（面試時邊寫邊講的英文） ----------
# 只唸正確版本（Approach 2）。格式：code → literal（照字面唸） / natural（面試時自然的講法）
#
# if len(s) != len(t):
#     literal: "if length of s is not equal to length of t"
#     natural: "First, if the two strings have different lengths, they can't be anagrams."
#
# return False
#     literal: "return false"
#
# count = {}
#     literal: "count equals an empty dict"
#     natural: "I'll use one hash map to count each character."
#
# for ch in s:
#     literal: "for ch in s"  /  "for each character ch in s"
#     natural: "I loop through every character in s."
#
# count[ch]
#     literal: "count at key ch"  /  "count of ch"
#     natural: "the count of ch"
#
# count.get(ch, 0)
#     literal: "count dot get ch, default zero"
#     natural: "the current count of ch, or zero if we haven't seen it yet"
#
# count[ch] = count.get(ch, 0) + 1
#     literal: "count at ch equals count dot get ch comma zero, plus one"
#     natural: "Increment the count of ch, starting from zero if it's new."
#
# for ch in t:
#     natural: "Then I go through t."
#
# count[ch] = count.get(ch, 0) - 1
#     literal: "count at ch equals count dot get ch comma zero, minus one"
#     natural: "Decrement the count of ch, because t uses one of them."
#
# if count[ch] < 0:
#     literal: "if count of ch is less than zero"
#     natural: "If a count goes below zero, t has more of that character than s."
#
# return True
#     natural: "If I finish without going negative, the lengths are equal and every count
#               balances out, so it's an anagram."
#
# Complexity
#     natural: "This is O of n time, because I visit each character once,
#               and O of one extra space, since there are at most 26 lowercase letters."
