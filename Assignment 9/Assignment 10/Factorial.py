'''
    Program to print factorial of number
'''

def factorial(a):
    ans = 1
    for i in range(1,a+1,1):
        ans = ans * i
        
    return ans 
    
def main():
    num = int(input("Enter a number: "))
    if num < 0:
        print("Factorial for negative number is not possible")
    else:
        fact = factorial(num)
        print("Factorial of",num,"is",fact)

if __name__ == "__main__":
    main()