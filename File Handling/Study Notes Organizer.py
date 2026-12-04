import os
print("==== Class Notes ====")
with open("Classnotes.txt", "r") as f:
    for line in f:
        words = line.split()
        print(len(words), "words ->", line.strip())
print()

print("==== Word Count ====")
with open("Shopping List.txt", "r") as f:
    for line in f:
        words = line.split()
        print(len(words), "words ->", line.strip())
print()

print("==== Merging notes ====")
if os.path.exists("All notes.txt"):
    print("All notes.txt already exists - Overwriting")
else:
    print("All notes.txt does not exist - Creating now")

content = ""
with open("Classnotes.txt", "r") as f:
    content += "==== Classnotes.txt ====\n"
    content += f.read() + "\n"
with open("Shopping List.txt", "r") as f:
    content += "==== Shopping List.txt ====\n"
    content += f.read() + "\n"

with open("All notes.txt", "w") as out:
    out.write(content)
print("Saved to All notes.txt")
print(content)
print()

if os.path.exists("All notes.txt"):
    os.remove("All notes.txt")
    print("All notes.txt deleted.")
else:
    print("All notes.txt does not exist!!")