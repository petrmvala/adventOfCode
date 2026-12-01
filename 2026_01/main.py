with open("data.txt", "r") as f:
    d = {}
    for line in f.readlines():
        l = line.strip()
        if len(l) == 0:
            continue
        if l not in d:
            d[l] = 0
        d[l] += 1
    s = sorted(d, key=lambda i: d[i], reverse=True)
    print(f"first star: {int(s[0])*int(s[1])*int(s[2])}\nsecond star: {int(s[-3])*int(s[-2])*int(s[-1])}")
