
# for i in range(1,11):   #break statement stops the loop
#     if(i==6):
#         break           #continue statement skips the current iteration
#     print(i)

# for i in range(1,11):
#     print(i)
#     if(i==6):
#         break
# for i in range(1,11):
#     if(i==6):
#         continue
#     print(i)    

# for i in range(1,11):
#     if(i==6):
#         print(i) 
#         continue
#     print(i)       


# i=1
# while(i<=6):
#     print(i)
#     if(i==4):
#         break   
#     i=i+1
 
# i=1
# while(i<=6):
#     if(i==4):
#         continue        #It again goes back to while with same i=4
#     print(i)
#     i=i+1
    
# i=1
# while i <= 6:
#     if i == 4:
#         i = i + 1
#         continue
#     print(i)
#     i = i + 1  

# num=int(input("Enter a number:"))   
# for i in range(1,num+1):
   
#     if(i%3==0):
#         continue
#     if(i==16):
#         break
#     print(i)

# n=int(input("Enter a positive number:"))
# seven_count=0
# three_not=0
# for i in range(1,n+1):
#     if(i%3==0):
#         continue
#     if(i%7==0):
#         print("found number divisible by 7")
#         seven_count=seven_count+1
#         if(seven_count==3):
#             break
#     print(i)    
#     three_not=three_not+1
# print("The total numbers divisible by 7 are:",seven_count)
# print("The total numbers that are not divisible by 3 are:",three_not)


# secret=7
# i=1
# while(i<=5):
#     n=int(input("Enter the password:"))
#     if(n==7):
#         print("Correct, you have entered", secret)
#         break
#     elif(n>secret):
#         print("Too High")
#     else:
#         print("Too low")   
#     if(i==5):
#           print("Game over")               
#     i=i+1

# n=int(input("Enter a number:"))
# even_count=0
# odd_count=0
# five_count=0
# largest=0
# total=0
# for i in range(1,n+1):
#     if(i%3==0):
#         continue
#     if(i%5==0):            #while(condition):print statement-any conditions-counter
#         five_count=five_count+1
#         if(five_count==5):
#           break
#     if(i%7==0):
#         largest=i           #for for loop print must be at the last
#     # if(i%5==0):            #while(condition):print statement-any conditions-counter
#     #     five_count=five_count+1
#     #     if(five_count==5):
#     #      break
#     if(i%2==0):
#         even_count=even_count+1
#     else:
#         odd_count=odd_count+1   
#     total=total+i      
#     print(i)
       
# print("Total numbers divisible by 5:",five_count)    
# print("Total number of even numbers:",even_count)
# print("Total number of odd numbers:",odd_count)
# print("The largest number divisible by 7:",largest)
# print("The sum of numbers that were not skipped is:",total)

# M1 = int(input("Enter the marks in English: "))
# M2 = int(input("Enter the marks in Math: "))
# M3 = int(input("Enter the marks in Science: "))
# M4 = int(input("Enter the marks in SST: "))
# M5 = int(input("Enter the marks in Hindi: "))

# total = 0
# pass_count = 0
# fail_count = 0
# total_subjects = 0

# for marks in (M1, M2, M3, M4, M5):

#     if marks < 0 or marks > 100:
#         print("Invalid marks")
#         continue

#     if marks >= 90:
#         print("Excellent")

#     elif marks >= 75:
#         print("Very Good")

#     elif marks >= 50:
#         print("Pass")

#     else:
#         print("Fail")

#     if marks >= 50:
#         pass_count = pass_count + 1
#     else:
#         fail_count = fail_count + 1

#     total_subjects = total_subjects + 1
#     total = total + marks

# avg = total / total_subjects

# print("The total marks scored are", total)
# print("The total number of passed subjects are", pass_count)
# print("The total number of failed subjects are", fail_count)
# print("The average is", avg)




# balance=10000
# deposit_amount=0
# withdrawal_amount=0
# new_balance=balance+deposit_amount
# n=input("Enter your choice(Check Balance/Deposit/Withdraw/Exit):")
# match n:
#     case "Check Balance":
#         print("Your balance is 10000")
#     case "Deposit":
#         deposit_amount=int(input("Enter deposit amount:"))
        
#         new_balance=balance+deposit_amount
#         print("Now the updated balance is:",new_balance)
#     case "Withdraw":
#         withdrawal_amount=int(input("Enter withdrawal amount:"))
#         if(withdrawal_amount>new_balance):
#             print("Insufficient balance")   
#         else:
#             new_balance = new_balance - withdrawal_amount
#             print("The current balance is :",new_balance)     
#     case "Exit":
#         print("Thank you for using the ATM")
#     case _:
#         print("Invalid choice")            

# n=int(input("Enter a positive number:"))
# i=1
# even_count=0
# odd_count=0
# total=0
# while(i<=n):
#     if(i%3==0):
#         i=i+1
#         continue
#     if(i%7==0):
#         print("The no is divisible by 7")
#     if(i%2==0):
#         even_count=even_count+1
#     else:
#         odd_count=odd_count+1        
#     print(i)
#     total =total+i   
#     if(total>100):
#       break 
#     i=i+1
# print("Total even numbers:",even_count)
# print("Total odd numbers:",odd_count)
# print("The sum of all numbers:",total)



# total=0
# item_count=0
# i=1
# while(i<=5):
#     n=int(input("Enter item price:"))
#     if(n==0):
#         print("0")
#         break
#     elif(n<0):
#         print("Invalid price")
#         continue
#     else:
#         print("Vaild price")
     
#     total=total+n
#     item_count=item_count+1
#     i=i+1
#     print("Total items:",item_count)
#     print("The current total is:",total)
# print("Total items are:",item_count)
# print("Total amount:",total)    

# balance = 10000

# while True:
#     n = input("Enter your choice(Check Balance/Deposit/Withdraw/Exit): ")

#     match n:
#         case "Check Balance":
#             print("Your balance is:", balance)

#         case "Deposit":
#             deposit_amount = int(input("Enter deposit amount:"))
#             balance = balance + deposit_amount
#             print("Now the updated balance is:", balance)

#         case "Withdraw":
#             withdrawal_amount = int(input("Enter withdrawal amount:"))

#             if withdrawal_amount > balance:
#                 print("Insufficient balance")
#             else:
#                 balance = balance - withdrawal_amount
#                 print("The current balance is:", balance)

#         case "Exit":
#             print("Thank you for using the ATM")
#             break

#         case _:
#             print("Invalid choice")