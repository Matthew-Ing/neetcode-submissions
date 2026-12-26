class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashMap = {}

        for i, a in enumerate (nums):
            if a in hashMap:
                return [hashMap[a], i]
            hashMap[target-a] = i
        return [-1]