def p1():
    with open("input.txt") as f:
        grid = f.read().splitlines()

        ROWS = len(grid)
        COLS = len(grid[0])

        squares = 0


        for row in range(ROWS):
            for col in range(COLS):
                if grid[row][col] != '#':
                    continue
                for i in range(COLS-1, col, -1):
                    if grid[row][i] != '#':
                        continue

                    d = i - col

                    if row + d >= ROWS or grid[row + d][i] != '#' or grid[row + d][col] != '#':
                        continue
                    squares += 1
        print(squares)
p1()


def p2():
    with open("input.txt") as f:
        grid = f.read().splitlines()

        ROWS = len(grid)
        COLS = len(grid[0])

        squares = 0

        for row in range(ROWS):
            for col in range(COLS):
                if grid[row][col] != '#':
                    continue
                for j in range(row, ROWS):
                    for i in range(COLS-1, col, -1):
                        down = j - row
                        right = i - col

                        if j + right >= ROWS or col - down < 0:
                            continue

                        if (grid[j][i] != '#' 
                            or grid[row + right][col - down] != '#'
                            or grid[j + right][i - down] != '#'):
                            continue


                        squares += 1
        print(squares)
p2()








