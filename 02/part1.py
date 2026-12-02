with open("02/input.txt", "r") as file:
    line = file.readline().strip()
    count = 0
    cur = "r"
    seq = "roygbv"

    for waypoint in line:
        # INFO: modulo of the distance (end - start) returns in [0, 5]
        # We want [1, 6] (so 0 is 6). Both ways work
        dist = 6 - ((seq.find(cur) - seq.find(waypoint)) % 6)
        # dist = (seq.find(waypoint) - seq.find(cur) - 1) % 6 + 1
        # print(f"{cur} --( {dist} )--> {waypoint}")
        count += dist
        cur = waypoint

    print(count)

