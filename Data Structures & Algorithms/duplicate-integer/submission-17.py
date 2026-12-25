class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # use a set to find duplicates

        hashSet = set()

        for a in nums:
            if a in hashSet:
                return True
            else:
                hashSet.add(a)
                continue
        return False