from math import floor, sqrt

psw = "abcde"
start = 60
length = 8
st = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "A", "B", "C", "D", "E", "F", "G", "H", "I"]

with open("08/input.txt", "r") as file:
    psw = file.readline().strip().split(": ")[1]
    start = int(file.readline().strip().split(": ")[1])
    length = int(file.readline().strip().split(": ")[1])

start += 100000000000000
print(psw, start, length)

def revs(r_pos):
    return 1 + floor((sqrt(1 + 8 * r_pos) - 1) / 2)


# for i in range(1, 12):
#     psw += st[i] * i
# print(psw)
# print(" "*(start-1), "|"*length, sep="")
# print(5* " ", end="")
# for i in range(len(psw) - 5):
#     print(st[revs(i)], end="")
# print("\nrevs and st work\n")

# *0 -> 0,
# *1-2 -> 2-1,
# *3-5 -> 4-2,
# *6-9 -> 6-6

# rev | l_positions | r_positions
# 1   | 0           | 0
# 2   | 1-2         | 1-2
# 3   | 2-4         | 3-5
# 4   | 3-6         | 6-9
# ... | ...         | ...
# n   | [n-1, ?]    | [?, n(n+1)/2 - 1]
# The last elem of a rev (r_pos) is from the first of l_positions
# The distance between the r_last and r_pos is the distance between l_first and l_pos


def letsgoo(r_pos):
    rev = revs(r_pos)
    last = (rev*(rev+1)) // 2 - 1
    l_pos = rev - 1 + last - r_pos
    return l_pos

for i in range(length):
    l_pos = start - 1 + i
    while(l_pos >= len(psw)):
        l_pos = letsgoo(l_pos - len(psw))

    print(psw[l_pos], end="")
# ppppp 1 22 333 4444 55555 666666 
# start - len(starting_psw) + 1 = start onto the repeating part (so [0] is the next one after the end)

