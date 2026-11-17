"""
#383 Ransom Note · Easy · Hashmap · Technique: counting
Problem: https://leetcode.com/problems/ransom-note/
Editorial: https://leetcode.com/problems/ransom-note/editorial/

Source: Approach 1 & 2 are reference solutions written by Claude

Approach 1 — Brute force (remove letters one by one)
  For each letter in ransomNote, find it in magazine and remove one copy.
  If a letter is missing, return False.
  Complexity: O(m · n) time (each find/remove scans magazine), O(n) space for the copy

Approach 2 — Better solution (count with a hashmap)
  Count every letter in magazine (+1), then spend letters for ransomNote (-1).
  If any count drops below 0, magazine doesn't have enough of that letter.
  Complexity: O(m + n) time, O(1) space (at most 26 lowercase letters)

Try 1 · 2026-11-17 · Roma · Logic correct (same as Approach 2), but IndentationError:
  `return True` 縮排 6 格，上面的區塊是 5 格 → 不能執行（see "Try 1" below）

Next: try 2 — 2026-11-19, redo from blank
"""


# ---------- Approach 1: Brute force (remove letters one by one) ----------
class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        letters = list(magazine)
        for ch in ransomNote:
            if ch not in letters:
                return False
            letters.remove(ch)  # 只移掉第一個 ch，O(n)
        return True


# ---------- Approach 2: Better solution (count with a hashmap) ----------
class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        count = {}
        for ch in magazine:
            count[ch] = count.get(ch, 0) + 1
        for ch in ransomNote:
            count[ch] = count.get(ch, 0) - 1
            if count[ch] < 0:  # magazine 裡這個字母不夠用
                return False
        return True


# ---------- Try 1 · 2026-11-17 · Roma 從空白寫（原樣保留，# ❌ 是要改的地方） ----------
# 這段縮排不合法，放在字串裡讓檔案還能執行。
TRY_1 = r"""
class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
     hashmap = {}                                   # 函式內縮排 5 格：Python 只要求同一層一致，但習慣用 4 的倍數（這裡應該 8 格）
     for ch in magazine:                            # ✅ 先把 magazine 的字母全部數一遍
        hashmap[ch]= hashmap.get(ch,0)+1            # ✅ .get(ch, 0) 用對了，新字母不會 KeyError
     for ch in ransomNote:
        hashmap[ch] = hashmap.get(ch,0)-1           # ✅ 用掉一個就 -1
        if hashmap[ch] < 0:                         # ✅ 不夠用馬上 return
              return False

      return True                                   # ❌ 縮排 6 格，跟上面的 5 格對不上 → IndentationError；要跟 for 對齊（5 格，或全部改成標準的 8 格）
"""
# ✅ 邏輯完全正確，只差縮排。跑過的測試：("a","b")→False、("aa","ab")→False、("aa","aab")→True。
# 白板 / Google Docs 不能執行，縮排錯了沒人提醒 → 寫完自己由上往下檢查每一層的縮排。


# ---------- Interview walkthrough（照面試流程，全英文） ----------
# 流程：1 Clarify → 2 Approach → 3 Code (say it out loud) → 4 Test → 5 Complexity → 6 Follow-up
# 只用正確版本（Approach 2）。

# ── 1. Clarify ──
# Restate: "So I need to check whether I can build ransomNote using letters from magazine,
#           and each letter in magazine can be used only once. I return true or false."
# Ask:
#   "Do the strings contain only lowercase English letters?"   → Yes.
#   "Can either string be empty?"                              → No, length is at least 1.
#   "How long can they be?"                                    → Up to 10^5.
#   "Is it case sensitive?"                                    → Only lowercase, so no issue.
#   "Does the order of letters matter?"                        → No, only the counts.

# ── 2. Approach ──
# "The brute force way: for each letter in ransomNote, find it in magazine and remove it.
#  Each removal scans magazine, so that's O of m times n."
# "Better: count the letters in magazine with a hash map, then go through ransomNote and
#  subtract. If any count goes below zero, magazine doesn't have enough. That's O of m plus n
#  time and O of one space, since there are only 26 letters. Does that sound good?"

# ── 3. Code — say it out loud（literal = 照字面唸 / natural = 面試時講） ──
# count = {}
#     literal: "count equals an empty dict"
#     natural: "I'll count the letters available in magazine."
# for ch in magazine:
#     literal: "for ch in magazine"
#     natural: "For every letter in magazine,"
#     count[ch] = count.get(ch, 0) + 1
#     literal: "count at key ch equals count dot get ch, default zero, plus one"
#     natural: "I add one to its count."
# for ch in ransomNote:
#     literal: "for ch in ransom note"
#     natural: "Then for every letter I need in the ransom note,"
#     count[ch] = count.get(ch, 0) - 1
#     literal: "count at key ch equals count dot get ch, default zero, minus one"
#     natural: "I use one up."
#     if count[ch] < 0:
#     literal: "if count at key ch is less than zero"
#     natural: "If the count goes negative, magazine ran out of that letter,"
#         return False
#     natural: "so I can't build the note."
# return True
#     natural: "If I get through the whole note, every letter was available."

# ── 4. Test ──
# Example 3: ransomNote = "aa", magazine = "aab"
#   after magazine: count = {a: 2, b: 1}
#   note: a → 1, a → 0 → never negative → True  ✓
# Example 2: ransomNote = "aa", magazine = "ab"
#   after magazine: count = {a: 1, b: 1}
#   note: a → 0, a → -1 < 0 → False  ✓
# Edge case — letter not in magazine: ransomNote = "a", magazine = "b"
#   count = {b: 1}; note: a → get(a, 0) - 1 = -1 → False  ✓
# Edge case — note longer than magazine: "abc", "ab" → c → -1 → False  ✓
#   (optional early exit: if len(ransomNote) > len(magazine): return False)

# ── 5. Complexity ──
# "Time is O of m plus n, one pass over each string.
#  Space is O of one, because the map holds at most 26 letters."

# ── 6. Follow-up ──
# Q: "Can you avoid the hash map?"
#    "Yes, an array of 26 ints indexed by ord of ch minus ord of 'a'. Same complexity."
# Q: "What if magazine is huge and ransomNote is tiny?"
#    "Count ransomNote instead, then scan magazine and stop as soon as every needed
#     letter is covered, so I may not read all of magazine."
# Q: "How is this different from Valid Anagram?"
#    "Anagram needs every count to be exactly zero; here magazine can have extra letters,
#     so I only fail when a count goes negative."
