from Microwave import Microwave

# TODO: Usefull comments

with open("05/input.txt") as file:
    mw = Microwave(file.readline())
    seen, completed, next = {0}, set(), []

    while seen:
        for state in seen:
            mw.reset(state)
            for but in mw:
                but()

                if mw.display > 9999 or mw.display in completed or mw.display in seen:
                    mw.undo()
                    continue

                next.append(mw.display)
                mw.undo()

        completed.update(seen)
        seen, next = set(next), []

    print(completed, sum(completed), sep="\n")

