#assignment with a condition statement (Walrus Operation)
# if (n := len([1, 2, 3, 4, 5])) > 3:
#     print(f"List is too long ({n} elements, expected <= 3)")


#Type defination in Python
# a:int =2 
# b:int=9
# def sum(a:int ,b:int)->int:
#     pass
# sum(a,b)#While calling the function the user Know what are the type of parameters

# #Similar can be done with list tuples dic
# from typing import List,Tuple,Dict,Union
# l:List[int]=[1,2,3,4,5,6]
# x:Tuple[int,str]=("priya",6)
# r:Dict[int,str]={"priya":6}
# x :Union[int,str]=5
# x="priya"
# print(x)
#These annotations help in making the code self-documenting and allow developers to
# understand the data structures used at a glance.


#Match Case
# def http_status(status):
#     match status:
#         case 200:
#             return "Ok"
#         case 404:
#             return "Not Found"
#         case _:
#             return "unkown Status"
        
# print(http_status(200))        