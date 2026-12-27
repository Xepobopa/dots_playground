from collections.abc import Sequence
from typing import Iterator


class Dot:
    def __init__(self, x: int, y: int, color: Sequence[int] | str | int) -> None:
        self.x = x
        self.y = y
        self.color = color

    def __str__(self) -> str:
        return f"({self.x}, {self.y}), {self.color}"

    def __repr__(self) -> str:
        return self.__str__()


class Dots:
    def __init__(self) -> None:
        self.dots = []

    def __iter__(self) -> Iterator[Dot]:
        return iter(self.dots)

    def add(self, dot: Dot) -> None:
        self.dots.append(dot)

    def pop(self) -> Dot | None:
        if len(self.dots) == 0:
            return None
        return self.dots.pop()

    def clear(self) -> None:
        self.dots.clear()

    def len(self) -> int:
        return len(self.dots)

    def count_by_color(self, color) -> int:
        return sum(d.color == color for d in self.dots)