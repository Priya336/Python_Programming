#Default Argument
# def greet(name="Ritu"):
#     print(f"Good Morning,{name}")

# a=input("ENter the Name")
# greet(a)  
# greet()  

#practice 1
# def geater(a,b,c):
#     if(a>b and a>c):
#         return a
    
#     elif(a<b and c<b):
#         return b
    
#     elif(a<c and a<c):
#         return c
   

# a=int(input()   )
# b=int(input()  )
# c=int(input()   ) 
# print(geater(a,b,c) )   

#practice2 

# def conversion(a):
#     return ((a*9)/5)+32)


# a=int(input())

# print("Hello",end=" ")
# print("Priya")

#practice 4
# def sum(n):
#     if n==1:
#         return 1
#     else:
#         return n+sum(n-1)
    
# a=int(input())    
# print(sum(a)  )  

#practice 5

# def pattern(n):
#     if(n==1):
#         print("*")
#     else:
#         print("*"*n)
#         pattern(n-1) 

# a=int(input())
# pattern(a)         


#  

# li=["priya","sona","geeta","   rita"]
# print(li)
# a=(input())
# x=""
# for i in li:
#     if a ==i:
#         c=li.index(a)
#         x=li.pop(c)
#         x=x.strip()

# print(li)
# print(x)

#practice 8

def mul(a,n=1):
    if(n==10):
        print(f"{a}*{n}={a*n}")
        return
    else:
        print(f"{a}*{n}={a*n}")
        mul(a,n+1)

mul(5)