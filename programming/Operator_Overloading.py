# Operator Overloading in two object of different class
# class A:
#     def __init__(self,a,b,name):
#         self.a=a
#         self.b=b
#         self.name=name
#     def __add__(self,other):
#         x=self.a+other.a
#         y=self.b+other.b
#         return [x,y]
#     def __mul__(self,other):
#         x=self.a*other.a
#         y=self.b*other.b
#         return [x,y]
#     def __sub__(self,other):
#         x=self.a-other.a
#         y=self.b-other.b
#         return [x,y]
#     def __str__(self):
#         return self.name
    
#     def __len__(self):
#         return len(self.name)

# class B:
#     def __init__(self,a,b,name):
#         self.a=a
#         self.b=b
#         self.name=name
#     def __str__(self):
#         return self.name
#     def __len__(self):
#         return len(self.name)

    

# p1=A(2,3,"Priya")
# p2=B(4,5,"ritu")
# print(p1+p2)
# print(p1-p2)
# print(p1*p2)
# print(p1)
# print(p2)
# print(len(p1))
# print(len(p2))

# Practice 1
# class A:
#     def __init__(self,x,y):
#         self.x=x
#         self.y=y
# class B(A):
#     def __init__(self,x,y,z):
#         self.z=z
#         super().__init__(x,y)

# obj1=A(2,3)
# obj2=B(8,7,5)
# print(obj1.x,obj1.y)
# print(obj2.x,obj2.y,obj2.z)
    

# practice 2

# class Animals:
#     def __init__(self,leg,eat):
#         self.leg=leg
#         self.eat=eat
# class Pets(Animals):
#     def __init__(self,leg,eat,name,age):
#         super().__init__(leg,eat)
#         self.name=name 
#         self.age=age
# class Dog(Pets):
#     def __init__(self,leg,eat,name,age):
#         super().__init__(leg,eat,name,age)
#     def bark(self):
#         return ("Bow BOw BOw")

# D1=Dog(4,"Milk","Tommy",5)
# print(f"The Dog name is {D1.name} .He has {D1.leg} legs . He is {D1.age} year old.He drinks {D1.eat}.")
# print(f"He make a sound like { D1.bark()}")


# practice 3



#practice 4

# class A:
#     def __init__(self,r,i):
#         self.r=r
#         self.i=i

#     def complex_number(self):
#         return f"{self.r}+{self.i}j"   
    
#     def __add__(self,other):
#         i=self.i+other.i
#         r=self.r+other.r
#         return f"{r}+{i}j"
#     def __mul__(self,other):
#         r=(self.i*other.i)-(self.r*self.r)
#         i=(self.i*other.i)+(self.r*self.r)
#         return f"{r}+{i}j"

# obj1=A(3,4)
# obj2=A(5,6)
# print(obj1.complex_number())
# print(obj2.complex_number())
# print(obj1*obj2)
# print(obj1+obj2)     

#practice 5

# class Vector:
#     def __init__(self,x,y):
#         self.x=x
#         self.y=y 
#     def __add__(self,other):
#         x=self.x+other.x
#         y=self.y+other.y
#         return f"{x}+{y}j"  
#     def __mul__(self,other):
#         x=((self.x**2)+(other.x**2))**1/2
#         y=((self.y**2)+(other.y**2))**1/2
#         return x*y    

# p1=Vector(3,4)
# p2=Vector(5,6)
# print(p1+p2)
# print(p1*p2) #suppose the angle is 90

#practice 6
# class  A:
#     x=7
#     y=6
#     z=10
#     def __str__(self):
#         return f"{self.x}i+{self.y}j+{self.z}k"


# obj1=A()
# print(obj1)
