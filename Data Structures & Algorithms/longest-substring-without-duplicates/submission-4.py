class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        longest = 0
        left = 0
        right = 0
        hSet = set()

        for a in s:
            while a in hSet:
                hSet.remove(s[left])
                left +=1
            hSet.add(a)
            right +=1
            longest = max(right-left, longest)

        return longest