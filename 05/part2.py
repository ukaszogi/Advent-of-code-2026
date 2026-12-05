from Microwave import Microwave

# mw = Microwave("[9] [*9] [/2] [1->9] [oct] [bksp]")

with open("05/input.txt") as file:
    mw = Microwave(file.readline())
    n = len(mw)
    seen, completed, next = {0}, set(), []

    while seen:
        print(len(seen), seen)
        for state in seen:
            mw.reset(state)
            print(f"\t{state:4d}: [", end="")
            for but_nr in range(n):
                mw.press(but_nr)

                if mw.display > 9999:
                    print("***", end=",\t")
                    mw.undo()
                    continue

                if mw.display in completed or mw.display in seen:
                    print("<->", end=",\t")
                    mw.undo()
                    continue

                print(mw.display, end=",\t")
                next.append(mw.display)
                mw.undo()

            print("\b\b]")
            completed.update(seen)
        seen = set(next)
        next = []

    print(completed, sum(completed), sep="\n")

