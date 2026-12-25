'''
    Program accepts one number and prints remaining numbers starting from 1
    
    Input : 5
    Output : 1 2 3 4 5 
    
    '''
def Numbers(a):
    for i in range(1,a+1):
        print(i,end=" ")

def main():
    num = int(input("Enter a number: "))
    Numbers(num)
if __name__ == "__main__":
    main()