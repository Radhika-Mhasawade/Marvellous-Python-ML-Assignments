'''
   Program which accepts a number and returns cube of that number
'''
def Cube(a):
    return a * a * a

def main():
    a=int(input("Enter a number : "))
    result = Cube(a)
    print("Cube of",a,"is",result)

if __name__ == "__main__":
    main()    
