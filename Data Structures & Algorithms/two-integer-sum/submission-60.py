class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # nums = [3,4,5,6], target = 7
        # return 0 and 1 since 3 + 4 = 7
        result = {}
        for i, num in enumerate(nums):
            complement = target - num
            if complement in result:
                return [result[complement], i]
            result[num] = i