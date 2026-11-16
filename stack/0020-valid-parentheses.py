"""
#20 Valid Parentheses · Easy · Stack · Technique: matching
Problem: https://leetcode.com/problems/valid-parentheses/
Editorial: https://leetcode.com/problems/valid-parentheses/editorial/

Source: reference solutions written by Claude (not a practice attempt yet)

Approach 1 — Brute force
  Repeatedly delete adjacent pairs "()", "[]", "{}" until nothing changes.
  Valid iff the string ends up empty.
  Complexity: O(n^2) time (up to n/2 rounds, each O(n)), O(n) space

Approach 2 — Better solution (stack)
  Push every open bracket. On a close bracket, the top of the stack must be
  its matching open bracket; pop it. Valid iff the stack is empty at the end.
  Complexity: O(n) time, O(n) space

Next: try 1 — write both from blank without looking
"""


# ---------- Approach 1: Brute force ----------
class Solution:
    def isValid(self, s: str) -> bool:
        prev = None
        while prev != s:
            prev = s
            s = s.replace("()", "").replace("[]", "").replace("{}", "")
        return s == ""


# ---------- Approach 2: Better solution (stack) ----------
class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {")": "(", "]": "[", "}": "{"}  # close -> open
        stack = []
        for ch in s:
            if ch in pairs:  # close bracket
                if not stack or stack[-1] != pairs[ch]:
                    return False
                stack.pop()
            else:  # open bracket
                stack.append(ch)
        return not stack  # leftover opens -> invalid
