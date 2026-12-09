# def cube(x):
#     return x * x * x

# print(cube(2))


# def cube(x):
#     return x * x * x

# L = [1, 2, 4, 6, 4, 3]
# newL = []
# for item in L:
#     newL.append(cube(item))
# print(newL)

# def cube(x):
#     return x*x*x
# def appl(fx,value):
#     return 6+fx(value)
# print(appl(cube,2))

# def cube(x):
#     return x * x * x
# L = [1, 2, 4, 6, 4, 3]
# newL = list(map(cube, L))
# print(newL)


# L = [1, 2, 4, 6, 4, 3]
# newL = list(map(lambda x: x * x * x, L))
# print(newL)

# def filter_function(a):
#     return a > 4
# L = [1, 2, 4, 6, 4, 3]
# newnewL = list(filter(filter_function, L))
# print(newnewL)

# def filter_function(a):
#     return a > 2
# L = [1, 2, 4, 6, 4, 3]
# newnewL = list(filter(filter_function, L))
# print(newnewL)

# L = [1, 2, 4, 6, 4, 3]
# newnewL = list(filter(lambda a:a>4, L))
# print(newnewL)

# def cube(x):
#     return x * x * x
# L = [1, 2, 3]
# result = list(map(cube, L))
# print(result)

# from functools import reduce
# def mysum(x, y):
#     return x + y
# L = [1, 2, 3, 4, 5]
# result = reduce(mysum, L)
# print(result)


from functools import reduce
L = [1, 2, 3, 4, 5]
result = reduce(lambda x, y: x + y, L)
print(result)