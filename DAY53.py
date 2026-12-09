# class Employee:
#     def __init__(self):
#         self.name = "Harry"
#         self.age = 25

# a = Employee()

# print(a.name)
# print(a.age)

# class Employee:
#     def __init__(self):
#         self.__name = "Harry"

# a = Employee()
# # print(a.__name)
# # print(a._Employee__name)
# # a._Employee__name="Harsh"
# # print(a._Employee__name)
# print(a.__dir__())
# print(dir(a))



# class Student:
#     def __init__(self):
#         self._name = "Harry"

#     def _funName(self):
#         print("This is a protected method")


# class Subject(Student):
#     pass


# obj = Student()
# obj1 = Subject()
# print(obj._name)
# obj._funName()
# print(obj1._name)
# obj1._funName()
# print(obj.__dir__())
# print(dir(obj1))



# class Student:
#     def __init__(self):
#         self._name = "Harry"

#     def _funName(self):
#         return "This is a protected method"


# class Subject(Student):
#     pass


# obj = Student()
# obj1 = Subject()
# print(obj._name)
# print(obj._funName())
# print(obj1._name)
# print(obj1._funName())
# print(obj.__dir__())
# print(dir(obj1))