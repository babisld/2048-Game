from tkinter import *
import random

globalMap: list[list]
permissionMap: list[list]


def swap(listToSwap, item1, item2):
    listToSwap[item1], listToSwap[item2] = listToSwap[item2], listToSwap[item1]


def checkFinished():
    whatNext = "lost"
    for i in range(4):
        for j in range(4):
            if globalMap[i][j] == "2048":
                # Won
                whatNext = "won"
            elif globalMap[i][j] == "#":
                # Move available
                whatNext = "continue"
            elif (i < 3 and globalMap[i + 1][j] == globalMap[i][j]) or (j < 3) and globalMap[i][j + 1] == globalMap[i][
                j]:
                # Move available
                whatNext = "continue"
    if whatNext != "continue":
        bUp.config(state="disabled")
        bDown.config(state="disabled")
        bRight.config(state="disabled")
        bLeft.config(state="disabled")
        win.unbind("<Left>")
        win.unbind("<Right>")
        win.unbind("<Up>")
        win.unbind("<Down>")
        if whatNext == "won":
            for i in range(4):
                for j in range(4):

                    labelMap[i][j].config(background="#ffbf00")
                    if globalMap[i][j] == "2048":
                        labelMap[i][j].config(text="2048")
                    else:
                        labelMap[i][j].config(text="You Won")
        elif whatNext == "lost":
            for i in range(4):
                for j in range(4):
                    labelMap[i][j].config(text="You lost", background="#ff0000")





def spawnNumber():
    positions = []
    for i in range(4):
        for j in range(4):
            if globalMap[i][j] == "#":
                positions.append([i, j])
    position = random.choice(positions)
    chances = ["2" for _ in range(9)]
    chances.append("4")
    globalMap[position[0]][position[1]] = random.choice(chances)



def moveRight(event=None):
    for i in range(4):
        for j in range(4):
            permissionMap[i][j] = False
    madeMove = False
    for row in range(4):
        for column in range(4 - 2, -1, -1):
            columnDemo = column
            while 1:
                if columnDemo < 3:
                    if globalMap[row][columnDemo] != "#":
                        if globalMap[row][columnDemo + 1] == "#":
                            swap(globalMap[row], columnDemo, columnDemo + 1)
                            swap(permissionMap[row], columnDemo, columnDemo + 1)
                            columnDemo += 1
                            madeMove = True

                        elif globalMap[row][columnDemo + 1] == globalMap[row][columnDemo] and \
                                permissionMap[row][columnDemo + 1] == False:
                            globalMap[row][columnDemo + 1] = str(int(globalMap[row][columnDemo]) * 2)
                            globalMap[row][columnDemo] = "#"
                            permissionMap[row][columnDemo + 1] = True
                            madeMove = True

                        else:
                            break
                    else:
                        break
                else:
                    break
    if madeMove:
        spawnNumber()
    displayMap()
    checkFinished()


def moveLeft(event=None):
    for i in range(4):
        for j in range(4):
            permissionMap[i][j] = False
    madeMove = False
    for row in range(4):
        for column in range(1, 4):
            columnDemo = column
            while 1:
                if columnDemo > 0:
                    if globalMap[row][columnDemo] != "#":
                        if globalMap[row][columnDemo - 1] == "#":
                            swap(globalMap[row], columnDemo, columnDemo - 1)
                            swap(permissionMap[row], columnDemo, columnDemo - 1)
                            columnDemo -= 1
                            madeMove = True

                        elif globalMap[row][columnDemo - 1] == globalMap[row][columnDemo] and \
                                permissionMap[row][columnDemo - 1] == False:
                            globalMap[row][columnDemo - 1] = str(int(globalMap[row][columnDemo]) * 2)
                            globalMap[row][columnDemo] = "#"
                            permissionMap[row][columnDemo - 1] = True
                            madeMove = True

                        else:
                            break
                    else:
                        break
                else:
                    break
    if madeMove:
        spawnNumber()
    displayMap()
    checkFinished()
