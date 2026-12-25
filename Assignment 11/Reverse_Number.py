'''
    Program accepts number and returns reverse of that number
'''
def Reverse(Num):
    res=Num[::-1]
    return res

def main():
    Number = input("Enter a number : ")
    Result = Reverse(Number)
    print("Reverse number : ",Result)

if __name__ == "__main__":
    main()    