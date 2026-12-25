'''
    Program accepting number and prints sum of digit  
'''
def Sum_Digit(num):
    ans=0
    for i in num:
        b = int(i)
        ans = ans + b
    return ans

def main():
    a= input("Enter a number : ")

    Total = Sum_Digit(a)
    print("Sum of digits is: ",Total)

if __name__ == "__main__":
    main()