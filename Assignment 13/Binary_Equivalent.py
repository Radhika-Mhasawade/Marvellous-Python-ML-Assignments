'''
    Program accepts number and prints binary equivalent

'''

def Binary(No):
    return bin(No)

def main():
    Num = int(input("Enter a number: "))
    res = Binary(Num)
    print("Binary Equivalent of",Num,"number : ",res)

if __name__ == "__main__":
    main()    