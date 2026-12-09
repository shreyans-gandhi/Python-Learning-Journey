# marks={}
# while True:
#     n=input("Enter your choice(ADD STUDENT/SHOW STUDENT/SEARCH STUDENT/SHOW RESULT/EXIT):")
#     match n:
#         case "ADD STUDENT":
#             name=input("Enter your name:")
#             try:
#              mark=int(input("Enter your marks:"))
#              if(mark>=0 and mark<=100):
#                     print("Valid Marks")
#                     marks.update({name: mark})
#              else:
#                  raise ValueError("Invalid Input")  
#             except ValueError:
#                 print("Invalid Input")   
#             finally:
#                 print("At the end we got to know whether the marks are valid or not")     
#         case "SHOW STUDENT":
#             if(len(marks)==0):
#                 print("No students available")
#             for name,mark in marks.items():
#                 print(f"{name} scored {mark}")       
#         case "SEARCH STUDENT":
#             name=input("Enter your name:")
#             if name in marks:
#                 mark=marks.get(name)
#                 print(f"{name} scored {mark}")  
#             else:
#                 print("Student not found")    
#         case "SHOW RESULT":
#             name=input("Enter your name:")    
#             for namee in marks:
#                 if(namee==name):
#                     mark=marks.get(name)
#                     print(f"{name} scored {mark}") 
#                     print("PASS") if mark>=50 else print("FAIL")   
#                     break
#             else:
#                 print("Student not found")        
#         case "EXIT":
#             print("THE FINAL LIST:")   
#             for name,mark in marks.items():
#                 print(f"{name} scored {mark}")   
#             break   
#         case _:
#             print("INVALID CHOICE")                          





# marks = [12, 56, 32, 98, 45]
# index = 0

# for mark in marks:
#     print(index, mark)
#     index += 1

# marks = [12, 56, 32, 98, 45]
# for index, mark in enumerate(marks):
#     print(index, mark)



# marks = [12, 56, 32, 98, 45]
# for index, mark in enumerate(marks):
#     print(mark)

#     if index == 3:
#         print("Harry, awesome!")

# marks = [12, 56, 32]
# for index, mark in enumerate(marks):
#     print(index, mark)

# marks = (12, 56, 32)
# for index, mark in enumerate(marks):
#     print(index, mark)

# name = "Harry"
# for index, character in enumerate(name):
#     print(index, character)

# marks = [12, 56, 32, 98]
# for index, mark in enumerate(marks, start=1):
#     print(index, mark)


# marks=[10,20,30,40,50,60]
# index=0
# for mark in marks:
#     print(index,mark)
#     index+=1

# marks=[10,20,30,40,50,60]
# for index,mark in enumerate(marks):
#     print(index,mark)
#     if index==4:
#         print("Good")
# marks=[10,20,30,40,50,60]
# for index,mark in enumerate(marks,start=1):
#     print(index,mark)
#     if index==4:
#         print("Good")



# marks=[10,20,40]
# index=0
# for mark in marks:
#     print(index,mark)
#     if index==1:
#         print("Fantastic")
#     index+=1    


marks=[10,20,40]
for index,mark in enumerate(marks,start=2):
    print(index,mark)
    if index==3:
        print("Fantastic")