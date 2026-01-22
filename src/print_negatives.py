# Program to print all negative numbers from input array A of size N
# Constraints: 1 <= N <= 1000, -1000 <= A[i] <= 1000
# Input: A single line with N followed by N integers
# Output: Negative numbers in the same order, space-separated, ending with a space

# Read the input line and split into integers
input_values = list(map(int, input().split()))

# The first value is N (number of elements)
N = input_values[0]
# The next N values are the array elements
A = input_values[1:N+1]

# Filter and print negative numbers in the same order
for num in A:
    if num < 0:
        print(num, end=' ')
# Print a newline at the end (optional, for clean output)
print()

#echo "5 1 -2 3 -4 0" | python /Users/kunalkachru/python/testproject/venv/src/print_negatives.py