n = int(input("How many characters do you want to preview? \n"))
file = open("Notes.txt", "r")
print(file.read(n))
file.close()
print()

file = open("Notes.txt", "r")
lines = file.readlines()
file.close()
print("Total lines:", len(lines))
for i in range(len(lines)):
    print(i+1, "->", lines[i].strip())
print()

word = input("Skip lines starting with: ")
file = open("Notes.txt", "r")
for line in file:
    if not line.startswith(word):
        print(line.strip())
file.close()
print()

file = open("Notes.txt", "r")
lines = file.readlines()
file.close()
out = open("Science.txt", "w")
for i in range(0, 3):
    out.write(lines[i])
out.close()
print("Science notes saved to Science Notes.txt")
file = open("Notes.txt", "r")
lines = file.readlines()
file.close()
out = open("To-Do.txt", "w")
for i in range(3,5):
    out.write(lines[i])
out.close()
print("To-Do List saved to To-Do.txt")