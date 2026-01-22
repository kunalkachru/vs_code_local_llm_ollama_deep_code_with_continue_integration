# Program to print the sum of elements of the input array A of size N
# Constraints: 1 <= N <= 1000, 1 <= A[i] <= 1000
# Input: The first integer N, followed by N integers (elements of A)
# Output: A single integer containing the sum of elements from the input array

# Read the input line and split into integers
input_values = list(map(int, input().split()))

# The first value is N (number of elements)
N = input_values[0]
# The next N values are the array elements
A = input_values[1:N+1]

# Calculate the sum of the array elements
result = sum(A)

# Print the result
print(result)
