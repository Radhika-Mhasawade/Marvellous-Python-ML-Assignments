'''
    Accept number from user and return number of digits in that number

    Input : 7657965     
    Output : 7

'''
def Count_digits(Num):
    Count = 0
    for i in Num:
        if i.isdigit():
            Count += 1

    return Count

def main():
    No = input("Enter a number : ")
    print("Number of digits in given number : ",Count_digits(No))


if __name__ == "__main__":
    main()