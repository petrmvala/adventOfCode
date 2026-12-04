import re
import itertools

def first(input, maxlen=10):
    s = 0
    patterns = dict(input)
    for patlen in range(1, maxlen):
        products = ["".join(i) for i in itertools.product("roygbv", repeat=patlen)]
        for product in products:
            prod = product * maxlen
            patterns_ = list(patterns)
            for p in patterns_:
                m = re.fullmatch(p.replace("?","."), prod[:len(p)])
                if m:
                    s += patlen * patterns[p]
                    del patterns[p]
                    if len(patterns) == 0:
                        return s


def second(input, max_modlen=20000):
    for modlen in range(1, max_modlen):
        indices = {}
        for i, c in enumerate(input):
            if c == "?":
                continue
            m = i % modlen
            if m not in indices:
                indices[m] = set()
            indices[m].add(c)
        if max(len(l) for l in indices.values()) == 1:
            break
    return modlen


with open("data.txt", "r") as f:
    input = {}
    for line in f.readlines():
      if len(l := line.strip()) > 0:
          input[l] = 1 + input.get(l, 0)
    print(f"first:  {first(input)}")

    f.seek(0)

    input = "".join([line.strip() for line in f.readlines()])
    print(f"second: {second(input)}")
