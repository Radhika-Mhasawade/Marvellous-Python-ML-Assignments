'''
    Program accepts name from user and displays its length

    Input : Marvellous

    Output : 
            Length : 10

'''

def Str_len(String):
    Count = 0
    for i in String:
        Count +=1
    return Count    

def main():
    Name = input("Enter a name : ")
    print("Length : ",Str_len(Name))

if __name__ == "__main__":
    main()