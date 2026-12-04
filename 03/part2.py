# HACK: This isn't robust enought!
# In the question it wasn't stated, that the grid is a square.
# Simple fix with checking len for every row invidually should work.

with open("03/input.txt", "r") as file:
    grid = file.readlines()
    n = len(grid)
    for i in range(n):
        grid[i] = grid[i].strip()
    count = 0

    for y in range(n):
        for x in range(n):
            for horz in range(1, min(n - y, n - x)):
                for vert in range(min(x + 1, n - y - horz)):
                    # INFO: 
                    # O-v-#-hor-O    x, y
                    # |   |     | 
                    # |   |    vert
                    # h   |     | 
                    # |   |-----#    x+h, y+v
                    # |   |     | 
                    # #---|     |    x-v, y+h
                    # |   |     h
                    # v   |     | 
                    # |   |     | 
                    # O--h--#-v-O    x+h-v, y+h+v

                    if grid[y][x] == ".": # NW
                        continue
                    if grid[y+vert][x+horz] == ".": # NE
                        continue
                    if grid[y+horz][x-vert] == ".": # SW
                        continue
                    if grid[y+horz+vert][x+horz-vert] == "#": # SE
                        count += 1

    print(count)

