
# from collections import deque

# dq = deque()

# # Add
# dq.append(1)       # Add to right  [1]
# dq.appendleft(0)   # Add to left   [0, 1]

# # Remove
# print(dq.pop())           # Remove from right → 1
# print(dq)
# print(dq.popleft())       # Remove from left  → 0
# print(dq)

# # Other useful methods
# dq.rotate(1)       # Rotate right
# dq.rotate(-1)      # Rotate left

from typing import Optional, List
# # Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# def list_to_tree(arr: List[Optional[int]]) -> Optional[TreeNode]:
#     """Convert a list (level-order) to a binary tree."""
#     if not arr or arr[0] is None:
#         return None
    
#     root = TreeNode(arr[0])
#     queue = [root]
#     i = 1
    
#     while queue and i < len(arr):
#         node = queue.pop(0)
        
#         if i < len(arr) and arr[i] is not None:
#             node.left = TreeNode(arr[i])
#             queue.append(node.left)
#         i += 1
        
#         if i < len(arr) and arr[i] is not None:
#             node.right = TreeNode(arr[i])
#             queue.append(node.right)
#         i += 1  
    
#     return root

# from collections import deque

def list_to_tree(arr: List[Optional[int]]) -> Optional[TreeNode]:
    if not arr or arr[0] is None:
        return None
    
    root = TreeNode(arr[0])
    queue = deque([root])  # Use deque for O(1) popleft
    i = 1
    
    while queue and i < len(arr):
        node = queue.popleft()  # ✅ FIFO
        
        if i < len(arr) and arr[i] is not None:
            node.left = TreeNode(arr[i])
            queue.append(node.left)
        i += 1
        
        if i < len(arr) and arr[i] is not None:
            node.right = TreeNode(arr[i])
            queue.append(node.right)
        i += 1
    
    return root  # Don't forget to return!

def tree_to_list(root: Optional[TreeNode]) -> List[Optional[int]]:
    if not root:
        return []
    queue = [root]
    result = []
    while queue:
        node = queue.pop(0)
        if node:
            result.append(node.val)
            queue.append(node.left)
            queue.append(node.right)
        else:
            result.append(None)
    # Remove trailing None values
    while result and result[-1] is None:
        result.pop()
    return result


# from collections import deque

# def bfs(root):
#     queue = deque([root])
#     while queue:
#         node = queue.popleft()  # O(1) ✅
#         # process node




from collections import deque
# BFS template

def bfs(root):
    queue = deque([root])
    while queue:
        node = queue.popleft()   # FIFO - take oldest O(1), for que.pop() is O(n)
        #process node
        print(node.val)
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
root = [4,2,7,1,3]
# bfs(list_to_tree(root))

def dfs(root):
    stack = [root]
    print(stack)
    print(tree_to_list(root))
    while stack:
        node = stack.pop()       # LIFO - take newest
        # print(node.val)
        if node.right:           # Add right first
            stack.append(node.right)
        if node.left:            # So left is on top
            stack.append(node.left)
dfs(list_to_tree(root))







# from collections import defaultdict

# # Default int (0)
# count = defaultdict(int)
# count['a'] += 1  # No KeyError! → {'a': 1}

# # Default list
# groups = defaultdict(list)
# groups['fruit'].append('apple')  # No KeyError!

# # Default set
# graph = defaultdict(set)
# graph['A'].add('B')





# from collections import Counter

# # Count elements
# nums = [1, 1, 2, 3, 3, 3]
# count = Counter(nums)  # Counter({3: 3, 1: 2, 2: 1})

# # Count characters
# count = Counter("hello")  # Counter({'l': 2, 'h': 1, 'e': 1, 'o': 1})

# # Useful methods
# count.most_common(2)      # [(3, 3), (1, 2)] — top 2
# count['a']                # 0 (no KeyError for missing!)
# count.update([1, 1])      # Add more counts
# count.subtract([1])       # Subtract counts

# # Math operations
# a = Counter([1, 2, 2])
# b = Counter([2, 3])
# a + b  # Counter({2: 3, 1: 1, 3: 1})
# a - b  # Counter({1: 1, 2: 1})
# a & b  # Intersection: Counter({2: 1})
# a | b  # Union: Counter({2: 2, 1: 1, 3: 1})