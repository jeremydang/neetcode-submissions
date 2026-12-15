class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        # [5,5,1,1,1,5,5]
        # {5: 4, 1: 3}
        mp = {}
        n = len(nums)
        for num in nums:
            mp[num] = mp.get(num, 0) + 1
        for (num, freq) in mp.items():
            if freq > n / 2:
                return num