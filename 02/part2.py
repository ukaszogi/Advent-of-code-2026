with open("02/input.txt", "r") as file:
    line = file.readline().strip()

    count = len(line) * 6 - 5

    for trailing in "oygbv":
        if trailing in line: break

        count += 1

    print(count)

