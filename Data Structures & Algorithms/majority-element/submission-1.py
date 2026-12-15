class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        # [5,5,1,1,1,5,5]
        # {5: 4, 1: 3}
        count = defaultdict(int)
        res = 0
        maxCount = 0
        for num in nums:
            count[num] += 1
            if maxCount < count[num]:
                maxCount = count[num]
                res = num

        return res

        