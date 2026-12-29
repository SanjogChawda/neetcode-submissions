class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        mapped = {}
        for i, n in enumerate(nums):
            if target - n in mapped:
                return [mapped[target - n], i]
            mapped[n] = i