class Solution:
    def reverseString(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        left, right = 0, len(s) - 1
        while left < right:
            curr_l = s[left]
            curr_r = s[right]
            s[left] = curr_r
            s[right] = curr_l
            left += 1
            right -= 1
        return s