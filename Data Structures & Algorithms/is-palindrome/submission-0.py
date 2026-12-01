class Solution:
    def isPalindrome(self, s: str) -> bool:
        left = 0
        right = len(s) - 1

        # We have to create a new string that filters out all alphanumeric characters
        # or, we can create cases within the loop that skips over the alphanumeric chars 

        while left <= right:
            if not s[left].isalnum() and not s[right].isalnum():
                left += 1
                right -= 1
                continue
            
            if not s[left].isalnum():
                left += 1
                continue

            if not s[right].isalnum():
                right -= 1
                continue

            if s[left].lower() != s[right].lower():
                return False
            left += 1
            right -= 1

        return True