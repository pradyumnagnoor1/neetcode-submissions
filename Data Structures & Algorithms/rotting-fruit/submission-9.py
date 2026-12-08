from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        directions = [(1,0), (-1,0), (0, 1), (0,-1)]
        ROWS, COLS = len(grid), len(grid[0])
        minutes = 0
        fresh_fruits = 0
        q = deque()


        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 2:
                    q.append((r,c))

                elif grid[r][c] == 1:
                    fresh_fruits += 1


        while q and fresh_fruits > 0:
            for _ in range(len(q)):
                r, c = q.popleft()

                for dr, dc in directions:
                    nr = r + dr
                    nc = c + dc

                    if 0 <= nr < ROWS and 0 <= nc < COLS and grid[nr][nc] == 1:
                       
                        grid[nr][nc] = 2
                        q.append((nr,nc))
                        fresh_fruits -= 1

            minutes += 1

        if fresh_fruits == 0:
            return minutes
        else:
            return -1 




        




        