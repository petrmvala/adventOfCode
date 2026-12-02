def first(input):
    d = {"r":0, "o":1, "y":2, "g":3, "b":4, "v":5}
    s = 0
    for i in input:
        ind = s % 6
        s += d[i] - ind
        if ind >= d[i]:
            s += 6
    return s


def second(input):
    counts = {}
    for i in input:
        counts[i] = 1 + counts.get(i, 0)
    colors = "rvbgyo"
    last = "r"
    s = 0
    for color in colors:
        c = counts.get(color, 0)
        if c == 0:
            continue
        s += 6 * c - colors.index(color) + colors.index(last)
        last = color
    return s


with open("data.txt", "r") as f:
    d = f.readline().strip()
    print(f"first:  {first(d)}")
    print(f"second: {second(d)}")
