class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # [1, 2, 3, 3] must return "true" since 3 is in the input twice
        # [1, 2, 3, 4] must return "false" since there are no duplicates

        seen = set()

        for num in nums:
            if num in seen:
                return True
            seen.add(num)
        return False

