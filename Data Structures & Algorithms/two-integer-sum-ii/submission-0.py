class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left = 0
        right = len(numbers) - 1

        while left < right:        
            x = numbers[left] + numbers[right]
            if x == target:
                return [left + 1, right + 1] #we add plus 1 to both indicies; the array is 1-indexed
            elif x > target:
                right -= 1 # make the right pointer smaller, since sum is BIGGER than target.
            else:
                left += 1 # make the left pointer bigger, since sum is SMALLER than target
            
        return [] # returns an empty array if left and right pointers reach each other.

# Runtime
# Time complexity: O(n)
# Space complexity: O(1)