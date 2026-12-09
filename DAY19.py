# l = [3, 5, 6]
# print(l)
# print(type(l))
# marks = [3, 5, 6]
# print(marks[0])
# print(marks[1])
# print(marks[2])
# marks = [3, 5, 6]
# marks.append(7)
# print(marks)
# marks = [3, 5, 6, "Harry", True]
# print(marks)
# marks = [3, 5, 6, "Harry", True]
# print(marks[-3])
# if 7 in marks:
#     print("Yes")
# else:
#     print("No")

# if "arry" in "harry":
#     print("Yes")
# marks = [3, 5, 6, "Harry", True]
# print(marks[1:4:2])

# lst=[i for i in range(4)]
# print(lst)
# for i in range(4):
#  print(i)
# lst=[i*i for i in range(4)]
# print(lst)

# lst=[i for i in range(10) if i%2==0]
# print(lst)
# list=[2,4,5,6]
# list.append(8)
# print(list)
 
   
 
    


total_count = 0
price = []

def calculate_total(price):
    total = 0

    for i in price:
        total = total + i

    return total


while True:

    n = input("Enter your choice(Add item/Show items/Calculate total/Exit):")

    match n:

        case "Add item":

            item_price = int(input("Enter the item price:"))

            if item_price <= 0:
                print("Invalid Price")
                continue

            else:
                price.append(item_price)
                total_count = total_count + 1
                print("Item added successfully")

        case "Show items":

            for i in price:
                print(i)

        case "Calculate total":

            calculatedtotal = calculate_total(price)

            print("Your total is:", calculatedtotal)

        case "Exit":

            calculatedtotal = calculate_total(price)

            if calculatedtotal > 1000:

                calculatedtotal = calculatedtotal - ((calculatedtotal * 10) / 100)

                print("You are eligible for a discount of 10 percent")
                print("The price after discount is:", calculatedtotal)

            else:

                print("The final bill is:", calculatedtotal)

            print("Thank You")
            print("The total number of items are:", total_count)

            break

        case _:

            print("Invalid Choice")
            continue

