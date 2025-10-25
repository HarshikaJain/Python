#File handling->Open()
#x->create file
#w->write (no file->create file)
#r->read (no file->FileNotFoundError)
#a->append (no file->create file)
#wb->write in binary
#rb->read in binary

# f = open("NEWTEXTFILE.txt","x")
# f.close() #close->Increased vulnerability

# f = open("NEWTEXTFILE.txt","w")
# f.write('''Firstline
#            Secondline
#            Thirdline''')
# f.close() #close->Increased vulnerability

# f = open("NEWTEXTFILE.txt","r")
# content = f.read()
# f.close() #close->Increased vulnerability
# print(content)
# f.close() #close->Increased vulnerability

# try:
#     f = open("NEWTEXTFILE.txt","a")
#     for i in range(1,6):
#         f.write('Hello')
#     f.close()
# except FileExistsError:    
#     print("File not found")

with open(r"C:\Users\HP\.vscode\extensions\gcf3\pic.jpg", "rb") as f:
    content = f.read()

with open(r"C:\Users\HP\.vscode\extensions\gcf3\copy_pic.jpg", "wb") as f:
    f.write(content)

print("Image copied successfully")

#reading from a file
f = open("data.txt","r")
content = f.read()
print(content)
f.close()

f = open("data.txt","r")
line1 = f.readline()
line2 = f.readline()
print(line1, line2)
f.close()

f = open("data.txt","r")
lines = f.readlines()
for line in lines:
    print(line.strip())
f.close()

#Create a text file and write student names to it
with open("students.txt", "w") as f:
    f.write("Alice\n")
    f.write("Bob\n")
    f.write("Charlie\n")
    f.write("David\n")
    f.write("Eva\n")
print("✅ Student names written to students.txt")

#Read and print the content of that file line by line
print("\n--- Reading File Line by Line ---")
with open("students.txt", "r") as f:
    for line in f:
        print(line.strip())

#Append exam scores to the file
with open("students.txt", "a") as f:
    f.write("Alice - 89\n")
    f.write("Bob - 76\n")
    f.write("Charlie - 92\n")
    f.write("David - 85\n")
    f.write("Eva - 90\n")
print("\n✅ Exam scores appended to students.txt")

#Copy the content of one file to another
with open("students.txt", "r") as f1, open("students_copy.txt", "w") as f2:
    for line in f1:
        f2.write(line)
print("✅ File copied to students_copy.txt")

#Count number of lines, words, and characters in a file
with open("students.txt", "r") as f:
    text = f.read()
    lines = text.splitlines()
    words = text.split()
    chars = len(text)

print("\n--- File Statistics ---")
print(f"Total Lines: {len(lines)}")
print(f"Total Words: {len(words)}")
print(f"Total Characters: {chars}")