from enum import Enum
from common import Color


def convert_pattern(pattern: list[str]) -> list:
    output = []
    for input_str in pattern:
        line = []
        for character in input_str:
            color = {
                'G': Color.Green,
                '_': Color.Gray,
                'Y': Color.Yellow,
            }.get(character)
            
            line.append(color)
        output.append(line)
    return output