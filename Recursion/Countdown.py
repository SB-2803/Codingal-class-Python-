def countdown(n):
    if n == 0:
        print("Time is up!!!")
    else:
        print(n)
        countdown(n-1)

n = int(input("Enter a number to countdown from it: "))
countdown(n)
