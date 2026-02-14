def pal(r):
    e = len(r) - 1
    s = 0
    while (s < e):
        if r[s] != r[e]:
            return False
        s += 1
        e -= 1
    return True
r = input("enter the string to check if it is flip flop or not: ")
if pal(r):
    print("it is flip flop")
else:   
    print("it is not flip flop")