import re
from typing import Self

# TODO: Add some cool docstrings and other usefull comments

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
    def __init__(self, but_str, keyboard):
        self._but_str = but_str
        match but_str:
            case s if re.search(r"^\[\d\]$", s):
                self._action = create_append(int(s[1]))
            case s if re.search(r"^\[\*\d\]$", s):
                self._action = create_multiply(int(s[2]))
            case s if re.search(r"^\[/\d\]$", s):
                self._action = create_divide(int(s[2]))
            case s if re.search(r"^\[\d\-\>\d\]$", s):
                self._action = create_replace(int(s[1]), int(s[4]))
            case s if re.search(r"^\[oct\]$", s):
                self._action = create_oct()
            case s if re.search(r"^\[bksp\]$", s):
                self._action = create_bksp()
            case _:
                raise(ValueError("Unrecognized button signature."))
        self._keyboard = keyboard

    def __str__(self) -> str:
        return self._but_str

    def __call__(self):
        self._keyboard._stack.append(self._keyboard.display)
        self._keyboard._display = self._action(self._keyboard.display)

    def press(self, x):
        return self._action(x)


class Microwave:
    def __init__(self, buttons: str):
        self._display = 0
        self._stack = []
        self._but_strs = buttons.strip("\n").split(' ')
        self._buttons = []
        for but_str in self._but_strs:
            self._buttons.append(Button(but_str, self))

    def __len__(self) -> int:
        return len(self._buttons)

    def __str__(self) -> str:
        return f"{self._display}: {self._but_strs}"

    def __iter__(self):
        return iter(self._buttons)

    def press(self, but_nr) -> Self:
        self._stack.append(self._display)
        self._display = self._buttons[but_nr].press(self._display)
        return self

    @property
    def display(self) -> int:
       return self._display

    def reset(self, display = 0) -> Self:
        self._display = display
        self._stack = []
        return self

    def undo(self) -> Self:
        self._display = self._stack.pop()
        return self

