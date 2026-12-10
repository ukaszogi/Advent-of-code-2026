import sys
from typing import Literal

from part1 import calculate_costs, check, fill_certain, print_v

input = [
"..........",
".|.F..|...",
"..|....-..",
"...L.F-..J",
"L...#...-.",
".....-...|",
"..7#L..|..",
"|.........",
"..||..-.-.",
"..........",
        ]

grid = []

# with open("09/input.txt", "r") as input:
for line in input:
    grid.append(list(line.strip()))

TOP_C = "|JL"
BOT_C = "|7F"
LEFT_C = "-J7"
RIGHT_C = "-LF"

fill_certain(grid)
print_v(grid)

# INFO: At this point grid is the solution for part1 - the maximal confident solution
# From now on we search the solution of a single cycle using UnionTree from Kruskal's

parent = [[[(y, x, z) for z in range(2)] for x in range(len(grid[0]))] for y in range(len(grid))]

def prnt(y, x, z) -> tuple[int, int, Literal[0, 1]]:
    return parent[y][x][z]

def root(y, x, z, compress = False) -> tuple[int, int, Literal[0, 1]]:
    r = prnt(y, x, z)
    while r != prnt(*r):
        r = prnt(*r)
    if compress:
        parent[y][x][z] = r
    return r

def ends(x: int, y: int, tile) -> tuple[tuple[int, int, Literal[0, 1]], tuple[int, int ,Literal[0, 1]]]:
    match tile:
        case "|":
            return (y, x, 1), (y-1, x, 1)
        case "-":
            return (y, x, 0), (y, x-1, 0)
        case "7":
            return (y, x, 1), (y, x-1, 0)
        case "J":
            return (y-1, x, 1), (y, x-1, 0)
        case "F":
            return (y, x, 1), (y, x, 0)
        case "L":
            return (y, x, 0), (y-1, x, 1)
        case _:
            raise ValueError

def same_root(x, y, tile) -> bool:
    end1, end2 = ends(x, y, tile)
    return root(*end1) == root(*end2)

def fill_parent():
    for y in range(len(grid)):
        for x in range(len(grid[0])):
            tile = grid[y][x]
            if tile not in "|-7FJL":
                continue

            if not same_root(x, y, tile):
                end1, end2 = ends(x, y, tile)
                r1, r2 = root(*end1, compress=True), root(*end2, compress=True)
                parent[r1[0]][r1[1]][r1[2]] = r2

fill_parent()
print_v(parent)

def solve():
    global grid, parent
    for y in range(len(grid)):
        for x in range(len(grid[0])):
            if grid[y][x] != ".":
                continue
            for tile in "|-7FJL":
                if check(x, y, tile, grid) and not same_root(x, y, tile) or sum(row.count(".") for row in grid) == 1:
                    # INFO: I'm in love with backtracking
                    grid[y][x] = tile
                    end1, end2 = ends(x, y, tile)
                    r1, r2 = root(*end1), root(*end2)
                    parent[r1[0]][r1[1]][r1[2]] = r2
                    if solve():
                        return True
                    grid[y][x] = "."
                    parent[r1[0]][r1[1]][r1[2]] = r1
            # INFO: Nothing can be written, something went wrong
            return False
    # INFO: Everything filled, nice
    print_v(grid)
    return True

print("Suspected recursion depth:", r := sum(row.count(".") for row in grid), "<?>", sys.getrecursionlimit())
if r > sys.getrecursionlimit():
    sys.setrecursionlimit(2 * r + 10)

solve()
print_v(grid)

print(calculate_costs(grid))

# BUG: Calculates correct solution for both example circuits, for input after 8 mins prints a circuit but it's cost is to low (8745533448)
# After implementing the path compression the time was cut down to 4 mins. Ideally it should compress all paths afetr part1.

