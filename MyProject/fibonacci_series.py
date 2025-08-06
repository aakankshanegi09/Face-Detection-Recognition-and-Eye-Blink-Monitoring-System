def fibonacci_series(n):
    a, b = 0, 1
    l = []
    for i in range(n):
        l.append(a)
        a, b = b, a + b
    return l

num_terms = int(input("Enter the number of terms in the Fibonacci series: "))
fibonacci = fibonacci_series(num_terms)
print("Fibonacci series:", fibonacci)
