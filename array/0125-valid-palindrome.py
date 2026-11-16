"""
#125 Valid Palindrome · Easy · Array · Technique: two pointers
Problem: https://leetcode.com/problems/valid-palindrome/
Editorial: https://leetcode.com/problems/valid-palindrome/editorial/

Source: reference solutions written by Claude (not a practice attempt yet)

Approach 1 — Brute force
  Build a cleaned string (lowercase, letters and digits only), then compare it
  with its reverse.
  Complexity: O(n) time, O(n) space (the cleaned copy + the reversed copy)

Approach 2 — Better solution (two pointers)
  Put one pointer at each end. Skip non-alphanumeric characters, compare the
  two characters in lowercase, then move both pointers inward.
  Complexity: O(n) time, O(1) space (no copies)

Next: try 1 — write both from blank without looking
"""


# ---------- Approach 1: Brute force ----------
class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleaned = "".join(ch.lower() for ch in s if ch.isalnum())
        return cleaned == cleaned[::-1]


# ---------- Approach 2: Better solution (two pointers) ----------
class Solution:
    def isPalindrome(self, s: str) -> bool:
        left, right = 0, len(s) - 1
        while left < right:
            while left < right and not s[left].isalnum():
                left += 1
            while left < right and not s[right].isalnum():
                right -= 1
            if s[left].lower() != s[right].lower():
                return False
            left += 1
            right -= 1
        return True
