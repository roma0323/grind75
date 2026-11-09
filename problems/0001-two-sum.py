"""
#1 Two Sum · Easy · Array / Hash
Try 1 · 2026-11-09 · Accepted (after 1 runtime error)
Approach: brute force, check every pair (i, j) with j > i
Complexity: O(n^2) time, O(1) space
Next: try 2 — get it to O(n)
"""
class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        for i in range(len(nums)) :
            for j in range(i + 1, len(nums)):#从当前元素的下一个位置开始
                if (nums[i]+ nums[j]== target):
                    return[i,j] #return insted of print
                    
        return[]#return in outer layer
