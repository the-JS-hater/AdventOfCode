def part_one(ns):
    d = {}
    for n in ns:
        if n in d: d[n]+=1
        else: d[n]=1
    s = sorted(d.items(), key=lambda i: i[1])
    return s[-1][0]*s[-2][0]*s[-3][0]


def part_two(ns):
    d = {}
    for n in ns:
        if n in d: d[n]+=1
        else: d[n]=1
    s = sorted(d.items(), key=lambda i: i[1])
    return s[0][0]*s[1][0]*s[2][0]
    


if __name__ == "__main__":
    ns = [int(l) for l in open(0).readlines()]
    print(f"Solution to part one {part_one(ns)}")
    print(f"Solution to part two {part_two(ns)}")
