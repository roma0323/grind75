"""
#3 Longest Substring Without Repeating Characters · Medium · Hashmap · Technique: sliding window + last-seen index
Problem: https://leetcode.com/problems/longest-substring-without-repeating-characters/
Editorial: https://leetcode.com/problems/longest-substring-without-repeating-characters/editorial/

Given a string s, find the length of the longest substring without duplicate characters.
Examples: "abcabcbb" → 3 ("abc") · "bbbbb" → 1 ("b") · "pwwkew" → 3 ("wke"; "pwke" is a subsequence, not a substring)
Constraints: 0 <= s.length <= 5 * 10^4; s consists of English letters, digits, symbols and spaces.

Source: reference solutions written by Claude (not a practice attempt yet)

Approach 1 — Brute force (grow from every start)
  For each start i, extend j to the right with a set of seen characters; stop at the
  first repeat. The set size at that point is the longest valid substring starting at i.
  Complexity: O(n * m) time — m = size of the charset (here at most ~95 printable chars),
              so O(n^2) in general; O(m) space for the set.

Approach 2 — Sliding window + set (shrink one step at a time)
  Window s[left..right] always has no repeats; the set holds its characters.
  Move right one step each time. If s[right] is already in the set, remove s[left] and
  move left forward until the repeat is gone, then add s[right] and update the best length.
  Complexity: O(n) time — each character enters once and leaves at most once (≤ 2n steps);
              O(m) space.

Approach 3 — Optimal (sliding window + last-seen index hashmap)
  Same window, but a dict remembers where each character was LAST seen. When s[right]
  was seen inside the window (last[ch] >= left), jump left straight to last[ch] + 1
  instead of stepping. An index left of `left` is stale (outside the window) → ignore it.
  Complexity: O(n) time — one pass, exactly n steps; O(m) space.

No try · 2026-11-29 · Roma asked for the answer before attempting (Hint S)

Next: try 1 — 2026-12-01, redo from blank
"""


# ---------- Approach 1: Brute force (grow from every start) ----------
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        best = 0
        for i in range(len(s)):         # 每個位置都當一次起點
            seen = set()
            for j in range(i, len(s)):  # 從 i 往右長
                if s[j] in seen:        # 碰到重複 → 從 i 開始的最長就到這
                    break
                seen.add(s[j])
            best = max(best, len(seen))
        return best


# ---------- Approach 2: Sliding window + set (shrink step by step) ----------
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        window = set()                  # 目前 window s[left..right] 裡的字元
        left = 0
        best = 0
        for right in range(len(s)):
            while s[right] in window:   # 新字元重複 → 左邊一格一格縮，直到把重複的那個踢出去
                window.remove(s[left])
                left += 1
            window.add(s[right])
            best = max(best, right - left + 1)  # window 長度 = right - left + 1
        return best


# ---------- Approach 3: Optimal (sliding window + last-seen index) ----------
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        last = {}                       # 字元 → 它最後一次出現的 index
        left = 0                        # window 左邊界；window = s[left..right]
        best = 0                        # 目前看過最長的 window 長度；空字串直接回傳 0
        for right, ch in enumerate(s):  # enumerate 每次給一對 (index, 字元)：right = 位置、ch = 那個字元；等於 for right in range(len(s)): ch = s[right]
            if ch in last and last[ch] >= left:  # ch 在「目前 window 裡」出現過（< left 的是舊紀錄，不算）
                left = last[ch] + 1     # 左邊界直接跳到上次那個 ch 的下一格
            last[ch] = right            # 更新 ch 最後出現的位置（一定要在 if 後面：先更新的話 last[ch] = right ≥ left，永遠判成重複）
            best = max(best, right - left + 1)  # window 長度 = right - left + 1（兩端都算，+1）；留最大的
        return best                     # 每一步的 window 都沒重複，best 就是答案


# ---------- Interview walkthrough（照面試流程，全英文） ----------
# 流程：1 Clarify → 2 Approach → 3 Code (say it out loud) → 4 Test → 5 Complexity → 6 Follow-up
# 只用正確版本（Approach 3）。

# ── 1. Clarify ──
# Restate: "Given a string, return the length of the longest contiguous substring
#           in which no character appears twice."
# Ask:
#   "Substring means contiguous, not a subsequence?"   → Yes, contiguous ("pwke" doesn't count).
#   "Can the string be empty?"                         → Yes, return 0.
#   "What characters can appear?"                      → Letters, digits, symbols and spaces.
#   "Is it case-sensitive — 'a' and 'A' different?"    → Yes, different characters.
#   "Do I return the length or the substring?"         → Just the length.

