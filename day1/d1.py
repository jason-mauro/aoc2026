import heapq

def p1():
    with open("input.txt") as f:
        lines = f.read().splitlines()
        count = dict()
        for line in lines:
            num = int(line.strip())
            if not num in count:
                count[num] = 1
            else:
                count[num] += 1


        heap = [(-value, key) for key, value in count.items()]
        heapq.heapify(heap)

        ans = 1
        for i in range(3):
            ans *= heapq.heappop(heap)[1]
        print(ans)

p1()


def p2():
    with open("input.txt") as f:
        lines = f.read().splitlines()
        count = dict()
        for line in lines:
            num = int(line.strip())
            if not num in count:
                count[num] = 1
            else:
                count[num] += 1


        heap = [(value, key) for key, value in count.items()]
        heapq.heapify(heap)

        ans = 1
        for i in range(3):
            ans *= heapq.heappop(heap)[1]
        print(ans)

p2()
