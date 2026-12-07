def p1():
    with open("input.txt") as f:
        lines = f.read().splitlines()

        instructions = 0

        for line in lines:
            # Find min length to create a repeatable pattern



