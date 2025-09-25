from typing import List

def generate_spiral_matrix(matrix: List[List[int]], start_row: int, start_col: int) -> List[int]:
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]  # East, South, West, North
    direction_index = 0
    result = []

    n = len(matrix)
    m = len(matrix[0])
    total_elements = n * m

    while len(result) < total_elements:
        result.append(matrix[start_row][start_col])

        # Mark the visited cell as -1
        matrix[start_row][start_col] = -1

        # Move to the next cell in the current direction
        next_row = start_row + directions[direction_index][0]
        next_col = start_col + directions[direction_index][1]

        # If the next cell is outside the grid or already visited, change direction
        if next_row < 0 or next_row >= n or next_col < 0 or next_col >= m or matrix[next_row][next_col] == -1:
            direction_index = (direction_index + 1) % 4
            next_row = start_row + directions[direction_index][0]
            next_col = start_col + directions[direction_index][1]

        # Update the current position
        start_row, start_col = next_row, next_col

    return result


rows, cols = map(int, input().split())
grid = [[int(x) for x in input().split()] for i in range(rows)]

start_row = int(input())
start_col = int(input())
spiral_matrix = generate_spiral_matrix(grid, start_row, start_col)
print(spiral_matrix)
