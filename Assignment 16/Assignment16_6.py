'''Program which accepts number from user and check whether number is zero,positive,negative

Input:  10              Output:Positive
Input: -90              Output:Negative
Input:  0               Output:Zero

'''

def ChkNum(No):
    if (No > 0):
        return "Positive"
    elif (No < 0):
        return "Negative"
    else :
        return "Zero"


def main():
    Num = int(input("Enter a number : "))
    print(ChkNum(Num))
    

if __name__ == "__main__":
    main()