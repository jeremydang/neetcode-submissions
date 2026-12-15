class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # 2, 1, 0
        # 1, 2, 0
        # 0, 2, 1
        # 0, 1, 2

        i = 0
        while i < len(nums):
            j = i + 1
            while j < len(nums):
                if nums[j] < nums[i]:
                    nums[i], nums[j] = nums[j], nums[i]
                j += 1
            i += 1
        