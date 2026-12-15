class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        seen = {}
        for num in nums1:
            seen[num] = True

        res = []
        for num in nums2:
            if num in seen:
                res.append(num)
                del seen[num]
        return res