class Location:
    def __init__(self, coords):
        self._x = int(coords[0])
        self._y = int(coords[1])

    def __str__(self) -> str:
        return f"{self._x}, {self._y}"
    
    def __add__(self, other):
        return Location([self._x + other._x, self._y + other._y])

    def __eq__(self, other) -> bool:
        return self._x == other._x and self._y == other._y

    def __floordiv__(self, denominator: int):
        return Location([self._x // denominator, self._y // denominator])

