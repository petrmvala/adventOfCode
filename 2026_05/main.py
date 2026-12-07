import itertools


def exec_cmd(number, command):
    n = int(number)
    c = command[1:-1]
    rv = 0
    if len(c) == 1:
        rv = 10 * n + int(c)
        # return 10 * n + int(c)
    elif c[0] == "*":
        rv = n * int(c[1:])
        # return n * int(c[1:])
    elif c[0] == "/":
        rv = n // int(c[1:])
        # return n // int(c[1:])
    elif c == "oct":
        rv = int(oct(n)[2:])
        # return int(oct(n)[2:])
    elif c == "bksp":
        rv = n // 10
        # return n // 10
    elif c[1:-1] == "->":
        rv = int(str(n).replace(c[0], c[-1]))
        # return int(str(n).replace(c[0], c[-1]))
    else:
        return NotImplemented
    return rv if rv < 10000 else n


def first(input):
    numbers = set()
    for cmd_len in range(4):
        sequences = itertools.product(input.split(), repeat=cmd_len)
        for sequence in sequences:
            number = 0
            for command in sequence:
                number = exec_cmd(number, command)
            numbers.add(number)
    return sum(int(i) for i in numbers)


def second(input):
    commands = set(input.split())
    reachable = set()
    candidates = {0}
    while candidates:
        candidate = candidates.pop()
        reachable.add(candidate)
        for command in commands:
            candidates.add(exec_cmd(candidate, command))
        candidates -= reachable
    return sum(int(i) for i in reachable)


if __name__ == '__main__':
    with open("data.txt", "r") as f:
        input = f.readline().strip()
        print(first(input))
        f.seek(0)
        print(second(input))
