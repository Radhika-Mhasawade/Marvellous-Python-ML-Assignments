'''
    Program accepts two numbers and prints Addition , Substraction , Multiplication and Division

'''    

def Addition(Num1,Num2):
    Add = Num1 + Num2
    return Add

def Substraction(Num1,Num2):
    Sub = Num1 - Num2 
    return Sub

def Multiplication(Num1,Num2):
    Mult = Num1 * Num2
    return Mult

def Division(Num1,Num2):
    Div = Num1 / Num2
    return Div

def main():
    No1 = int(input("Enter first number: "))
    No2 = int(input("Enter second number: "))

    Add = Addition(No1,No2)
    print("Addition is ",Add)

    Sub = Substraction(No1,No2)
    print("Substraction is : ",Sub)

    Mult = Multiplication(No1,No2)
    print("Multiplication is : ",Mult)

    Div = Division(No1,No2)
    print("Division is : ",Div)

if __name__ == "__main__":
    main()    