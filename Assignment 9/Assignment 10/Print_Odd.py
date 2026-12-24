'''
    Program which accepts one number and prints all odd numbers till that number 

    Input : 10
    Output : 1 3 5 7 9

'''
def PrintOdd(num):
    for i in range(1,num+1,2):
        if i % 2 !=0:
            print(i,end=" ")
    
def main():
    a = int(input("Enter a number : "))
    PrintOdd(a)
    

if __name__ == "__main__":
    main()

