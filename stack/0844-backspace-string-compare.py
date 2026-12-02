"""
#844 Backspace String Compare · Easy · Stack · Technique: simulate typing with a stack (pop on '#') → optimal: two pointers from the end + skip count
Problem: https://leetcode.com/problems/backspace-string-compare/
Editorial: https://leetcode.com/problems/backspace-string-compare/editorial/

Given two strings s and t, return True if they are equal when both are typed into empty text editors.
'#' means a backspace character. Backspacing an empty text keeps it empty.
  （白話：把字串當成「鍵盤上依序按的鍵」：字母 = 打一個字，'#' = 按一次退格鍵（刪掉前一個字）。
    兩個字串各自在空白的編輯器裡打完，最後畫面上的字一不一樣？
    例："ab#c" → 打 a、打 b、退格刪掉 b、打 c → 畫面是 "ac"。
    編輯器已經是空的還按退格 → 什麼都不會發生，還是空的。）
Example 1: s = "ab#c", t = "ad#c" → True   (both become "ac")
Example 2: s = "ab##", t = "c#d#" → True   (both become "")
Example 3: s = "a#c",  t = "b"    → False  ("c" vs "b")
Constraints: 1 <= s.length, t.length <= 200; s and t only contain lowercase letters and '#'.
Follow-up: can you solve it in O(n) time and O(1) space?

Source: reference solutions written by Claude (not a practice attempt yet)

Approach 1 — Brute force (build each final text with a stack)
  Type each string into a stack: a letter → push; '#' → pop if the stack isn't empty.
  The stack is exactly what's on the screen at the end. Compare the two stacks.
  Complexity: O(n + m) time; O(n + m) space for the two stacks

Approach 2 — Optimal (two pointers from the end + skip count)
  A '#' only deletes characters BEFORE it. Reading from the right, I see the '#' before the
  character it deletes, so a counter `skip` is enough: '#' → skip += 1; a letter while skip > 0
  → it got deleted, skip -= 1; a letter with skip == 0 → it survives.
  Walk both strings from the end, jump each pointer to its next surviving character, and compare
  them one pair at a time. If only one string runs out, the texts have different lengths.
  Complexity: O(n + m) time; O(1) space

No try · 2026-12-02 · Roma asked for the answer before attempting (Hint S)

Next: try 1 — 2026-12-04, redo from blank
"""


# ---------- Approach 1: Brute force (build the final text with a stack) ----------
class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        def build(text):
            stack = []                              # 其實就是 Python list（動態陣列）；只從尾端 append / pop 來用，它就是 stack。存畫面上的字，尾端 = 最後打的字
            for ch in text:                         # 照順序一個鍵一個鍵按
                if ch == "#":                       # 退格鍵
                    if stack:                       # 畫面有字才刪；空的按退格什麼都不會發生
                        stack.pop()                 # 刪掉最後打的那個字
                else:
                    stack.append(ch)                # 一般字母 → 打上去
            return stack                            # 最後畫面上剩下的字
        return build(s) == build(t)                 # 兩個畫面一模一樣（list 逐個比）→ True


# ---------- Approach 2: Optimal (two pointers from the end + skip count) ----------
class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        def next_valid(text, i):                    # 從 index i 往左找「沒被刪掉」的字，回傳它的 index；找不到回 -1
            skip = 0                                # 還欠幾次退格：遇到 '#' 就 +1，之後的字母要先被刪掉
            while i >= 0:
                if text[i] == "#":                  # 退格鍵 → 左邊的字要多刪一個
                    skip += 1
                elif skip > 0:                      # 字母，但還欠退格 → 這個字被刪了
                    skip -= 1
                else:                               # 字母，而且沒欠退格 → 它會留在畫面上
                    return i
                i -= 1                              # 往左走一格
            return -1                               # 走到最左邊都沒找到 → 這邊的字用完了

        i, j = len(s) - 1, len(t) - 1               # 兩個指標都從最右邊開始
        while i >= 0 or j >= 0:                     # 只要還有一邊沒走完就繼續
            i = next_valid(s, i)                    # s 下一個留下來的字
            j = next_valid(t, j)                    # t 下一個留下來的字
            if i < 0 and j < 0:                     # 兩邊同時用完 → 前面比過的都一樣 → 相等
                return True
            if i < 0 or j < 0:                      # 只有一邊用完 → 留下來的字數不一樣
                return False
            if s[i] != t[j]:                        # 這一對字不一樣
                return False
            i -= 1                                  # 這一對比過了，兩邊都往左一格
            j -= 1
        return True                                 # 兩邊都走完都沒有不一樣


# ---------- Interview walkthrough（照面試流程，全英文） ----------
# 流程：1 Clarify → 2 Approach → 3 Code (say it out loud) → 4 Test → 5 Complexity → 6 Follow-up
# 只用最佳解（Approach 2）。

# ── 1. Clarify ──
# Restate: "Each string is a sequence of key presses: a letter types it, '#' deletes the previous
#           character. I return True if both strings produce the same final text."
# Ask:
#   "What does '#' do on an empty text?"  → Nothing, the text stays empty.
#   "Which characters can appear?"         → Lowercase letters and '#'.
#   "How long are the strings?"            → Up to 200, but the follow-up asks for O(1) space.

