r = "roygbv"


def part_one(p):
    s = "r"
    d = 0
    for c in p:
        d += (r.index(c) - r.index(s)) % 6
        if (c == s): d+= 6
        s = c
    return d


def part_two(p):
    def max_dist(c):
        i = r.index(c)
        return r[i::-1] + r[:i:-1]
    s = "r"
    d = 0
    p_dict = {"r": 0, "o": 0, "y": 0, "g": 0, "b": 0, "v": 0}
    for c in p: p_dict[c]+=1
    for _ in range(len(p)):
        for c in max_dist(s): 
            if p_dict[c]: 
                p_dict[c] -= 1
                d += (r.index(c) - r.index(s)) % 6
                if (c == s): d+= 6
                s = c
                break
    return d


if __name__ == "__main__":
    f = open(0).read().strip()
    print(f"Solution to part one {part_one(f)}")
    print(f"Solution to part two {part_two(f)}")