def moveUp(event=None):
    for i in range(4):
        for j in range(4):
            permissionMap[i][j] = False
    madeMove = False
    for column in range(4):
        for row in range(1, 4):
            rowDemo = row
            while 1:
                if rowDemo > 0:
                    if globalMap[rowDemo][column] != "#":

                        if globalMap[rowDemo - 1][column] == "#":
                            globalMap[rowDemo - 1][column], globalMap[rowDemo][column] = globalMap[rowDemo][
                                column], globalMap[rowDemo - 1][column]
                            permissionMap[rowDemo - 1][column], permissionMap[rowDemo][column] = \
                                permissionMap[rowDemo][column], permissionMap[rowDemo - 1][column]

                            # swap(globalMap[row], rowDemo, rowDemo + 1)
                            # swap(permissionMap[row], rowDemo, rowDemo + 1)
                            rowDemo -= 1
                            madeMove = True

                        elif globalMap[rowDemo - 1][column] == globalMap[rowDemo][column] and \
                                permissionMap[rowDemo - 1][column] == False:
                            globalMap[rowDemo - 1][column] = str(int(globalMap[rowDemo][column]) * 2)
                            globalMap[rowDemo][column] = "#"
                            permissionMap[rowDemo - 1][column] = True
                            madeMove = True
                        else:
                            break
                    else:
                        break
                else:
                    break
    if madeMove:
        spawnNumber()
    displayMap()
    checkFinished()
def moveDown(event=None):
    for i in range(4):
        for j in range(4):
            permissionMap[i][j] = False
    madeMove = False
    for column in range(4):
        for row in range(4 - 2, -1, -1):
            rowDemo = row
            while 1:
                if rowDemo < 3:
                    if globalMap[rowDemo][column] != "#":

                        if globalMap[rowDemo + 1][column] == "#":
                            globalMap[rowDemo + 1][column], globalMap[rowDemo][column] = globalMap[rowDemo][
                                column], globalMap[rowDemo + 1][column]
                            permissionMap[rowDemo + 1][column], permissionMap[rowDemo][column] = \
                                permissionMap[rowDemo][column], permissionMap[rowDemo + 1][column]

                            # swap(globalMap[row], rowDemo, rowDemo + 1)
                            # swap(permissionMap[row], rowDemo, rowDemo + 1)
                            rowDemo += 1
                            madeMove = True

                        elif globalMap[rowDemo + 1][column] == globalMap[rowDemo][column] and \
                                permissionMap[rowDemo + 1][column] == False:
                            globalMap[rowDemo + 1][column] = str(int(globalMap[rowDemo][column]) * 2)
                            globalMap[rowDemo][column] = "#"
                            permissionMap[rowDemo + 1][column] = True
                            madeMove = True

                        else:
                            break
                    else:
                        break
                else:
                    break

    if madeMove:
        spawnNumber()
    displayMap()
    checkFinished()


win = Tk()
labelMap = [[Label(width=10, height=5, borderwidth=2, relief="groove") for i in range(4)] for j in range(4)]
for i in range(4):
    for j in range(4):
        labelMap[i][j].grid(row=i + 1, column=j)
def displayMap():
    for i in range(4):
        for j in range(4):
            if globalMap[i][j] != "#":
                labelMap[i][j].config(text=globalMap[i][j], background={"2": "#dbdbdb", "4": "#adad7d", "8": "#d6a569", "16": "#f2a03d", "32": "#ab2224", "64": "#cf292c", "128": "#f5b664", "256": "#dbbd25", "512": "#c4a50a", "1024": "#1df5ee"}[globalMap[i][j]])
            else:
                labelMap[i][j].config(text="", background="white")
bUp = Button(text="up", command=moveUp)
bUp.grid(row=5, column=0)
bDown = Button(text="down", command=moveDown)
bDown.grid(row=5, column=1)
bRight = Button(text="right", command=moveRight)
bRight.grid(row=5, column=2)
bLeft = Button(text="left", command=moveLeft)
bLeft.grid(row=5, column=3)
def start():
    global globalMap
    global permissionMap
    for i in range(4):
        for j in range(4):
            labelMap[i][j].config(text="", background="white")

    globalMap = [["#" for j in range(4)] for i in range(4)]
    permissionMap = [[False for n in range(4)] for x in range(4)]
    win.bind("<Up>", moveUp)
    win.bind("<Down>", moveDown)
    win.bind("<Left>", moveLeft)
    win.bind("<Right>", moveRight)
    bUp.config(state="active")
    bDown.config(state="active")
    bRight.config(state="active")
    bLeft.config(state="active")
    spawnNumber()
    spawnNumber()
    displayMap()


start()
bRestart = Button(text="Restart", command=start)
bRestart.grid(row=0, column=3)
win.mainloop()





