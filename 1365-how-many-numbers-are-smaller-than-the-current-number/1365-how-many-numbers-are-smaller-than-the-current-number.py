class Solution:
    def smallerNumbersThanCurrent(self, nums: List[int]) -> List[int]:
        rank = {}
        for i, num in enumerate(sorted(nums)):
            if num not in rank:
                rank[num] = i
        return [rank[num] for num in nums]