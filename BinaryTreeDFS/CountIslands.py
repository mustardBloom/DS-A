"""
2D array, 1 = land, 0 = water
[
    [1, 1, 0, 0, 0],
    [1, 1, 0, 0, 1],
    [1, 0, 1, 0, 0]
]
island = connecting lands

count number of island = 3
"""

"""
DFS: preorder , inorder, postorder (traversal)
BFS: layer by layer
"""
def countIslands(grid):
    count = 0
    if not grid:
        return 0
        
    rows , cols = len(grid), len(grid[0])
    def dfs(r,c):
        if r<0 or r>= rows or c<0 or c>= cols or grid[r][c] == 0:
            return 
        
        #mark current cell to sea
        grid[r][c] = 0
        
        dfs(r+1,c ) #down
        dfs(r-1,c ) #up
        dfs(r, c+1) #right
        dfs(r, c-1) # left
    
    
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 1:
                count +=1
                dfs(r,c)
    return count

grid = [
    [1, 1, 0, 0, 0],
    [1, 1, 0, 0, 1],
    [1, 0, 1, 0, 0]
]
print(countIslands(grid))

"""
Refined Explanation:
This is a DFS flood-fill approach to count connected components in a 2D grid.

Iterate through every cell in the grid
When we find a land cell (1):

Increment the island count
Use DFS to sink the entire island—mark all connected land cells as water (0)


The DFS explores all 4 directions (up, down, left, right) recursively
By "sinking" visited land, we avoid counting the same island twice
Return the total count

Why it works: Each time we encounter an unvisited 1, it must be a new island. The DFS then marks all connected 1s as visited (by setting them to 0), so we never recount them.
Time: O(m × n) — visit each cell at most twice (once in loop, once in DFS)
Space: O(m × n) — worst case recursion depth if entire grid is land

For interviews, you might also mention:

Alternative: BFS with a queue instead of DFS recursion
Trade-off: DFS is simpler to write but can stack overflow on very large grids; BFS uses explicit queue
Optimization: Could use a separate visited set instead of modifying the input grid, if mutation is not allowed


One-liner summary:

"Scan the grid; when we hit land, count it and DFS to sink the whole island so we don't double-count."
"""