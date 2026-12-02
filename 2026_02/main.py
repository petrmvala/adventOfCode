def main(input):
    d = {"r":0, "o":1, "y":2, "g":3, "b":4, "v":5}
    s = 0
    for i in input:
        ind = s % 6
        s += d[i] - ind
        if ind >= d[i]:
            s += 6
    return s


with open("data.txt", "r") as f:
    print(main(f.readline().strip()))
