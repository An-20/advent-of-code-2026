with open("input.txt") as file:
    grid = [x.strip() for x in file.readlines()]


n = 0
for y in range(len(grid)):
    for x1 in range(len(grid[0])):
        if grid[y][x1] != "#":
            continue
        for x2 in range(x1 + 1, len(grid[0])):
            if grid[y][x2] != "#":
                continue
            sidelen = x2 - x1
            y2 = y + sidelen
            if y2 >= len(grid):
                continue
            if grid[y2][x1] != "#" or grid[y2][x2] != "#":
                continue
            n += 1

print(n)
