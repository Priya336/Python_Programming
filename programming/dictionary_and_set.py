#practice1
# dic={}
# for i in range(5):
#     a=input("Enter the value of the key :")
#     b=input ("Enter the value of the values:")
#     dic.update({a:b})

# word=input("enter the word you wnat the meaning")
# print(dic[word])
# print(dic)

#practice2
# x=set()
# for i in range(8):
#     a=int(input("enter the number"))
#     x.add(a)
# for i in x:
#     print(i," ")

#practice 3
# s={20,20.0,"20"}
# print(len(s))
# print(10.0==10)

#practice 6
# c={}
# for i in  range(4):
#     a=input("Enter the value of the key :")
#     b=input ("Enter the value of the values:")
#     c.update({a:b})
# print(c)

# s={1,2,3,[5,6]}

dic={}
dic.update({"priya":1,"ritu":2})
print(dic["priya"])
print(dic.get("riya"))
print(dic.items())
print(dic.keys())
print(dic.values())
dic.pop("ritu")
dic.update({4:5})
print(dic)



s=set()
s.add(2)
s.add(3)
s1=set()
s1.add(3)
s1.add(9)
print(s1|s)
print(s1&s)
print(s1-s)
print(s1.pop())
print(s.remove(3))
print(s1.issuperset(s))
print(s1.issubset(s))
print(s1.isdisjoint(s))
print(s)
print(s1)
