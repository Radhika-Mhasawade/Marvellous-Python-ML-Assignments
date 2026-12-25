'''
    Program accepts length and breadth of rectangle and prints area
'''

def Rectangle_Area(len,wid):
    area = len * wid
    return area

def main():
    Length = float(input("Enter length : "))
    Width =float(input("Enter Width : "))

    Result = Rectangle_Area(Length,Width)
    print("Area of rectangle : ",Result)

if __name__ == "__main__":
    main()    