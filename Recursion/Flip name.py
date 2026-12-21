def flip_name(n):
    if len(n) == 1:
        return n
    return flip_name(n[1:]) + n[0]
    

input("Flip name recurses on n[1:] then attaches n[0] at the end. Press Enter.")
print(" flip_name('maya'): ", flip_name('maya'))
print(" flip_name('Riya'): ", flip_name('Riya'))
n = input("Enter a name to reverse it: ")
input("Flip_name(n) = flip_name(n[1:]) + n[0]. Press Enter.")
print("Flip_name", n,":", flip_name(n),)