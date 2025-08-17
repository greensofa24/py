playableBoard = [
[1, 1, 1, 1],
[1, 1, 1, 1],
[1, 1, 1, 1],
[0, 0, 0, 0],
[0, 0, 0, 0],
[2, 2, 2, 2],
[2, 2, 2, 2],
[2, 2, 2, 2]
]

board = []

'''[
[0, 2, 0, 2, 0, 2, 0, 2],
[2, 0, 2, 0, 2, 0, 2, 0],
[0, 2, 0, 2, 0, 2, 0, 2],
[1, 0, 1, 0, 1, 0, 1, 0],
[0, 1, 0, 1, 0, 1, 0, 1],
[3, 0, 3, 0, 3, 0, 3, 0],
[0, 3, 0, 3, 0, 3, 0, 3],
[3, 0, 3, 0, 3, 0, 3, 0]
]'''

'''
def parseNotation(string):
'''

def updateDBoard():
    global board
    board = playableBoard
    for i in range(len(board)):
        for j in range(len(board[i])):
            if i % 2 == 0:
                board[i][j] = [0, board[i][j] + 1]
            if i % 2 == 1:
                board[i][j] = [board[i][j] + 1, 0]
        board[i] = [k for l in board[i] for k in l]

def displayBoard():
    for i in board:
        for j in i:
            match j:
                case 0:
                    print("\u25a0 ", end="")
                case 1:
                    print("\u25a1 ", end="")
                case 2:
                    print("\u25cf ", end="")
                case 3:
                    print("\u25cb ", end="")
        print()

updateDBoard()
displayBoard()
