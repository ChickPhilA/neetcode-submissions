# The guess API is already defined for you.
# @param num, your guess
# @return -1 if num is higher than the picked number
#          1 if num is lower than the picked number
#          otherwise return 0
# def guess(num: int) -> int:

class Solution:
    def guessNumber(self, n: int) -> int:
        left, right = 1, n
        mid = (left + right) // 2

        while left < right:
            if guess(mid) == 0:
                return mid
            # closing in on the left boundary
            elif guess(mid) == -1:
                right = mid - 1
                mid = (right + left) // 2
            else: # closing in on the right boundary
                left = mid + 1
                mid = (left + right + 1) // 2

        return mid