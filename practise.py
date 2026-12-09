# balance=10000
# while True:
#     n=input("Enter your choice(Check balance/Deposit/Withdraw/Exit):")
#     match n:
#         case "Check Balance":
#             print("Your balance is Rupees ",balance)
#         case "Deposit":
#             deposit_amount=int(input("Enter the deposit amount:"))
#             balance=balance+deposit_amount
#             print("The new balance is:",balance)
#         case "Withdraw":
#             with_amount=int(input("Enter withdrawal amount:")) 
#             if(with_amount>balance):
#                 print("Insufficient Balance")
#             else:    
#              balance=balance-with_amount   
#              print("The new balance is:",balance)
#         case "Exit":
#             print("Thank you for using the system")
#             break
#         case _:
#             print("Invalid choice")

# total=0
# item_count=0
# n_count=0
# while True:
#     n=int(input("Enter item price:"))
#     if(n==0):
#         break
#     elif(n<0):
#         print("Invalid price")    
#         continue   
#     else:
#         print("Valid price") 
#         total=total+n
#         item_count=item_count+1
#         print("The current total is :",item_count)
#         print("The current amount is :", total)
#     n_count=n_count+1    
#     if(n_count==6):
#      break
         
# print("The total items are:",item_count)
# print("The total amount is:",total)              



# balance=10000
# transaction_count=0
# while True:
#      n=input("Enter your choice(Check balance/Deposit/Withdraw/Exit):")
#      match n:
#         case "Check Balance":
#             print("Your balance is Rupees ",balance)
#             if(balance>=10000):
#                 print("High Balance:Good")
#             else:
#                 print("Balance is low")    
#         case "Deposit":
#             deposit_amount=int(input("Enter the deposit amount:"))
#             if(deposit_amount<=0):
#                 print("Invalid amount")
#                 continue
#             else:
#                 balance=balance+deposit_amount
#                 transaction_count=transaction_count+1
#                 print("The new balance is:",balance)
#         case "Withdraw":
#             with_amount=int(input("Enter withdrawal amount:")) 
#             if(with_amount<=0):
#              print("Invalid amount")
#              continue
#             else:
#               if(with_amount>balance):
#                 print("Insufficient Balance")
#                 continue
#               else:    
#                 balance=balance-with_amount   
#                 transaction_count=transaction_count+1
#                 print("The new balance is:",balance)
#         case "Exit":
#             print("Thank you for using the system")
#             print("The total transactions are:",transaction_count)
#             print("Final Balance:",balance)
#             break
#         case _:
#             print("Invalid choice")
  
total_tickets=0
total_bill=0

while True:
    n=input("Enter a movie(Singham/Simmba/URI/Hulchul/Exit):")
    match n:
     case "Singham":
      price=200
      print("The price of ticket is:",price)
      tickets=int(input("Enter total tickets:"))
      if(tickets<=0):
        print("Invalid ")
        continue
      else:
          print("You have selected:",tickets)
         
      bill=tickets*price  
      print("The  bill is",bill)
      if(bill>1000):
        bill=bill-((bill*10)/100)  
        print("You are eligible for a discount of 10%",bill)
      else:
        print("No discount'")
      total_tickets = total_tickets + tickets
      total_bill = total_bill + bill
     
     case "Simmba":
      price=250
      print("The price of ticket is:",price)
      tickets=int(input("Enter total tickets:"))
      if(tickets<=0):
              print("Invalid ")
              continue
      else:
                print("You have selected:",tickets)
                
      bill=tickets*price        
      print("The  bill is",bill)  
      if(bill>1000):
              bill=bill-((bill*10)/100)  
              print("You are eligible for a discoun of 10%",bill)
      else:
              print("No discount'")  
      total_tickets = total_tickets + tickets
      total_bill = total_bill + bill        

     case "URI":
      price=300
      print("The price of ticket is:",price)
      tickets=int(input("Enter total tickets:"))
      if(tickets<=0):
              print("Invalid ")
              continue
      else:
                print("You have selected:",tickets)
     
                
      bill=tickets*price     
      print("The  bill is",bill)
      if(bill>1000):
                    bill=bill-((bill*10)/100)  
                    print("You are eligible for a discount of 10%",bill)
      else:
                    print("No discount'")
      total_tickets = total_tickets + tickets
      total_bill = total_bill + bill              
         
  
     case "Hulchul":
      price=150
      print("The price of ticket is:",price)
      tickets=int(input("Enter total tickets:"))
      if(tickets<=0):
              print("Invalid ")
              continue
      else:
                print("You have selected:",tickets)
               
      bill=tickets*price
      print("The  bill is",bill) 
      if(bill>1000):
                    bill=bill-((bill*10)/100)  
                    print("You are eligible for a discount of 10%",bill)
      else:
                    print("No discount'")
      total_tickets = total_tickets + tickets
      total_bill = total_bill + bill              
     
     case "Exit":
            print("Thank you for booking with us")
           
            break 
     case _:
              print("Invalid choice")
              continue
            
    

  
   
if(total_tickets>10):
         print("You are a frequent customer")  

print("The total tickets purchased are:",total_tickets)
print("The final bill is:",total_bill)