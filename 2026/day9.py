from aocd import get_data
import aoc_utils as au

DATA = get_data(day=9, year=2026)
#DATA = open('day9.input').read()
INPUT = au.splitTwice(DATA)

PRINTTIME = {'|': 2, '-': 3, '7': 7, 'J': 13, 'L': 11, 'F': 5}

# U, D, L, R
PATHS = [#No Path
         [#No Path
             [#No Path
              ['X','X','X'],
              # Path
              ['X','-', '-'],
              # Unknown
              ['X','-','-']
             ],
          # Path
             [   #No Path
                 ['X','F','F'],
                 #Path
                 ['7','X','7'],
                 #Unknown
                 ['7','F','X']
             ],
          # Unknown
             [   # No Path
                 ['X','F','F'],
                 #Path
                 ['7','-','X'],
                 #Unknown
                 ['7','X','X'],
             ]
         ],
         # Path
         [  # No Path
            [   #No Path
                ['X','L','L'],
                # Path
                ['J','X','J'],
                # Unknown
                ['J','L','X']],
            # Path 
             [   #No Path
                 ['|', 'X','|'],
                 #Path
                 ['X','X','X'],
                 #Unknown
                 ['|','X','|']
             ],
            # Unknown
             [  # No Path
                 ['|','L','X'],
                 #Path
                 ['J','X','J'],
                 #Unknown
                 ['X','L','X']
            ]
         ],
         # Unknown
         [  # No Path
            [   #No Path
                ['X','L','L'],
                # Path
                ['J','-','X'],
                # Unknown
                ['J','X','X']],
            # Path 
             [   #No Path
                 ['|','F','X'],
                 #Path
                 ['7','X','7'],
                 #Unknown
                 ['X','F','X']
             ],
            # Unknown
             [  # No Path
                 ['|','X','X'],
                 #Path
                 ['X','-','X'],
                 #Unknown
                 ['X','X','X']
            ]
         ]]

def deduceMainBoard(board: list[list[str]]) -> tuple[list[list[str]], bool]: 
    boardHasBeenUpdated = False
    for y in range(len(board)):
        for x in range(len(board[y])):
            # #print(board[y][x])
            if board[y][x] == '.':
                myPath = []
                # Up
                if y - 1 >= 0:
                    if board[y - 1][x] in ['|', '7', 'F']:
                        myPath.append(1)
                    elif board[y-1][x] == '.':
                        myPath.append(2)
                    else:
                        myPath.append(0)
                else:
                    myPath.append(0)
                # Down
                if y + 1 < len(board):
                    if board[y + 1][x] in ['|', 'J', 'L']:
                        myPath.append(1)
                    elif board[y + 1][x] == '.':
                        myPath.append(2)
                    else:
                        myPath.append(0)
                else:
                    myPath.append(0)
                # Left
                if x - 1 >= 0:
                    if board[y][x - 1] in ['-', 'L', 'F']:
                        myPath.append(1)
                    elif board[y][x - 1] == '.':
                        myPath.append(2)
                    else:
                        myPath.append(0)
                else:
                    myPath.append(0)
                # Right
                if x + 1 < len(board[y]):
                    if board[y][x + 1] in ['-', '7', 'J']:
                        myPath.append(1)
                    elif board[y][x + 1] == '.':
                        myPath.append(2)
                    else:
                        myPath.append(0)
                else:
                    myPath.append(0)
                #print(myPath)
                u, d, l, r = myPath
                if PATHS[u][d][l][r] != 'X':
                    board[y][x] = PATHS[u][d][l][r]
                    boardHasBeenUpdated = True
    return board, boardHasBeenUpdated

def calcBoard(board: list[list[str]]) -> int:
    total = 0
    for y in range(len(board)):
        for x in range(len(board[y])):
            if board[y][x] not in ['.', '#']:
                total += (1 + y + 1000 * x) * PRINTTIME[board[y][x]]
    return total

def p1():
    hasBeenUpdated = True
    myBoard = INPUT
    while hasBeenUpdated:
        #au.printMatrixAsString(myBoard)
        #print('')
        myBoard, hasBeenUpdated = deduceMainBoard(myBoard)
    print('')
    print(calcBoard(myBoard))

def p2():
    pass

p1()
#p2()