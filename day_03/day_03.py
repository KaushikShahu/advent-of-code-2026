def count_tree_squares(inp: tuple[str, ...]) -> int:
    count = 0
    n = len(inp)
    for i in range(n - 1):
        for j in range(n - 1):
            m = max(i,j)
            for k in range(1, n - m):
                #print(f"{i = }, {j = }, {k = }")
                if inp[i][j] == "#" and inp[i+k][j] == "#" and inp[i][j+k] == "#" and inp[i+k][j+k] == "#":
                    count += 1
                    #print("#")

    return count

def ctsv2(inp: tuple[str, ...]) -> int:
    count = 0
    squares = []
    n = len(inp)
    for i in range(1, n - 1):
        for j in range(1, n - 1):
            a = 0
            while i + a < n and i - a >= 0 and j + a < n and j - a >= 0:
                b = 1
                while i + b < n and i - b >= 0 and j + b < n and j - b >= 0:
                    if inp[i+a][j+b] == "#" and inp[i-a][j-b] == "#" and inp[i+b][j-a] == "#" and inp[i-b][j+a] == "#" and ((i+a, j+b), (i-a, j-b), (i+b, j-a), (i-b, j+a)) not in squares:
                        count += 1
                        squares.append(((i+a, j+b), (i-a, j-b), (i+b, j-a), (i-b, j+a)))
                    if inp[i+b][j+a] == "#" and inp[i-b][j-a] == "#" and inp[i+a][j-b] == "#" and inp[i-a][j+b] == "#" and ((i+b, j+a), (i-b, j-a), (i+a, j-b), (i-a, j+b)) not in squares:
                        count += 1
                        squares.append(((i+b, j+a), (i-b, j-a), (i+a, j-b), (i-a, j+b)))

                    if inp[i+a][j-b] == "#" and inp[i-a][j+b] == "#" and inp[i+b][j+a] == "#" and inp[i-b][j-a] == "#" and ((i+a, j-b), (i-a, j+b), (i+b, j+a), (i-b, j-a)) not in squares:
                        count += 1
                        squares.append(((i+a, j-b), (i-a, j+b), (i+b, j+a), (i-b, j-a)))
                    if inp[i+b][j-a] == "#" and inp[i-b][j+a] == "#" and inp[i+a][j+b] == "#" and inp[i-a][j-b] == "#" and ((i+b, j-a), (i-b, j+a), (i+a, j+b), (i-a, j-b)) not in squares:
                        count += 1
                        squares.append(((i+b, j-a), (i-b, j+a), (i+a, j+b), (i-a, j-b)))



                    b += 1
                a += 1
    return count

def ctsv2_ai(inp: tuple[str, ...]) -> int:
    rows = len(inp)
    if rows == 0:
        return 0
    cols = len(inp[0])
    # Collect all '#' coordinates in a set for O(1) lookup
    hashes = {
        (r, c)
        for r in range(rows)
        for c in range(cols)
        if inp[r][c] == "#"
    }
    count = 0
    for r1, c1 in hashes:
        for r2, c2 in hashes:
            if (r1, c1) == (r2, c2):
                continue
            # Vector from point 1 to point 2
            dr = r2 - r1
            dc = c2 - c1
            # Rotate vector 90 degrees to find the other two corners
            r3, c3 = r2 - dc, c2 + dr
            r4, c4 = r1 - dc, c1 + dr
            if (r3, c3) in hashes and (r4, c4) in hashes:
                count += 1

    # Each square is found once for each of its 4 directed edges
    return count // 4

ts = ("""#...#
.....
.....
.....
#...#""",
""".#..#
.....
.....
.#..#
.....""",
""".....
.....
.##..
.##..
.....""",
"""#.###
.##.#
##.##
.#.#.
.##.#"""
)
"""
for t in ts:
    t1 = tuple(t.split('\n'))
    print(count_tree_squares(t1))

"""
t2 = """....#..
.......
#......
.......
......#
.......
..#...."""
"""
t2 = tuple(t2.split('\n'))
for _ in range(len(t2)):

    print('\n'.join(t2))
    print()
"""
if __name__ == "__main__":
    with open("./real_input_03.txt") as f:
        inp = tuple(map(lambda a: a.rstrip(), f.readlines()))
        assert len(inp) == len(inp[0])

    print(count_tree_squares(inp))
    print(ctsv2_ai(inp))
