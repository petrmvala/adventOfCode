import itertools


def A(number):
    def A_(input) -> str:
        s = str(input)
        if int(input) == 0:
            s = ""
        return s + str(number)
    return A_

def starA(number):
    def starA_(input) -> str:
        s = int(input)
        if s == 0:
            return s
        return str(int(s) * int(number))
    return starA_

def divA(number):
    def divA_(input) -> str:
        return str(int(input) // int(number))
    return divA_

def AtoB(a, b):
    def AtoB_(input) -> str:
        return str(input).replace(str(a), str(b))
    return AtoB_

def octal(input) -> str:
    return oct(int(input))[2:]

def bksp(input) -> str:
    s = str(input)
    if len(s) == 1:
        return "0"
    return s[:-1]

def first(input):
    commands = set()
    for b in input.split():
        b_ = b[1:-1]
        if len(b_) == 1:
           commands.add(A(b_))
        elif b_[0] == "*":
           commands.add(starA(b_[1]))
        elif b_[0] == "/":
           commands.add(divA(b_[1]))
        elif b_ == "oct":
           commands.add(octal)
        elif b_ == "bksp":
           commands.add(bksp)
        elif b_[1:-1] == "->":
           commands.add(AtoB(b_[0], b[-2]))

    numbers = set()
    for clen in range(4):
        prod = itertools.product(commands, repeat=clen)
        for p in prod:
            s = 0
            for f in p:
                s = f(s)
            numbers.add(s)
    print(numbers)
    return sum(int(i) for i in numbers)


with open("data.txt", "r") as f:
    input = f.readline().strip()
    print(first(input))
