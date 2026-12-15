class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        # 1,2,3,1
        # {1: [0, 3], 2: [1], 3:[2]}
        mp = {}

        for i in range(len(nums)):
            if nums[i] in mp and i - mp[nums[i]] <= k:
                return True
            mp[nums[i]] = i

        return False