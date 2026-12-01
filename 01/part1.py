from queue import PriorityQueue

with open("01/input.txt", "r") as file:
    lines = file.readlines()
    ids = []
    for line in lines:
        ids.append(int(line.strip()))

    counts = {}
    for id in ids:
        if id in counts:
            counts[id] += 1
        else:
            counts[id] = 1

    queue = PriorityQueue()
    for entry in counts.items():
        # INFO: -entry[1] to reverse the order (higher number = higher priority)
        queue.put((-entry[1], entry[0]))
    print(a := queue.get())
    print(b := queue.get())
    print(c := queue.get())
    # print(queue.get()) # To make shure the next elem has lower count
    print(a[1] * b[1] * c[1])

