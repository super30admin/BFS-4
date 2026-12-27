from typing import List

class Solution:
    def updateBoard(
        self, board: List[List[str]], click: List[int]
    ) -> List[List[str]]:

        rows, cols = len(board), len(board[0])

        # All 8 possible neighboring directions
        directions = [
            (-1, -1), (-1, 0), (-1, 1),
            (0, -1),           (0, 1),
            (1, -1),  (1, 0),  (1, 1)
        ]

        def dfs(r, c):

            # Check boundaries and skip already revealed cells
            if (
                r < 0 or r >= rows or
                c < 0 or c >= cols or
                board[r][c] != "E"
            ):
                return

            mines = 0

            # Count adjacent mines
            for dr, dc in directions:
                nr, nc = r + dr, c + dc

                if (
                    0 <= nr < rows and
                    0 <= nc < cols and
                    board[nr][nc] == "M"
                ):
                    mines += 1

            # If adjacent mines exist, reveal the count
            # and stop expanding from this cell
            if mines > 0:
                board[r][c] = str(mines)
                return

            # No adjacent mines: reveal as blank
            # Mark before recursion to prevent revisiting
            board[r][c] = "B"

            # Recursively reveal all neighboring empty cells
            for dr, dc in directions:
                dfs(r + dr, c + dc)

        r, c = click

        # Clicking a mine ends the game
        if board[r][c] == "M":
            board[r][c] = "X"
        else:
            dfs(r, c)

        return board


# Time Complexity: O(m * n)
# m is the number of rows.
# n is the number of columns.
# Each empty cell is processed at most once.
# For each cell, we check 8 neighboring positions.
# Overall: O(8 * m * n) = O(m * n).

# Auxiliary Space Complexity: O(m * n)
# In the worst case, the DFS recursion stack can
# contain up to m * n cells.
# No additional visited matrix is required because
# we modify the board in place.