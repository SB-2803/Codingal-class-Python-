#Recursion is calling a function again and again till it reaaches the base case
def sumdown(n):
    if n == 0:
        return 0
    return n + sumdown(n-1)

input("Stack overflow - Each call adds a frame to the stack. The maximum limit is 1000. Press enter")
print("  Sumdown(3) = 3+2+1+0 =", sumdown(3),"\nIt uses 3 frames.")
print("  Sumdown(4) = 4+3+2+1+0 =", sumdown(4),"\nIt uses 4 frames")
n = int(input("Enter a number to find its sumdown: "))
input("Sumdown adds n to sumdown(n-1) until n reaches 0(base case). Press enter")
print("Sumdown of", n, "is", sumdown(n), "\nFrames used:", n)