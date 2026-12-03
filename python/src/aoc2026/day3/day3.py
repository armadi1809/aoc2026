def count_squares(grid):
    height = len(grid)
    width = len(grid[0])
    count = 0

    for y in range(height):
        for x in range(width):
            if grid[y][x] != '#':
                continue

            max_size = min(width - x - 1, height - y - 1)

            for s in range(1, max_size + 1):
                if (grid[y][x + s] == '#' and
                    grid[y + s][x] == '#' and
                    grid[y + s][x + s] == '#'):
                    count += 1

    return count

def count_squares_rotated(grid):
    points = {
        (x, y)
        for y, row in enumerate(grid)
        for x, cell in enumerate(row)
        if cell == '#'
    }

    count = 0

    for x1, y1 in points:
        for x2, y2 in points:
            if (x1, y1) == (x2, y2):
                continue

            dx = x2 - x1
            dy = y2 - y1

            c = (x1 - dy, y1 + dx)
            d = (x2 - dy, y2 + dx)

            if c in points and d in points:
                count += 1

    return count // 4

file = open("input.txt")
grid = [line.strip() for line in file.readlines()]

print("Part 1: ", count_squares(grid))
print("Part 2: ", count_squares_rotated(grid))