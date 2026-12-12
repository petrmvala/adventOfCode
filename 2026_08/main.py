import math

def first(seed, start, length):
    extended = seed
    step = 1
    while len(extended) <= start+length:
        extended = extended + extended[step-1:2*step-1][::-1]
        step += 1
    return extended[start-1:start+length-1]


def get_indices(seed_length, start_index, length):
    """
    Returns a list of indices referenced by the indices of this box (length starting from start_index given seed_length)

    How it works:
    Infinite field is created as an extension of seed. Each position is populated with a value from reference.
    The indices are always the same irrespective of the seed, only offset by the seed_length.

    Index:      0 1 2 3 4 5 6 7 8 9 10
    Value:      a b c d e a c b e d c
    Seed:       + + + + + - - - - - -
    Reference:  0 1 2 3 4 0 2 1 4 3 2
    Step:                 1 2 2 3 3 3

    To obtain the indices, we only need to resolve references from the last step.
    Step n is adding n characters, and we have a sum (start_index).
    Gaussian sum of sequence s = 1 + 2 + 3 + 4 + 5 + ... + n = n * (n+1) / 2
    We can use this to estimate the step we are looking for: n =~ sqrt(2 * s)
    and then refine by stepping back until we are below start_index.
    Then we can just add as many steps as necessary so we can slice what we need.
    """
    seed_indices = list(range(seed_length))
    if start_index + length < seed_length:
        return seed_indices[start_index:start_index+length]
    elif start_index < seed_length:
        return seed_indices[start_index:] + get_indices(seed_length, seed_length, length - seed_length + start_index)
    extension_length = start_index + 1 - seed_length
    step = math.floor(math.sqrt(2 * extension_length))
    while (step * (step + 1) / 2) + seed_length >= start_index + 1:
        step -= 1
    previous_step = step - 1
    step_index = int(previous_step * step / 2) + seed_length
    indices = []
    while step_index + len(indices) < start_index + length:
        indices += [i for i in reversed(range(step-1, 2*step-1))]
        step += 1
    return indices[start_index - step_index : start_index - step_index + length]


def get_chunks(input):
    """
    Converts list into a list of lists of consecutive numbers. Order of numbers is preserved.
    [1, 2, 3, 4, 3, 2, 1, 6, 7, 8] -> [[1, 2, 3, 4], [3, 2, 1], [6, 7, 8]]
    """
    chunks, direction = [], None
    for i, v in enumerate(input):
        if i == 0 or abs(input[i] - input[i-1]) != 1 or direction and input[i] != input[i-1] + direction:
            chunk = []
            direction = None
            chunks.append(chunk)
        chunk.append(input[i])
        if len(chunk) == 2:
            direction = 1 if chunk[1] > chunk[0] else -1
    return chunks


def second(seed, start, length):
    """
    Returns password of length starting at position given seed.
    Indices returned by get_indices can be in arbitrary order.
    We chunk them into consecutive sequences (increasing or decreasing)
    and then invoke get_indices on such chunks iteratively.
    Password is only resolved at the end once we have indices that point
    to seed indices.
    """
    seed_length = len(seed)
    start_index = start-1
    indices = get_indices(seed_length, start_index, length)
    chunks, tmp = [], []
    while any(ind > seed_length-1 for ind in indices):
        chunks = get_chunks(indices)
        for chunk in chunks:
            direction = 1
            c = chunk
            if len(chunk) > 1 and chunk[1] < chunk[0]:
                direction = -1
            if len(chunk) > 1 or chunk[0] > seed_length-1:
                c = get_indices(seed_length, min(chunk), len(chunk))[::direction]
            tmp.append(c)
        indices = [i for t in tmp for i in t]
        tmp = []
    return "".join(seed[i] for i in indices)


if __name__ == '__main__':
    seed, start, length = "", 0, 0
    with open("data.txt", "r") as f:
        for line in f.readlines():
            key, val = line.strip().split(": ")
            match key:
                case "Seed": seed = val
                case "Password start": start = int(val)
                case "Password length": length = int(val)

    print(f"first:  {first(seed, start, length)}")
    print(f"second: {second(seed, start + 100000000000000, length)}")
