def Fibonacci(n):
    a,b = 0,1
    Sequence = []
    for _ in range(n):
        Sequence.append(a)
        a, b = b, a + b
    return Sequence

Amount = int(input("How many lines of Fibonacci do you want? "))
print((Fibonacci(Amount)))