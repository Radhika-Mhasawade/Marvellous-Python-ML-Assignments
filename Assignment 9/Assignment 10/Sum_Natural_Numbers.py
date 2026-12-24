'''
    Program to print sum of first N natural numbers
'''
def AddN(a):
    ans=0
    for i in range(1,a+1,1):
        ans = ans + i
    return ans

def main():
    num = int(input("Enter a number : "))
    Total = AddN(num)
    print("Addition of first",num,"numbers is",Total)

if __name__ == "__main__":
    main()
