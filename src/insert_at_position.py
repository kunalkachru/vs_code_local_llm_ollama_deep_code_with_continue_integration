# Program to insert an element Y at position X (1-based) in array A of size N
# Constraints: 1 <= N <= 100, 1 <= A[i] <= 1000, 1 <= X <= N, 1 <= Y <= 1000
# Input:
#   First line: N (number of elements)
#   Second line: N space separated integers (array A)
#   Third line: X (position to insert, 1-based)
#   Fourth line: Y (value to insert)
# Output: N+1 space separated integers after insertion

# Read N
N = int(input())
# Read array A
A = list(map(int, input().split()))
# Read position X (1-based)
X = int(input())
# Read value Y
Y = int(input())

# Insert Y at position X (convert to 0-based index)
A.insert(X - 1, Y)

# Print the updated array with a space at the end
print(' '.join(map(str, A)) + ' ')
