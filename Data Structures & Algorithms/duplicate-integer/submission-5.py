class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen_set = set()

        for num in nums:
            if num not in seen_set:
                seen_set.add(num)
            
            else:
                return True
        
        return False