"""
#438 Find All Anagrams in a String · Medium · Hashmap · Technique: fixed-size sliding window + letter counts
Problem: https://leetcode.com/problems/find-all-anagrams-in-a-string/
Editorial: https://leetcode.com/problems/find-all-anagrams-in-a-string/editorial/

Given two strings s and p, return an array of all the start indices of p's anagrams in s,
in any order.
Examples: s = "cbaebabacd", p = "abc" → [0, 6] ("cba", "bac") · s = "abab", p = "ab" → [0, 1, 2]
Constraints: 1 <= s.length, p.length <= 3 * 10^4; s and p consist of lowercase English letters.

Source: reference solutions written by Claude (not a practice attempt yet)

Approach 1 — Brute force (sort every window)
  An anagram of p has the same length k = len(p). For every start i, take s[i:i+k],
  sort it and compare with sorted(p) (same idea as #242 Valid Anagram).
  Complexity: O((n - k + 1) * k log k) time — every window is rebuilt and sorted from scratch;
              O(k) space for the sorted copy.

Approach 2 — Optimal (fixed-size sliding window + 26 letter counts)
  Two windows next to each other share k - 1 letters, so don't rebuild: keep a count of
  the 26 letters in the current window. Each step one letter enters on the right (+1) and,
  once the window is longer than k, one letter leaves on the left (-1). When the window is
  full (length k) and its counts equal p's counts, it's an anagram → record its start.
  Complexity: O(26 * n) = O(n) time (2 updates + a 26-slot compare per step);
              O(1) extra space (two lists of 26, not counting the output).

No try · 2026-11-29 · Roma asked for the answer before attempting (Hint S)

Next: try 1 — 2026-12-01, redo from blank
"""
from typing import List


# ---------- Approach 1: Brute force (sort every window) ----------
class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        k = len(p)
        target = sorted(p)              # p 排序後的樣子；anagram 排序後會一模一樣
        result = []
        for i in range(len(s) - k + 1): # 起點 i = 0 … len(s)-k（最後一個 window 剛好碰到結尾）；range 不含結尾值，所以 +1 才包含 len(s)-k；p 比 s 長 → range 是空的 → 回傳 []
            if sorted(s[i:i + k]) == target:  # slice 語法 s[start:end]：含 start、不含 end，長度 = end - start → s[i:i+k] = 從 i 開始切 k 個字；sorted 後變成排好的字元 list，跟 sorted(p) 一樣 → 是 anagram
                result.append(i)
        return result


# ---------- Approach 2: Optimal (fixed-size sliding window + letter counts) ----------
class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        k = len(p)                      # window 大小固定 = p 的長度
        p_count = [0] * 26              # p 裡 a~z 各有幾個
        window = [0] * 26               # 目前 window 裡 a~z 各有幾個
        for ch in p:                    # 先把 p 的字母數好（只做一次）
            p_count[ord(ch) - ord('a')] += 1  # ord(ch) - ord('a')：'a' → 0、'b' → 1 … 'z' → 25
        result = []                     # 記每個 anagram window 的起點
        for right in range(len(s)):     # right = window 右端，一格一格往右；每圈做三件事：進 → 出 → 檢查
            window[ord(s[right]) - ord('a')] += 1          # 右邊新字元進 window
            if right >= k:                                 # window 變成 k + 1 個 → 最左邊那個出去
                window[ord(s[right - k]) - ord('a')] -= 1  # 出去的是 s[right - k]
            if right >= k - 1 and window == p_count:       # window 滿 k 個，且 26 格都跟 p 一樣 → anagram
                result.append(right - k + 1)               # window = s[right-k+1 .. right]，記起點
        return result                   # 所有 anagram 的起點


# ---------- Interview walkthrough（照面試流程，全英文） ----------
# 流程：1 Clarify → 2 Approach → 3 Code (say it out loud) → 4 Test → 5 Complexity → 6 Follow-up
# 只用正確版本（Approach 2）。

# ── 1. Clarify ──
# Restate: "Return every index i where the substring of s starting at i with the length of p
#           is a rearrangement of p."
# Ask:
#   "Only lowercase English letters?"           → Yes.
#   "Can matches overlap?"                       → Yes ("abab", "ab" → [0, 1, 2]).
#   "What if p is longer than s?"                → No window fits, return an empty list.
#   "Does the output order matter?"              → No, any order.

