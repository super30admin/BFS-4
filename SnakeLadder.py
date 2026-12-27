from typing import List
from collections import deque

class Solution:
    def snakesAndLadders(self, board: List[List[int]]) -> int:

        n = len(board)
        target = n * n

        # Convert a square number into matrix coordinates
        def getPosition(square):

            # Row number counted from the bottom
            row_from_bottom = (square - 1) // n

            # Column position before adjusting direction
            col = (square - 1) % n

            # Convert to actual matrix row
            row = n - 1 - row_from_bottom

            # Reverse column for right-to-left rows
            if row_from_bottom % 2 == 1:
                col = n - 1 - col

            return row, col

        # Queue stores (current square, number of dice rolls)
        queue = deque([(1, 0)])

        # Prevent revisiting the same square
        visited = {1}

        while queue:

            square, moves = queue.popleft()

            # Reached the destination
            if square == target:
                return moves

            # Explore all 6 possible dice outcomes
            for dice in range(1, 7):

                next_square = square + dice

                # Cannot move beyond the final square
                if next_square > target:
                    break

                # Convert square number to matrix coordinates
                r, c = getPosition(next_square)

                # Follow a snake or ladder if present
                if board[r][c] != -1:
                    next_square = board[r][c]

                # Visit each destination only once
                if next_square not in visited:

                    visited.add(next_square)

                    queue.append((next_square, moves + 1))

        # Destination is unreachable
        return -1


# Time Complexity: O(n^2)
# The board contains n^2 squares.
# Each square is added to the BFS queue at most once.
# For every square, we explore at most 6 dice outcomes.
# Converting a square to matrix coordinates takes O(1).
# Overall: O(6 * n^2) = O(n^2).

# Auxiliary Space Complexity: O(n^2)
# The visited set can store up to n^2 squares.
# The BFS queue can contain up to n^2 squares.
# Overall: O(n^2) + O(n^2) = O(n^2).