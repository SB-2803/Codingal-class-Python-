def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n-1)

input("Factorial of n = n x (n-1) x ..... x 1\n Base case: 0! = 1.\n Press enter.")
n = int(input("Enter a number to find its factorial: "))
guess = input("What do you think will be the factorial of ("+ str(n) +")?")
print("Factorial of", n, ":", factorial(n), "    your guess:", guess)
if guess == factorial(n):
    print("Your guess was correct:)")
else:
    print("Oopsss!! Your guess was wrong!!\n Better luck next time:)")