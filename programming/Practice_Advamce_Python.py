try:    
    with open("1.txt") as f:
        print(f.read())
    with open("2.txt") as f:
        print(f.read())
    with open("3.txt") as f:
        print (f.read())
except FileNotFoundError:
    print("File Not Exist")

#practice  3

a=int(input("Enter a NUmber : "))
li=[item*a for item in range(1,11)]
print(li)

#program4
with open("tables/table5",'w') as f:
       for i in range(1,11):
            f.write(f"{a}*{i} : {li[i-1]}")
