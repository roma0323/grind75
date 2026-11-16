"""
#1 Two Sum · Easy · Hashmap · Technique: complement lookup
Problem: https://leetcode.com/problems/two-sum/
Editorial: https://leetcode.com/problems/two-sum/editorial/

Approach 1 — Brute force
  Try 1 · 2026-11-09 · Accepted (after 1 runtime error)
  Check every pair (i, j) with j > i
  Complexity: O(n^2) time, O(1) space

Approach 2 — Better solution
  Try 2 · 2026-11-10 · Accepted
  One pass with a hashmap {value: index}; for each nums[i], check whether
  target - nums[i] was already seen
  Complexity: O(n) time, O(n) space

Next: try 3 — redo from blank, no hints
"""


# ---------- Approach 1: Brute force ----------
class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        for i in range(len(nums)) :
            for j in range(i + 1, len(nums)):#从当前元素的下一个位置开始
                if (nums[i]+ nums[j]== target):
                    return[i,j] #return insted of print
                    
        return[]#return in outer layer


# ---------- Approach 2: Better solution ----------
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}
        for i in range(len(nums)):
            complement = target - nums[i]
            if complement in hashmap:
                return [i, hashmap[complement]]
            hashmap[nums[i]] = i
        # Return an empty list if no solution is found
        return []
