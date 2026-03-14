#!/usr/bin/env -S uv run
import time

def first(data):
    result = 0

    for rng in data:
        lo, hi = rng[0], rng[1]

        id = lo
        while id <= hi:
            s = str(id)
            if len(s) % 2 != 0:
                id = 10 ** len(s)
                continue

            if s[:len(s)//2] == s[len(s)//2:]:
                result += id
                id += 10 ** (len(s)//2) + 1
                continue

            id+=1

    print(result)


def second(data):
    result = 0

    for rng in data:
        lo, hi = rng[0], rng[1]

        id = lo
        while id <= hi:
            s = str(id)

            if s[:len(s)//2] == s[len(s)//2:]:
                result += id

            id+=1

    print(result)


start = time.perf_counter()

# with open("test.txt", "r") as f:
with open("data.txt", "r") as f:
    line = f.readline()

ranges = []
for rng in line.split(","):
    l, h = rng.split("-")
    ranges += [[int(l),int(h)]]

first(ranges)

diff = (time.perf_counter() - start) * 1000
print(f"first time: {diff}")


start = time.perf_counter()

second(ranges)

diff = (time.perf_counter() - start) * 1000
print(f"second time: {diff}")
