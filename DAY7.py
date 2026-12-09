#Typecasting in python
#Conversion of one datatype into another data type is knon as typecasting in python
# Explicit typecasting(programmer tells to perform the conversion)
# Implicit typecasting(python performs on its own)
a=1
b=2
print(a+b)
print(type(a+b))
a="1"
b="2"
print(a+b)
print(int(a)+int(b))      #eg of explicit typecasting
a=1
b=6.7
print(a+b)                #eg of implicit typecasting
a=2
print(type(a))
b="7"
print(type(b))
print("\'The sum of two numbers is\'",a+int(b))
print(type(a+int(b)))
a="9"
b=4
print(int(a)+b)
print(a+str(b))
x=1
y=0
print(x)
print(y)
print(type(x))
print(type(y))
x=bool(x)
y=bool(y)
print(x)
print(y)
print(type(x))
print(type(y))
a="1.6"
b="9"
print(float(a)+int(b))
print(type(a+b))
print(type(float(a)+int(b)))
x=1.3
print(type(x))
x=1
print(float(x))