# 1. two sum

class Solution(object):            
    def twoSum(self, nums, target):
        seen = {}
        for i, num in enumerate(nums):
            comp = target - num
            if comp in seen:
                return [seen[comp], i]
            seen[num] = i
        return []
sol = Solution()
print(sol.twoSum([2, 7, 11, 15], 9))



# 2. Palindrome

class Solution(object):            
    def isPalindrome(self, x):
        if x < 0:
            return False
        original = x
        reverse = 0
        while x > 0:
            digit = x % 10
            reverse = reverse * 10 + digit
            x //= 10
        return original == reverse
sol = Solution()
print(sol.isPalindrome(121))


# 3. Longest Substring Without Repeating Character

class Solution:                   
    def lengthOfLongestSubstring(self, s: str) -> int:
        char_map = {}
        max_len = 0
        left = 0
        for right, char in enumerate(s):
            if char in char_map and char_map[char] >= left:
                left = char_map[char] + 1
            char_map[char] = right
            max_len = max(max_len, right - left + 1)  
        return max_len
sol = Solution()
print(sol.isPalindrome("abcabcbb"))