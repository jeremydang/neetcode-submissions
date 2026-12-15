class Solution:
    # 1,2,3,4,5,6,7
    # k = 3
    def rotate(self, nums: List[int], k: int) -> None:
        for i in range(0, k):
            nums.insert(0, nums.pop())

        