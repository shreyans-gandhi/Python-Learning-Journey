Markss=[]
total=0
while True:
 n=input("Enter your choice(ADD MARKS/SHOW MARKS/SORT MARKS/REVERSE MARKS/FIND MARK/COUNT MARK/COPY MARK/EXIT):")
 match n:
  case "ADD MARKS":
   Marks=int(input("Enter the marks:"))
   if(Marks<0 or Marks>100):
    print("Invalid Marks")
    continue
   else:
    Markss.append(Marks)
    total=total+Marks
  case "SHOW MARKS":
   for i in Markss:
    print(i)
  case "SORT MARKS":
   Markss.sort()
   print("The marks are sorted")
   
  case "REVERSE MARKS":
   Markss.reverse()
   print("The marks are reversed")
  case "FIND MARK":
   Marks=int(input("Enter the marks you want to find:"))
   print(Markss.index(Marks)) 
   
  
  case "COUNT MARK":
   Marks=int(input("Enter the marks you want to count:"))
   print(Markss.count(Marks))
  case "COPY MARK":
   Mark=Markss.copy()
   print(Mark)
   if(len(Mark)>3):
    Mark[3]=67
   else:
    print("Invalid Entry") 
   print(Mark)
  case "EXIT":
   print("The final list is:",Markss)
   print("The total of all the marks is:",total)   
   print("Thank you")
   break
  case _:
   print("Invalid Choice")
   continue
   

# l = [1, 2, 4, 6] 
# l.append(7)
# print(l)

# list=[2,4,5,6]
# list.append(8)
# print(list)

# l = [1, 2, 4, 6, 11, 45]
# l.sort()
# print(l)
# l.sort(reverse=True)
# print(l)

# l = [1, 2, 4, 6]
# l.reverse()
# print(l)

# l = [1, 2, 4, 6]
# print(l.index(1))
# print(l)
# l = [5, 1, 2, 1, 4]
# print(l.index(1))

# l = [1, 2, 1, 4, 1]
# print(l.count(1))

# l=[1,2,3,4]
# print(l)
# m=l
# m[0]=0
# print(m)
# print(l)

# l=[1,2,3,4]
# print(l)
# m=l.copy()

# m[0]=0
# print(m)
# print(l)

# l = [1, 11, 45]
# l.insert(1,899)
# print(l)

# m = [900, 1000, 1100]
# l = [1, 2, 4, 6]
# l.extend(m)
# print(l)
# print(m) 

# l = [1, 2, 4, 6]
# m = [900, 1000, 1100]
# k=l+m
# print(k)