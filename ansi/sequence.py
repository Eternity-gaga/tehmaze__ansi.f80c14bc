import sys

from typing import Any, List, Optional, TYPE_CHECKING, Union

if sys.version_info >= (3, 8):
    from typing import Protocol
else:
    from typing_extensions import Protocol

if TYPE_CHECKING:
    from ansi.colour.base import Graphic

CSI = '\x1b['
OSC = '\x1b]'
BEL = '\a'


class SequenceGenerator(Protocol):

    def __call__(self, *vals: Union[int, str, 'Graphic']) ->str:
        """Generate an ANSI escape sequence from the given values.
        
        Args:
            *vals: Values to include in the escape sequence (integers, strings, or Graphic objects)
            
        Returns:
            str: The generated ANSI escape sequence
        """
        ...


def sequence(letter: str, fields: int = 1,
             default: Optional[List[Union[int, str, "Graphic"]]] = None) -> SequenceGenerator:
    """Create a function that creates escape sequences."""

    def _sequence(*values: Union[int, str, 'Graphic']) ->str:
        """TODO: Implement this function"""
        vals = list(default) if (not values and default is not None) else list(values)
        str_vals = [str(v) for v in vals]
        return CSI + (';'.join(str_vals) if fields > 1 else str_vals[0]) + letter

    return _sequence


class OSCGenerator(Protocol):
    def __call__(*args: str, **kwargs: Any) -> str: ...


def osc(number: Union[int, str]) -> OSCGenerator:
    """Create a function that creates OSC sequences."""

    def _osc(*args: str, **kwargs: Any) -> str:
        key_value_pairs = ["%s:%s" % (k, v) for (k, v) in kwargs.items()]
        return ''.join([
            OSC,
            str(number),
            ';',
            ';'.join(list(args) + key_value_pairs),
            BEL,
        ])

    return _osc
