# tup = (1, 2, 3)
# tup[0] = 10
# print(tup)
# tup = (1, 2, 3)
# temp = list(tup)
# temp.append(4)
# tup = tuple(temp)
# print(tup)

# tuple1=(2,4,6,8)
# tuple2=list(tuple1)
# tuple2.append(10)
# tuple1=tuple(tuple2)
# print(tuple1)

# tup1 = (1, 2, 3)
# tup2 = (4, 5, 6)
# tuple3 = tup1 + tup2
# print(tuple3)

# tup = (1, 3, 5, 3, 7, 3)
# print(tup.count(3))
# tup = (1, 5, 3, 7, 3, 9)
# print(tup.index(3))

# tup = (1, 2, 3, 4, 3, 5, 3, 7)
# print(tup.index(3, 4, 8))
# tup = (1, 2, 3, 4)
# print(len(tup))
# tup = (1, 2, 3)
# temp = list(tup)
# temp.append(4)
# temp.pop()
# tup = tuple(temp)
# print(tup)
total=0
bonus=0
bonus_sum=0

Marks=[]
def sum_total():
 sum=0
 for i in Marks:
  sum=sum+i
 return sum
 
while True:
 n=input("Enter your choice(ADD MARKS/SHOW MARKS/CONVERT MARKS TO TUPLE/COUNT MARKS/FIND MARKS/ADD BONUS MARK/EXIT):")
 match n:
  case "ADD MARKS":
   Markss=int(input("Enter your marks:"))
   if (Markss<0 or Markss>100):
    print("Invalid Marks")
    continue
   else:
    print("You have entered valid marks")
    Marks.append(Markss)
    Sum=sum_total()
    total=total+1
  case "SHOW MARKS":
   for i in Marks:
    print("You have entered",i)  
  case"CONVERT MARKS TO TUPLE":
   Markstup=tuple(Marks)
   print("The list is now converted to tuple and it is",Markstup)
   print(type(Markstup))
   print(len(Markstup))  
  case "COUNT MARKS":
   Markss=int(input("Enter the marks you want to count:"))
   print(Marks.count(Markss)) 
  case "FIND MARKS":
   Markss=int(input("Enter the marks you want to find:"))  
   print(Marks.index(Markss))
  case "ADD BONUS MARK":
   Markss=int(input("Enter the bonus marks:"))
   Marks.append(Markss)
   Markstup=tuple(Marks)
   print("The bonus marks are now included inside the tuple",Markstup) 
   bonus_sum=bonus_sum+Markss
   bonus=bonus+1
  case "EXIT":
   if 55 in Marks:
    print("55 is present in the list")
   else:
    print("55 is not present in the list") 
   
   print("The final list is:",Marks)
   print("The final tuple is:",tuple(Marks))
   print("The total number of marks are:",total+bonus)
   print("The sum of marks is:",Sum+bonus_sum)
   break
  case _:
   print("Invalid Choice")
   continue
  