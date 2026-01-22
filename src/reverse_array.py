# Program to return the reversed form of the input array A
# Constraints: 1 <= len(A) <= 10000, 1 <= A[i] <= 10000
# Input: A single line with space-separated integers (array A)
# Output: The reversed array as a list

# Read the input line and split into integers
A = list(map(int, input().split()))

# Reverse the array
reversed_A = A[::-1]

# Print the reversed array in list format
print(reversed_A)
