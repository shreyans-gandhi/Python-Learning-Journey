
# age=int(input("Enter your age:"))
# print("Your age is", age)
# print(age>18)
# print(age<18)
# print(age>=18)
# print(age<=18)
# print(age==18)
# print(age!=18)
# if(age>18):
#     print("You can drive a vehicle")
#     print("Happy for you")
# else:
#     print("You cannot drive a vehicle")
#     print("Sad for you")
# print("Accept the truth")    

# appleprice=56
# budget=60
# if(appleprice<=40):
#     print("You can buy the apple")
# elif(appleprice<=50):
#     print("Its ok you can buy the apple")
# else:
#     print("You cannot buy the apple")

# appleprice=int(input("Enter the price of apple:"))
# budget=int(input("Enter your budget:"))
# if(appleprice<=40):
#     print("You can buy the apple")
# elif(appleprice<=50):
#     print("Its ok you can buy the apple")
# else:
#     print("You cannot buy the apple")

# appleprice=50
# budget=80
# if(budget-appleprice>=40):
#     print("You can buy the apple")
# elif(budget-appleprice>=20):
#     print("Its ok you can buy the apple")
# else:
#     print("You cannot buy the apple")

# num=int(input("Enter your number:"))
# if(num>0):
#     print("Number is positive")
# elif(num==0):
#     print("Number is 0")
# elif(num==98):
#     print("Number is special")
# else:
#     print("Number is negative")       

# num=int(input("Enter your number:"))
# if(num<0):
#     print("Number is negative")
# elif(num>0):
#     if(num<10):
#         print("Number is smaller than 10")
#     elif(num>=10 and num<=30):
#         print("Number is special")
#     else:
#         print("Number is greater than 30")
# else:
#     print("Number is 0")                    

# import time
# timestamp=time.strftime('%H:%M:%S')
# print(timestamp)
# hour=int(time.strftime('%H'))
# print(hour)
# minute=int(time.strftime('%M'))
# print(minute)
# second=int(time.strftime('%S'))
# print(second)
# if(hour<12):
#     print("Good Morning")
# elif(hour<17):
#     print("Good Afternoon") 
# else:
#     print("Good Evening")       

# Marks=float(input("Enter you marks:"))
# print("Your marks are:", Marks)
# if(Marks>90):
#     print("Excellent")
# elif(Marks>80):
#     if(Marks>=82.5 and Marks<85):                  #if(Marks<82.5):
#         print("Good")                              #print("Good")
#     elif(Marks>=85):                               #elif(Marks<85):
#         print("Very Good")                         #print("Very Good") 
#     else:                                          #else:
#         print("Better")                            #print("Extremely Good")
# elif(Marks>70):
#     print("Poor")
# else:
#     print("Extremely poor")                    


# import time
# timestamp=time.strftime('%H:%M:%S')     #strftime is a method which displays or converts time object as/to a string
# print(timestamp)
# hour=int(time.strftime('%H'))
# print(hour)
# minute=int(time.strftime('%M'))
# print(minute)
# second=int(time.strftime('%S'))
# print(second)
# if(hour<12):
#     print("Good Morning")
# elif(hour<17):
#     print("Good Afternoon")
# else:
#     print("Good Evening")    

# Marks=float(input("Enter you marks:"))
# print("Your marks are:", Marks)
# if(Marks>90):
#     print("Excellent")
# elif(Marks>80):
#     if(Marks<82.5):                  
#         print("Good")                              
#     elif(Marks<85):                               
#         print("Very Good")                          
#     else:                                          
#         print("Extremely Good")                            
# elif(Marks>70):
#     print("Poor")
# else:
#     print("Extremely poor")   

# Attendance=float(input("Enter your Atendance:"))
# print("Your Attendance is:", Attendance)
# if(Attendance>=95):
#     print("20 Marks")
# elif(Attendance>=90):
#     print("15 Marks")
# elif(Attendance>80):
#     if(Attendance<83):
#         print("3 Marks")
#     elif(Attendance<=86):
#         print("5 Marks")
#     elif(Attendance<=87.5):
#         print("7 Marks")            
#     else:
#         print("10 Marks")
# elif(Attendance>=75):
#     print("2 Marks") 
# else:
#     print("0 Marks")   

# Attendance=float(input("Enter your Attendance:"))
# print("Your Attendance is:", Attendance)
# if(Attendance>=95):
#     print("20 Marks")
# elif(Attendance>=90):
#     print("15 Marks")   
# elif(Attendance>=80):
#     if(Attendance>83 and Attendance<=87):
#         print("4.5 Marks")
#     elif(Attendance>=80 and Attendance<=83):
#         print("3 Marks")
#     else:
#         print("10 Marks")
# else:
#     print("0 Marks")                  




import time
timestamp=time.strftime('%H:%M:%S')
print(timestamp)
hour=int(time.strftime('%H'))
print(hour)
minute=int(time.strftime('%M'))
print(minute)
second=int(time.strftime('%S'))
print(second)
if(hour<12):
    print("Good Morning")
elif(hour<17):
    print("Good Afternoon") 
else:
    print("Good Evening")       