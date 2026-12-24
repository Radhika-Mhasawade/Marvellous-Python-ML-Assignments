'''
    Program which accepts one number and prints all even numbers till that number 

    Input : 10
    Output : 2 4 6 8 10

'''
def PrintEven(num):
    for i in range(1,num+1):
        if i % 2 == 0:
            print(i,end=" ")

def main():
    a = int(input("Enter a number : "))

    PrintEven(a)
    

if __name__ == "__main__":
    main()
    
