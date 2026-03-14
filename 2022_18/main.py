#!/usr/bin/env -S uv run

def adjacent(t1, t2):
    diff = (t1[0] - t2[0], t1[1] - t2[1], t1[2] - t2[2])
    if ((diff[0]==0 and diff[1] ==0) or (diff[1]==0 and diff[2]==0) or (diff[2]==0 and diff[0]==0)) and abs(sum(diff))==1:
        return True
    return False

def get_data(input="data.txt"):
    cubes = []
    with open(input, "r") as f:
        for line in f:
            c = line.rstrip().split(",")
            cube = (int(c[0]), int(c[1]), int(c[2]))
            cubes.append(cube)
    return cubes

def first(cubes):
    total_surface = 0
    scanned = []
    for new_cube in cubes:
        sides = 6
        # print(f"new_cube: {new_cube}, sides to add: 6, total_surface: {total_surface}")
        for old_cube in scanned:
            # print(f"comparing with old_cube: {old_cube}")
            if adjacent(new_cube, old_cube):
                sides -= 2
            # print(f"sides to add: {sides}")
        total_surface += sides
        scanned.append(new_cube)
    return total_surface


def get_neighbours(cube, volume_box):
    movements = [(-1,0,0),(1,0,0),(0,-1,0),(0,1,0),(0,0,-1),(0,0,1)]
    neighbours = set()
    for movement in movements:
        neighbour = tuple(sum(x) for x in zip(cube, movement))
        neighbours.add(neighbour)
    return neighbours.intersection(volume_box)


def second(cubes):
    max_x, max_y, max_z = 0, 0, 0
    for cube in cubes:
        max_x = max(cube[0], max_x)
        max_y = max(cube[1], max_y)
        max_z = max(cube[2], max_z)

    droplet_area = first(cubes)
    # generate all possible nodes
    volume_box = set()
    starting_points = set()
    for x in range(max_x):
        for y in range(max_y):
            for z in range(max_z):
                volume_box.add((x,y,z))
                if x == 0 or x == max_x or y == 0 or y == max_y or z == 0 or z == max_z:
                    starting_points.add((x,y,z))
    # remove scanned cubes
    volume_box = volume_box - set(cubes)
    starting_points = starting_points - set(cubes)
    print(f"starting_points: {starting_points}")

    while len(starting_points) > 0:
        print(f"list of starting_points: {starting_points}")
        starting_point = starting_points.pop()
        volume_box.discard(starting_point)
        # print(f"getting neighbours for {starting_point}")

        neighbours = get_neighbours(starting_point, volume_box)
        accessible_points = list(neighbours)
        volume_box = volume_box - neighbours
        starting_points = starting_points - neighbours
        # print(f"starting expansion from starting point {starting_point} with following accessible_points: {accessible_points}")
        while len(accessible_points) > 0:
            next_point = accessible_points.pop(0)
            # print(f"expanding next_point: {next_point}, volume_box: {volume_box}")
            neighbours = get_neighbours(next_point, volume_box)
            # print(f"neighbours: {neighbours}")
            accessible_points = accessible_points + list(neighbours)
            # print(f"accessible_points: {accessible_points}")
            volume_box = volume_box - neighbours
            # print(f"volume_box after discard: {volume_box}")
            starting_points = starting_points - neighbours
        # print(f"All points accessible from {starting_point} expanded")

    print("All starting points expanded")
    remaining_cubes = len(volume_box)
    print(f"{remaining_cubes} cubes remained")

    remaining_cubes_surface = first(set(volume_box))
    print(f"remaining_cubes_surface: {remaining_cubes_surface}")

    return droplet_area - remaining_cubes_surface

def test_first():
    d = get_data("test.txt")
    assert first(d) == 64

def test_second():
    d = get_data("test.txt")
    assert second(d) == 58

d = get_data()
# s1 = first(d)
s2 = second(d)
print(f"Results:")
# print(f"First: {s1}")
print(f"Second: {s2}")
