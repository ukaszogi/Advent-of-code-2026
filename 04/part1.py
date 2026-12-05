# TODO: Usefull comments

with open('04/input.txt') as file:
    lines = [line.strip() for line in file]
    result = []

    for line in lines:
        for freq in range(1, len(line)):
            for i in range(freq):
                letters = set(line[i::freq])
                letters.add("?")

                if len(letters) > 2:
                    break
            else:
                result.append(freq)
                break
            continue
        else:
            result.append(len(line))

    print(result, sum(result), sep="\n")
