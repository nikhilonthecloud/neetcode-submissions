class Solution:
    def isPalindrome(self, s: str) -> bool:
        alphanum = "".join(char for char in s if char.isalnum()).lower()
        left, right = 0, len(alphanum) - 1

        while left < right:
            if alphanum[left] != alphanum[right]:
                return False
            else:
                left += 1
                right -= 1
        return True