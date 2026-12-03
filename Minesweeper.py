# Time Complexity : O(MN)
# Space Complexity : O(MN)
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this : No

# Your code here along with comments explaining your approach
# Using BFS Approach

class Solution:
    def updateBoard(self, board: List[List[str]], click: List[int]) -> List[List[str]]:
        m = len(board)
        n = len(board[0])
        queue = deque()
        queue.append((click[0],click[1]))
        dirs = {(0,1), (1,0), (0,-1), (-1,0), (-1,-1), (1,1), (-1,1), (1,-1)}
        while queue:
            row, col = queue.popleft()
            if board[row][col] == "M":
                board[row][col] = "X"
                return board
            count = 0
            if board[row][col] == "E":
                for dir in dirs:
                    r = row + dir[0]
                    c = col + dir[1]
                    if r >= 0 and r < m and c >= 0 and c < n and board[r][c] == "M":
                        count += 1
                if count > 0:
                    board[row][col] = str(count)
                else:
                    board[row][col] = "B"
                    for dir in dirs:
                            r = row + dir[0]
                            c = col + dir[1]
                            if r >= 0 and r < m and c >= 0 and c < n:
                                queue.append((r,c))
        return board
                

                