def printing_cost(inp: tuple[str, ...]) -> int:
    i_cost = 0
    for ei in inp:
        si = ei.strip("?")
        if "?" not in si:
            if len(si) == 0:
                i_cost += 1
                continue
            p_size = 1
            while p_size < len(si):
                for idx, ec in enumerate(si):
                    if si[idx] != si[idx % p_size]:
                        p_size += 1
                        break
                else:
                    break
            i_cost += p_size

        else:
            max_cost = len(si)
            bucket_size = 1
            while bucket_size < max_cost:
                bucket = {}
                for idx, ec in enumerate(si):
                    if ec == "?":
                        continue
                    elif (idx % bucket_size) not in bucket:
                        bucket[idx % bucket_size] = ec
                    elif ec != bucket[idx % bucket_size]:
                        bucket_size += 1
                        break
                else:
                    break

            i_cost += bucket_size

    return i_cost


print(f"{printing_cost(("rgbrgbrgbr",)) = }")
print(f"{printing_cost(("?rv",)) = }")
print(f"{printing_cost(("o??v???y",)) = }")
print(f"{printing_cost(("??bg?v??",)) = }")
print(f"{printing_cost(("????b???",)) = }")
print(f"{printing_cost(("???",)) = }")


if __name__ == "__main__":
    with open("./real_input_04.txt") as f:
        inp = tuple(map(lambda a: a.strip(), f.readlines()))
    print(printing_cost(inp))
    inp2 = ''.join(inp)
    print(printing_cost((inp2,)))
