
from Microwave import Microwave

microwave = Microwave("[9] [*9] [/2] [1->9] [oct] [bksp]")

with open("05/input.txt") as file:
    # mw = Microwave(file.readline())
    mw = Microwave("[9] [*9] [/2] [1->9] [oct] [bksp]")
    # print(mw)
    results = set()

    for fir_press in (range(len(mw))):
        # INFO: Collect after one key press.
        mw.press(fir_press)
        results.add(mw.display)
        mw.reset()
        for sec_press in (range(len(mw))):
            # INFO: Collect after two key presses.
            mw.press(fir_press).press(sec_press)
            results.add(mw.display)
            mw.reset()
            for thr_press in (range(len(mw))):
                # INFO: Collect after 3 presses
                mw.press(fir_press).press(sec_press).press(thr_press)
                results.add(mw.display)
                mw.reset()

    print(results, sum(results), sep="\n")
