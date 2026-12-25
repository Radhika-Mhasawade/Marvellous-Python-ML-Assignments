'''
    Program accepts one number and prints remaining numbers starting from 1
    
    Input : 5
    Output : 5 4 3 2 1
    
    '''

def Numbers(a):
    for i in range(a,0,-1):
        print(i,end=" ")

def main():
    num = int(input("Enter a number: "))
    Numbers(num)
if __name__ == "__main__":
    main()