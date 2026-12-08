class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # [1, 2, 3, 3] must return "true" since 3 is in the input twice
        # [1, 2, 3, 4] must return "false" since there are no duplicates
    
        # Set allows us to see which elements are duplicates
        seen = set()

        for num in nums:
            # Condition to see if num is in set
            if num in seen:
                return True
            # add num
            seen.add(num)
        # return false
        return False