# def name(name):
#     print("Your name is:",name)

# name("Shreyans")    

# def average(a,b):
#     print((a+b)/2)
# average(4,6)    

# def average(a=9,b=1):
#     print((a+b)/2)
# average()    
# average(1,5)
# average(5)
# average(b=9)

# def name(first, middle="Jhon", last="Whatson"):
#     print(first, middle, last)
# name("Amy")
# name("Amy", "Agarwal")
# name("Amy","Agrawal","Jain")    

# def average(a,b):
#     print((a+b)/2)
# average(21,9)    
# average(9,21)
# average(b=9,a=21)
# average(b=21,a=9)


# def average(a,b=1):
#     print((a+b)/2)
# average(4,2)  
# average(2)

# def average(a,b,c=1):
#     print((a+b+c)/3)
# average(5,6)
# average(5,6,6)    


# def average(*numbers):
#     sum = 0

#     for i in numbers:
#         sum = sum + i

#     print("Average is:", sum / len(numbers))
  
# average(5,6)
# average(5,6,7)
# average(5,6,7,1)    


# def average(*numbers):
#     sum = 0

#     for i in numbers:
#         sum = sum + i

#     return sum / len(numbers)

# c=average(5,6,7,1)
# print(c)

# def addition(a,b):
#     return a+b
# c=addition(4,5)
# print(c)

# def check(num):

#     if num > 10:
#         return 100
#     else:
#         return 50
# c=check(5)  
# print(c)  
# c=check(15)
# print(c)



# balance = 10000
# transaction_count = 0
# def deposit(balance, amount):
#     new_balance = balance + amount
#     print("The new balance is:", new_balance)
#     return new_balance
# def withdraw(balance, amount):
#     if amount <= 0:
#         print("Invalid amount")
#         return balance
#     elif amount > balance:
#         print("Insufficient balance")
#         return balance
#     else:
#         new_balance = balance - amount
#         print("The new balance is:", new_balance)
#         return new_balance
# while True:
#     n = input("Enter your choice(Check Balance/Deposit/Withdraw/Exit): ")
#     match n:
#         case "Check Balance":
#             print("Your current balance is:", balance)
#         case "Deposit":
#             amount = int(input("Enter the amount you want to deposit: "))
#             if amount <= 0:
#                 print("Invalid amount")
#                 continue
#             balance = deposit(balance, amount)
#             transaction_count = transaction_count + 1
#         case "Withdraw":
#             amount = int(input("Enter the amount you want to withdraw: "))
#             balance = withdraw(balance, amount)
#             transaction_count = transaction_count + 1
#         case "Exit":
#             print("You have selected exit")
#             print("Your Final Balance is:", balance)
#             print("Your Total Transactions are:", transaction_count)
#             break
#         case _:
#             print("Invalid choice")
#             continue                 
                
    
def average(*numbers):
    sum = 0

    for i in numbers:
        sum = sum + i
    print("The Avg is:", sum/len(numbers))
    return sum / len(numbers)

numbers=average(5,6,7,1)
  