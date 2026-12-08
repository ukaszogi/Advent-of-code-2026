# INFO: The part 2 also solves part 1.
# Also does it much better and is better documented.
# This file and it's method is kinda deprecated

from math import ceil, sqrt

psw = "abcde"
start = 60
length = 8

with open("08/input.txt", "r") as file:
    psw = file.readline().strip().split(": ")[1]
    start = int(file.readline().strip().split(": ")[1])
    length = int(file.readline().strip().split(": ")[1])

n = ceil(sqrt(2*(start+length-len(psw))))

for i in range(n):
    print(f"Step {i+1}:")
    print(psw)
    print(" "*(i), "^"*(i+1), " "*(len(psw)-1-2*i), "v"*(i+1), sep="")
    psw += psw[i:2*i+1][::-1]
    print(psw)

print(f"\nPassword starting at {start}th letter, {length} letters long:")
print(psw)
print(" "*(start-1), "^"*length, sep="")

print("Password:", psw[start-1:start+length-1])
    
