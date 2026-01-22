# Program to count pairs in array A whose sum equals B
# Constraints: 1 <= len(A) <= 10000, 1 <= A[i] <= 10000, 1 <= B <= 10000
# Input: First argument is integer array A, second argument is integer B
# Output: Integer representing count of required pairs

class Solution:
    # @param A : list of integers
    # @param B : integer
    # @return an integer
    def solve(self, A, B):
        count = 0
        n = len(A)
        # Check all unique pairs (i < j)
        for i in range(n):
            for j in range(i+1, n):
                if A[i] + A[j] == B:
                    count += 1
        return count

# Example usage:
A = [1, 2, 3, 2, 1]
B = 5
sol = Solution()
print(sol.solve(A, B))
