def add(Num1,Num2):
    return Num1+Num2

def sub(Num1,Num2):
    return Num1-Num2

def mul(Num1,Num2):
    return Num1*Num2

def Div(Num1,Num2):
    return Num1/Num2

def Mod(Num1,Num2):
    return Num1%Num2

print("Select Operation:\n"
      "\n1.Addition"
      "\n2.Subtract"
      "\n3.Multiply"
      "\n4.Division"
      "\n5.Modulus")


select=int(input("Enter Operation:"))

Num1=int(input("Enter Num1:"))
Num2=int(input("Enter Num2:"))  

if select==1:
    print("Addition:",add(Num1,Num2))

elif select==2:
    print("Subtraction:",sub(Num1,Num2))

elif select==3:
    print("Multiplication:",mul(Num1,Num2))

elif select==4:
    print("Division:",Div(Num1,Num2))

elif select==5:
    print("Modulus:",Mod(Num1,Num2))
