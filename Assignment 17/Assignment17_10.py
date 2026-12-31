'''
    Accept number from user and return addition of digits in that number

'''

def Digi_Add(Num):
    Ans = 0
    for no in Num:
        Ans = Ans + int(no)
    return Ans

def main():
    Num = input("Enter a number: ")
    print(Digi_Add(Num))

if __name__ == "__main__":
    main()