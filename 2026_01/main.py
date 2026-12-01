with open("data.txt", "r") as f:
    d = {}
    for l in (int(line.strip()) for line in f.readlines() if line.strip()):
        d[l] = 1 + d.get(l, 0)
    s = sorted(d, key=lambda i: d[i], reverse=True)
    print(f"first:  {s[0]*s[1]*s[2]}\nsecond: {s[-3]*s[-2]*s[-1]}")
