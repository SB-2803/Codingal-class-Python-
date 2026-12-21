def ispower4(n):
    if n <= 0:
        return False
    if n == 1:
        return True
    if n % 4 == 0:
        return ispower4(n //4)
    return False

input("Ispower4 divides by 4 till the number left is 1 or not divisible by 4. If it is 1 it returns True, if it is nbot divisible by 4 it returns False. Press Enter.")
print(" ispower4(12): ", ispower4(12))
print(" ispower4(64): ", ispower4(64))
n = int(input("Enter a number: "))
input("Ispower4 has two stops: n==1 is True or remainder =! 0 is False. Press Enter.")
print("Ispower4", n,":", ispower4(n),)