# ── 2. Approach ──
# "Brute force: try every start index and grow to the right with a set until I hit a repeat.
#  That's O of n squared."
# "Better: a sliding window. I keep a window from left to right that never has a repeat.
#  Right moves one step each time. With a set, when the new character is a repeat I shrink
#  from the left one step at a time until it's gone. Each character enters and leaves at most
#  once, so O of n."
# "Best: instead of a set, a hashmap from each character to the index where I last saw it.
#  If the new character was last seen inside the window, I jump left straight past that index.
#  If its last index is before left, it's outside the window, so I ignore it.
#  One pass, O of n time, O of charset space. Does that sound good?"

# ── 3. Code — say it out loud（literal = 照字面唸 / natural = 面試時講） ──
# last = {}
#     literal: "last equals empty dict"
#     natural: "A map from each character to the last index I saw it at."
# left = 0
#     literal: "left equals zero"
#     natural: "The window starts at index zero."
# best = 0
#     literal: "best equals zero"
#     natural: "Longest length so far — zero handles the empty string."
# for right, ch in enumerate(s):
#     literal: "for right comma ch in enumerate s"
#     natural: "Move the right end one character at a time; ch is the new character."
#     if ch in last and last[ch] >= left:
#         literal: "if ch in last and last at key ch is greater than or equal to left"
#         natural: "If I've seen ch before and that copy is still inside the window —"
#         left = last[ch] + 1
#         literal: "left equals last at key ch plus one"
#         natural: "move left to just after the old copy, so the window has no repeat."
#     last[ch] = right
#         literal: "last at key ch equals right"
#         natural: "Record that ch was last seen here."
#     best = max(best, right - left + 1)
#         literal: "best equals max of best and right minus left plus one"
#         natural: "The window length is right minus left plus one; keep the largest."
# return best
#     literal: "return best"
#     natural: "Return the longest window I saw."

# ── 4. Test ──
# Example 1: s = "abcabcbb"
#   right ch | last[ch] before | left | window  | best
#   0     a  |  –              | 0    | a       | 1
#   1     b  |  –              | 0    | ab      | 2
#   2     c  |  –              | 0    | abc     | 3
#   3     a  |  0 (>= 0)       | 1    | bca     | 3
#   4     b  |  1 (>= 1)       | 2    | cab     | 3
#   5     c  |  2 (>= 2)       | 3    | abc     | 3
#   6     b  |  4 (>= 3)       | 5    | cb      | 3
#   7     b  |  6 (>= 5)       | 7    | b       | 3
#   return 3  ✓
# Edge — stale index, s = "abba":
#   0 a → left 0, best 1;  1 b → best 2;  2 b → last[b] = 1 >= 0 → left 2, window "b"
#   3 a → last[a] = 0 < left 2 → stale, left stays 2, window "ba", best 2  ✓
#   (without the ">= left" check, left would jump BACK to 1 → "bba" → wrong answer 3)
# Edge — "" → loop never runs → 0  ✓;  "bbbbb" → left follows right → 1  ✓
# Edge — " " (a single space) → 1  ✓ (space is a normal character)

# ── 5. Complexity ──
# "Right visits each character once and every step is O of one dict work: O of n time.
#  The dict holds at most one entry per distinct character: O of min of n and the charset size,
#  which is O of one for a fixed charset."

# ── 6. Follow-up ──
# Q: "Why do you need last[ch] >= left?"
#    "The dict never deletes old entries. An index before left belongs to a character already
#     outside the window, so jumping to it would move left backwards and let a repeat back in."
# Q: "Could you avoid the dict?"
#    "If the charset is fixed, like ASCII, an array of 128 ints indexed by ord of ch works the
#     same and is a bit faster."
# Q: "What if I want the substring itself, not the length?"
#    "Whenever I update best, also save start = left; at the end return s[start : start + best]."
# Q: "Longest substring with at most k distinct characters?"
#    "Same window, but a counter of characters in it; while the counter has more than k keys,
#     decrease s[left], delete it at zero, and move left. Still O of n."
# Q: "Does it handle Unicode?"
#    "Yes — the dict version works for any hashable character; only the array version assumes ASCII."
