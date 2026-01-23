"""
https://leetcode.com/problems/top-k-frequent-elements/description/
347. Top K Frequent Elements

Given an integer array nums and an integer k, return the k most frequent elements. You may return the answer in any order.

 
Example 1:

Input: nums = [1,1,1,2,2,3], k = 2

Output: [1,2]

Example 2:

Input: nums = [1], k = 1

Output: [1]

Example 3:

Input: nums = [1,2,1,2,1,2,3,1,3,2], k = 2

Output: [1,2]

 

Constraints:

1 <= nums.length <= 105
-104 <= nums[i] <= 104
k is in the range [1, the number of unique elements in the array].
It is guaranteed that the answer is unique.
 

Follow up: Your algorithm's time complexity must be better than O(n log n), where n is the array's size.
"""

import heapq
class Solution:
#     def topKFrequent(self, nums: List[int], k: int) -> List[int]:
#Method 1: Heap (Min Heap)

# Time
# Counting: O(n)
# Heap ops:
# m unique elements
# each push/pop: O(log k)
# ➡️ Total: O(n log k)
# Space
# Frequency map: O(n)
# Heap: O(k)
# ➡️ Total: O(n)

    def topKFrequent(self,nums, k):
        freq = {}
        for n in nums:
            freq[n] = freq.get(n, 0) + 1

        heap = []

        for num, count in freq.items():
            heapq.heappush(heap, (count, num))
            if len(heap) > k:
                heapq.heappop(heap)
        # for count, num in heap:
        #     return num
        return [num for count, num in heap]



#Method 2: Bucket Sort (Queue-like buckets)
    def topKFrequent2(self,nums, k):
        freq = {}
        for n in nums:
            freq[n] = freq.get(n, 0) + 1
    # 2. Create buckets: index = frequency
        buckets = [[] for _ in range(len(nums) + 1)]
        for num, count in freq.items():
            buckets[count].append(num)
    # 3. Collect top k from high frequency to low
        res = []
        for i in range(len(buckets) - 1, 0, -1):
            for num in buckets[i]:
                res.append(num)
                if len(res) == k:
                    return res

#Method 3: Sorting (Stack-like thinking, simplest)
    def topKFrequent3(self, nums, k):
        freq = {}
        for n in nums:
            freq[n] = freq.get(n, 0) + 1

        sorted_items = sorted(freq.items(), key=lambda x: x[1], reverse=True)
        return [num for num, count in sorted_items[:k]]

s = Solution()
print(s.topKFrequent3([1,1,1,2,2,3], 2))