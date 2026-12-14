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

                    if len(adj[id]) == 3:
                        corners += 1

                if corners == 4:
                    return l 
                elif corners > 0:
                    return -1

                l += 1

            return -1

        for node in adj.keys():
            length = bfs(adj, node)
            if length != -1:
                n = length * 2 + 1 
                break


        grid = [[0] * n] * n




p2()







