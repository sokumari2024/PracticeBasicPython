def cal(a,b,*args):
    sum = a + b
    for i in args:
        sum += i
    
    mul= a * b
    if args:
        for i in args:
            mul *= i
    return sum, mul

calulation = cal(1, 2)
calulation = cal(1, 2, 3, 4, 5)
print(f"Sum of all elements: {calulation[0]}")
print(f"Product of all elements: {calulation[1]}") 

