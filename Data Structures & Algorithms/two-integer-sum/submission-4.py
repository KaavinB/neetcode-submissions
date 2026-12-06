class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen_set = {}

        for i in range(len(nums)):
            if nums[i] not in seen_set:
                seen_set[target - nums[i]] = i
            
            else:
                return [seen_set[nums[i]], i]
