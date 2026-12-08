def sort_from_buckets(inp: dict[str, set[str]]) -> dict[str, set[str]]:
    buckets: list[list[tuple[str, set[str]]]] = [[] for _ in range(5)]
    for k, v in inp.items():
        buckets[len(v)].append((k,v))
    return {k: v for bucket in buckets for k, v in bucket}


def middle_light(inp: dict[str, set[str]]) -> int:
    while inp:
        inp = sort_from_buckets(inp)
        print(inp)
        if len(inp) == 1:
            break
        sizes = {len(v) for v in inp.values()}
        print(f"{sizes = }")
        min_keys = set(filter(lambda k: len(inp[k]) == min(sizes), inp.keys()))
        print(f"{min_keys = }")
        for k in min_keys:
            vals = inp[k]
            for val in vals:
                inp[val].remove(k)
            del inp[k]
    for k in inp:
        return int(k)
    return -1

test_inp = {
    '7': {'8', '5'},
    '6': {'9', '8', '1', '5'},
    '1': {'4', '6', '3'},
    '5': {'7', '6', '2'},
    '9': {'2', '4', '6'},
    '3': {'1', '8'},
    '8': {'3', '7', '6'},
    '2': {'5', '9'},
    '4': {'1', '9'}
}

print(middle_light(test_inp))

if __name__ == "__main__":
    inp = {}
    with open("./real_input_06.txt") as f:
        for line in f.readlines():
            k, _, v = line.strip().partition('-')
            inp[k] = set(v.split(','))
    print(inp)
    for k, vs in tuple(inp.items()):
        for v in vs:
            if v not in inp:
                inp[v] = {k}
            elif k not in inp[v]:
                inp[v].add(k)
#    print(inp)
    print(middle_light(inp))
