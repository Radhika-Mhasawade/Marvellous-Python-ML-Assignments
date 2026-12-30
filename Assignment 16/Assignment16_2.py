'''
    Program contain funcion ChkNum() which accepts one number as parameter and 
                display Even number if number is even otherwise display Odd Number on console

                Input : 2           Output : Even Number
                Input : 11          Output : Odd Number

'''

def ChkNum(Num):
    if (Num % 2 == 0):
        return "Even Number"
    else :
        return "Odd Number"

def main():
    Number = int(input("Enter a number : "))    
    print(ChkNum(Number))

if __name__ == "__main__":
    main()    