"""
https://leetcode.com/problems/maximum-average-subarray-i/
643. Maximum Average Subarray I
You are given an integer array nums consisting of n elements, and an integer k.

Find a contiguous subarray whose length is equal to k that has the maximum average value and return this value. Any answer with a calculation error less than 10-5 will be accepted.

 

Example 1:

Input: nums = [1,12,-5,-6,50,3], k = 4
Output: 12.75000
Explanation: Maximum average is (12 - 5 - 6 + 50) / 4 = 51 / 4 = 12.75
Example 2:

Input: nums = [5], k = 1
Output: 5.00000
 

Constraints:

n == nums.length
1 <= k <= n <= 105
-104 <= nums[i] <= 104


"""

from typing import List
class Solution:
    def findMaxAverage(self, nums: List[int], k: int) -> float:
        window = sum(nums[:k])
        max_sum = float("-inf")
        if len(nums) <= k:
            return sum(nums)/k
        max_sum = window
        for i in range(k,len(nums)):
            window = window - nums[i-k] + nums[i]
            max_sum = max(max_sum, window)

        return max_sum/k

print(Solution().findMaxAverage([1,12,-5,-6,50,3], 4))


"""
Refined Explanation:
This is a sliding window approach to find the maximum average of a subarray of size k.

Initialize the window sum with the sum of the first k elements
Set max_sum = window as our initial maximum
Slide the window from index k to the end:

Update window: subtract the leftmost element (nums[i-k]), add the new right element (nums[i])
Update max_sum if current window is larger


Return max_sum / k

Why it works: Instead of recalculating the sum of k elements every time, we just adjust by one element—remove the old left, add the new right.
Time: O(n) — single pass
Space: O(1) — only storing two variables

Interview script (how to say it naturally):

"I'll use a sliding window approach. First, I calculate the sum of the first k elements as my initial window. Then I slide the window one position at a time—subtracting the element that's leaving on the left and adding the new element on the right. I keep track of the maximum sum seen so far, and finally return that divided by k."


Even shorter version:

"Sliding window—initialize with sum of first k elements, then slide right by removing one from the left and adding one from the right, tracking the max along the way."
"""
