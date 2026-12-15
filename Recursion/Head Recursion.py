def mirror(n):
    if n == 0:
        return 0
    rest = mirror(n-1)
    return rest + 2*n
    
input("Head Recursion - It recurses first then adds 2*n on the way back up. Press enter")
print("  Mirror(3)", mirror(3))
print("  Mirror(4)", mirror(4))
n = int(input("Enter a number to find its mirror: "))
guess = input("What do you think is the mirror of ("+str(n) +")?")
input("Mirror (n) = mirror(n-1) + 2*n. It adds 2*n on its way back up. Press Enter")
print("Sumdown of", n, "is", mirror(n), "    your guess:", guess)