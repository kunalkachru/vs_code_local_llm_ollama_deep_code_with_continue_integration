# Program to print Fibonacci series using recursion
# Input: N (number of terms in the Fibonacci series)
# Output: First N numbers in the Fibonacci series

def fibonacci(n):
    """
    Recursive function to calculate the nth Fibonacci number
    @param n : position in Fibonacci series (0-indexed)
    @return : nth Fibonacci number
    """
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)

# Read the number of terms to print
N = int(input("Enter the number of terms: "))

# Print Fibonacci series using recursion
print(f"Fibonacci series up to {N} terms:")
for i in range(N):
    print(fibonacci(i), end=' ')
print()
