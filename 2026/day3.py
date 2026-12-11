from aocd import get_data
import aoc_utils as au

DATA = get_data(day=3, year=2026)
#DATA = open('day3.input').read()
INPUT = au.splitTwice(DATA)

def p1():
    count = 0
    for y1 in range(len(INPUT) - 1):
        for x1 in range(len(INPUT[0]) - 1):
            for x2 in range(x1 + 1, len(INPUT[0])):
                if INPUT[y1][x1] == '#' and INPUT[y1][x2] == '#':
                    y2 = y1 + x2 - x1
                    if y2 >= len(INPUT):
                        continue
                    if INPUT[y2][x1] == '#' and INPUT[y2][x2] == '#':
                        count += 1
    print(count)

def p2():
    count = 0
    for y1 in range(len(INPUT) - 1):
        for x1 in range(len(INPUT[0]) - 1):
            for y2 in range(y1, len(INPUT)):
                for x2 in range(x1 + 1, len(INPUT[0])):
                    if INPUT[y1][x1] == '#' and INPUT[y2][x2] == '#':
                        dy = x2 - x1
                        dx = y2 - y1
                        if 0 <= y1 + dy < len(INPUT) and \
                           0 <= x1 - dx < len(INPUT[0]) and \
                           0 <= y2 + dy < len(INPUT) and \
                           0 <= x2 - dx < len(INPUT[0]) and \
                           INPUT[y1 + dy][x1 - dx] == '#' and \
                           INPUT[y2 + dy][x2 - dx] == '#':
                            count += 1
    print(count)

#p1()
p2()