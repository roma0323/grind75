"""
#409 Longest Palindrome · Easy · Hashmap · Technique: counting
Problem: https://leetcode.com/problems/longest-palindrome/
Editorial: https://leetcode.com/problems/longest-palindrome/editorial/

Source: Approach 1 & 2 are reference solutions written by Claude

Approach 1 — Brute force (set of unpaired letters)
  Walk through s; keep a set of letters waiting for a partner. If ch is in the set,
  it forms a pair → remove it and add 2. Otherwise add it to the set.
  At the end, if any letter is still unpaired, one can sit in the middle → +1.
  Complexity: O(n) time, O(1) space (at most 52 letters) — already optimal, just another view

Approach 2 — Better solution (count with a hashmap)
  Count each letter. Every count contributes its largest even part (c if even, c - 1 if odd).
  If at least one count is odd, one letter can go in the center → +1.
  Complexity: O(n) time, O(1) space (at most 52 distinct letters: a–z, A–Z)

Try 1 · 2026-11-18 · Roma · Idea correct (even → all, odd → c - 1, has_odd → +1),
  2 bugs: `if ch is even` 不是 Python；最後兩行縮排對不上 → IndentationError
  (see "Try 1" below)

Next: try 2 — 2026-11-20, redo from blank
"""


# ---------- Approach 1: Brute force (set of unpaired letters) ----------
class Solution:
    def longestPalindrome(self, s: str) -> int:
        unpaired = set()
        length = 0
        for ch in s:
            if ch in unpaired:
                unpaired.remove(ch)
                length += 2  # 湊成一對，左右各放一個
            else:
                unpaired.add(ch)
        if unpaired:
            length += 1  # 還有落單的，挑一個放中間
        return length


# ---------- Approach 2: Better solution (count with a hashmap) ----------
class Solution:
    def longestPalindrome(self, s: str) -> int:
        count = {}
        for ch in s:
            count[ch] = count.get(ch, 0) + 1
        length = 0
        has_odd = False
        for c in count.values():
            if c % 2 == 0:
                length += c
            else:
                length += c - 1
                has_odd = True
        if has_odd:
            length += 1
        return length


# ---------- Try 1 · 2026-11-18 · Roma 從空白寫（原樣保留，# ❌ 是要改的地方） ----------
# 這段不是合法的 Python，放在字串裡讓檔案還能執行。
TRY_1 = r"""
class Solution:
    def longestPalindrome(self, s: str) -> int:
       count = 0
       has_odd = False                              # ✅ 用一個 flag 記「有沒有奇數」，最後只 +1 一次
       hashmap = {}
       if len(s)==1:                                # 不需要特判：一般邏輯對 "a" 也會得到 0 + 1 = 1；少一個分支 code 更乾淨
           return 1
       else: 
           for ch in s:
              hashmap[ch]= hashmap.get(ch, 0)+1     # ✅ 計數寫對了
           for ch in hashmap :                      # 走 dict 會拿到 key（字元）；只需要次數的話可以寫 for c in hashmap.values()
              if ch is even:                        # ❌ Python 沒有 is even；而且要判斷的是「次數」不是字元 → if hashmap[ch] % 2 == 0:
                 count+=hashmap[ch]                 # ✅ 偶數全部用上
              else:
                 has_odd = True
                 count+=hashmap[ch]-1               # ✅ 奇數用 c - 1 個（5 個只能用 4 個成對）

         if  has_odd == True:                       # ❌ 縮排 9 格，外層是 7 格、else 裡是 11 格，對不上 → IndentationError；另外寫 if has_odd: 就好
             count+=1                               # ✅ 有奇數就挑一個放中間
         return count                               # ❌ 同上，縮排要跟 count = 0 對齊
"""
# ✅ 思路完全正確。改好後跑過："abccccdd"→7、"a"→1、"Aa"→1、"ccc"→3、"bb"→2。
#
# 你的口述：英文表達小修（左邊是你說的，右邊是建議）
#   "key of character of hash map"          → "hashmap at key ch" / "the count of ch"
#   "count plus equal ..."                   → "count plus equals ..." / "I add ... to count"
#   "if character is even"                   → "if the count of ch is even"
#   "create one more integer called has odd" → "a boolean called has_odd"（True/False 是 boolean 不是 integer）
#   "If there's some odd number, divide by 2" → 跟你的 code（c - 1）不一致；口述和 code 要講同一件事
#   "if the string contains more than one odd character, that character will be the center"
#       → "if at least one count is odd, I can put one of those characters in the center, so I add one"
#       （不管有幾個奇數，中間只能放一個，所以只 +1 一次）
#   ✅ 你主動講出 edge case、先講做法再寫 code、解釋為什麼 -1 和為什麼要 has_odd —— 這些都是面試加分的地方


