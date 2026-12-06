def p1():
    with open("input.txt") as f:
        content = f.read().strip()

        indexes = {
            'r' : 0,
            'o' : 1,
            'y' : 2,
            'g' : 3,
            'b' : 4,
            'v' : 5
        }

        distance = 0
        curr_index = 0

        for c in content:
            new_index = indexes[c]

            d = new_index - curr_index
            if d  > 0:
                distance += d 
            else:
                distance += 6 + d 

            curr_index = new_index
        print(distance)
p1()

def p2():
    with open("input.txt") as f:
        content = f.read().strip()

        colors = {
            'r' : 0,
            'o' : 0,
            'y' : 0,
            'g' : 0,
            'b' : 0,
            'v' : 0
        }

        indexes = [ 'r', 'o', 'y', 'g', 'b', 'b']

        distance = 0
        curr_index = 0
        
        count = 0

        for c in content:
            count += 1
            colors[c] += 1


        curr_index = 0

        for _ in range(count):
            best = curr_index

            if colors[indexes[best]]:
                distance += 6
                colors[indexes[best]] -= 1
            else:
                for i in range(1, 6):
                    if colors[indexes[(((best - i) % 6) + 6) % 6]]:
                        best = (((best - i) % 6) + 6) % 6
                        break
                colors[indexes[best]] -= 1
                d = best - curr_index
                curr_index = best
                if d  > 0:
                    distance += d 
                else:
                    distance += 6 + d 

        print(distance)

p2()


                
                



            



