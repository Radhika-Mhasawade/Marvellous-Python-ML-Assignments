'''
    Program accepts radius of circle and prints area of circle
'''

def Area_Circle(rad,Pi):
    Area = Pi * rad * rad
    return Area

def main():
    result = Area_Circle(rad=15.2,Pi=3.14)
    print("Area of circle : ",result)

if __name__ == "__main__":
    main()