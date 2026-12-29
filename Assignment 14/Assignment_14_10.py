'''Lambda function accepting three numbers and returning largest number'''


def max_three(a,b,c):
    if a>=b and a>=c:
        return a
    else:
        if b>=c:
            return b
        else:
            return c

print(max_three(1,2,3))       