# ── 2. Approach ──
# "The straightforward way: type each string into a stack — push letters, pop on '#' — then
#  compare the two stacks. That's O of n plus m time and O of n plus m space."
# "To get O of one space: a '#' only deletes characters to its left. If I read from the right,
#  I see the '#' first, so I just count how many characters to skip. I walk both strings from
#  the end, move each pointer to its next character that survives, and compare them pair by pair.
#  Does that sound good?"

# ── 3. Code — say it out loud（literal = 照字面唸 / natural = 面試時講） ──
# def next_valid(text, i):
#     literal: "define next-valid, taking text and i"
#     natural: "A helper that returns the index of the next surviving character at or left of i, or minus one."
# skip = 0
#     literal: "skip equals zero"
#     natural: "How many backspaces are still waiting to delete something."
# while i >= 0:
#     literal: "while i is greater than or equal to zero"
#     natural: "Scan leftwards —"
#     if text[i] == "#": skip += 1
#         literal: "if text at i equals hash, skip plus-equals one"
#         natural: "a backspace means one more character to the left gets deleted."
#     elif skip > 0: skip -= 1
#         literal: "else if skip is greater than zero, skip minus-equals one"
#         natural: "a letter while a backspace is pending — it's deleted, use up one backspace."
#     else: return i
#         literal: "else, return i"
#         natural: "a letter with nothing pending survives, so return its index."
#     i -= 1
#         literal: "i minus-equals one"
#         natural: "Move left."
# return -1
#     literal: "return minus one"
#     natural: "No surviving character left."
# i, j = len(s) - 1, len(t) - 1
#     literal: "i comma j equals length of s minus one, comma, length of t minus one"
#     natural: "Start both pointers at the last character."
# while i >= 0 or j >= 0:
#     literal: "while i is at least zero or j is at least zero"
#     natural: "While either string has characters left —"
#     i = next_valid(s, i); j = next_valid(t, j)
#         literal: "i equals next-valid of s and i; j equals next-valid of t and j"
#         natural: "jump each pointer to its next surviving character."
#     if i < 0 and j < 0: return True
#         literal: "if i is less than zero and j is less than zero, return true"
#         natural: "Both ran out together, so everything matched."
#     if i < 0 or j < 0: return False
#         literal: "if i is less than zero or j is less than zero, return false"
#         natural: "Only one ran out — the final texts have different lengths."
#     if s[i] != t[j]: return False
#         literal: "if s at i is not equal to t at j, return false"
#         natural: "The characters differ."
#     i -= 1; j -= 1
#         literal: "i minus-equals one, j minus-equals one"
#         natural: "This pair matches, move both left."
# return True
#     literal: "return true"
#     natural: "Both strings are fully checked with no difference."

# ── 4. Test ──
# s = "ab#c", t = "ad#c"   (index: s → a0 b1 #2 c3, t → a0 d1 #2 c3)
#   round | next_valid(s) | next_valid(t) | compare
#   1     | i=3 'c'       | j=3 'c'       | equal → i=2, j=2
#   2     | i=2 '#' skip1 → i=1 'b' deleted skip0 → i=0 'a' → 0
#         |               | j=2 '#' → j=1 'd' deleted → j=0 'a' → 0 | equal → i=-1, j=-1
#   loop ends (i < 0 and j < 0) → True  ✓
# s = "ab##", t = "c#d#": s → '#','#' skip 2, deletes b and a → -1; t → '#' deletes d, '#' deletes c → -1
#   both -1 → True  ✓
# s = "a#c", t = "b": round 1 → 'c' vs 'b' → differ → False  ✓
# Edge — backspace on empty text: s = "a##c", t = "#a#c" → both become "c" → True  ✓
# Edge — skip carries across: s = "bxj##tw", t = "bxo#j##tw" → both "btw" → True  ✓
# Edge — one runs out first: s = "a", t = "aa" → round 1 a = a; round 2 i=-1, j=0 → False  ✓

# ── 5. Complexity ──
# "Each pointer only moves left and visits every character once, so time is O of n plus m.
#  I only keep two indexes and two counters, so extra space is O of one."

# ── 6. Follow-up ──
# Q: "Why scan from the end instead of the start?"
#    "From the left, when I see a letter I don't know yet whether a later '#' deletes it.
#     From the right, the '#' comes first, so a simple counter decides on the spot."
# Q: "Why do you need a counter, not just skip one character?"
#    "Several '#' in a row delete several characters, e.g. 'ab##' deletes both. The counter
#     remembers how many deletions are still pending."
# Q: "What if the strings were huge streams you can only read once from the start?"
#    "Then I can't go backwards; I'd build the result with a stack (Approach 1), which needs O of n space."
# Q: "Can you write it more compactly in Python?"
#    "Write a generator that yields surviving characters from the right, then compare with
#     itertools.zip_longest: all(x == y for x, y in zip_longest(gen(s), gen(t)))."
