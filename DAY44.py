# with open("file.txt","r") as f:
#     print(type(f))
#     f.seek(10)
#     print(f.tell())
#     data=f.read(5)
#     print(data)

# f = open("file.txt", "r")
# print(type(f))
# f.seek(10)
# print(f.tell())
# data = f.read(5)
# print(data)
# f.close()

# with open("sample.txt","w") as f:
#     f.write("Hello,World")
#     f.truncate(5)
# with open("sample.txt","r") as f:
#     data=f.read()
#     print(data)    
#########################################################################################################



























students = {}
while len(students) < 3:
    name = input("Enter student name: ").strip()

    if not name:
        print("Name cannot be empty.")
        continue

    if name in students:
        print("This student name already exists.")
        continue

    try:
        marks = int(input("Enter marks (0-100): "))

        if marks < 0 or marks > 100:
            print("Marks must be between 0 and 100.")
            continue

        students[name] = marks

    except ValueError:
        print("Invalid input! Please enter marks as a number.")

lines = []

for name, marks in students.items():
    lines.append(f"{name},{marks}\n")


with open("students.txt", "w+") as f:
    f.writelines(lines)

  
    print("\nPosition after writing:", f.tell())

    f.seek(0)
    print("Position after seek(0):", f.tell())

    total = 0
    count = 0

    while True:
        line = f.readline()

        if not line:
            break

        name, marks = line.strip().split(",")
        marks = int(marks)

        total += marks
        count += 1


    def calculate_average(total, count):
        if count == 0:
            return 0
        return total / count

    average = calculate_average(total, count)

   
    print("\nStudent Records:")

    for serial_no, (name, marks) in enumerate(students.items(), start=1):
        print(f"{serial_no}. {name}: {marks}")

    print("\nTotal marks:", total)
    print("Average marks:", average)

    f.seek(0)
    f.truncate(6)

print("\nFile truncated to 6 bytes.")
print("Check students.txt to see the effect.")

