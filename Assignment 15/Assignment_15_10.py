'''   Lambda function using filter() 
            which accepts list of numbers and returns count of even numbers  '''
Count_Even = lambda Num : Num % 2 ==0

def reduceX(Task,Elements):
    Result = []

    for no in Elements:
        Ret = Task(no)
        if (Ret == True):
            Result.append(no)
    return len(Result)


def main():
    Number_list = [101,102,103,104,105,106,107,108,109,110,111,112,113,114,115] 

    print("Input Data : ",Number_list)

    RData = reduceX(Count_Even,Number_list)
    print("Count of even numbers : ",RData)

if __name__ == "__main__":
    main()