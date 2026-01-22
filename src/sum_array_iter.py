# Program to print the sum of elements of the input array A of size N by iterating over the array
# Constraints: 1 <= N <= 1000, 1 <= A[i] <= 1000
# Input: The first integer N, followed by N integers (elements of A)
# Output: A single integer containing the sum of elements from the input array

# Read the input line and split into integers
input_values = list(map(int, input().split()))

# The first value is N (number of elements)
N = input_values[0]
# The next N values are the array elements
A = input_values[1:N+1]

# Initialize sum to zero
result = 0

# Iterate over the array and add each element to result
for num in A:
    result += num

# Print the result
print(result)
