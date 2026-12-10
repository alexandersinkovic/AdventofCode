from functools import reduce

from aocd import get_data
import aoc_utils as au

DATA = get_data(day=10, year=2026)
#DATA = open('day10.input').read()
MAPS = DATA.split('\n\n')
MAPS = [m.splitlines() for m in MAPS]


def analyzeMap(myMap: list[list[str]]):
    robots=[]
    goals=[]
    for y in range(1, len(myMap)-1):
        for x in range(1, len(myMap[y])-1):
            if myMap[y][x] == '@':
                robots.append((y, x))
            elif myMap[y][x] == 'S':
                goals.append((y, x))
    return robots, goals


def copyMap(myMap: list[list[str]]):
    newMap = [[c for c in line] for line in myMap]
    for line in newMap:
        for i in range(len(line)):
            if line[i] == '@':
                line[i] = '0'
            elif line[i] == 'S':
                line[i] = '.'
    return newMap


def floodFill(myMap: list[list[str]], distMap: list[list[str]], start: list[tuple[int, int]]):
    queue = start
    while queue:
        y, x = queue.pop(0)
        for dy, dx in au.DIRS_ADJ:
            ny, nx = y + dy, x + dx
            if myMap[ny][nx] in ['.', 'S']:
                if distMap[ny][nx] == '.':
                    distMap[ny][nx] = str(int(distMap[y][x]) + 1)
                    queue.append((ny, nx))
                elif distMap[ny][nx] != '.':
                    if int(distMap[y][x]) + 1 < int(distMap[ny][nx]):
                        distMap[ny][nx] = str(int(distMap[y][x]) + 1)
                        queue.append((ny, nx))
    return distMap

def p1():
    #au.printMatrixAsString(MAPS[0])
    res = 1
    for m in MAPS:
        robots, goals = analyzeMap(m)
        #print(f'Robots: {robots}, Goals: {goals}')
        newMap = copyMap(m)
        distMap = floodFill(m, newMap, robots)
        #au.printMatrixAsString(distMap)
        for y, x in goals:
            print(f'Distance to goal {y, x}: {distMap[y][x]}')
            
        res = res * sum([int(distMap[y][x]) for y, x in goals])
    print(f'Result: {res}')

def p2():
    pass

p1()
#p2()