'''
    Accept number from user and check whether number is prime or not

    Input : 5    
    Output : It is not prime number

'''
def Chk_Prime(Num):
    if Num <= 1 :
        print("It is not prime number")
        return
    
    for i in range(2,Num):
        if Num % i == 0:
            print("It is not prime number")
            return
    else:
        print("It is prime number")
               

def main():
    Num = int(input("Enter a number: "))
    Chk_Prime(Num)

if __name__ == "__main__":
    main()