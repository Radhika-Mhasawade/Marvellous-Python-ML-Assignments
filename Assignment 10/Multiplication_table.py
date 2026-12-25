'''
    Program to print multiplication table of a number
'''

def table(a):
    for i in range(1,11,1):
            print(a * i,end=" ")            
 
def main():
    No1 = int(input("Enter a number : "))

    table(No1)
    
if __name__ =="__main__":
    main() 
