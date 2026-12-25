'''
    Program accepts radius of circle and prints area of circle
'''
def Area_Circle(rad,Pi):
    Area = Pi * rad *rad
    return Area

def main():
    radius = float(input("Enter the radius: "))
    Pi = float(input("Enter value of PI: "))
    result = Area_Circle(radius,Pi)
    print("Area of circle : ",result)

if __name__ == "__main__":
    main()