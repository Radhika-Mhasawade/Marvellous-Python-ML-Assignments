'''
    Program accepts character and checks whether consonant or vovel
         
        Input: a
        Output : Vowel
    
    '''    

def Check(string):
    if (string =="A" or string == "a" or string =="E" or string == "e" or string =="I" or string == "i" or string =="O" or string =="o" or string == "U" or string =="u"):
        return "Vowel"
    else:
        return "Consonant"

def main():
    char = input("Enter a character : ")
    res=Check(char)
    print(res)

if __name__== "__main__":
    main()
