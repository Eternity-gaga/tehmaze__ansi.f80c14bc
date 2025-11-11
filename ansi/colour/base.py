# pylint: disable=C0103,R0903
from typing import TypeVar, Union, cast

from ansi.sequence import sequence

__all__ = ['Graphic']

T = TypeVar('T', str, 'Graphic')


class Graphic(object):
    """
    Compose a Select Graphic Rendition (SGR) ANSI escape sequence.
    """

    def __init__(self, *values: Union[str, 'Graphic']) -> None:
        """Create a new graphics object with a list of commands."""
        self.values = []
        for value in values:
            if isinstance(value, Graphic):
                self.values.extend(value.values)
            else:
                self.values.append(value)

    def __add__(self, other: T) -> T:
        """Append either a string to the escape sequence resulting in a new string, or combine with more commands."""
        if isinstance(other, str):
            return cast(T, str(self) + other)
        elif isinstance(other, Graphic):
            new_graphic = Graphic()
            new_graphic.values = self.values + other.values
            return cast(T, new_graphic)
        return cast(T, NotImplemented)

    def __radd__(self, other: T) -> T:
        """Append either a string to the escape sequence resulting in a new string, or combine with more commands."""
        if isinstance(other, str):
            return cast(T, other + str(self))
        return cast(T, NotImplemented)

    def __call__(self, text: str, reset: bool = True) -> str:
        """Apply the escape sequence to a string, issuing a reset at the end if desired."""
        result = str(self) + text
        if reset:
            result += str(Graphic('0'))
        return result

    @property
    def sequence(self) -> str:
        """Returns the formatted escape sequence with all values passed to this object."""
        return sequence(*self.values)

    def __str__(self) -> str:
        """Return the escape sequence as a string."""
        return self.sequence
