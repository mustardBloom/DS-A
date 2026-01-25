"""
https://leetcode.com/problems/subarray-sum-equals-k/description/
Given an array of integers nums and an integer k, return the total number of subarrays whose sum equals to k.

A subarray is a contiguous non-empty sequence of elements within an array.

 

Example 1:

Input: nums = [1,1,1], k = 2
Output: 2
Example 2:


Input: nums = [1,2,3], k = 3
Output: 2
 

Constraints:

1 <= nums.length <= 2 * 104
-1000 <= nums[i] <= 1000
-107 <= k <= 107
"""
from typing import List
from collections import defaultdict
class Solution:
 
    def subarraySum(self, nums: List[int], k: int) -> int:

        mp = defaultdict(int)
        mp[0] = 1  # Important: empty prefix has sum 0
        
        current_sum = 0
        ans = 0
        
        for num in nums:
            current_sum += num
            
            # Check if (current_sum - k) exists in map
            if (current_sum - k) in mp:
                ans += mp[current_sum - k]
            
            # Add current prefix sum to map
            mp[current_sum] += 1
        
        return ans
s = Solution()
print(s.subarraySum([1,1,1], 2))  # Output: 2