def p1():
    with open("input.txt") as f:
        input = [i.strip()[1:len(i.strip())-1] for i in f.read().split()]


        def press_button(ans, i):
            if i[0] == '*':
                ans *= int(i[1:])
            elif i[0] == '/':
                ans //= int(i[1:])
            elif '->' in i:
                a, b = i.split('->')[:2]
                ans = int(str(ans).replace(a, b))
            elif i == 'oct':
                if ans == 0:
                    return 0
                temp = 1
                while temp * 8 <= ans:
                    temp *= 8

                buff = []

                while temp:
                    digit = ans // temp
                    buff.append(str(digit))
                    ans %= temp
                    temp //= 8

                ans = int("".join(buff))
            elif i == 'bksp':
                ans //= 10
            else:
                ans = ans * 10 + int(i) 

            return ans


        total = 0
        cache = set()
        used = set()

        def backtrack(curr, count):
            nonlocal total

            if count > 0 and curr not in cache:
                total += curr
                cache.add(curr)

            if count == 3:
                return


            # Start from a button and backtrack / visit each combination of 3 presses
            for i in range(len(input)):
                backtrack(press_button(curr, input[i]), count + 1) 



        backtrack(0, 0)
        print(total)



p1()


def p2():
    with open("input.txt") as f:
        input = [i.strip()[1:len(i.strip())-1] for i in f.read().split()]

        def to_large(num):
            return num > 9999

        def press_button(ans, i):
            old_ans = ans
            if i[0] == '*':
                ans *= int(i[1:])
            elif i[0] == '/':
                ans //= int(i[1:])
            elif '->' in i:
                a, b = i.split('->')[:2]
                ans = int(str(ans).replace(a, b))
            elif i == 'oct':
                if ans == 0:
                    return 0
                temp = 1
                while temp * 8 <= ans:
                    temp *= 8

                buff = []

                while temp:
                    digit = ans // temp
                    buff.append(str(digit))
                    ans %= temp
                    temp //= 8

                ans = int("".join(buff))
            elif i == 'bksp':
                ans //= 10
            else:
                ans = ans * 10 + int(i) 

            if to_large(ans):
                return old_ans

            return ans


        total = 0
        cache = set()

        stack = [0]

        while stack:
            val = stack.pop()

            if val in cache:
                continue 
            else:
                total += val 
                cache.add(val)


            for i in range(len(input)):
                stack.append(press_button(val, input[i]))



        print(total)



p2()
