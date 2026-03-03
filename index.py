def factorial(n):
    mul= 1
    for i in range(1,n+1):
        mul = mul*i
        print("{i}*".format(i))
    return mul

b = 5
a = factorial(b)
print(a)