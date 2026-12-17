# computer|player  snake(-1)  Water(0)   Gun(1)
# snake(-1)         0          -1          1
# Water(0)          1           0         -1
# Gun(1)            -1          1          0












# import random
# def check(comp, user):
#     if comp == user:
#         return 0
#     if comp == 0 and user == 1:
#         return -1
#     if comp == 1 and user == 2:
#         return -1
#     if comp == 2 and user == 0:
#         return -1
#     return 1
# user = int(input("0 for Snake, 1 for Water and 2 for Gun: "))
# comp = random.randint(0, 2)
# score = check(comp, user)
# print("You:", user)
# print("Computer:", comp)
# if score == 0:
#     print("It's a draw")
# elif score == -1:
#     print("You lose")
# else:
#     print("You won")












# import random
# comp=random.randint(0,2)
# user=int(input("0 for Snake,1 for Water and 2 for Gun:"))
# def check(comp,user):
#     if comp==user:
#         return 0
#     if comp==0 and user==1:
#         return -1
#     if comp==1 and user==2:
#         return -1
#     if comp==2 and user==0:
#         return -1
#     return 1
# print("User:",user)
# print("Comp:",comp)
# score=check(comp,user)
# if score==0:
#     print("Its a draw")
# elif score==-1:
#     print("You Lose")
# else:
#     print("You Won")        






import random
comp=random.randint(0,2)
user=int(input("0 for Snake,1 for Water and 2 for Gun:"))
def check(comp,user):
    if comp == user:
        return 0
    if comp==0 and user==1:
        return -1
    if comp==1 and user==2:
        return -1
    if comp==2 and user==0:
        return -1
    return 1
print("User:",user)
print("Comp:",comp)
score=check(comp,user)
if score==0:
    print("Its a Draw")
elif score==-1:
    print("You Lose")
else:
    print("You Won")        