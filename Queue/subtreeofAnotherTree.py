"""
https://leetcode.com/problems/subtree-of-another-tree/description/
572. Subtree of Another Tree

Given the roots of two binary trees root and subRoot, return true if there is a subtree of root with the same structure and node values of subRoot and false otherwise.

A subtree of a binary tree tree is a tree that consists of a node in tree and all of this node's descendants. The tree tree could also be considered as a subtree of itself.

 

Example 1:
Input: root = [3,4,5,1,2], subRoot = [4,1,2]
Output: true

Example 2:
Input: root = [3,4,5,1,2,null,null,null,null,0], subRoot = [4,1,2]
Output: false
 

Constraints:

The number of nodes in the root tree is in the range [1, 2000].
The number of nodes in the subRoot tree is in the range [1, 1000].
-104 <= root.val <= 104
-104 <= subRoot.val <= 104
"""

from typing import Optional, List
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
####################################################################################
class Solution:
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not root and not subRoot:
            return True
        if not root or not subRoot:
            return False
        
        def isIdentical(root: TreeNode, subRoot: TreeNode):
            if not root and not subRoot:
                return True
            if not root or not subRoot:
                return False
            
            if root.val != subRoot.val:
                return False
            return isIdentical(root.left, subRoot.left) and isIdentical(root.right, subRoot.right)
        
        
        if isIdentical(root, subRoot): return True
            
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)

# Test cases
root_list = [3,4,5,1,2]
subRoot_list = [4,1,2]
root = list_to_tree(root_list)
subRoot = list_to_tree(subRoot_list)
s = Solution()
print(s.isSubtree(root, subRoot))  # Expected: True

# Test case 2
root_list2 = [3,4,5,1,2,None,None,None,None,0]
subRoot_list2 = [4,1,2]
root2 = list_to_tree(root_list2)
subRoot2 = list_to_tree(subRoot_list2)
print(s.isSubtree(root2, subRoot2))  # Expected: False


"""
Time Complexity: O(n * m)(n = root nodes, m = subRoot nodes)

Space Complexity: O(h)(Recursive stack)
"""