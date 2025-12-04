# ALGORITHMIC GRID PATH OPTIMIZER
# Uses Depth First Search (DFS) & Backtracking

class GridSolver:
    def exist(self, board, word):
        self.rows = len(board)
        self.cols = len(board[0])
        self.board = board
        self.word = word
        # Using a Set for O(1) lookup efficiency
        self.visited = set()

        for r in range(self.rows):
            for c in range(self.cols):
                if self.dfs(r, c, 0): return True
        return False

    def dfs(self, r, c, i):
        # 1. Base Case: Win Condition
        if i == len(self.word):
            return True
        
        # 2. Base Case: Fail Conditions (Bounds, Visited, Mismatch)
        if (r < 0 or c < 0 or r >= self.rows or c >= self.cols or 
            (r, c) in self.visited or 
            self.board[r][c] != self.word[i]):
            return False

        # 3. Mark Path (Enter Node)
        self.visited.add((r, c))

        # 4. Recursion (Explore Neighbors)
        res = (self.dfs(r+1, c, i+1) or 
               self.dfs(r-1, c, i+1) or 
               self.dfs(r, c+1, i+1) or 
               self.dfs(r, c-1, i+1))

        # 5. Backtracking (Leave Node & Cleanup)
        self.visited.remove((r, c))

        return res

# --- DRIVER CODE ---
if __name__ == "__main__":
    solver = GridSolver()
    
    # Test Data
    grid = [
        ['A', 'B', 'C', 'E'],
        ['S', 'F', 'C', 'S'],
        ['A', 'D', 'E', 'E']
    ]
    target_word = "ABCCED"
    
    print(f"Searching for: {target_word}")
    result = solver.exist(grid, target_word)
    
    if result:
        print(">> STATUS: Path Found (Success)")
    else:
        print(">> STATUS: Path Not Found (Failed)")
