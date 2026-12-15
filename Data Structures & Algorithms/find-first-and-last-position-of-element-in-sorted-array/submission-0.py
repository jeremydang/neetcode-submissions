class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        def find(go_left):
            left, right = 0, len(nums) - 1
            found = -1
            while left <= right:
                mid = (left + right) // 2
                if nums[mid] < target:
                    left = mid + 1
                elif nums[mid] > target:
                    right = mid - 1
                else:
                    found = mid
                    if go_left:
                        right = mid - 1
                    else:
                        left = mid + 1
            return found

        return [find(True), find(False)]