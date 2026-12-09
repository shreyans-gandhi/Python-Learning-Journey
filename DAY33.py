# l = [1, 5, 6, 7]
# try:
#     i = int(input("Enter the index: "))
#     print(l[i])

# except:
#     print("Some error occurred")

# finally:
#     print("I'm always executed")

# def func1():

#     try:
#         # code
#         return 0

#     except:
#         return 1

#     finally:
#         print("I'm always executed")

# x=func1()
# print(x)
# func1()

# def func1():
#  l = [1, 5, 6, 7]
#  try:
#      i = int(input("Enter the index: "))
#      print(l[i])
#      return 1

#  except:
#      print("Some error occurred")
#      return 0
#  finally:
#      print("I'm always executed")

# func1()    

# x= func1()
# print(x)





# try:
#     num = int(input("Enter a number: "))
#     print(num)

# except:
#     print("Invalid Input")

# finally:
#     print("Program finished")




# def fin():
#     try:
#       num = int(input("Enter a number: "))
#       print(num)
#       return 1
#     except:
#      print("Invalid Input")
#      return 0
#     finally:
#      print("Program finished")

# fin()    
# x=fin()
# print(x)

# marks = [85, 72, 91, 64, 78]
# try:
#     name=input("Enter your name:")
#     markss=int(input("Enter the marks index:"))
#     print(marks[markss])
#     print(f"{name} scored {marks[markss]}")
# except ValueError:
#     print("Invalid Input")
# except IndexError:
#     print("Invalid Index")
# finally:
#     print("Program execution completed")        

# def check_marks():
#  marks = [85, 72, 91, 64, 78]
#  try:
#     name=input("Enter your name:")
#     markss=int(input("Enter the marks index:"))
#     print(marks[markss])
#     print(f"{name} scored {marks[markss]}")
#     return marks[markss]
#  except ValueError:
#     print("Invalid Input")
#     return 0
#  except IndexError:
#     print("Invalid Index")
#     return 0
#  finally:
#     print("Program execution completed")   


# x=check_marks()
# print(x)    




# students={}
# while True:
#     n=input("Enter your choice(ADD STUDENT/SHOW STUDENTS/SEARCH STUDENT/SHOW RESULT/DELETE STUDENT/EXIT):")
#     match n:
#         case "ADD STUDENT":
#             name=input("Enter your first name:")
           
#             try:
#                 marks=int(input("Enter your marks:"))
#                 if marks>=0 and marks<=100:
#                     print("Valid Marks")
#                     students.update({name:marks}) 
#                 else:
#                     print("Invalid Marks")
#             except ValueError:
#                 print("Invalid Marks")
             
#             finally:
#                 print("At the end  we got to know about the validity of marks")    
                
#         case "SHOW STUDENTS":
#             if(len(students)==0):
#                 print("No students available")         
#             for name,marks in students.items():
#                 print(f"{name} scored {marks}")
#         case "SEARCH STUDENT":
#             name=input("Enter your name:")
#             if name in students:
#                 marks=students.get(name)
#                 print(f"{name} scored {marks}")  
#             else:
#                 print("Student not found")
#         case "SHOW RESULT":
#             name=input("Enter student name:")
#             if name in students:
#                 marks=students.get(name)  
#                 print(f"{name} scored {marks}")    
#                 try:
#                     if marks>=50:
#                         print("Pass") 
#                 except:
#                     print("Fail")  
#             else:
#                 print("Student not found")          
#         case "DELETE STUDENT":
#             name=input("Enter student name:")
#             for namee in students:
#                 if(namee==name):
#                     print("Student Found")
#                     marks=students.get(name)
#                     print(f"{name} scored {marks}")
#                     students.pop(name)
#                     print("Deleted Successfully'")
#                     break
#             else:
#                 print("Student not found")   
#         case "EXIT":
#             print("The final display:")
#             for name,marks in students.items():
#                 print(f"{name} scored {marks}")  
#             print("Thank you")     
#             break     
#         case _:
#             print("Invalid Choice")
                                         

# a={1:2,
#    1:3,
#    1:4}
# a.update({1:9})
# print(a)


# a={2:2,
#    4:3,
#    5:4}
# a.update({1:9,1:8})
# print(a)

# a={2:2,
#    4:3,
#    5:4}
# a.update({2:9,1:8})
# print(a)

# a={2:2,
#    4:3,
#    5:4}
# a.update({7:9,1:8})
# print(a)