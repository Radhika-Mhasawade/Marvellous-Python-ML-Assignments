'''   Lambda function using reduce() 
            which accepts list of numbers and returns addition of all elements  '''

Add = lambda Num1,Num2 : Num1 + Num2

def reduceX(Task,Elements):
    Ret = 0
    for no in Elements:
        Ret = Task(Ret,no)
    return Ret   

def main():
    Numbers = [21,22,23,24,25,26,27]
    print("Input Data : ",Numbers)

    RData = reduceX(Add,Numbers)
    print("Addition of all elements : ",RData)

if __name__ == "__main__":
    main()