from aocd import get_data
import re

DATA = get_data(day=11, year=2026)
#DATA = open('day11.input').read()
INPUT = DATA.splitlines()

IF_GT = 'if acc >'
IF_LT = 'if acc <'

def operation(a, op, b, acc):
    if op == '+':
        return acc + int(b)
    else:
        return int(a) - acc

def if_gt(acc, n):
    return acc > n

def if_lt(acc, n):
    return acc < n

def parse_input(inp: list[str]):
    return [line[6:] for line in inp]

def run(program: list[str], item):
    acc = item
    print(acc)
    for line in program:
        #print(line)
        if re.search(IF_GT, line) and if_gt(acc, int(line[line.find('>') + 1:]))\
         or re.search(IF_LT, line) and if_lt(acc, int(line[line.find('<') + 1:])):
                a, op, b, _, _, _, _ = line.split(' ')
                acc = operation(a, op, b, acc)
        if not (re.search(IF_GT, line) or re.search(IF_LT, line)):
            a, op, b = line.split(' ')
            acc = operation(a, op, b, acc)
        #print(acc)
    print(acc)


def create_ranges(goals: list[list[int]], a: str, op: str, b:str, comp: str, c: str):
    next_goals = []
    c = int(c)
    for range in goals:
        if comp == '<':
            if range[0] >= c:
                next_goals.append(range)
            elif range[1] >= c:
                next_goals.append([c, range[1]])
            shifted_range = shift_range(range, a, b, op)
            if shifted_range[1] < c:
                next_goals.append(shifted_range)
            elif shifted_range[0] < c:
                next_goals.append([shifted_range[0], c-1])
        else:
            if range[1] <= c:
                next_goals.append(range)
            elif range[0] <= c:
                next_goals.append([range[0], c])
            shifted_range = shift_range(range, a, b, op)
            if shifted_range[0] > c:
                next_goals.append(shifted_range)
            elif shifted_range[1] > c:
                next_goals.append([c+1, shifted_range[1]])
    return next_goals

def shift_ranges(ranges, shifta, shiftb, op):
    return [shift_range(r, shifta, shiftb, op) for r in ranges]

def shift_range(my_range, shifta, shiftb, op):
    if op == '+':
        return [my_range[0] - int(shiftb), my_range[1] - int(shiftb)]
    else:
        return [int(shifta) - my_range[1], int(shifta) - my_range[0]]

def merge_ranges(ranges):
    sorted_ranges = sorted(ranges, key =lambda r: r[0])
    merged_ranges = []
    next_range = sorted_ranges[0]
    for r in sorted_ranges[1:]:
        if r[0] == next_range[1] + 1:
            next_range = [next_range[0], r[1]]
        else:
            merged_ranges.append(next_range)
            next_range = r
    merged_ranges.append(next_range)
    return merged_ranges

def calc_res(ranges):
    return sum([abs(r[1] - r[0]) + 1 for r in ranges])

def p1():
    my_in = parse_input(INPUT)
    run(my_in, 2026)

def p2():
    instructions = parse_input(INPUT)[::-1]
    goals = [[2026, 2026]]
    #print(goals)
    for instr in instructions:
        print(instr)
        if re.search('if', instr):
            a, op, b, _, _, comp, c = instr.split(' ')
            goals = create_ranges(goals, a, op, b, comp, c)
            #print(goals)
        else:
            a, op, b = instr.split(' ')
            goals = shift_ranges(goals, a, b, op)
            #print(goals)
        goals = merge_ranges(goals)
        #print(goals)
    print(calc_res(goals))


#p1()
p2()
#582701450750214 too high