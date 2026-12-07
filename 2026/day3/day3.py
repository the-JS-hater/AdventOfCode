def part_one(m):
    w = len(m[0])
    h = len(m)
    n = 0
    for y in range(h):
        for x in range(w):
            if m[y][x] == "#":
                x1 = x + 1
                y1 = y + 1
                while x1 < w and y1 < h:
                    n += (m[y1][x1] == "#" and m[y1][x] == "#" and m[y][x1] == "#")
                    x1 += 1
                    y1 += 1
    return n


def part_two(m):
    w = len(m[0])
    h = len(m)
    n = 0
    for y in range(h):
        for x in range(w):
            if m[y][x] == "#":
                for dx in range(1, w):
                    for dy in range(0, min(x, w) + 1):
                        if x + dx >= w or y + dx + dy >= h: break
                        n += (m[y+dy][x+dx] == "#" and m[y+dx+dy][x+dx-dy] == "#" and m[y+dx][x-dy] == "#")
    return n


if __name__ == "__main__":
    m = open(0).readlines()
    print(f"Solution to part one {part_one(m)}")
    print(f"Solution to part two {part_two(m)}")
