from copy import deepcopy

grid = []

with open("09/input.txt", "r") as input:
    for line in input:
        grid.append(list(line.strip()))

def print_v(v):
    for row in v:
        for t in row:
            print(t, end="")
        print()

TOP_C = "|JL"
BOT_C = "|7F"
LEFT_C = "-J7"
RIGHT_C = "-LF"

def check(x, y, tile):
    if tile in TOP_C:
        if y == 0 or grid[y-1][x] not in BOT_C + ".":
            return False
    else:
        if y != 0 and grid[y-1][x] in BOT_C:
            return False

    if tile in BOT_C:
        if y == len(grid) - 1 or grid[y+1][x] not in TOP_C + ".":
            return False
    else:
        if y != len(grid) - 1 and grid[y+1][x] in TOP_C:
            return False

    if tile in LEFT_C:
        if x == 0 or grid[y][x-1] not in RIGHT_C + ".":
            return False
    else:
        if x != 0 and grid[y][x-1] in RIGHT_C:
            return False

    if tile in RIGHT_C:
        if x == len(grid[0]) - 1 or grid[y][x+1] not in LEFT_C + ".":
            return False
    else:
        if x != len(grid[0]) - 1 and grid[y][x+1] in LEFT_C:
            return False
    return True


def solve():
    global grid
    for y in range(len(grid)):
        for x in range(len(grid[0])):
            if grid[y][x] != ".":
                continue
            for tile in "|-7FJL":
                if check(x, y, tile):
                    # INFO: I'm in love with backtracking
                    grid[y][x] = tile
                    solve()
                    grid[y][x] = "."
            print("I'm stuck")
            print_v(grid)
            print()
            return
    print("Finished")
    print_v(grid)

# solve()
print_v(grid)
if sum(l := [check(0, 0, t) for t in "|-7FJL"]) == 1:
    print(l)
    print(l.index(True))
    print("|-7FJL"[l.index(True)])

n_grid = deepcopy(grid)
changed = True
while changed:
    changed = False
    for y in range(len(grid)):
        for x in range(len(grid[0])):
            if grid[y][x] != ".":
                continue
            # INFO: I use walrus operator, because i'm EVIL
            if sum(l := [check(x, y, t) for t in "|-7FJL"]) == 1:
                n_grid[y][x] = "|-7FJL"[l.index(True)]
                changed = True
    grid = deepcopy(n_grid)

print_v(grid)

menu = {
        "|": 2,
        "-": 3,
        "F": 5,
        "7": 7,
        "L": 11,
        "J": 13
        }

def calculate_costs(grid):
    cost = 0
    for y in range(len(grid)):
        for x in range(len(grid[0])):
            cost += (1 + y + 1000 * x) * menu.get(grid[y][x], 0)
    return cost

print(calculate_costs(grid))

