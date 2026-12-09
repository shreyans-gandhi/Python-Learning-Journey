# coding = True
# # coding = False
# import random
# coding=input("Enter 1 for coding or 0 for decoding:")
# coding=True if (coding=="1") else False
# print(coding)
# if coding:
#     st = input("Enter message: ")

#     words = st.split()
#     nwords = []

#     for word in words:
#         if len(word) >= 3:
#             st_new = word[1:] + word[0]

#             # 3 random characters at start and end
#             r1 = "".join(random.choices("abcdefghijklmnopqrstuvwxyz", k=3))
#             r2 = "".join(random.choices("abcdefghijklmnopqrstuvwxyz", k=3))

#             st_new = r1 + st_new + r2
#             nwords.append(st_new)

#         else:
#             nwords.append(word[::-1])

#     print(" ".join(nwords))

# else:
#     st = input("Enter message: ")

#     words = st.split()
#     nwords = []

#     for word in words:
#         if len(word) >= 3:
#             st_new = word[3:-3]
#             st_new = st_new[-1] + st_new[:-1]
#             nwords.append(st_new)

#         else:
#             nwords.append(word[::-1])

#     print(" ".join(nwords))   

import random
coding=input("Enter 1 for Coding or 0 for Decoding:")
coding=True if(coding=="1") else False
print(coding)
if coding:
    st=input("Enter message:")
    words=st.split()
    nwords=[]
    for word in words:
        if (len(word)>=3):
            st_new=word[1:]+word[0]
            r1="".join(random.choices("abcdefghijklmnopqrstuvwxyz",k=3))
            r2="".join(random.choices("abcdefghijklmnopqrstuvwxyz",k=3))
            st_new=r1+st_new+r2
            nwords.append(st_new)
        else:
            nwords.append(word[::-1])
    print(" ".join(nwords))        
else:
    st=input("Enter message:")
    words=st.split()
    nwords=[]
    for word in words:
        if (len(word)>=3):
            st_new=word[3:-3]
            st_new=st_new[-1]+st_new[0:-1]
            nwords.append(st_new)   
        else:
            nwords.append(word[::-1])
    print(" ".join(nwords))        
