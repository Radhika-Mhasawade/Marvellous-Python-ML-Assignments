'''Lambda function accepting two numbers and returning smallest number'''

def min_two(a,b) : 
    if (a<b):
        return a
    else :
        return b

print(min_two(0,3))
print(min_two(17,9))
print(min_two(6,4))