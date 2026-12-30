'''
    Program accept number from user and print that number of * on screen
    
    Input : 5
    Output : * * * * *

    '''

def Display(No):
    print(" ".join("*" * No))

def main():
    Num = int(input("Enter a number: "))
    Display(Num)
    

if __name__ == "__main__":
    main()    