# ---------- Interview walkthrough（照面試流程，全英文） ----------
# 流程：1 Clarify → 2 Approach → 3 Code (say it out loud) → 4 Test → 5 Complexity → 6 Follow-up
# 只用正確版本（Approach 2）。

# ── 1. Clarify ──
# Restate: "So I can rearrange the letters any way I like, and I need the length of the longest
#           palindrome I can build. I return just the length, not the palindrome itself."
# Ask:
#   "Is it case sensitive? Is 'Aa' a palindrome?"          → Case sensitive, so no.
#   "Only English letters, or digits and spaces too?"       → Only upper and lower case letters.
#   "Do I have to use all the letters?"                     → No, any subset.
#   "Can the string be empty?"                              → No, length 1 to 2000.

# ── 2. Approach ──
# "A palindrome is made of pairs, one on each side, plus at most one letter in the center.
#  So I count each letter. Each count gives its largest even part: all of it if it's even,
#  count minus one if it's odd. If any count was odd, one letter can sit in the middle, so I
#  add one. That's O of n time and O of one space, since there are at most 52 letters.
#  Does that sound good?"

# ── 3. Code — say it out loud（literal = 照字面唸 / natural = 面試時講） ──
# count = {}
#     literal: "count equals an empty dict"
#     natural: "First I count each letter."
# for ch in s:
#     count[ch] = count.get(ch, 0) + 1
#     literal: "for ch in s, count at key ch equals count dot get ch, default zero, plus one"
#     natural: "For every character, I increment its count."
# length = 0
# has_odd = False
#     literal: "length equals zero, has odd equals false"
#     natural: "length is the answer, and has_odd is a boolean that tells me if any count is odd."
# for c in count.values():
#     literal: "for c in count dot values"
#     natural: "Then I look at each count."
#     if c % 2 == 0:
#     literal: "if c mod two equals zero"
#     natural: "If the count is even,"
#         length += c
#         literal: "length plus equals c"
#         natural: "I can use all of them as pairs."
#     else:
#         length += c - 1
#         literal: "else, length plus equals c minus one"
#         natural: "If it's odd, I use all but one, so they still form pairs,"
#         has_odd = True
#         natural: "and I remember that there's a leftover letter."
# if has_odd:
#     length += 1
#     literal: "if has odd, length plus equals one"
#     natural: "If there's at least one leftover, I put exactly one of them in the center."
# return length

# ── 4. Test ──
# Example: s = "abccccdd"
#   count = {a: 1, b: 1, c: 4, d: 2}
#   a: odd → +0, has_odd = True;  b: odd → +0;  c: even → +4;  d: even → +2  → length = 6
#   has_odd → +1 → 7  ✓  (e.g. "dccaccd")
# Edge case — single letter: "a" → {a: 1} → +0, has_odd → 1  ✓（不需要特判）
# Edge case — case sensitive: "Aa" → {A: 1, a: 1} → 0 + 1 = 1  ✓
# Edge case — all one letter, odd: "ccc" → +2, has_odd → 3  ✓
# Edge case — several odd counts: "abc" → 0 + 1 = 1（中間只能放一個）  ✓

# ── 5. Complexity ──
# "Time is O of n to count, plus O of 52 to go over the counts, so O of n.
#  Space is O of one, because there are at most 52 distinct letters."

# ── 6. Follow-up ──
# Q: "Can you do it in one pass?"
#    "Yes, with a set of unpaired letters: when I see a letter that's already in the set,
#     I remove it and add two. At the end, if the set isn't empty, I add one."
# Q: "Can you return the palindrome itself?"
#    "Build the left half from count // 2 copies of each letter, pick one odd letter for the
#     middle, and append the reversed left half."
# Q: "What if the input includes digits and symbols?"
#    "The hash map works for any character; nothing changes."
