class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        # Get the dimensions of the matrix
        rows = len(grid)
        cols = len(grid[0])

        # DFS explores an entire connected island
        def dfs(r, c):

            # Stop if the position is outside the matrix
            if r < 0 or c < 0 or r >= rows or c >= cols:
                return

            # Stop if the cell is water or already visited
            if grid[r][c] == "0":
                return

            # Mark the current cell as visited
            grid[r][c] = "0"

            # Recursively explore all four neighbors
            dfs(r, c + 1)  # Right
            dfs(r + 1, c)  # Down
            dfs(r, c - 1)  # Left
            dfs(r - 1, c)  # Up

        # Count the number of islands
        count = 0

        # Examine every cell in the matrix
        for r in range(rows):
            for c in range(cols):

                # Discover an unvisited island
                if grid[r][c] == "1":

                    # Count the island once
                    count += 1

                    # Mark the entire island as visited
                    dfs(r, c)

        return count
        
        
            
                
        