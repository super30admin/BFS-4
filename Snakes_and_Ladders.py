# Time Complexity : O(MN)
# Space Complexity : O(MN)
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this : No

# Your code here along with comments explaining your approach
# Using BFS Approach
# First we need to flatten the array to result
# Then use a queue size to get the min moves
# Then check for the rolled dice from 1 to 6 we will add to node + j
# Check if the value in flattened array is -1 or else
# Add that to queue and visited if -1 and not in visited
# If not -1 then add the end node in visited and queue
# Return moves if node reaches the end m*n
#In the end return -1

class Solution:
    def snakesAndLadders(self, board: list[list[int]]) -> int:
        m = len(board)
        n = len(board[0])
        result = [0]
        row = m - 1
        col = 0
        while row  >= 0 and col < n:
            while row  >= 0 and col < n:
                result.append(board[row][col])
                col += 1
            row -= 1
            col = n - 1
            while row >= 0 and col >= 0:
                result.append(board[row][col])
                col -= 1
            row -= 1
            col = 0
        queue = deque()
        visited = set()
        queue.append(1)
        visited.add(1)
        moves = 0
        while queue:
            size = len(queue)
            for i in range(size):
                node = queue.popleft()
                if node == m*n:
                    return moves
                for j in range(1,7):
                    nextNode = node + j
                    if nextNode > m*n:
                        break
                    if result[nextNode] != -1:
                        nextNode = result[nextNode]
                    if nextNode not in visited:
                        queue.append(nextNode)
                        visited.add(nextNode)
            moves += 1
        return -1
