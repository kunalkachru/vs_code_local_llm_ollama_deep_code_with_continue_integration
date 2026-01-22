# Program to print the maximum and minimum elements of the input array A of size N
# Constraints: 1 <= N <= 1000, 1 <= A[i] <= 1000
# Input: First integer N, followed by N integers (elements of A)
# Output: Two space-separated integers: max and min of the array (no space after min)

# Read the input line and split into integers
input_values = list(map(int, input().split()))

# The first value is N (number of elements)
N = input_values[0]
# The next N values are the array elements
A = input_values[1:N+1]

# Find the maximum and minimum values in the array
max_val = max(A)
min_val = min(A)

# Print the result in the required format
print(f"{max_val} {min_val}")
