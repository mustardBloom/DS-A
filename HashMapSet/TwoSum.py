"""
https://leetcode.com/problems/two-sum/description/
1. Two Sum

Given an array of integers nums and an integer target, return indices of the two numbers such that they add up to target.

You may assume that each input would have exactly one solution, and you may not use the same element twice.

You can return the answer in any order.

 

Example 1:

Input: nums = [2,7,11,15], target = 9
Output: [0,1]
Explanation: Because nums[0] + nums[1] == 9, we return [0, 1].
Example 2:

Input: nums = [3,2,4], target = 6
Output: [1,2]
Example 3:

Input: nums = [3,3], target = 6
Output: [0,1]
 

Constraints:

2 <= nums.length <= 104
-109 <= nums[i] <= 109
-109 <= target <= 109
Only one valid answer exists.
 

Follow-up: Can you come up with an algorithm that is less than O(n2) time complexity?
"""

from typing import List
# class Solution:
#     def twoSum(self, nums: List[int], target: int) -> List[int]:
#         mp = {}
#         for i, num in enumerate(nums):
#             complement = target - num
#             if complement in mp:
#                 v = mp[complement]
#                 return [v, i]
#             mp[num] = i
#         return []
class Solution:
    def twoSum(self, num: List[int], target: int)-> List[int]:
        mp = {}
        for i, n in enumerate(num):
            k = target - n
            if k in mp:
                return [mp[k], i]
            mp[n] = i
        return []
    
s = Solution()
nums = [2,7,11,15,1,8]
target = 9  
print(s.twoSum(nums, target))


"""
Refined Explanation:
This is a hash map (dictionary) approach to find two numbers that sum to the target.

1. Create an empty hash map to store {value: index}
2. For each number in the list:

        Calculate the complement: target - current_number
        If the complement exists in the hash map → we found the pair, return both indices
        Otherwise, add {current_number: index} to the hash map


3. The hash map lets us check for the complement in O(1) time

Why it works: For each number, we ask "Have I already seen the number that would complete this pair?" The hash map remembers all previously seen numbers and their positions.
Time: O(n) — single pass through the array
Space: O(n) — hash map stores up to n elements

"""






