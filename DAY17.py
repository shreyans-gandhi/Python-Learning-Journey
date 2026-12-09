# def greet(name):
#     print("Hello",name)
# greet("Shreyans")    
# def student(name, age):
#     print("Name:", name)
#     print("Age:", age)
# student("Shreyans", 21)

# def add(a, b):
#     return a + b
# result = add(10, 20)
# print(result)

# a=9
# b=10
# Gmean=a*b/(a+b)
# print(Gmean)
# c=10
# d=11
# Gmean=c*d/(c+d)
# print(Gmean)

# def calculateGmean(a,b):
#     mean=a*b/(a+b)
#     print(mean)

# a=9
# b=10
# calculateGmean(a,b)
# c=10
# d=11
# calculateGmean(c,d)

# a=9
# b=8
# if(a>b):
#     print("First number is greater")
# else:
#     print("Second number is greater")

# c=10
# d=11
# if(c>d):
#     print("First number is greater")
# else:
#     print("Second number is greater")

# def Greater(a,b):
#     if(a>b):
#         print("First number is greater")
#     else:
#         print("Second number is greater")

# a=9
# b=8
# Greater(a,b)

# c=10
# d=11
# Greater(c,d)
 
# a=8
# b=9
# if(a<b):
#     print("First number is smaller")
# else:
#     print("Second number is larger")    

# c=11
# d=10
# if(c<d):
#     print("First number is smaller")
# else:
#     print("First number is larger")     

# def smaller(a,b):
#     if(a<b):
#       print("First number is smaller")
#     else:
#        print("First number is larger'")

# a=8
# b=9
# smaller(a,b)
# c=11
# d=10
# smaller(c,d)


total_Marks=0
total_subject=0
avg=0
passed_count=0
def Category(Marks):
    if(Marks>=90):
        print("Excellent")
    elif(Marks>=75):
        print("Very Good")
    elif(Marks>=50):
        print("Pass")
    else:
        print("Fail")         
def passed(Marks):
    if(Marks>=50):
      print("The student has passed the subject")
    else:
        print("The student has failed in that subject")
while True:
    Subject=input("Enter the subject  (Hindi/Science/Math/History/English/Exit):")
 
    match Subject:
        case "Hindi":
            Marks=int(input("Enter the marks in HINDI:"))
            if(Marks<0 or Marks>100):
                    print("Invalid Marks")
                    continue
                    
                    
            else:
                    print("You have entered valid marks") 
            Category(Marks)
            passed(Marks)
            total_Marks=total_Marks+Marks
         
            
           
        case "Science":
            Marks=int(input("Enter the marks in Science:"))
            if(Marks<0 or Marks>100):
                    print("Invalid Marks")
                    continue
                    
                    
            else:
                    print("You have entered valid marks") 
            Category(Marks)
            passed(Marks)
            total_Marks=total_Marks+Marks 
                      
        case "Math":
            Marks=int(input("Enter the marks in Math:"))
            if(Marks<0 or Marks>100):
                    print("Invalid Marks")
                    continue
                    
                    
            else:
                    print("You have entered valid marks") 
            Category(Marks)
            passed(Marks)
            total_Marks=total_Marks+Marks
            
        case "History":
            Marks=int(input("Enter the marks in History:"))
            if(Marks<0 or Marks>100):
                    print("Invalid Marks")
                    continue
                    
                    
            else:
                    print("You have entered valid marks") 
            Category(Marks)
            passed(Marks)
            total_Marks=total_Marks+Marks          
        case "English":
            Marks=int(input("Enter the marks in English:"))
            if(Marks<0 or Marks>100):
                    print("Invalid Marks")
                    continue
                    
                    
            else:
                    print("You have entered valid marks") 
            Category(Marks)
            passed(Marks)
            total_Marks=total_Marks+Marks
        case "Exit":
            print("You have selected exit")
            break
        case _:
            print("Invalid choice")
            continue
    total_subject=total_subject+1
    if(Marks>=50):
        passed_count=passed_count+1
      
    avg=total_Marks/total_subject
print("The total marks are:",total_Marks)
print("The student have passed in",passed_count,"subjects")
print("The avg is",avg)                



# def greet(name):
#     print("Hello",name)
# greet("Harsh")    


# def add(a,b):
#     print("The addition is:",a+b)
# add(10,20)    



# def add(a,b):
#     pass
# add(10,20)