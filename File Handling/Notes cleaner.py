n = int(input("How many characters do you want to preview? \n"))
file = open("Classnotes.txt", "r")
print(file.read(n))
file.close()
print()

file = open("Classnotes.txt", "r")
lines = file.readlines()
file.close()
print("Total lines:", len(lines))
for i in range(len(lines)):
    print(i+1, "->", lines[i].strip())
print()

word = input("Skip lines starting with: ")
file = open("Classnotes.txt", "r")
for line in file:
    if not line.startswith(word):
        print(line.strip())
file.close()
print()

file = open("Classnotes.txt", "r")
lines = file.readlines()
file.close()
out = open("Odd_lines.txt", "w")
for i in range(0, len(lines), 2):
    out.write(lines[i])
out.close()
print("odd lines saved to Odd_lines.txt")