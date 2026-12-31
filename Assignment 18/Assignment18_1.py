'''Program accept N numbers from user and store it into List.Return addition of all elements from that list

    Input:
        Number of elements : 6
        Input Elements : 13 5 45 7 4 56 
        
    Output : 
        Addition of all numbers : 130    
        
'''
def List_Add(Num):
        Result = 0
        Num_list = []
        for i in range(Num):
            no = int(input())
            Num_list.append(no)
            Result = Result + no
        return Result

def main():
    Num_Count = int(input("Number of elements : "))
    print("Enter the elements : ")
    print("Addition of all numbers : ",List_Add(Num_Count),end=" ")

if __name__ == "__main__":
    main()
