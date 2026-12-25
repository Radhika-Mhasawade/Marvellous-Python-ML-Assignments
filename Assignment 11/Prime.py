def prime(a):
    if a < 2:
       return False
    else:
        for i in range(2,int(a ** 0.5)+1):
            if a % i==0:
                return False
                
        return True       

def main():
    num = int(input("Enter a number : "))
    if prime(num):
        print(num,"is a prime number")
    else:
        print(num,"is not a prime number")    
    

if __name__ == "__main__":
    main()    