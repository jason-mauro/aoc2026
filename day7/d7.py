from dataclasses import dataclass

@dataclass
class BetweenPoints:
    pointA: str
    pointB: str

@dataclass 
class FromPoint:
    offset: (int, int)
    point: str

def parse(found, to_solve,  lines):
    for line in lines:
        if 'between' in line:
            parts = line.split()
            to_solve[parts[0]] = BetweenPoints(parts[-1], parts[-3])
        elif 'from' in line:
            parts = line.split()
            offset = tuple(int(x) for x in parts[2].split(','))
            to_solve[parts[0]] = FromPoint(offset, parts[-1])
        else:
            parts = line.split()
            found[parts[0]] = tuple(int(x) for x in parts[-1].split(','))

def solve(point, found, to_solve):
    if point in found:
        return found[point]

    match to_solve[point]:
        case FromPoint(offset, p):
            coord = tuple(a + b for a,b in zip(offset, solve(p, found, to_solve)))
            found[point] = coord
            return coord

        case BetweenPoints(a, b):
            coord = tuple((x + y) // 2 for x,y in zip(solve(a, found, to_solve), solve(b, found, to_solve)))
            found[point] = coord
            return coord

    

def p1():
    with open("input.txt") as f:
        lines = f.read().splitlines()

        
        found = dict()
        to_solve = dict()
        pos = dict()

        parse(found, to_solve, lines)

        print(solve("SHOVEL", found, to_solve))
p1()



def p2():
    with open("input.txt") as f:
        lines = f.read().splitlines()

        
        found = dict()
        to_solve = dict()

        parse(found, to_solve,  lines)

        length = len(found)

        while True:
            old_length = length

            for key, value in list(to_solve.items()):
                match value:
                    case FromPoint(offset, point):
                        print("HERE")

                    case BetweenPoints(a, b):
                        print("HERE")


                    # del to_solve[key]


            length = len(found)

            if old_length == length:
                break

p2()




        
