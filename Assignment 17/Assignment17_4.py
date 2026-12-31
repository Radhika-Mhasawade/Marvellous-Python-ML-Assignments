'''
    Accept number from user and return addition of its factors

    Input : 12    
    Output : 16

'''
def Factors(Num):
    Total = 0
    for i in range(1,Num):
        if Num % i == 0:
            Total += i
    return Total

def main():
    Number = int(input("Enter a number : "))
    print("Addition of factors : ",Factors(Number))

if __name__ == "__main__" :
    main()