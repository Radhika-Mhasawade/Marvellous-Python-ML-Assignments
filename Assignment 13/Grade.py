'''
    Program accepts marks and displays grade

    
    >= 75 ->Distinction
    >= 60 ->First class
    >= 50 ->Second Class
    <50   ->Fail
    '''

def Mark_Grade(Marks):
    if (Marks >= 75):
        return "Distinction"
    elif (Marks >= 60) and (Marks < 75):
        return "First Class"
    elif (Marks >= 50) and (Marks < 60):
        return "Second Class"
    else:
        return "Fail"

def main():
    marks=int(input("Enter your marks : "))
    result=Mark_Grade(marks)
    print(result)

if __name__ == "__main__":
    main()
