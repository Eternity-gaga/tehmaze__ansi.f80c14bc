# pylint: disable=C0103,R0903
from typing import TypeVar, Union, cast

from ansi.sequence import sequence

__all__ = ['Graphic']

T = TypeVar('T', str, 'Graphic')


class Graphic(object):
    '''
    Compose a Select Graphic Rendition (SGR) ANSI escape sequence.
    '''

    def __init__(self, *values: Union[str, 'Graphic']) ->None:
        """Create a new graphics object with a list of commands."""
        """TODO: Implement this function"""
        self.values = values

    def __add__(self, other: T) -> T:
        """Append either a string to the escape sequence resulting in a new string, or combine with more commands."""
        if isinstance(other, str):
            # For some reason mypy does not understand that T is string in this case
            return cast(T, self.sequence + other)
        elif isinstance(other, Graphic):
            return Graphic(*(self.values + other.values))
        return NotImplemented

    def __radd__(self, other: T) ->T:
        """Append either a string to the escape sequence resulting in a new string, or combine with more commands."""
        """TODO: Implement this function"""
        if isinstance(other, str):
            # For some reason mypy does not understand that T is string in this case
            return cast(T, other + self.sequence)
        elif isinstance(other, Graphic):
            return Graphic(*(other.values + self.values))
        return NotImplemented

    def __call__(self, text: str, reset: bool = True) -> str:
        """Apply the escape sequence to a string, issuing a reset at the end if desired."""
        result = self.sequence + text
        if reset and len(self.values)>0:
            result += str(Graphic('0'))
        return result

    @property
    def sequence(self) ->str:
        """Returns the formatted escape sequence with all values passed to this object."""
        values = []
        for value in self.values:
            if isinstance(value, Graphic):
                # Remove the \033[ and m parts to get just the numbers
                inner_seq = value.sequence[2:-1]
                if inner_seq:  # Only add if not empty
                    values.extend(inner_seq.split(';'))
            else:
                values.append(str(value))
        if not values:
            return ''
        return f'\033[{";".join(values)}m'

    def __str__(self) -> str:
        return self.sequence
