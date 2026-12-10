class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        # We have two pointers, one on s, and one on t.

        # S' pointer traverses to verify if the valid subsequence exits. It traverses for everytime
        # a valid char is found on t's pointer and that it doesn't disrupt its position.

        # T's pointer traverses to find a char that matches the char that S' pointer currently points on.

        # This approach takes O(n) time complexity and O(1) space complexity.

        if s == "":
            return True

        word = []
        sIndex, tIndex = 0, 0

        for i in range(len(t)):
            if s[sIndex] == t[tIndex]:
                word.append(t[tIndex])
                sIndex += 1 # move the s pointer by 1, since a matching char was found

            tIndex += 1

            if len(word) == len(s):
                return True

        return False