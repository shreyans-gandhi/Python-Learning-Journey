# def square(n):
#     """Takes a number n and returns the square of n."""
#     return n * n

# print(square(5))
# print(square.__doc__)


# def addition(a,b):
#     """It performs the addition """
#     return a+b
# print(addition(2,8))
# print(addition.__doc__)


# Names = []
# Marks1 = []
# Marks2 = []
# Marks3 = []

# def show_result(i):
#     """Calculates and displays the total, average and result of a student."""
    
#     total = Marks1[i] + Marks2[i] + Marks3[i]
#     average = total / 3

#     if average >= 90:
#         result = "Excellent"
#     elif average >= 75:
#         result = "Very Good"
#     elif average >= 50:
#         result = "Pass"
#     else:
#         result = "Fail"

#     print(f"{Names[i]} scored {total} marks")
#     print(f"Average: {average:.2f}")
#     print(f"Result: {result}")


# while True:

#     n = input(
#         "Enter your choice(ADD STUDENT/SHOW STUDENTS/SEARCH STUDENT/SHOW RESULT/EXIT): "
#     )

#     match n:

#         case "ADD STUDENT":

#             name = input("Enter the name of the student: ")

#             M1 = int(input("Enter marks in Maths: "))
#             if M1 < 0 or M1 > 100:
#                 print("Invalid Marks")
#                 continue

#             M2 = int(input("Enter marks in Science: "))
#             if M2 < 0 or M2 > 100:
#                 print("Invalid Marks")
#                 continue

#             M3 = int(input("Enter marks in English: "))
#             if M3 < 0 or M3 > 100:
#                 print("Invalid Marks")
#                 continue

#             Names.append(name)
#             Marks1.append(M1)
#             Marks2.append(M2)
#             Marks3.append(M3)

#             print("Student added successfully!")

#         case "SHOW STUDENTS":

#             if len(Names) == 0:
#                 print("No students available")

#             else:
#                 for i in range(len(Names)):
#                     print(
#                         f"Name: {Names[i]} | "
#                         f"Maths: {Marks1[i]} | "
#                         f"Science: {Marks2[i]} | "
#                         f"English: {Marks3[i]}"
#                     )

#         case "SEARCH STUDENT":

#             search = input("Enter student name: ")

#             if search in Names:
#                 i = Names.index(search)

#                 print(
#                     f"Name: {Names[i]} | "
#                     f"Maths: {Marks1[i]} | "
#                     f"Science: {Marks2[i]} | "
#                     f"English: {Marks3[i]}"
#                 )
#             else:
#                 print("Student not found")

#         case "SHOW RESULT":

#             search = input("Enter student name: ")

#             if search in Names:
#                 i = Names.index(search)
#                 show_result(i)
#             else:
#                 print("Student not found")

#         case "EXIT":

#             print("Program ended.")
#             break

#         case _:

#             print("Invalid Choice")



# def multiplication(a,b):
#     """we are performing multiplication"""
#     return a*b
# print(multiplication(2,4))
# print(multiplication.__doc__)