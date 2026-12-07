import itertools


def exec_cmd(number, command):
    n = int(number)
    c = command[1:-1]
    if len(c) == 1:
        return 10 * n + int(c)
    elif c[0] == "*":
        return n * int(c[1:])
    elif c[0] == "/":
        return n // int(c[1:])
    elif c == "oct":
        return int(oct(n)[2:])
    elif c == "bksp":
        return n // 10
    elif c[1:-1] == "->":
        return int(str(n).replace(c[0], c[-1]))
    else:
        return NotImplemented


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


if __name__ == '__main__':
    with open("data.txt", "r") as f:
        input = f.readline().strip()
        print(first(input))
