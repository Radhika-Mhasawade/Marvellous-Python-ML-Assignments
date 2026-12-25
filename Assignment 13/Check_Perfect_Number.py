'''
    Program accepts one number and checks whether it is perfect or not

    Input : 6
    Output : Perfect Number

    '''    

def Chk_Perfect(Num):
    ans=0
    for i in range(1,Num):
        if Num % i == 0:
            ans = ans + i  
           
    return ans == Num

def main():
    No = int(input("Enter a number : "))
    if Chk_Perfect(No):
        print(No,"Perfect number")
    else:
        print(No,"Not perfect number")    

if __name__ == "__main__":
    main()