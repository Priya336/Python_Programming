#prctice 1
# class Programmer :
#     company :"Microsoft" #clas Attributes
#     def __init__(self,name,age,experience,degree,salary,position):# instance attributes
#         self.name=name
#         self.age=age
#         self.experience=experience
#         self.degree=degree
#         self.salary=salary
#         self.position=position


# employee1=Programmer("riya",23,5,"B.Tech",2000000,"CEO")
# employee2=Programmer("Jatin",25,3,"BCA",80000,"Manager")
# employee3=Programmer("Kavita",22,2,"BCA",500000,"Chief executive")
# employee4=Programmer("Priya",21,1,"M.Tech",2500000,"CEO")
# employee5=Programmer("Ritu",20,0,"BSC",930000,"Chif Manager")

# print(f"Name of a Employee1: {employee1.name}")
# print(f"Name of a Employee2: {employee2.name}")
# print(f"Name of a Employee3: {employee3.name}")
# print(f"Name of a Employee4: {employee4.name}")
# print(f"Name of a Employee5: {employee5.name}")
    
#practice 2
# import math
# class Calculator:
#     def __init__(self,n):
#         self.n=n

#     def square(self):
#         return self.n**2

#     def cube(self):
#         return self.n**3
    
#     def squareroot(self):
#         return math.sqrt(self.n)
    
    
# obj1= Calculator(9)
# a=obj1.square()
# b=obj1.cube()
# c=obj1.squareroot()
# print("Square of a Number:" , a)
# print("Cube of a Number:" , b)
# print("Squareroot of a Number:" , c)

#practice 3

# class A:
#     a=0 #public Access 

# obj1=A()
# obj1.a=2   #modification in the instance attribute
# print(A.a)  #class Attribute remain the same 
# print(obj1.a) #instance attribute value is change but the class attribute value remain same

#practice 4

# import math
# class Calculator:
#     def __init__(self,n):
#         self.n=n
#     @staticmethod
#     def greet():
#         print("Good Morning")
#     def square(self):
#         return self.n**2

#     def cube(self):
#         return self.n**3
    
#     def squareroot(self):
#         return math.sqrt(self.n)
    
    
# obj1= Calculator(9)
# obj1.greet() # no instance of the object is required
# a=obj1.square()
# b=obj1.cube()
# c=obj1.squareroot()
# print("Square of a Number:" , a)
# print("Cube of a Number:" , b)
# print("Squareroot of a Number:" , c)

#practice 5

# class Train:
#     name="Chennei Express"
#     def book_a_ticket(self,a):
#         return (f"Seat no. {a} is booked")

#     def fare(self):
#         s="25 rupess per Km"
#         return  s  
    
#     def get_status(self,train_no):
#         s=f"Total Number of seats in a Train {6} are 30"
#         return s

# obj1=Train()
# fare=obj1.fare()
# seat_book=obj1.book_a_ticket(4)    
# seats=obj1.get_status(6)
# print(f"{fare}\n{seats}\n{seat_book}")

#practice 6

class A:
    names ="priya"
    def __init__(a):
        print("I am a default Constructor")
    
    def name(a):
        print(f"I am {a.names}") #self keyword is not necessary youcan use any word which refer the instance object

obj1=A()
obj1.name()