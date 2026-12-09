Marks=[]
Marks1=[]
Marks2=[]
Marks3=[]
Set=set()
maths_marks=set()
science_marks=set()
def total(i):
   """Calculates the total as well as average"""
   
   total=Marks1[i]+Marks2[i]+Marks3[i]
   avg=total/3
   if(avg>=90):
      print("Excellent")
   elif(avg>=75):
      print("Very Good")
   elif(avg>=50):
      print("Pass")     
   else:
      print("Fail")    
   print(f"{Marks[i]} scored {total}",
         f"Average:{avg:.2f}")   
def fibonacci(Fn):
   if(Fn==0):
      return 0
   elif(Fn==1):
      return 1
   else:
      return fibonacci(Fn-1)+fibonacci(Fn-2)  
   
      
while True:
  n=input("Enter your choice(ADD STUDENT/SHOW STUDENTS/SEARCH STUDENT/SHOW RESULT/SHOW UNIQUE MARKS/SET OPERATIONS/EXIT):")
  match n:
   case "ADD STUDENT":
      name=input("Enter your first name:")
      Marks.append(name)
      M1=int(input("Enter the marks in Math:"))
      if(M1>0 and M1<=100):
         print("Valid Marks")
      else:
         print("Invalid Marks")  
         continue 
      Marks1.append(M1) 
      Set.add(M1)  
      maths_marks.add(M1)
      M2=int(input("Enter the marks in Science:"))
      if(M2>0 and M2<=100):
         print("Valid Marks")
      else:
         print("Invalid Marks")
         continue
      Marks2.append(M2) 
      Set.add(M2)
      science_marks.add(M2)
      M3=int(input("Enter the marks in English:"))
      if(M3>0 and M3<=100):
         print("Valid Marks")
      else:
         print("Invalid Marks")   
         continue
      Marks3.append(M3) 
      Set.add(M3)
   case "SHOW STUDENTS":
        for i in range(len(Marks)):
          print(f"Name:{Marks[i]}||Math:{Marks1[i]}||Science:{Marks2[i]}||English:{Marks3[i]}")   
   case "SEARCH STUDENT":
        name=input("Enter the name of the student:")
        if name in Marks:
           print("Student Found")
           i=Marks.index(name)
           print(f"Name:{Marks[i]}||Math:{Marks1[i]}||Science:{Marks2[i]}||English:{Marks3[i]}")
        else:
           print("Student not found")  
   case "SHOW RESULT":
        name=input("Enter your name:") 
        if name in Marks:
           print("Valid Name")
           i=Marks.index(name)
           total(i)
           print(total.__doc__)
   case "SHOW UNIQUE MARKS":
        print("The unique marks are:",Set) 
        if 50 in Set:
           Set.remove(50)
           print(Set)
           Set.update([199])
           print(Set)       
   case "SET OPERATIONS":
        print("Union:",maths_marks.union(science_marks))
        print("Intersection:",maths_marks.intersection(science_marks))
        print("Difference:",maths_marks.difference(science_marks))
        print("Symmetric Difference:",maths_marks.symmetric_difference(science_marks))
        print("Isdisjoint:",maths_marks.isdisjoint(science_marks))
        print("Issuperset:",maths_marks.issuperset(science_marks))
        print("Issubset:",maths_marks.issubset(science_marks))
   case "Fibonacci":
        Fn=int(input("Enter the number:"))
        fibonacci(Fn)
        print("Fibonacci number:",fibonacci(Fn))
   case "EXIT":
        print("Thank You")
        break
   case _:
        print("Invalid Choice")       
        
        
                

            












 