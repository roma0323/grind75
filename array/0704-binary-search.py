"""
#704 Binary Search · Easy · Array · Technique: binary search
Problem: https://leetcode.com/problems/binary-search/
Editorial: https://leetcode.com/problems/binary-search/editorial/

Source: reference solutions written by Claude (not a practice attempt yet)

Approach 1 — Brute force (linear scan)
  Check every element from left to right.
  Complexity: O(n) time, O(1) space
  Note: works, but the problem requires O(log n), so it would not be accepted
  in an interview.

Approach 2 — Better solution (binary search)
  nums is sorted, so compare target with the middle element and throw away
  the half that cannot contain it. Each step halves the search range.
  Complexity: O(log n) time, O(1) space

Next: try 1 — write both from blank without looking
"""
from typing import List


# ---------- Approach 1: Brute force (linear scan) ----------
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        for i in range(len(nums)):
            if nums[i] == target:
                return i
        return -1


# ---------- Approach 2: Better solution (binary search) ----------
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left, right = 0, len(nums) - 1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        return -1
