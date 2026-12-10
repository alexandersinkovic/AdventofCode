from functools import reduce

from aocd import get_data
import aoc_utils as au

DATA = get_data(day=1, year=2026)
#DATA = open('dayX.input').read()
INPUT = DATA.splitlines()

def p1():
    counter = {}
    for n in INPUT:
        au.add_to_num_dict(n, 1, counter)
    s = sorted(counter.items(), key=lambda x: x[1], reverse=True)
    print(reduce(lambda a, b: a * b, [int(x[0]) for x in s[:3]]))

def p2():
    counter = {}
    for n in INPUT:
        au.add_to_num_dict(n, 1, counter)
    s = sorted(counter.items(), key=lambda x: x[1])
    print(reduce(lambda a, b: a * b, [int(x[0]) for x in s[:3]]))

p1()
p2()