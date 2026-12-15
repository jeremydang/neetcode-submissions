class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        # [5,5,1,1,1,5,5]
        count = 0
        res = 0
        for num in nums:
            if count == 0:
                res = num
            if num == res:
                count += 1
            else:
                count -= 1
        return res


        