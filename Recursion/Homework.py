def ispower9(n):
    if n <= 0:
        return False
    if n == 1:
        return True
    if n % 9 == 0:
        return ispower9(n //9)
    return False

input("Ispower4 divides by 9 till the number left is 1 or not divisible by 9. If it is 1 it returns True, if it is not divisible by 9 it returns False. Press Enter.")
print(" ispower9(12): ", ispower9(12))
print(" ispower9(81): ", ispower9(81))
n = int(input("Enter a number: "))
input("Ispower9 has two stops: n==1 is True or remainder =! 0 is False. Press Enter.")
print("Ispower9", n,":", ispower9(n),)