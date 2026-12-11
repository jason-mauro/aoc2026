def p1():
    with open("input.txt") as f:
        lines = f.read().splitlines()

        ans = 0

        def find_min(line):

            for i in range(1, len(line) + 1):
                # Slice the first ith characters (starting at length 1)
                curr = list(line[0:i])
                # Start after the slice
                valid = True
                # Ensure each slice is valid for the current substring
                for slices in range(i, len(line), i):
                    if not valid:
                        break
                    s = line[slices : min(slices + i, len(line))] 

                    for index in range(len(s)):
                        # If same, we continue
                        if curr[index] == s[index]:
                            continue
                        # If the current has a '?' we need to update it to the strings character
                        elif curr[index] == '?':
                            curr[index] = s[index]
                        # But if the string has a '?' we can just say its valid as it can be anything
                        elif s[index] == '?':
                            continue 
                        # Otherwise the substring cannot repeat to complete the string
                        else:
                            valid = False
                # If all substrings are valid, we return it
                if valid:
                    return i
            return len(line)

        for line in lines:
            ans += find_min(line)

        print(ans)
p1()



def p2():
    with open("input.txt") as f:
        lines = f.read().splitlines()

        line = "".join(lines)

        ans = 0

        def find_min(line):

            for i in range(1, len(line) + 1):
                # Slice the first ith characters (starting at length 1)
                curr = list(line[0:i])
                # Start after the slice
                valid = True
                # Ensure each slice is valid for the current substring
                for slices in range(i, len(line), i):
                    if not valid:
                        break
                    s = line[slices : min(slices + i, len(line))] 

                    for index in range(len(s)):
                        # If same, we continue
                        if curr[index] == s[index]:
                            continue
                        # If the current has a '?' we need to update it to the strings character
                        elif curr[index] == '?':
                            curr[index] = s[index]
                        # But if the string has a '?' we can just say its valid as it can be anything
                        elif s[index] == '?':
                            continue 
                        # Otherwise the substring cannot repeat to complete the string
                        else:
                            valid = False
                # If all substrings are valid, we return it
                if valid:
                    return i
            return len(line)

        print(find_min(line))


p2()
