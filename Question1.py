def Question1(a,b):
    product = a*b
    if product > 1000:
        return a+b
    else:
        return product

result=Question1(3,2)
print("Result:", result)