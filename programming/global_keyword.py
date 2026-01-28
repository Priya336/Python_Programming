a=4

def fun():
    global a 
    a=6
    print(a)
 
fun()
print(a)