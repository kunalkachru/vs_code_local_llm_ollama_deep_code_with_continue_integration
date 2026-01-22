# Program to find the longest palindromic substring in a given string A
# Constraints: 1 <= N <= 6000
# Input: A string A
# Output: The longest palindromic substring of A


class Solution:
    # @param A : string
    # @return a string
    def longestPalindromeCenter(self, A):
        n = len(A)
        if n == 0:
            return ""
        start = 0
        max_len = 1

        def expand_around_center(left, right):
            while left >= 0 and right < n and A[left] == A[right]:
                left -= 1
                right += 1
            # Return the length and the new start index
            return right - left - 1, left + 1

        for center in range(n):
            # Odd length palindrome
            len1, s1 = expand_around_center(center, center)
            if len1 > max_len:
                max_len = len1
                start = s1
            # Even length palindrome
            len2, s2 = expand_around_center(center, center + 1)
            if len2 > max_len:
                max_len = len2
                start = s2
        return A[start:start + max_len]

# Example usage:
A = "aaaabaaa"
sol = Solution()
print(sol.longestPalindrome(A))
