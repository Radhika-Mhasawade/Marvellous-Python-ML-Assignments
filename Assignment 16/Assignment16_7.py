'''
    Program which accept number from user returns True if number is divisible by 5 otherwise returns False

    Input : 9        Output : False
    Input :15        Output : True

'''

def ChkDiv(Num):
    if (Num % 5 == 0):
        return True
    else:
        return False
def main():
    No = int(input("Enter a number : "))
    print(ChkDiv(No))

if __name__ == "__main__":
    main()