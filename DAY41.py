# x=4
# print(x)


# def hello():
#     x=5
#     y=1
#     print(f"The local variable x is {x}")
#     print("Hello Harry")
#     print(y)
# print(f"The global variable x is {x}")    
# hello()
# x=5
# print(f"The global variable x is {x}")  
# print(y)  

# x=10
# def my_function():
#     y=5
#     print(y)
# my_function()
# print(x)
# y=100
# print(y)    
# x=90
# print(x)

# x=10
# def my_function():
#     global x
#     x=100
#     print(x)
#     y=5
#     print(y)
#     x=29
#     print(x)
#     x=900
#     print(x)
# my_function()
# print(x)
# print(y)    


# x=10
# def my_function():
#     global x
#     x=5
#     y=5
#     print(y)
#     y=20
#     print(y)
#     print(y)
# my_function()
# print(x)    

x = 10
print(x)
def my_function():
    global x
    x = 15
    y = 5
    print(x)
    print(y)
    y = 25
    x = 30
    print(y)
    print(x)
my_function()
print(x)