# ── 2. Approach ──
# "An anagram of p has exactly p's length, so I only look at windows of length k = len(p)."
# "Brute force: for each start, sort the window and compare with sorted p.
#  That's O of n times k log k, because every window is rebuilt from scratch."
# "Better: neighbouring windows share k minus one letters. I keep letter counts for the
#  current window in an array of 26. Moving one step, one letter comes in on the right and
#  one goes out on the left — two updates. When the window is full and its counts equal p's
#  counts, I record the start. Comparing 26 slots is constant, so O of n overall,
#  O of one extra space. Does that sound good?"

# ── 3. Code — say it out loud（literal = 照字面唸 / natural = 面試時講） ──
# k = len(p)
#     literal: "k equals length of p"
#     natural: "The window size is fixed at the length of p."
# p_count = [0] * 26 ; window = [0] * 26
#     literal: "p count equals a list of twenty-six zeros; window equals a list of twenty-six zeros"
#     natural: "Letter counts for p and for the current window."
# for ch in p: p_count[ord(ch) - ord('a')] += 1
#     literal: "for ch in p, p count at ord ch minus ord a, plus equals one"
#     natural: "Count p's letters; ord ch minus ord a maps 'a' to zero up to 'z' to twenty-five."
# result = []
#     literal: "result equals empty list"
#     natural: "Start indices I'll return."
# for right in range(len(s)):
#     literal: "for right in range length of s"
#     natural: "Move the right end of the window across s."
#     window[ord(s[right]) - ord('a')] += 1
#         literal: "window at ord of s at right minus ord a, plus equals one"
#         natural: "The new letter enters the window."
#     if right >= k:
#         literal: "if right is greater than or equal to k"
#         natural: "If the window now has k plus one letters —"
#         window[ord(s[right - k]) - ord('a')] -= 1
#         literal: "window at ord of s at right minus k, minus ord a, minus equals one"
#         natural: "— the leftmost letter, at right minus k, leaves."
#     if right >= k - 1 and window == p_count:
#         literal: "if right is at least k minus one and window equals p count"
#         natural: "Once the window is full, if every letter count matches p, it's an anagram —"
#         result.append(right - k + 1)
#         literal: "result append right minus k plus one"
#         natural: "— so record where the window starts."
# return result
#     literal: "return result"
#     natural: "All the starting indices."

# ── 4. Test ──
# Example 1: s = "cbaebabacd", p = "abc", k = 3, p_count = {a:1, b:1, c:1}
#   right ch | in | out      | window (s[r-2..r]) | match?
#   0     c  | c  | –        | (not full)         |
#   1     b  | b  | –        | (not full)         |
#   2     a  | a  | –        | cba  {a1 b1 c1}    | yes → 0
#   3     e  | e  | s[0]=c   | bae  {a1 b1 e1}    | no
#   4     b  | b  | s[1]=b   | aeb  {a1 b1 e1}    | no
#   5     a  | a  | s[2]=a   | eba  {a1 b1 e1}    | no
#   6     b  | b  | s[3]=e   | bab  {a1 b2}       | no
#   7     a  | a  | s[4]=b   | aba  {a2 b1}       | no
#   8     c  | c  | s[5]=a   | bac  {a1 b1 c1}    | yes → 6
#   9     d  | d  | s[6]=b   | acd  {a1 c1 d1}    | no
#   return [0, 6]  ✓
# Example 2: s = "abab", p = "ab" → windows ab, ba, ab all match → [0, 1, 2]  ✓ (overlapping)
# Edge — p longer than s: s = "a", p = "ab" → right never reaches k - 1 = 1 → []  ✓
# Edge — s == p length: s = "ba", p = "ab" → one window, match → [0]  ✓

# ── 5. Complexity ──
# "Each of the n steps does two count updates and one 26-slot comparison: O of 26 n,
#  which is O of n. Extra space is two arrays of 26 — O of one — plus the output list."

# ── 6. Follow-up ──
# Q: "Can you avoid comparing 26 slots every step?"
#    "Keep a counter `matches` = how many of the 26 letters have equal counts. Each step only
#     two letters change, so I update matches for just those two; a window is an anagram when
#     matches is 26. Strictly O of n, though 26 is a constant anyway."
# Q: "What if the strings can contain any Unicode characters?"
#    "Use a dict or Counter instead of the 26 array. When a count drops to zero, delete the key
#     so two dicts compare equal."
# Q: "What if I only need to know whether ANY anagram exists?" (LeetCode 567 Permutation in String)
#    "Same window; return True at the first match, False at the end."
# Q: "How is this different from Longest Substring Without Repeating Characters?"
#    "There the window size changes — left moves only when a repeat appears. Here the size is
#     fixed at k, so every step exactly one letter comes in and one goes out."
