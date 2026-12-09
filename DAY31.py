# for i in range(5):
#     print(i)
# else:
#     print("Sorry no i")

# for i in []:
#     print(i)
# else:
#     print("Sorry no i")    

# for i in range(6):
#     print(i)

#     if i == 4:
#         break
# else:
#     print("Sorry no i")

# for i in range(5):
#     print(i)
# else:
#     print("Loop completed")

# for i in range(5):
#     if i == 2:
#         break
# else:
#     print("Loop completed")


# i = 0

# while i < 7:
#     print(i)
#     i = i + 1

# else:
#     print("Sorry no i")

# i = 0

# while i < 7:
#     print(i)

#     if i == 4:
#         break

#     i = i + 1

# else:
#     print("Sorry no i")   

# for i in range(5):
#     print(i)
# else:
#     print("Out of Loop")     

# students=["Jay","Suresh","Harsh"]
# for name in students:
#     if name == "Rahul":
#         print("Student Found")
#         break
        
# else:
#     print("Student Not Found")    




student = {}

while True:

    n = input("Enter your choice(ADD STUDENT/SHOW STUDENT/SEARCH STUDENT/UPDATE STUDENT/DELETE STUDENT/CHECK STUDENT/EXIT): ")

    match n:

        case "ADD STUDENT":

            name = input("Enter student name: ")
            marks = int(input("Enter marks: "))

            if marks >= 0 and marks <= 100:
                print("Valid Marks")
            else:
                print("Invalid Marks")
                continue

            student.update({name: marks})
            print("Student added successfully")

        case "SHOW STUDENT":

            if len(student) == 0:
                print("No students available")
            else:
                for name, marks in student.items():
                    print(f"{name} scored {marks}")

        case "SEARCH STUDENT":

            name = input("Enter student name: ")

            if name in student:
                print("Student found")
                marks = student.get(name)
                print(f"{name} scored {marks}")
            else:
                print("Student not found")

        case "UPDATE STUDENT":

            name = input("Enter student name: ")

            if name in student:

                marks = int(input("Enter new marks: "))

                if marks >= 0 and marks <= 100:
                    student.update({name: marks})
                    print("Marks updated successfully")
                else:
                    print("Invalid Marks")

            else:
                print("Student not found")

        case "DELETE STUDENT":

            name = input("Enter student name: ")

            if name in student:

                marks = student.get(name)
                print(f"{name} scored {marks}")

                student.pop(name)

                print("DELETED SUCCESSFULLY")

            else:
                print("Student not found")

        case "CHECK STUDENT":

            name = input("Enter student name: ")

            for namee in student:

                if namee == name:

                    print("Student found")
                    print(f"{name} scored {student[name]}")
                    break

            else:
                print("Student not found")

        case "EXIT":

            print("Final Student Data:")

            for name, marks in student.items():
                print(f"{name} scored {marks}")

            print("THANK YOU")
            break

        case _:

            print("Invalid choice")

