'''Write a lambda function using map() 
             which accepts list of numbers and 
                    returns a list of squares of each number'''

Square = lambda No : No **2  

def mapX(Task,Elements):
    Result = []

    for no in Elements:
       Ret = Task(no)
       Result.append(Ret)
    return Result  

def main():
    Num = [11,12,13,14,15]

    MData = list(mapX(Square,Num))
    print("List of Squares: ",MData)

if __name__ == "__main__":
    main()    
