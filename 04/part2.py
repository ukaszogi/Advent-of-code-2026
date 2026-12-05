# TODO: Usefull comments

with open('04/input.txt') as file:
    line = file.read().replace("\n", "")

    for freq in range(1, len(line)):
        for i in range(freq):
            letters = set(line[i::freq])
            letters.add("?")

            if len(letters) > 2:
                break
        else:
            print(freq)
            exit()
        continue
    print(len(line))

