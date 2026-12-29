'''   Lambda function using filter() 
            which accepts list of strings and returns list of strings havig length grater than 5  '''
Str_length = lambda String : len(String)>5

def filterx(Task,Elements):
    Result = []
    for str1 in Elements:
        Ret = Task(str1)
        if(Ret == True):
            Result.append(str1)
    return Result    
def main():
    Strings =["Hello","Volunteer","Garden","Polish"]

    FData=list(filterx(Str_length,Strings))
    print("List of Strings : ",FData)

if __name__ == "__main__":
    main()