a='I  am good'
b='   hello i am priya  '
c=["i","am","ritu"]
#Functions in a string
print(len(a))
print(a.lower())
print(a+b)
print(f"ye kya{a}or kya {b}")
print("ye kya{} aur kya {}".format(a,b))
print(".".join(c))
x=(a.split(" "))#convert into list
print(x)
b=b.capitalize()
print(b)#First Character is white space 
print(b.title())
print(a.startswith("I"))
print(a.endswith("d"))
y=a.replace("am","was")
print(y)
print(a.count('o'))
z=b.strip()
print(z)
x=input()
print(f"{x} Good Afternoon")
name ="priya"
date="04/3/2004"
letter="Dear name ,\nYou are selected!\n date "
letter=letter.replace("name","priya")
letter=letter.replace("age","22")
print(letter)
a="i  am Priya goswami"
p=a.find("  ")
if p==True: 
    print("Double Space is Detected ")

a=a.replace("  "," ")
print(a)

