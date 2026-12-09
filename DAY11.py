# Name="Mahendra"
# print(Name)
# print(len(Name))
# print(Name[::2])
# print(Name[::-3])
# print(Name[2:7])
# print(Name[-5:-7])
# print(Name[-7:-5])
# print(Name[0:7:2])
# print(Name[0:7:-2])
# print(Name[7:2:-2])

name = "python"
print(name.upper())     #Coverts character to uppercase

name = "PYTHON"
print(name.lower())     #Converts character to lowercase

name = "  Python  "
print(name.strip())     #Removes spaces from the beginning and end.

name = "  Python is good  "
print(name.strip()) 

text = "Hello!#@!!"
print(text.rstrip("!"))  #Removes characters from the right side.

text = "I like Java"
print(text.replace("Java", "Python"))  #Replaces one part of a string with another.

text = "I like Java"
print(text.replace("J", "Python"))

text = "Python is easy"
print(text.split())   #Splits a string and returns a list.

text = "pYTHON "
print(text.capitalize())   #Makes the first character uppercase and the remaining characters lowercase.

text = "Python"
print(text.center(80))     #Places the string in the center of a specified width.
print(len(text))
print(len(text.center(80)))  
text = "banana"            
print(text.count("a"))     #Counts how many times something occurs.

text = "Python Programming" 
print(text.startswith("Python"))      #Checks whether a string starts with something.

text = "Python Programming"           #Checks whether a string ends with something.
print(text.endswith("Programming"))

text = "Hello Python"
print(text.find("Python"))   #find() searches for something and gives its index.
print(text.find("Java"))      # find() → returns -1 if not found.

# print(text.index("Java"))    #will produce an error because "Java" isn't present.

text = "Python123"
print(text.isalnum())      #Checks whether all characters are letters or numbers.
text = "Python 123"
print(text.isalnum())      #Space not allowed

text = "Python"           #Checks whether all characters are alphabets.
print(text.isalpha())
text = "Python123"
print(text.isalpha())      

text = "python"
print(text.islower())
text = "PYTHON"
print(text.isupper())

text = " "               #Checks whether the string contains only whitespace.
print(text.isspace())        

text = "Python Programming"           #Checks whether every word begins with a capital letter.
print(text.istitle())

text = "PyThOn"
print(text.swapcase())

text = "python is powerful"       #Capitalizes the first letter of every word.
print(text.title())

text = "python is a powerful language"       #Capitalizes the first letter of every word.
print(text.title())