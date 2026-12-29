'''Lambda function accepting two numbers and returning largest number'''

def max_two( a,b) :
    if a > b:
        return a
    else:
        return b

print(max_two(9,3))