import sys
Num = int(input("Enter a number : "))
          
print("Data Type of entered value is : ",type(Num))

print("Memory address of entered value is : ",id(Num))

print("Size in bytes : ",sys.getsizeof(Num))
