'''
   Program having ChkGrater() accepting two numbers and prints grater number
'''
def ChkGrater(Num1,Num2):
    if Num1 > Num2:
        return Num1
    elif Num2 > Num1:
        return Num2
    else :
        return "Both numbers are equal"
    
def main():
    Val1 = int(input("Enter First number : "))
    Val2 = int(input("Enter second number : "))

    Ans = ChkGrater(Val1,Val2)
    if Val1 == Val2:
        print("Both numbers are equal")
    else:    
        print(Ans,"is grater ")

if __name__ == "__main__":
    main()
