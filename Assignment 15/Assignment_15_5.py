'''   Lambda function using reduce() 
            which accepts list of numbers and returns maximum element  '''

def Max_element(a,b): 
    if(a>b):
        return a
    elif (b>a):
        return b
    else :
        return "Both numbers are equal"

def reduceX(Task,Elements):
    Ret = 0

    for no in Elements:
        Ret = Task(Ret,no)
    return Ret    


def main():
    Numbers_list = [11,101,9,67,567,435,7,90.7,54.6,109.76]

    print("Input Data : ",Numbers_list)

    RData = reduceX(Max_element,Numbers_list)
    print("Maximum Element : ",RData)



if __name__ == "__main__":
    main()