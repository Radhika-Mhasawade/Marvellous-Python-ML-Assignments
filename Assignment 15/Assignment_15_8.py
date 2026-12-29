'''   Lambda function using filter() 
            which accepts list of numbers and returns list of numbers divisible by both 3 & 5 '''

Check_Divisible = lambda Num : ((Num % 3 == 0) and (Num % 5 ==0))

def filterx(Task,Elements):
    Result = []

    for no in Elements:
        Ret = Task(no)
        if Ret == True:
            Result.append(no)
    return Result    

def main():
   Data =[11,56,50,15,30,33,12]

   FData = list(filterx(Check_Divisible,Data))
   print("Numbers divisible by 3 and 5 : ",FData)

if __name__ == "__main__":
    main()