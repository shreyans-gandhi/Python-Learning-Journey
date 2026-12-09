# class person:
#     name="Harry"
#     occupation="Developer"
#     def info(self):
#         print(f"{self.name} is a {self.occupation}")
# a=person()
# print(a.name)
# print(a.occupation)    
# a.name="Shankar"
# a.occupation="HR"
# print(a.name)
# print(a.occupation)    
# a.info()

# class person():
#     def __init__(self):
#         print("Hey,I am a person")
# a=person()
# b=person()        
        
class person():
    def __init__(self,name,occupation):
        self.name=name
        self.occupation=occupation
    def info(self):
        print(f"{self.name} is a {self.occupation}")
a=person("Harry","Developer")
b=person("Divya","HR")        
a.info()
b.info()

