class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        # Get the dimensions of the matrix.
        rows = len(grid)
        cols = len(grid[0])

        # DFS returns the number of unvisited land cells
        # discovered from position (r, c).
        def dfs(r, c):

            # Base case 1: Outside the matrix.
            # Invalid positions contribute 0 to the area.
            if r < 0 or r >= rows or c < 0 or c >= cols:
                return 0

            # Base case 2: Water or previously visited land.
            # These cells also contribute 0 to the area.
            if grid[r][c] == 0:
                return 0

            # Mark the current cell as visited BEFORE recursion.
            # Prevents infinite recursion and double-counting.
            grid[r][c] = 0

            # Count the current land cell itself.
            count = 1

            # Explore all four neighboring cells.
            # Accumulate the areas returned by recursive calls.
            count += dfs(r + 1, c)  # Down
            count += dfs(r - 1, c)  # Up
            count += dfs(r, c + 1)  # Right
            count += dfs(r, c - 1)  # Left

            # Return the total area discovered by this DFS call.
            return count

        # Store the maximum island area found so far.
        # Start at 0 in case the grid contains no islands.
        count = 0

        # Traverse every cell to discover separate islands.
        for r in range(rows):
            for c in range(cols):

                # Unvisited land indicates a new island.
                if grid[r][c] == 1:

                    # DFS explores the entire island and returns its area.
                    # Compare it with the largest previous island.
                    count = max(count, dfs(r, c))

        # Return the largest island area.
        return count