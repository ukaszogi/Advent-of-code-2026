from math import floor, sqrt

seed = "abcde"
start = 60
length = 8

with open("08/input.txt", "r") as file:
    seed = file.readline().strip().split(": ")[1]
    start = int(file.readline().strip().split(": ")[1])
    length = int(file.readline().strip().split(": ")[1])

start += 100000000000000

def rev_num(r_pos) -> int:
    """ 
    Calculates the rev number.

    Revs fill the text to the right with in a specific pattern:
        `seed122333444455555666666`

    This function returns that number
    """
    return 1 + floor((sqrt(1 + 8 * r_pos) - 1) / 2)

# INFO: 
# rev | l_positions | r_positions
# 1   | 0           | 0
# 2   | 1-2         | 1-2
# 3   | 2-4         | 3-5
# 4   | 3-6         | 6-9
# ... | ...         | ...
# n   | [n-1, ?]    | [?, n(n+1)/2 - 1]
# The last elem of a rev (r_pos) is from the first of l_positions
# The distance between the r_last and r_pos is the distance between l_first and l_pos


def r_to_l(r_pos):
    """
    Jumps rev back, converts from r_pos to l_pos.

    Where l_pos lands is usually many revs before the current (7285 -> 164 -> 20...), making this very quick.
    """

    rev = rev_num(r_pos)
    """The rev number for the r_pos"""

    last = (rev*(rev+1)) // 2 - 1
    """The last r_pos within that rev"""

    # INFO: (rev - 1) is the l_pos of last. (last - r_pos) is the recomp
    l_pos = rev - 1 + last - r_pos
    return l_pos

for i in range(length):
    l_pos = start - 1 + i
    while(l_pos >= len(seed)):
        l_pos = r_to_l(l_pos - len(seed))

    print(seed[l_pos], end="")

