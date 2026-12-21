def flip_number(n):
    if n // 10 == 0:
        return n
    last = n % 10
    rest = flip_number(n // 10)
    return last * pow(10, len(str(rest))) + rest

input("Flip number peels last digit with % 10, then recurses on // 10. Press Enter.")
print(" flip_number(123): ", flip_number(123))
print(" flip_number(9861): ", flip_number(9861))
n = int(input("Enter a number to reverse it: "))
input("Flip_number peels the last digit and places it at the front each step. Press Enter.")
print("Flip_number", n,":", flip_number(n),)