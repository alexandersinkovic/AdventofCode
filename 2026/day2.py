from aocd import get_data
import aoc_utils as au

DATA = get_data(day=2, year=2026)
#DATA = open('day2.input').read()
INPUT = DATA.splitlines()[0]

COLORS = {'r': 1, 'o': 2, 'y': 3, 'g': 4, 'b': 5, 'v': 6}

def p1():
    dist = 0
    instructions = 'r' + INPUT
    for i in range(len(instructions) - 1):
        if instructions[i] == instructions[i+1]:
            dist += 6
        else:
            dist += (COLORS[instructions[i+1]] - COLORS[instructions[i]]) % 6
    print(dist)


def p2():
    print((len(INPUT) * 6) - 5)
    
    

#p1()
#1990 too low

p2()