import Arithematic

def main():
    No1 = int(input("Enter first number: "))
    No2 = int(input("Enter second number: "))

    Add = Arithematic.Addition(No1,No2)
    Sub = Arithematic.Substraction(No1,No2)
    Mult = Arithematic.Multiplication(No1,No2)
    Div = Arithematic.Division(No1,No2)

    print("Addition : ",Add)
    print("Substraction : ",Sub)
    print("Multiplication : ",Mult)
    print("Division : ",Div)


if __name__ == "__main__":
    main()
