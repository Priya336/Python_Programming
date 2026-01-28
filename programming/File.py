#practice 1
# f= open("programming\poem.txt") 
# x=f.read()
# print(type(x))

# f.close()
# if ("Twinkle" in x):
#     print("The word Twinkle is Present in the File")

# else:
#     print("The word Twinkle is not present in the File")  
# 
# Practice2
# import random
# def game():
#     x=random.randrange(1,100)
#     return x


# with open("hi.txt",'r') as f:
#     x=0
#     a=f.read()
#     if(a==""):
#         x=0
#     else:
#         x=int(a)
#         print(x)
# s=game()
# if(x<s):
#     with open("hi.txt",'w') as f:
#         f.write(str(s))
#         print(s)
# else:
#     print("Not the highest score")

#programe 3
# import os
# os.makedirs("tables",exist_ok=True)

# for i in range(2,21):
#     file_path=os.path.join("tables",f"table_of{i}")
#     with open(file_path,'w') as f:
#         for j in range(1,11):
#             f.write(f"{i}*{j}={i*j}\n")

#programe 3

# for i in range(2,21):
#     with open(f"tables/table_of_{i}",'w') as f:
#         for j in range(1,11):
#             f.write(f"{i}*{j}={i*j}\n")

            
            
#practice 4

# with open("donkey.txt" , "r") as f:
#     x=f.read()
#         x_new=x.replace("d","######")
#     with open("donkey.txt" , "w") as f:    
#         f.write(x_new)
#         print(x_new)
       
#program 5

# words=["donkey","bad","priya"] #substring for a string 
# with open("donkey.txt" , "r") as f:
#     x=f.read()
#     print (x)
#     for word in words:
#             x=x.replace(word,"*"*len(word))
           
#     with open("donkey.txt" , "w") as f:     
#         f.write(x)
#         print(x)

#program 6
# with open("long.html") as f:
#     x=f.read()
#     if("python" in x):
#         print("Python Present in the text")
#     else:
#         print("Python is not present in the file")    

#program 8

# with open("long.txt")as f:
#     x=f.read()
#     s1=x
#     print(s1)

 
