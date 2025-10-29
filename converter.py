pattern = [
    ' GGG ',
    '   GG',
    ' GGGG',
    ' GGG ',
    ' G G ',
    '     '
]

# for testing
def convert_pattern(pattern: list[str]) -> list[Color]:
    output = []
    for input_str in pattern:
        line = []
        for character in input_str:
            color = {
                'G': Color.Green,
                ' ': Color.Gray,
                'Y': Color.Yellow,
            }.get(character)
            
            line.append(color)
        output.append(line)
    return output