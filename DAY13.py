# x=2
# match x:
#     case 1 :
#         print("One")
#     case 2 :
#         print("Two")
#     case 3 : 
#         print("Three")        

# x = 8
# match x:
#     case 1:
#         print("One")
#     case 2 :
#         print("Two")
#     case 3 :
#         print("Three")
#     case 4 :
#         print("Four")
#     case _:
#         print("Something else")


# x=19
# if(x==1):
#     print("One")      
# elif(x==2):
#     print("Two") 
# elif(x==3):
#     print("Three")              
# elif(x==4):
#     print("Four")                 
# elif(x==5):
#     print("Five")                 
# elif(x==6):
#     print("Six")
# elif(x==7):
#     print("Seven")      
# elif(x==8):
#     print("Eight")  
# elif(x==9):
#     print("Nine")
# elif(x==10):
#     print("Ten")
# else:
#     print("Invalid")   

# x=90
# match x:
#     case 1:
#         print("One")
#     case 2:
#         print("Two")
#     case 3:
#         print("Three")
#     case 4:
#         print("Four")
#     case 5:
#         print("Five")
#     case 6:
#         print("Six")
#     case 7:
#         print("Seven")
#     case 8:
#         print("Eight")
#     case 9:
#         print("Nine")
#     case 10:
#         print("Ten")
#     case _:
#         print("Invalid")                                                          


# Day=int(input("Enter the number between 1-7:"))
# print("The Day based on your given number is ")
# match Day:
#     case 1:
#         print("Monday")
#     case 2:
#         print("Tuesday")
#     case 3:
#         print("Wednesday")
#     case 4:
#         print("Thursday")
#     case 5:print("Friday")
#     case 6:
#         print("Saturday")
#     case 7:
#         print("Sunday")
#     case _:
#         print("Invalid input")                        


# num1=int(input("Enter first number:"))
# num2=int(input("Enter second number:"))
# operation=input("Enter your operation (+,-,*,/,//,%,**):")
# match operation:
#     case '+':
#         print("The addition is", num1+num2)
#     case '-':
#         print("The subtraction is", num1-num2)
#     case '*':
#         print("The multiplication is", num1*num2)
#     case '/':
#         print("The division is", num1/num2)
#     case '//' :
#         print("The floor division is", num1//num2)
#     case '%' :
#         print("The modulus is", num1%num2)  
#     case '**' :
#         print("The exponential is", num1**num2)
#     case _:
#         print("Invalid operation")                      

# num=int(input("Enter your number:"))
# match num:
#     case 1:
#         print("One")
#     case 2:
#         print("Two")
#     case 3:
#         print("Three")
#     case _ if num>3: 
#         print("Number is greater than 3 ")
#     case _:
#         print("Number is 0 or -ve")    
        
# num=int(input("Enter your number:"))
# match num:
#     case 1:
#         print("Number is 1")
#     case 2:
#         print("Number is 2")
#     case _ if num!=6 :
#         print("Number is not equal to 6 ")
#     case _ if num!=10 :
#         print("Number is not equal to 10")
#     case _:
#         print(num)        


# fooditem = input("Enter your food choice: Pizza/Burger/Coffee/Sandwich: ")
# quantity = int(input("Enter the quantity: "))

# match fooditem:
#     case "Pizza":
#         price = 200
#         print("The price of Pizza is", price * quantity)

#     case "Burger":
#         price = 120
#         print("The price of Burger is", price * quantity)

#     case "Sandwich":
#         price = 100
#         print("The price of Sandwich is", price * quantity)

#     case "Coffee":
#         price = 80
#         print("The price of Coffee is", price * quantity)

#     case _:
#         print("Ordered out of menu")
#         price = 0

# totalbill = price * quantity
# print("The total bill is", totalbill)

# if totalbill >= 500:
#     print("You are eligible for a discount of 10 percent")
#     print("Your final amount is", totalbill - (totalbill * 10) / 100)
# else:
#     print("You are not eligible for a discount")                


# Movie=input("Enter the movie you would like to see(Singham/Simmba/Hulchul/URI):")
# print("You have selected", Movie)
# Ticket=int(input("Enter total number of tickets:"))
# print("Total Tickets:", Ticket)
# match Movie:
#     case "Singham":
#         price=200
#         print("The total order value is:", Ticket*price)
#     case "Simmba":
#         price=250
#         print("The total order value is:", Ticket*price)    
#     case "Hulchul":
#         price=300
#         print("The total order value is:", Ticket*price)    
#     case"URI":
#         price=400
#         print("The total order value is:", Ticket*price)    
#     case _:
#         print("This movie is not available")
#         price=0
# totalbill=Ticket*price
# if(totalbill>1000):
#     print("You are eligible for a discount of 15%")        
#     print("Your total order value is", totalbill-(totalbill*15)/100)
# else:
#     print("Your final order value is ", totalbill)    


Product=input("Enter which product would you like to buy(Laptop/Mobile/Headphone/Keyboard):")
print("You are purchasing a", Product)
Quantity=int(input("Enter the total quantity:"))
print("You have selected total", Quantity,Product)
match Product:
    case "Laptop":
        price = 90000
        print("The total amount is ", price*Quantity)
        if(Quantity>2 ):
            print("You are eligible for additional 10 percent discount", (price*Quantity)-((price*Quantity)*10)/100) 
        elif(Quantity>0):
            print("Your are eligible for only 10 percent discount if and only if total bill > 70000") 
        else:
            print("No discount")       
    case "Mobile":
        price=80000
        print("The total amount is", price*Quantity) 
        if(Quantity>2):
            print("You are eligible for additional 10 percent discount",(price*Quantity)-((price*Quantity)*10)/100) 
        elif(Quantity>0):
            print("Your are eligible for only 10 percent discount if and only if total bill > 70000")  
        else:
            print("No discount")        
    case "Headphone":
        price=50000
        print("The total amount is", price*Quantity)
        if(Quantity>2):
            print("You are eligible for additional 10 percent discount",(price*Quantity)-((price*Quantity)*10)/100) 
        elif(Quantity>0):
             print("Your are eligible for only 10 percent discount if and only if total bill > 70000") 
        else:
            print("No discount")
    case "Keyboard":
        price=35000
        print("The total amount is", price*Quantity)
        if(Quantity>2):
           print("You are eligible for 10 percent discount",(price*Quantity)-((price*Quantity)*10)/100) 
        elif(Quantity>0):
            print("Your are eligible for only 10 percent discount if and only if total bill > 70000")  
        else:
            print("No discount")         
    case _:
        price=0
        print("The product is unavailable")
if(Quantity<=2):       
     totalbill=price*Quantity 
else:
     totalbill=(price*Quantity)-((price*Quantity)*10)/100    
if(totalbill>70000):
    print("You are eligible for a discount of 10%")
    print("The final bill is ",totalbill-(totalbill*10)/100)
else:
    print("The final bill is", totalbill)                            