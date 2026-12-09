
# Question=[
#     "Who built Taj Mahal?",
#     "Who is known as father of India?",
#     "Who is PM of India?",
#     "What is the capital of India?"
# ]
# Answer=[
#     "Shah Jahan",
#     "Mahatma Gandhi",
#     "Modi",
#     "New Delhi"
# ]
# money = 0

# for i in range(len(Question)):

#     print("\nQuestion", i + 1)
#     print(Question[i])

#     user_answer = input("Enter your answer: ")

#     if user_answer.lower() == Answer[i].lower():
#         print("Correct Answer!")

#         money = money + 10000

#         print("You have won:", money)

#     else:
#         print("Wrong Answer!")
#         print("The correct answer was:", Answer[i])
#         break


# print("\nGame Over")
# print("Final amount you are taking home:", money)

Question = [
    "Who built Taj Mahal?",
    "Who is known as father of India?",
    "Who is PM of India?",
    "What is the capital of India?"
]

Options = [
    ["1. Akbar", "2. Shah Jahan", "3. Aurangzeb", "4. Humayun"],
    
    ["1. Jawaharlal Nehru", "2. Mahatma Gandhi", "3. Subhash Chandra Bose", "4. Sardar Patel"],
    
    ["1. Rahul Gandhi", "2. Narendra Modi", "3. Amit Shah", "4. Arvind Kejriwal"],
    
    ["1. Mumbai", "2. Kolkata", "3. New Delhi", "4. Chennai"]
]

Answers = [
    "2",
    "2",
    "2",
    "3"
]

money = 0

for i in range(len(Question)):

    print("\nQuestion", i + 1)
    print(Question[i])

    # Displaying options
    for option in Options[i]:
        print(option)

    user_answer = input("Enter your option number: ")

    if user_answer == Answers[i]:
        print("Correct Answer!")

        money = money + 10000

        print("You have won:", money)

    else:
        print("Wrong Answer!")
        break


print("\nGame Over")
print("Final amount you are taking home:", money)

