"""
https://leetcode.com/problems/binary-tree-right-side-view/description/?envType=study-plan-v2&envId=leetcode-75

199. Binary Tree Right Side View
Given the root of a binary tree, imagine yourself standing on the right side of it, return the values of the nodes you can see ordered from top to bottom.

Example 1:
Input: root = [1,2,3,null,5,null,4]
Output: [1,3,4]
Explanation:



Example 2:
Input: root = [1,2,3,4,null,null,null,5]
Output: [1,3,4,5]
Explanation:



Example 3:
Input: root = [1,null,3]
Output: [1,3]

Example 4:
Input: root = []
Output: []

 

Constraints:

The number of nodes in the tree is in the range [0, 100].
-100 <= Node.val <= 100"""
from typing import Optional, List
from collections import deque
# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def list_to_tree(arr: List[Optional[int]]) -> Optional[TreeNode]:
    """Convert a list (level-order) to a binary tree."""
    if not arr or arr[0] is None:
        return None
    
    root = TreeNode(arr[0])
    queue = [root]
    i = 1
    
    while queue and i < len(arr):
        node = queue.pop(0)
        
        if i < len(arr) and arr[i] is not None:
            node.left = TreeNode(arr[i])
            queue.append(node.left)
        i += 1
        
        if i < len(arr) and arr[i] is not None:
            node.right = TreeNode(arr[i])
            queue.append(node.right)
        i += 1
    
    return root
####################################################################################
####################################################################################
class Solution:
        def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
            dq = deque()
            if not root: return []
            dq.append(root)
            ans = []
            while dq:
                n = len(dq) #lengh of dq is changing all the way
                ans.append(dq[0].val)
                # print("current nodes in this queue: ", [nd.val for nd in dq])
                for i in range(n):
                    cur = dq.popleft()
                    # print("pop: ", cur.val)
                    if cur.right:
                        dq.append(cur.right)
                    if cur.left:
                        dq.append(cur.left)
            return ans

s = Solution()
# tree = list_to_tree([1,2,3,None,5,None,4])
# print(s.rightSideView(tree))  # Output: [1,3,4]
tree = list_to_tree([1,2,3,4,None,None,None,5])
print(s.rightSideView(tree))  # Output: [1,3,4,5

"""
Refined Explanation:
This is a BFS (level-order traversal) approach with a twist—we process nodes right-to-left instead of left-to-right.

1. Initialize a deque with the root node
2. For each level:

1) Record the first element in the deque (this is the rightmost node of that level)
2) Process all nodes at this level: pop from left, then add right child first, then left child


3. Repeat until the deque is empty
4. Return the collected rightmost values

Why it works: By adding right children before left children, the first node we see at each new level is always the rightmost one—exactly what we need for the right side view.
Time: O(n) — visit each node once
Space: O(w) — where w is the max width of the tree

Quick tip for interviews: You could also mention the alternative approach—standard left-to-right BFS where you take the last element of each level instead of the first. Both work!"""


# <-----