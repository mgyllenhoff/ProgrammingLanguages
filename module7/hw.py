def tailFactorial(n, acc=1):
    if n == 0:
        return acc
    return tailFactorial(n - 1, n * acc)

# Example call
print(tailFactorial(5))  # Output: 120