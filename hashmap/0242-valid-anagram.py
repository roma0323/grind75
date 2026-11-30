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

Try 2 · 2026-11-24 · Roma · 複習，口頭順過 · AC · Hint N

Try 3 · 2026-11-30 · Roma · 11/24 複習完成（沒貼 code），自評 AC · Hint N

Next: done
"""


# ---------- Approach 1: Brute force (sort) ----------
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        return sorted(s) == sorted(t)   # sorted() 把字串排成字元 list："anagram" → ['a','a','a','g','m','n','r']；anagram 排完會一模一樣


# ---------- Approach 2: Better solution (count with a hashmap) ----------
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):            # 長度不同一定不是 anagram，直接結束
            return False
        count = {}                      # 一個 dict 就夠：s 的字 +1、t 的字 -1
        for ch in s:
            count[ch] = count.get(ch, 0) + 1  # get(ch, 0)：ch 已在 dict 就拿它的次數，不在就當 0；再 +1 存回去。直接寫 count[ch] += 1 第一次遇到 ch 會 KeyError
        for ch in t:
            count[ch] = count.get(ch, 0) - 1  # t 用掉一個 ch → -1（t 有 s 沒有的字：get 給 0，-1 後變 -1）
            if count[ch] < 0:  # t has more of ch than s
                return False
        return True                     # 長度相同又沒有任何 < 0 → 全部剛好 0（有 > 0 的話一定有別的 < 0）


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

# ---------- Interview walkthrough（照面試流程，全英文） ----------
# 流程：1 Clarify → 2 Approach → 3 Code (say it out loud) → 4 Test → 5 Complexity → 6 Follow-up
# 只用正確版本（Approach 2）。

# ── 1. Clarify（先用自己的話重述題目，再問問題） ──
# Restate: "So t is an anagram of s if it uses exactly the same letters, each the same
#           number of times, just in a different order. I return true or false. Right?"
# Ask:
#   "Is it only lowercase English letters?"                → Yes (constraint).
#   "Is it case sensitive? Do spaces or punctuation count?" → Only lowercase, so no.
#   "Can a string be empty?"                               → Length is at least 1.
#   "How long can the strings be?"                         → Up to 5 × 10^4.
#   "If the lengths differ, it's just false, right?"       → Yes.
# Unicode 留到 follow-up 才會被問；先問「只有小寫英文字母嗎」就能決定可不可以用 26 格的 array。

# ── 2. Approach（idea + complexity + drawback，最後確認） ──
# "The simplest way: sort both strings and compare. Anagrams become the same string
#  after sorting. That's O of n log n time and O of n space for the sorted copies."
# "Better: count the characters. I add one for each character in s and subtract one for
#  each character in t. If every count ends at zero, it's an anagram. That's O of n time,
#  and O of one space, since there are at most 26 letters. Does that sound good?"

# ── 3. Code — say it out loud（一行對一行；literal = 照字面唸 / natural = 面試時講） ──
# if len(s) != len(t):
#     literal: "if length of s is not equal to length of t"
#     natural: "First, if the two strings have different lengths, they can't be anagrams,"
#     return False
#     literal: "return false"
#     natural: "so I return false right away."
# count = {}
#     literal: "count equals an empty dict"
#     natural: "I'll use one hash map to count each character."
# for ch in s:
#     literal: "for ch in s"
#     natural: "I loop through every character in s,"
#     count[ch] = count.get(ch, 0) + 1
#     literal: "count at key ch equals count dot get ch, default zero, plus one"
#     natural: "and increment its count, starting from zero if it's new."
# for ch in t:
#     literal: "for ch in t"
#     natural: "Then I loop through every character in t,"
#     count[ch] = count.get(ch, 0) - 1
#     literal: "count at key ch equals count dot get ch, default zero, minus one"
#     natural: "and decrement its count, because t uses one of them."
#     if count[ch] < 0:
#     literal: "if count at key ch is less than zero"
#     natural: "If a count goes below zero, t has more of that character than s,"
#         return False
#     natural: "so it's not an anagram."
# return True
#     literal: "return true"
#     natural: "If I finish without any count going negative, and the lengths are equal,
#               every count must be exactly zero, so it's an anagram."

# ── 4. Test（唸出每一步 count 的內容；先跑例子，再自己提 edge case） ──
# Example 1: s = "anagram", t = "nagaram"
#   after s: count = {a: 3, n: 1, g: 1, r: 1, m: 1}
#   go through t: n→0, a→2, g→0, a→1, r→0, a→0, m→0 → never negative → True  ✓
# Example 2: s = "rat", t = "car"
#   after s: count = {r: 1, a: 1, t: 1}
#   t: c → count.get(c, 0) - 1 = -1 < 0 → False  ✓
# Edge case — different lengths: s = "a", t = "ab" → length check → False  ✓
# Edge case — same letters, different counts: s = "aab", t = "abb"
#   after s: {a: 2, b: 1}; t: a→1, b→0, b→-1 < 0 → False  ✓
# Edge case — single character: s = "a", t = "a" → {a: 1} → a→0 → True  ✓
# 為什麼只檢查 < 0 就夠：長度相同時，如果有某個 count > 0，就一定有另一個 count < 0。

# ── 5. Complexity ──
# "Time is O of n, because I visit each character of s and t once.
#  Space is O of one, since the map holds at most 26 lowercase letters.
#  In general it's O of k, where k is the number of distinct characters."

# ── 6. Follow-up ──
# Q: "What if the inputs contain Unicode characters?"
#    "My hash map version already works, because any character can be a key.
#     A fixed array of 26 counts would not; I'd switch to the hash map."
# Q: "Can you do it with a fixed-size array instead of a hash map?"
#    "Yes, an array of 26 ints, indexed by ord of ch minus ord of 'a'.
#     Same O of n time, O of one space, and a bit faster in practice."
# Q: "What if you have many strings and want to group the anagrams?"
#    "Use the sorted string, or the 26 counts as a tuple, as the key of a hash map.
#     That's Group Anagrams, problem 49."
