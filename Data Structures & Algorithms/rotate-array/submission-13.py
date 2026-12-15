class Solution:
    # 1,2,3,4,5,6,7
    # k = 3
    # 5, 6, 7, 1, 2, 3, 4
    # 7, 6, 5, 4, 3, 2, 1

    def rotate(self, nums: List[int], k: int) -> None:
        n = len(nums)
        k = k % n
        if k == 0:
            return
        
        def reverse(l: int, r: int) -> None:
            while l < r:
                nums[l], nums[r] = nums[r], nums[l]
                l += 1
                r -= 1

        reverse(0, n - 1)
        reverse(0, k - 1)
        reverse(k, n - 1)

        

        