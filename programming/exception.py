def fun()  :  
    try:
        a=int(input())
        b=int(input())
        
        if b==0:
            raise Exception("1 Number Cannot be divisible by 0")
        else:
            c=a/b
        return c
    except ZeroDivisionError:
        print("2 A Numvber cannot be divisible by 0")
    except ValueError:
        print("Conversion Eror")
    except Exception as e:
        print(e)
    else:
        print("The program is run Successfully")# in this case else will no execute as the funtion retuen from try block
    finally:
        print("The finally is the Baap")

print(fun())
