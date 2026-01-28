# print("The name of the student is {0} ,his marks are {1} and phone number {2}".format("harry",72,99999888))

#practice 3

li=[i*7 for i in range(1,11)]
for i in li:
    print(i)

#practice 4
li=[2,4,5,25,30,9,6,3]
li=list(filter(lambda x:x%5==0,li))
print(li)

#practice 5
from  functools import reduce
li=[3,4,6,2,8,9,5]
def fun(a,b):
    if a>b:
        return a
    else:
        return b
    
a1=reduce(fun,li)
print(a1)