with open("03/input.txt", "r") as file:
    grid = file.readlines()
    for i in range(len(grid)):
        grid[i] = grid[i].strip()
    count = 0

    for y in range(len(grid)):
        for x in range(len(grid[y])):
            for i in range(1, min(len(grid) - y, len(grid[y]) - x)):
                if grid[y][x] == ".":
                    continue
                if grid[y][x+i] == ".":
                    continue
                if grid[y+i][x] == ".":
                    continue
                if grid[y+i][x+i] == "#":
                    count += 1

    print(count)
