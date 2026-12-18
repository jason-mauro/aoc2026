from collections import deque

def p1():
    with open("input.txt") as f:
        lines = f.read().splitlines()

        adj = dict()

        for line in lines:
            parts = line.replace('-', ',').split(',')

            n1 = int(parts[0])

            

            for i in range(1, len(parts)):
                if not n1 in  adj:
                    adj[n1] = []



                node = int(parts[i])
                if not node in adj:
                    adj[node] = []


                adj[n1].append(node)
                adj[node].append(n1)


        # BFS from the middle would reach each corner at the same time so track if we get to all 4.
        # If we see a corner, we can end prematurely
        def bfs(adj, node):
            q = deque()
            
            l = 0

            q.append(node)
            visited = set()

            while q:
                amount = len(q)

                corners = 0
                for i in range(amount):
                    id = q.popleft()
                    if id in visited:
                        continue

                    visited.add(id)

                    for n in adj[id]:
                        q.append(n)

                    if len(adj[id]) == 2:
                        corners += 1

                if corners == 4:
                    return node
                elif corners > 0:
                    return -1

            return -1

        for node in adj.keys():
            if bfs(adj, node) != -1:
                print(node)
                break


p1()


def p2():
    with open("input.txt") as f:
        lines = f.read().splitlines()

        adj = dict()

        for line in lines:
            parts = line.replace('-', ',').split(',')

            n1 = int(parts[0])

            

            for i in range(1, len(parts)):
                if not n1 in  adj:
                    adj[n1] = set()



                node = int(parts[i])
                if not node in adj:
                    adj[node] = set()


                adj[n1].add(node)
                adj[node].add(n1)


        # BFS from the middle would reach each corner at the same time so track if we get to all 4.
        # If we see a corner, we can end prematurely
        def bfs(adj, node):
            q = deque()
            
            l = 0

            q.append(node)
            visited = set()

            while q:
                amount = len(q)

                corners = 0
                for i in range(amount):
                    id = q.popleft()
                    if id in visited:
                        continue

                    visited.add(id)

                    for n in adj[id]:
                        q.append(n)

                    if len(adj[id]) == 2:
                        corners += 1

                if corners == 2:
                    return l 

                l += 1

            return -1

        length = 0
        corner = 0
        for node in adj.keys():
            if len(adj[node]) == 2:
                length = bfs(adj, node) + 1
                corner = node
                break


        grid = [[0] * length for _ in range(length)] 

        grid[0][0] = corner 
        n1, n2  = adj[corner]

        grid[0][1] = n1
        grid[1][0] = n2

        used = set() 
        used.add(corner)
        used.add(n1)
        used.add(n2)

        # Build the graph in an actual grid form
        for col in range(1, length):
            # Set grid[1][col]

            leftNode  = adj[grid[1][col-1]].difference(used)

            topNode  =  adj[grid[0][col]].difference(used)


            grid[1][col] = leftNode.intersection(topNode).pop()


            used.add(grid[1][col])

            #update grid[0][col + 1]

            if col != length - 1:
                grid[0][col + 1] = adj[grid[0][col]].difference(used).pop()
                used.add(grid[0][col + 1])

        for row in range(2, length):
            # Set first entry
            grid[row][0] = adj[grid[row-1][0]].difference(used).pop()
            used.add(grid[row][0])

            for col in range(1, length):
                # Set grid[1][col]

                leftNode  = adj[grid[row][col-1]].difference(used)

                topNode  =  adj[grid[row -1][col]].difference(used)

                grid[row][col] = leftNode.intersection(topNode).pop()


                used.add(grid[row][col])


        one = (0,0)
        two = (0,0)
        three = (0,0)
        ans  = (0, 0)
        for row in range(length):
            for col in range(length):
                if grid[row][col] == 1:
                    one = (row, col)
                if grid[row][col] == 2:
                    two = (row, col)
                if grid[row][col] == 3:
                    three = (row, col)

                if grid[row][col] == 2026:
                    ans = (row, col)

        x1, y1 = one
        x2, y2 = two
        x3, y3 = three


        def flip_vert():
            new_grid = [[0] * length for _ in range(length)] 
            for row in range(length-1, -1, -1):
                for col in range(length):
                    new_grid[length-1 - row][col] = grid[row][col] 
            return new_grid


        def flip_horizontal():
            new_grid = [[0] * length for _ in range(length)] 
            for row in range(length):
                for col in range(length-1, -1, -1):
                    new_grid[row][length-1-col] = grid[row][col] 
            return new_grid




        def rotate():
            new_grid = [[0] * length for _ in range(length)] 
            for col in range(length):
                for row in range(length-1, -1, -1):
                    new_grid[col][length-1-row] = grid[row][col]
            return new_grid


        def find_2026(grid):
            one = (0,0)
            two = (0,0)
            three = (0,0)
            ans  = (0, 0)
            for row in range(length):
                for col in range(length):
                    if grid[row][col] == 1:
                        one = (row, col)
                    if grid[row][col] == 2:
                        two = (row, col)
                    if grid[row][col] == 3:
                        three = (row, col)

                    if grid[row][col] == 2026:
                        ans = (row, col)

            x1, y1 = one
            x2, y2 = two
            x3, y3 = three
            ansx, ansy = ans

            if (x1 - x2 == 47-29 and
                x1-x3 == 47-56 and
                x2 - x3 == 29-56 and
                y1 - y2 == 30-59 and
                y1-y3 == 30-35 and
                    y2 - y3 == 59-35):
                return (True, ansx - x1 +  47, ansy - y1 + 30)

            return (False, 0, 0)


        answer = (0, 0)
        for i in range(4):
            found, ansx, ansy = find_2026(grid)
            if found:
                answer = (ansx, ansy)
                break
            found, ansx, ansy = find_2026(flip_vert())
            if found:
                answer = (ansx, ansy)
                break
            found, ansx, ansy = find_2026(flip_horizontal())
            if found:
                answer = (ansx, ansy)
                break
            grid = rotate()


        print(answer)

            







            
            





p2()

