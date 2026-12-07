import re

from Location import Location

lines = [
"A is at 10606,13707",
"B is +17,-161 from A",
"C is -91,+60 from D",
"E is at 10379,13888",
"G is +0,-0 from H",
"SHOVEL is between F and C",
"F is at 9960,13817",
"D is between E and B"
]

with open("07/input.txt", "r") as file:
    lines = [line.strip() for line in file]
    

locs = {}
for line in lines:
    splitted = line.split(" is ")
    locs[splitted[0]] = splitted[1]

print(locs)

def find(key):
    match locs[key]:
        case loc if re.search(r"at", loc):
            return Location(loc.replace("at ", "").split(","))
        case loc if re.search(r"between", loc):
            ends = loc.replace("between ", "").split(" and ")
            return (find(ends[0]) + find(ends[1])) // 2
        case loc if re.search(r"from", loc):
            ends = loc.split(" from ")
            return Location(ends[0].split(",")) + find(ends[1])
        case _:
            raise ValueError("Dupa")



print(find("SHOVEL"))

