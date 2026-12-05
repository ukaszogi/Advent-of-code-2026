import re
from typing import Self


def create_append(a):
    return lambda x: 10 * x + a

def create_multiply(a):
    return lambda x: x * a

def create_divide(a):
    return lambda x: x // a

def create_replace(a, b):
    return lambda x: int(str(x).replace(str(a), str(b)))

def create_oct():
    return lambda x: int(oct(x)[2:])

def create_bksp():
    return lambda x: x // 10

class Button:
    def __init__(self, but_str):
        self.__but_str = but_str
        match but_str:
            case s if re.search(r"^\[\d\]$", s):
                self.__action = create_append(int(s[1]))
            case s if re.search(r"^\[\*\d\]$", s):
                self.__action = create_multiply(int(s[2]))
            case s if re.search(r"^\[/\d\]$", s):
                self.__action = create_divide(int(s[2]))
            case s if re.search(r"^\[\d\-\>\d\]$", s):
                self.__action = create_replace(int(s[1]), int(s[4]))
            case s if re.search(r"^\[oct\]$", s):
                self.__action = create_oct()
            case s if re.search(r"^\[bksp\]$", s):
                self.__action = create_bksp()
            case _:
                raise(ValueError("Twoja stara"))

    def __str__(self):
        return self.__but_str

    def press(self, x):
        # print(f"Pressed {self.__but_str}, while the display shows {x}")
        return self.__action(x)


class Microwave:
    def __init__(self, buttons: str):
        self.__display = 0
        self.__stack = []
        self.__but_strs = buttons.strip("\n").split(' ')
        self.__buttons = []
        for but_str in self.__but_strs:
            self.__buttons.append(Button(but_str))

    def __len__(self):
        return len(self.__buttons)

    def __str__(self):
        return f"{self.__display}: {self.__but_strs}"

    def press(self, but_nr) -> Self:
        self.__stack.append(self.__display)
        self.__display = self.__buttons[but_nr].press(self.__display)
        return self

    @property
    def display(self) -> int:
       return self.__display

    def reset(self, display = 0) -> Self:
        self.__display = display
        self.__stack = []
        return self

    def undo(self) -> Self:
        self.__display = self.__stack.pop()
        return self

