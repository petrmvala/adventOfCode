def avg(x, y):
    return (x[0]+y[0])/2, (x[1]+y[1])/2


def coordinates(location, instructions, locations):
    if location in locations:
        return locations[location]
    inst = instructions[location].split()
    if inst[0] == "at":
        x, y = (int(i) for i in inst[1].split(","))
        locations[location] = x, y
        return x, y
    elif inst[0] == "between":
        locs = inst[1], inst[3]
        for loc in locs:
            if loc not in locations:
                locations[loc] = coordinates(loc, instructions, locations)
        return avg(locations[locs[0]], locations[locs[1]])
    else:
        rel, loc = inst[0], inst[2]
        if loc not in locations:
            locations[loc] = coordinates(loc, instructions, locations)
        x, y = rel.split(",")
        return locations[loc][0]+int(x), locations[loc][1]+int(y)


def first(input):
    instructions = {}
    locations = {}
    for line in input:
        loc, inst = line.strip().split(" is ")
        instructions[loc] = inst
    return coordinates("SHOVEL", instructions, locations)


if __name__ == '__main__':
    with open("data.txt", "r") as f:
        x, y = first(f)
        print(f"first:  {int(x)},{int(y)}")
