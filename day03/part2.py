with open("input.txt") as file:
    grid = [x.strip() for x in file.readlines()]


def has(x, y):
    if not (0 <= x < len(grid[0]) and 0 <= y < len(grid)):
        return False
    return grid[y][x] == "#"


n = 0
# yup, thats right, an even bigger for loop stack
for y1 in range(len(grid)):
    for x1 in range(len(grid[0])):
        if grid[y1][x1] != "#":
            continue
        for y2 in range(y1, len(grid)):
            for x2 in range(x1 + 1, len(grid[0])):
                if grid[y2][x2] != "#":
                    continue
                dy = y2 - y1
                dx = x2 - x1
                (x3, y3) = (x1 - dy, y1 + dx)
                (x4, y4) = (x2 - dy, y2 + dx)
                if not (has(x3, y3) and has (x4, y4)):
                    continue
                n += 1

print(n)
