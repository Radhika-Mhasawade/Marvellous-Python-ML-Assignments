'''
   Program which accepts a number and returns square of that number
'''
def Square(a):
    return a * a

def main():
    a=int(input("Enter a number : "))
    result = Square(a)
    print("Square of",a,"is",result)

if __name__ == "__main__":
    main()    