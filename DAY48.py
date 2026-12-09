class person:
    name="Harry"
    occupation="Software Developer"
    networth=10
    def info(self):
        print(f"{self.name} is a {self.occupation}")
a=person()
print(a.name)  
print(a.occupation)
a.name="Shubham"
a.occupation="Accountant"
print(a.name)
print(a.occupation)  
a.info()
b=person()
b.name="Nitika"
b.occupation="HR"
b.info()
c=person()
print(c.name)
print(c.occupation)
print(c.networth)
c.info()