'''
    Program accepts number from user and returns its factorial

    Input : 5     Output : 120

'''

def factorial(Num):
    Ans = 1
    for i in range(Num,0,-1):
        Ans = Ans * i 
    return Ans   

def main():
    Num = int(input("Enter a number: "))
    fact = factorial(Num)
    print("Factorial : ",fact)

if __name__ == "__main__":
    main()