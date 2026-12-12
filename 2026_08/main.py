import math

def first(seed, start, length):
    extended = seed
    step = 1
    while len(extended) <= start+length:
        extended = extended + extended[step-1:2*step-1][::-1]
        step += 1
    return extended[start-1:start+length-1]


def get_indices(seed_length, start_index, length):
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
    seed_length = len(seed)
    start_index = start-1
    indices = get_indices(seed_length, start_index, length)
    chunks, tmp = [], []
    it = 0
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
