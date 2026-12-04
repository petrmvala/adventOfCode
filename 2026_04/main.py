import re
import itertools

def first(input):
    s = 0
    maxlen = 10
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


with open("data.txt", "r") as f:
    input = {}
    for line in f.readlines():
      if len(l := line.strip()) > 0:
          input[l] = 1 + input.get(l, 0)
    print(first(input))
