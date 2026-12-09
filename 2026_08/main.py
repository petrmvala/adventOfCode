def first(input):
    seed, start, length = "", 0, 0
    for line in input:
        key, val = line.strip().split(": ")
        match key:
            case "Seed": seed = val
            case "Password start": start = int(val)
            case "Password length": length = int(val)
    extended = seed
    step = 1
    while len(extended) <= start+length:
        extended = extended + extended[step-1:2*step-1][::-1]
        step += 1
    return extended[start-1:start+length-1]


if __name__ == '__main__':
    with open("data.txt", "r") as f:
        print(first(f.readlines()))
