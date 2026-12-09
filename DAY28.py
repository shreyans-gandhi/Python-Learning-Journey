# set={}
# print(type(set))
# set=set()
# print(type(set))
# s = {1, 2, 2, 5, 6}
# print(s)
# s1 = {1, 2, 5, 6}
# s2 = {3, 6, 7}
# print(s1.union(s2))
# print(s1)
# print(s2)
# A={1,2,4,6}
# B={4,7,9}
# print(A.union(B))
# s1 = {1, 2, 5, 6}
# s2 = {3, 6, 7}
# s1.update(s2)
# print(s1)
# A={1,2,4,6}
# B={4,7,9}
# A.update(B)
# print(A)
# s1 = {1, 2, 3, 4}
# s2 = {3, 4, 5, 6}
# print(s1.intersection(s2))
# A={1,2,4,6}
# B={4,7,9}
# print(A.intersection(B))
# s1 = {1, 2, 3, 4}
# s2 = {3, 4, 5, 6}
# s1.intersection_update(s2)
# print(s1)
# A={1,2,4,6}
# B={4,7,9}
# A.intersection_update(B)
# print(A)
# cities = {"Tokyo", "Madrid", "Berlin", "Delhi"}
# cities2 = {"Tokyo", "Seoul", "Kabul", "Madrid"}
# print(cities.symmetric_difference(cities2))
# A={1,2,4,6}
# B={4,7,9}
# print(A.symmetric_difference(B))
# cities = {"Tokyo", "Madrid", "Berlin", "Delhi"}
# cities2 = {"Tokyo", "Seoul", "Kabul", "Madrid"}
# print(cities.difference(cities2))
# A={1,2,4,6}
# B={4,7,9}
# print(A.difference(B))
# cities = {"Tokyo", "Madrid", "Berlin", "Delhi"}
# cities2 = {"Tokyo", "Seoul", "Kabul", "Madrid"}
# cities.difference_update(cities2)
# print(cities)
# A={1,2,4,6}
# B={4,7,9}
# A.difference_update(B)
# print(A)
# a = {1, 2, 3}
# b = {4, 5, 6}
# print(a.isdisjoint(b))
# a = {1, 2, 3}
# b = {3, 4, 5}
# print(a.isdisjoint(b))
# A={1,2,4,6}
# B={4,7,9}
# print(A.isdisjoint(B))
# cities = {"Tokyo", "Madrid", "Berlin", "Delhi"}
# cities3 = {"Tokyo", "Madrid"}
# print(cities.issuperset(cities3))
# A={1,2,4,6}
# B={4,7,9}
# print(A.issuperset(B))
# cities = {"Tokyo", "Madrid", "Berlin", "Delhi"}
# cities3 = {"Tokyo", "Madrid"}
# print(cities3.issubset(cities))
# A={1,2,3,4}
# B={1,2}
# print(B.issubset(A))
# cities = {"Tokyo", "Madrid", "Berlin"}
# cities.add("Helsinki")
# print(cities)
# A={1,2,3,4}
# A.add(7)
# print(A)
# cities = {"Tokyo", "Madrid"}
# cities.update(["Berlin", "Delhi"])
# print(cities)
# A={1,2,3}
# A.update([1,4,5,6])
# print(A)
# cities = {"Tokyo", "Madrid", "Berlin", "Delhi"}
# cities.remove("Tokyo")
# print(cities)
# A={1,2,3,4}
# A.remove(2)
# print(A)
# A={1,2,3,4}
# A.remove(8)
# print(A)
# cities = {"Tokyo", "Madrid", "Berlin", "Delhi"}
# cities.discard("Tokyo")
# print(cities)
# A={1,2,3,4}
# A.discard(2)
# print(A)
# A={1,2,3,4}
# A.discard(8)
# print(A)
# cities = {"Tokyo", "Madrid", "Berlin", "Delhi"}
# item = cities.pop()
# print(item)
# print(cities)

# A={1,2,3,4}
# print(A.pop())
# print(A)

# B={"Sun","Moon","Star"}
# print(B.pop())
# print(B)
# cities = {"Tokyo", "Madrid", "Berlin"}
# del cities
# print(cities)

# cities = {"Tokyo", "Madrid", "Berlin"}
# cities.clear()
# print(cities)

# info = {"Carla", 19, False, 5, 9}

# if "Carla" in info:
#     print("Carla is present")
# if "Rahul" not in info:
#     print("Rahul is not present")    

# A={"BMW","Audi","Bugatti"}
# A.update(["Mercedes","Alto"])
# print(A)
# A={"BMW","Audi","Bugatti"}
# A.add("Mercedes")
# A.add("Alto")
# print(A)

# A={1,2,3,4,5,6}
# if 1 in A:
#     print("Yes")
# if 9 not in A:
#     print("No")    