"""
#242 Valid Anagram · Easy · Hashmap · Technique: counting
Problem: https://leetcode.com/problems/valid-anagram/
Editorial: https://leetcode.com/problems/valid-anagram/editorial/

Source: reference solutions written by Claude (not a practice attempt yet)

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

Next: try 1 — write both from blank without looking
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
