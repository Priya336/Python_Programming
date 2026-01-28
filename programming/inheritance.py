# class A:
#     name="priya"
#     def __init__(self):
#         print("Hello")
#         self.age=4
#         self.salary=300

# class B(A):
#     name="ritu"

# obj1=A()
# obj2=B()
# print(obj1.age)
# print(obj2.age)# constructor inheritance works in python if the child class do not define its own constructor

#super keyword

# class A:
#     def hello(self):
#         print("Hello I am A")

# class B(A):
#     def hello(self):
#         super().hello()
#         print("Hello I am B")

# class C(B):
#     def hello(self):
#         super().hello()
#         print("Hello I am C")

# obj1=C()
# obj1.hello() #Sequence of Execution of the Method When ther is 

#class Method
# class A:
#     name ="priya"
#     @classmethod
#     def names(cls):
#         cls.name="ritu"

# obj1=A()
# print(obj1.name)
# obj1.names()
# print(obj1.name)
# obj2=A()
# print(obj2.name)