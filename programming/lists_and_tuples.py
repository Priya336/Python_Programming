li=[1,2,"ritu",7.5,"heelo"]
print(li[0])
li.remove("ritu")
p=li[1:3]
print(p)
print(li[-4:])
li.append(7)
li.insert(0,9)
li.pop(3)
li.reverse()
print(li.count(2))
print(li.index(9))
print(li)
li.clear()
li=[]
li.append("priya")
print(li)

#tuple
a=(1,)
print(a.count(1))
a1=a*5
print(a1)
print(a+a1)
print(a.index(1))
p=[2,3,4,5,1]
for i in p:
    if i not in a:
        print("No Matching")

# practice set

list=[]
for i in range(7):
    a=input("enter the fruits Nmae:")
    list.append(a)

print(list)
list.clear()
for i in range(7):
    a=int(input("Enter MArks of the students:"))
    list.append(a)
list.sort()
print(list)
print(sum(list))

