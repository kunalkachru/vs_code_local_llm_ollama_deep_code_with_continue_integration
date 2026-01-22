# Program to return pretty numbers from array A
# Pretty numbers: numbers with at least 2 numbers less than themselves
# Input: A single line with space-separated integers (array A)
# Output: Pretty numbers in the same relative order

class Solution:
    # @param A : list of integers
    # @return a list of integers
    def solve(self, A):
        pretty = []
        for num in A:
            # Count numbers less than current num
            count = sum(1 for x in A if x < num)
            if count >= 2:
                pretty.append(num)
        return pretty

# Example usage:
A = [1, 2, 3, 2, 1]
sol = Solution()
print(sol.solve(A))
