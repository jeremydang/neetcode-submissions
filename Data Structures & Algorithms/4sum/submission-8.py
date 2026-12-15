class Solution:
    # [-3, 0, 1, 2, 3, 3], 3
    # [[-3, 0, 3, 3], [-3, 1, 2, 3]]
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        n = len(nums)           
        res = []
        for i in range(n - 3):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            for j in range(i + 1, n):
                if j > i + 1 and nums[j] == nums[j - 1]:
                    continue
                left = j + 1
                right = n - 1
                while left < right:
                    currentSum = nums[i] + nums[j] + nums[left] + nums[right]
                    if currentSum < target:
                        left += 1
                    elif currentSum > target:
                        right -= 1
                    else:
                        res.append([nums[i], nums[j], nums[left], nums[right]])
                        left += 1
                        right -= 1
                        while left < right and nums[left] == nums[left - 1]:
                            left += 1
        return res