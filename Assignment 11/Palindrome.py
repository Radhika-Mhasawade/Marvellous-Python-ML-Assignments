def Palindrome(Num):
    if Num == Num[::-1]:
        print("Palindrome")
    else:
        print("Not Palindrome")    

def main():
    No = input("Enter a number")
    Palindrome(No)

if __name__ == "__main__":
    main()