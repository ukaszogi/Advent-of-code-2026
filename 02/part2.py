with open("02/input.txt", "r") as file:
    line = file.readline().strip()
    count = 0
    counts = {
            "r": 0,
            "o": 0,
            "y": 0,
            "g": 0,
            "b": 0,
            "v": 0
            }

    for w in line:
        counts[w] += 1
    # print(counts)

    # HACK: The trailing `- 1`
    # It works as a _waypoint switching cost_.
    # It carries over correctly for counts[waypoint] = 0,
    # because if the switch to 5 is not possible, the next is a switch to 4.

    count += counts["r"] * 6
    count += counts["v"] * 6 - 1
    count += counts["b"] * 6 - 1
    count += counts["g"] * 6 - 1
    count += counts["y"] * 6 - 1
    count += counts["o"] * 6 - 1

    # BUG: This is not robust enought!!!
    # For the case, when the last optimal waypoint is lacking (o),
    # there is no switching, but the `- 1` switching cost is still counted!
    # It's worse if the two last otpimal waypoints are missing (-2).
    # Finally, if we put an empty `line`, the result is -5, nonsense!
    # A deeply nested if statement fixes, but looks terrible.

    rev = "oygbv"
    for trailing in rev:
        if counts[trailing] != 0:
            # print(trailing, "!= 0, :", counts[trailing])
            break
        # print(trailing, "== 0")
        count += 1

    print(count)

