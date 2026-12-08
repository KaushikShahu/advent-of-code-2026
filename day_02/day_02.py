COLORS = {
    'r' : 0,
    'o' : 1,
    'y' : 2,
    'g' : 3,
    'b' : 4,
    'v' : 5
}

def distance_traveled(steps: str) -> int:
    pos = 0
    dist = 0
    for step in steps:
        if pos == COLORS[step]:
            dist += 6
        else:
            dist += (COLORS[step] - pos) % 6
        pos = COLORS[step]
    return dist

def max_possible_distance(steps: str) -> int:
    new_steps = ''.join(sorted(steps, key=lambda i : (-COLORS[i])%6))
    return distance_traveled(new_steps)

print(f"{distance_traveled("obbvb") = }")
print(f"{distance_traveled("roygbv") = }")
print(f"{distance_traveled("vbgyor") = }")
print(f"{distance_traveled("vvvvvv") = }")

print(f"{max_possible_distance("vrvbvg") = }")
print(f"{max_possible_distance("groovyyoyo") = }")
print(f"{max_possible_distance("roygbvroygbvroygbv") = }")

if __name__ == "__main__":
    with open("./real_input_02.txt") as f:
        steps = f.read().strip()
    result1 = distance_traveled(steps)
    result2 = max_possible_distance(steps)
    print(f"{result1 = }")
    print(f"{result2 = }")
