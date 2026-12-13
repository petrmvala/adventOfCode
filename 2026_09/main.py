OBSTRUCTION = "#"
DAMAGED = "."
VERTICAL = "|"
HORIZONTAL = "-"
DOWN_RIGHT = "F"
DOWN_LEFT = "7"
UP_RIGHT = "L"
UP_LEFT = "J"

TIMES = {
    OBSTRUCTION: 0,
    DAMAGED: 0,
    VERTICAL: 2,
    HORIZONTAL: 3,
    DOWN_RIGHT: 5,
    DOWN_LEFT: 7,
    UP_RIGHT: 11,
    UP_LEFT: 13,
}


def resolve_options(positions, position, max_row, max_col):
    current_options = positions[position].copy()
    above = positions[position + 1j] if abs(position.imag) > 0 else OBSTRUCTION
    if isinstance(above, str):
        if any(above == tile for tile in [OBSTRUCTION, HORIZONTAL, UP_LEFT, UP_RIGHT]):
            current_options -= {VERTICAL, UP_LEFT, UP_RIGHT}
        elif any(above == tile for tile in [VERTICAL, DOWN_LEFT, DOWN_RIGHT]):
            current_options -= {HORIZONTAL, DOWN_LEFT, DOWN_RIGHT}
        else:
            raise Error("Weird position", position)

    below = positions[position - 1j] if abs(position.imag) < max_row else OBSTRUCTION
    if isinstance(below, str):
        if any(below == tile for tile in [OBSTRUCTION, HORIZONTAL, DOWN_LEFT, DOWN_RIGHT]):
            current_options -= {VERTICAL, DOWN_LEFT, DOWN_RIGHT}
        elif any(below == tile for tile in [VERTICAL, UP_LEFT, UP_RIGHT]):
            current_options -= {HORIZONTAL, UP_LEFT, UP_RIGHT}
        else:
            raise Error("Weird position", position)

    left = positions[position - 1] if position.real > 0 else OBSTRUCTION
    if isinstance(left, str):
        if any(left == tile for tile in [OBSTRUCTION, VERTICAL, UP_LEFT, DOWN_LEFT]):
            current_options -= {HORIZONTAL, UP_LEFT, DOWN_LEFT}
        elif any(left == tile for tile in [HORIZONTAL, DOWN_RIGHT, UP_RIGHT]):
            current_options -= {VERTICAL, DOWN_RIGHT, UP_RIGHT}
        else:
            raise Error("Weird position", position)

    right = positions[position + 1] if position.real < max_col else OBSTRUCTION
    if isinstance(right, str):
        if any(right == tile for tile in [OBSTRUCTION, VERTICAL, UP_RIGHT, DOWN_RIGHT]):
            current_options -= {HORIZONTAL, UP_RIGHT, DOWN_RIGHT}
        elif any(right == tile for tile in [HORIZONTAL, DOWN_LEFT, UP_LEFT]):
            current_options -= {VERTICAL, DOWN_LEFT, UP_LEFT}
        else:
            raise Error("Weird position", position)

    return current_options


def first(input):
    positions = {}
    max_col, max_row = 0, 0
    for r, row in enumerate(input):
        max_row = r if r > max_row else max_row
        for c, column in enumerate(row.strip()):
            max_col = c if c > max_col else max_col
            positions[c-r*1j] = column if column != DAMAGED else {HORIZONTAL, VERTICAL, DOWN_LEFT, DOWN_RIGHT, UP_LEFT, UP_RIGHT}

    removed_opts = 1
    while removed_opts > 0:
        removed_opts = 0
        for p, position in positions.items():
            print(f"{p}: {position}")
            if not isinstance(position, str):
                options = resolve_options(positions, p, max_row, max_col)
                # print(f"resolved options: {options}")
                removed_opts += len(position) - len(options)
                positions[p] = options
                if len(options) == 1:
                    positions[p] = options.pop()
        print(f"removed this iteration: {removed_opts}")
        # print(positions)

    return int(sum(TIMES[pos]*(1 + abs(p.imag)*1 + p.real*1000) for p, pos in positions.items() if isinstance(pos, str)))


if __name__ == '__main__':
    with open("data.txt", "r") as f:
        print(first(f))
