def part_one(input):
    solution = 0
    palin = lambda x: x[:len(x)//2:] == x[len(x)//2::] and x[0] != '0' 
    for a,b in input:
        for id in range(a,b):
            if not len(str(id))%2 and palin(str(id)):
                solution += id
    print(f"solution to part one: {solution}")

from textwrap import wrap
def part_two(input):
    solution = 0
    def valid(x):
        x_str = str(x)
        if x_str[0] == '0':
            return 0
        for div in range(2,len(x_str)):
            if len(x_str)%div: 
                continue
            partition = len(x_str)//div
            if len(set(wrap(x_str, partition))) == 1: 
                return x
        if len(set(wrap(x_str, 1))) == 1: return x 
        return 0
    for a,b in input:
        for id in range(a,b+1):
            solution += valid(id)
    print(f"solution to part two: {solution}")

if __name__ == "__main__":
    convert = lambda s: (int(s.split('-')[0]), int(s.split('-')[1]))
    *l, = map(convert, open("input.txt", "r").read().split(','))
    #*l, = map(convert, open("test.txt", "r").read().split(','))
    part_one(l)
    part_two(l)
