def stars(input):
    map = set()
    for l, line in enumerate(input):
        for c, char in enumerate(line):
            if char == "#":
                map.add(complex(l, c))

    visited = set()
    s1, s2 = 0, 0
    for tree in map:
        visited.add(tree)
        remaining = map - visited
        for other in remaining:
            diff = other - tree
            if (tree + diff*1j) in remaining and (tree + diff + diff*1j) in remaining:
                if diff.real == 0 or diff.imag == 0:
                    s1 += 1
                s2 += 1
    return s1, s2


with open("data.txt", "r") as f:
    lines = f.readlines()
    s1, s2 = stars(lines)
    print(f"first:  {s1}")
    print(f"second: {s2}")
