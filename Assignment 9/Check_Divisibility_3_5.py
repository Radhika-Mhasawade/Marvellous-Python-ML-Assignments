''' 
      Program accepting a number to check whether it is divisible by 3 & 5
'''

def Divisible(num):
     return (num % 3 ==0) and (num % 5==0)
        
def main():
    No1 = int(input("Enter a number : "))
    res = Divisible(No1)
    if res:
        print(No1,"divisible by 3 & 5")
    else:
        print(No1,"is not divisible by 3 & 5")    

if __name__ == "__main__":
    main()
