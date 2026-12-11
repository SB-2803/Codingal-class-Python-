#Recursion is calling a function again and again till it reaaches the base case
def sumdown(n):
    if n == 0:
        return 0
    return n + sumdown(n-1)

input("Recursion - A functon calls itself until a base case stops it. Press enter")
print("  Sumdown(3) = 3+2+1+0 =", sumdown(3))
print("  Sumdown(4) = 4+3+2+1+0 =", sumdown(4))
n = int(input("Enter a number to find its sumdown: "))
guess = input("What do you think is the sumdown of ("+str(n) +")?")
input("Sumdown adds n to sumdown(n-1) until n reaches 0(base case). Press enter")
print("Sumdown of", n, "is", sumdown(n), "    your guess:", guess)