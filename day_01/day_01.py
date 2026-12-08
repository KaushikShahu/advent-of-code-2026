def read_ints_from_file(file_path: str) -> tuple[int, ...]:
    with open(file_path) as f:
        data = f.readlines()
    return tuple(map(int, data))

def frequency_of_ints(ls: tuple[int, ...]) -> dict[int, int]:
    return {key: ls.count(key) for key in set(ls)}

def take_max_3_freq(fc: dict[int, int]) -> tuple[int, ...]:
    return tuple(sorted(fc.keys(), key=lambda a: fc[a], reverse=True)[:3])

def take_min_3_freq(fc: dict[int, int]) -> tuple[int, ...]:
    return tuple(sorted(fc.keys(), key=lambda a: fc[a])[:3])


if __name__ == "__main__":
    file_path = "./real_input_01.txt"
    print(max_ints := take_max_3_freq(frequency_of_ints(read_ints_from_file(file_path))))
    prod = 1
    for el in max_ints:
        prod *= el
    print(prod)

    print(min_ints := take_min_3_freq(frequency_of_ints(read_ints_from_file(file_path))))
    prod2 = 1
    for el in min_ints:
        prod2 *= el
    print(prod2)
