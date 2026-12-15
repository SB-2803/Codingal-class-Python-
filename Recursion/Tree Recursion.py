def fib(n):
    if n<=1:
        return n
    return fib(n-1) + fib(n-2)

input("Tree Recursion - Two recursive calls per step. Press Enter")
print("Fib(3):", fib(3))
print("Fib(4):", fib(4))
n = int(input("Enter n:"))
input("Fibonacci: fib(n) = fib(n-1)+fib(n-2) \nBase fib(0): 0, fib(1):1\nPress Enter")
print("Fib("+str(n)+"):", fib(n))