'''   Lambda function using reduce() 
            which accepts list of numbers and returns the minimum element  '''

Min_Element = lambda a,b : a if a < b else b

def reduceX(Task,Elements):
    Ret = Elements[0]
    for no in Elements:
        Ret = Task(Ret,no)
    return Ret    

def main():
    Numbers = [34,52,21,93,20,15,6,77]
    print("Input Data : ",Numbers)
    
    RData = reduceX(Min_Element,Numbers)
    print("Minimum element : ",RData)

if __name__ == "__main__":
    main()