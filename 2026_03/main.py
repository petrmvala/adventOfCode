def first(input):
    map = set()
    for l, line in enumerate(input):
        for c, char in enumerate(line):
            if char == "#":
                map.add(complex(l, c))

    visited = set()
    s = 0
    for tree in map:
        visited.add(tree)
        remaining = map - visited
        for other in remaining:
            diff = other - tree
            if abs(diff.real) == abs(diff.imag):
                if (tree + diff.real) in remaining and (tree + diff.imag * 1j) in remaining:
                    s += 1
    return s


with open("data.txt", "r") as f:
    lines = f.readlines()

    print(f"first:  {first(lines)}")
