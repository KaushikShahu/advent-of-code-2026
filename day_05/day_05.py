# [0->2] [bksp] [4] [oct] [1->9] [/2] [*8] [*5] [9] is the real input for me.

fun_map = {
    '[0->2]' : lambda a: a.replace('0', '2'),
    'bksp'   : lambda a: str(int(a) // 10),
    '[4]'    : lambda a: '4' if a == '0' else a + '4',
    '[oct]'  : lambda a: oct(int(a))[2:],
    '[1->9]' : lambda a: a.replace('1', '9'),
    '[/2]'   : lambda a: str(int(a) // 2),
    '[*8]'   : lambda a: str(int(a) * 8),
    '[*5]'   : lambda a: str(int(a) * 5),
    '[9]'    : lambda a: '9' if a == '0' else a + '9'
}

val1 = {fun_map[ek]('0') for ek in fun_map.keys()}
val2 = {fun_map[ek](ev) for ek in fun_map.keys() for ev in val1}
val3 = {fun_map[ek](ev) for ek in fun_map.keys() for ev in val2}

vals = val1 | val2 | val3
print(sum(map(int,vals)))

fun_map_2 = {
    '[0->2]' : lambda a: a.replace('0', '2'),
    'bksp'   : lambda a: str(int(a) // 10),
    '[4]'    : lambda a: '4' if a == '0' else a if len(a) == 4 else a + '4',
    '[oct]'  : lambda a: oct(int(a))[2:] if len(oct(int(a))[2:]) <= 4 else a,
    '[1->9]' : lambda a: a.replace('1', '9'),
    '[/2]'   : lambda a: str(int(a) // 2),
    '[*8]'   : lambda a: a if int(a) >= 1250 else str(int(a) * 8),
    '[*5]'   : lambda a: a if int(a) >= 2000 else str(int(a) * 5),
    '[9]'    : lambda a: '9' if a == '0' else a if len(a) == 4 else a + '9'
}

v2_1 = {fun_map_2[ek]('0') for ek in fun_map_2.keys()}

v2s = [v2_1]
while True:
    v2_t = {fun_map_2[ek](ev) for ek in fun_map_2.keys() for ev in v2s[-1]}
    if v2_t != v2s[-1]:
        v2s.append(v2_t)
        continue
    break

v2_vals = set()
for v in v2s:
    v2_vals |= v

#print(v2_vals)
print(sum(map(int, v2_vals)))
