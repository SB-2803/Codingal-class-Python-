def sumdown(n, acc=0):
    if n == 0:
        return acc
    return sumdown(n-1, acc+n)

input("Tail Recursion - The last action is the recursive call with an accumulator. Press enter")
print("  Sumdown(3) = 3+2+1+0 =", sumdown(3))
print("  Sumdown(4) = 4+3+2+1+0 =", sumdown(4))
n = int(input("Enter a number to find its sumdown: "))
guess = input("What do you think is the sumdown of ("+str(n) +")?")
print("Sumdown of", n, "is", sumdown(n), "    your guess:", guess)