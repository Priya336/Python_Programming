'''
1-snake
0 for gun
-1 for water
'''
import random
computer= random.choice([-1,0,1])
you_str=input("Enter your Choice : ")
you_dic={"s":1,"w":-1,"g":0}
rev_you_dic={1:"snake",-1:"water",0:"gun"}
you=you_dic[you_str]
print(f"Computer Choice : {rev_you_dic[computer]} \nYour choice : {rev_you_dic[you] }")
if(computer== -1 and you ==0):
    print("computer is the winner")

elif(computer==-1 and you==1) :
    print("You are the winner")   


elif(computer==-1 and you==-1) :
    print("Match is Draw")   
    
elif(computer==0 and you==-1) :
    print("You is the winner")   
    
elif(computer==0 and you==1) :
    print("COMPUTER IS the winner")       
    
elif(computer==0 and you==0) :
    print("Match is Draw")   


elif(computer==1 and you==0) :
    print("You are the winner")   
    
elif(computer==1 and you==1) :
    print("Match is Draw")   
    
elif(computer==1 and you==-1) :
    print("Computer is the winner")  

else:
    print("Something went wrong")     