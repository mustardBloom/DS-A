"""
https://leetcode.com/problems/move-zeroes/description/?envType=study-plan-v2&envId=leetcode-75

283. Move Zeroes
Given an integer array nums, move all 0's to the end of it while maintaining the relative order of the non-zero elements.

Note that you must do this in-place without making a copy of the array.


Example 1:
Input: nums = [0,1,0,3,12]
Output: [1,3,12,0,0]
Example 2:
Input: nums = [0]
Output: [0]
 
Constraints:

1 <= nums.length <= 104
-231 <= nums[i] <= 231 - 1
 
Follow up: Could you minimize the total number of operations done?
"""
from typing import List
class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        #slow pointer move only when swaps, faster pointer always move, and swaps when it meets non-Zero
        slow, fast = 0, 0
        for fast in range(len(nums)):
            if nums[fast] != 0:
                nums[slow], nums[fast] = nums[fast], nums[slow]
                slow += 1
            


        # #brute force: a new array to store non zero elements, and append 0 to the end
        # #step1: create new array with non-zeros
        # a = [num for num in nums if num!=0]
        # #step2: add zeros to fill the rest
        # a += [0]*(len(nums)-len(a))
        # return a


        #two pointers: one to track the position of non-zero elements, another to traverse the array
        # j = 0 #pointer for non-zero elements
        # for i in range(len(nums)):
        #     if nums[i]!=0:
        #         nums[j] = nums[i]
        #         j+=1


        # a = []
        # for num in nums:
        #     if num != 0:
        #         a.append(num)
        # l = len(nums) - len(a)
        # for i in range(l):
        #     a.append(0)
        # return a
nums = [0,1,0,3,12]
s = Solution()
s.moveZeroes(nums)
print(nums)
        

        
"""
List Comprehension 是什么？
就是把 for 循环压缩成一行：
# 普通写法
result = []
for x in items:
    if condition:
        result.append(x)

# List Comprehension
result = [x for x in items if condition]
######################################################################################

你的写法 (Substitute, No Swap)
pythonj = 0  # pointer for non-zero elements
for i in range(len(nums)):
    if nums[i] != 0:
        nums[j] = nums[i]
        j += 1

# ⚠️ 还需要一步！Fill remaining with zeros
for i in range(j, len(nums)):
    nums[i] = 0

Dry Run 对比
nums = [0, 1, 0, 3, 12]
你的写法 (Substitute)
Stepinums[i]ActionjArray100skip0[0,1,0,3,12]211nums[0]=11[1,1,0,3,12]320skip1[1,1,0,3,12]433nums[1]=32[1,3,0,3,12]5412nums[2]=123[1,3,12,3,12]
After first loop: [1, 3, 12, 3, 12] ← 后面有垃圾数据！
需要第二个循环：
pythonfor i in range(j, len(nums)):  # range(3, 5)
    nums[i] = 0
Final: [1, 3, 12, 0, 0] ✅

Swap 写法
Stepinums[i]ActionjArray100skip0[0,1,0,3,12]211swap(0,1)1[1,0,0,3,12]320skip1[1,0,0,3,12]433swap(1,3)2[1,3,0,0,12]5412swap(2,4)3[1,3,12,0,0]
Final: [1, 3, 12, 0, 0] ✅ 一个循环搞定！

两种方法对比
方面Substitute (你的)Swap (标准)循环次数2 个 for 循环1 个 for 循环时间复杂度O(n)O(n)空间复杂度O(1) ✅O(1) ✅代码简洁稍长更短

完整代码对比
你的写法 (Substitute) - 需要两个循环
pythondef moveZeroes(nums):
    j = 0
    for i in range(len(nums)):
        if nums[i] != 0:
            nums[j] = nums[i]
            j += 1
    
    # 必须有这一步！
    for i in range(j, len(nums)):
        nums[i] = 0
Swap 写法 - 只需一个循环
pythondef moveZeroes(nums):
    j = 0
    for i in range(len(nums)):
        if nums[i] != 0:
            nums[j], nums[i] = nums[i], nums[j]  # Swap!
            j += 1
```

---

## 为什么 Swap 不需要第二个循环？

因为 swap 会把 **零换到后面去**：
```
[0, 1, 0, 3, 12]
    ↓ swap(0,1)
[1, 0, 0, 3, 12]  ← 0 被换到后面了！
```

而 substitute 只是**覆盖**，不管原来的值：
```
[0, 1, 0, 3, 12]
    ↓ nums[0] = 1
[1, 1, 0, 3, 12]  ← 原来的 0 没了，但后面有垃圾！

一句话总结

Substitute = 需要 2 个循环（覆盖 + 填零）
Swap = 只需 1 个循环（自动把零换到后面）

两种都是 O(n) 时间 O(1) 空间，面试都可以用！但 Swap 更优雅 ✨
"""