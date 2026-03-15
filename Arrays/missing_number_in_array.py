# Missing Number in Array
# Problem:
# Given an array containing n-1 numbers from 1 to n, 
# find the missing number.
# Approach:
# 1. Find the sum of all elements in the array.
# 2. Calculate the expected sum of numbers from 1 to n using the formula n*(n+1)/2.
# 3. The difference between expected sum and actual sum gives the missing number.

# Time Complexity: O(n)
# Space Complexity: O(1)

class Solution:
    def missingNum(self, arr):
        s = sum(arr)
        n = len(arr) + 1
        sn = n * (n + 1) // 2
        return sn - s
