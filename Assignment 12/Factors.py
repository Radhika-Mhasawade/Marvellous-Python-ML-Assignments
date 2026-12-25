'''
    Program accepts number and prints its fators

        Input : 12
        Output :1 2 3 4 6 12

'''    
def factors(num):
    for i in range(1,num+1):
        if num % i ==0:
            print(i,end=" ")

def main():
    No = int(input("Enter a number: "))
    factors(No)

if __name__ =="__main__":
    main()