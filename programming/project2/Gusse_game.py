from random import randint

generated_number=randint(1,100)
gusse=0
ans=False
while ans==False :
    a= int(input("Gusse a number : "))
    if(a==generated_number):
        gusse+=1
        ans==True
        break
    else:
        if (a>generated_number) :
            gusse+=1
            print("Lower NUmber Please")
        else:
            gusse+=1
            print("Higher number Please")

print(f"Hurry!!!! You Gusse it right in {gusse} gusses")