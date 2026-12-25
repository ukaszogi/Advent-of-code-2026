PATH = "roygbv"

#---Problem 1---

def read_program():
    with open("input.txt") as file:
        return file.read().strip()

def distance(program):
    steps = 0
    for char in program:
        steps += 1
        while PATH[steps % 6] != char:
            steps += 1
    return steps

#--- Problem 2 ---

def longest_order(program):
    #one can directly see the following order gives the longest path:
    return "".join(sorted(program, key="rvbgyo".index))

if __name__ == "__main__":
    program = read_program()
    print("Problem 1:", distance(program))
    print("Problem 2:", distance(longest_order(program)))

