from typing import Tuple

from ansi.sequence import sequence

RGB = Tuple[int, int, int]

ANSI_COLOURS = (
    (0x00, 0x00, 0x00), (0xcd, 0x00, 0x00),
    (0x00, 0xcd, 0x00), (0xcd, 0xcd, 0x00),
    (0x00, 0x00, 0xee), (0xcd, 0x00, 0xcd),
    (0x00, 0xcd, 0xcd), (0xe5, 0xe5, 0xe5),
    (0x7f, 0x7f, 0x7f), (0xff, 0x00, 0x00),
    (0x00, 0xff, 0x00), (0xff, 0xff, 0x00),
    (0x5c, 0x5c, 0xff), (0xff, 0x00, 0xff),
    (0x00, 0xff, 0xff), (0xff, 0xff, 0xff),
)


def rgb_distance(rgb1: RGB, rgb2: RGB) -> int:
    """
    Calculate the distance between two RGB sequences.
    """
    return sum(map(lambda c: (c[0] - c[1]) ** 2,
                   zip(rgb1, rgb2)))


def rgb_reduce(r: int, g: int, b: int, mode: int=8) ->str:
    """
    Convert an RGB colour to 8 or 16 colour ANSI graphics.

    Finds the closest color within the 8 or 16 color palette to a given RGB value.
    """
    input_rgb = (r, g, b)
    palette = ANSI_COLOURS[:8] if mode == 8 else ANSI_COLOURS
    min_distance = float('inf')
    closest_index = 0
    
    for i, color in enumerate(palette):
        distance = rgb_distance(input_rgb, color)
        if distance < min_distance:
            min_distance = distance
            closest_index = i
    
    # ANSI codes: 30-37 for colors 0-7, 90-97 for colors 8-15
    ansi_code = 30 + closest_index if closest_index < 8 else 90 + (closest_index - 8)
    return sequence('m', fields=3)(38, 5, ansi_code)


def rgb8(r: int, g: int, b: int) -> str:
    """
    Convert an RGB colour to 8 colour ANSI graphics.

    Finds the closest color within the 8 color palette to a given RGB value.
    """
    return rgb_reduce(r, g, b, 8)


def rgb16(r: int, g: int, b: int) -> str:
    """
    Convert an RGB colour to 16 colour ANSI graphics.

    Finds the closest color within the 16 color palette to a given RGB value.
    """
    return rgb_reduce(r, g, b, 16)


def rgb256(r: int, g: int, b: int) ->str:
    """
    Convert an RGB colour to 256 colour ANSI graphics.

    Finds the closest color within the 256 color palette to a given RGB value.
    """
    if r == g == b and r >= 8 and r <= 238:
        # Grayscale case
        gray_value = round((r - 8) / 10)
        if gray_value < 0:
            gray_value = 0
        elif gray_value > 23:
            gray_value = 23
        return sequence('m')(f'38;5;{232 + gray_value}')
    
    # RGB cube case
    r_idx = round((r / 255) * 5)
    g_idx = round((g / 255) * 5)
    b_idx = round((b / 255) * 5)
    
    # Clamp values to 0-5 range
    r_idx = max(0, min(5, r_idx))
    g_idx = max(0, min(5, g_idx))
    b_idx = max(0, min(5, b_idx))
    
    index = 16 + 36 * r_idx + 6 * g_idx + b_idx
    return sequence('m')(f'38;5;{index}')
