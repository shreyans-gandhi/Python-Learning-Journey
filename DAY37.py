names = []
marks = []
avg=0
total=0
index_count=0
def result():
    print("RESULT:PASS") if mark>=50 and mark<=100 else print("RESULT:FAIL")
    if mark>=95:
       print("Excellent")
    elif mark>=90:
       print("Very Good")   
    elif mark>=80:
       print("Good")
    elif mark>=70:
       print("Nice")
    elif mark>=50:
       print("OK OK")
    else:
       print("Try hard next time")            
while True:
    try:
     name=input("Enter your name:")
     
     mark=int(input("Enter your marks:"))
     if mark>=0 and mark<=100:
        print("Valid Marks")
        marks.append(mark)
        names.append(name)
     else:
        print("Invalid Entry") 
        continue  
    except:
       print("Invalid Entry") 
       continue   
    result()  
    total=total+mark
    index_count=index_count+1
    if(index_count==6):
       break
print("The names are as follows:")
for index,name in enumerate(names):
    print(index,name)
print("The marks are as follows:")
for index,mark in enumerate(marks):
    print(index,mark)   
print("The Total is:",total)      
avg=total/index_count 
print(f"The Avg is: {avg:.2f}") 
highest=max(marks)
print(f"The highest marks are {highest}")         

