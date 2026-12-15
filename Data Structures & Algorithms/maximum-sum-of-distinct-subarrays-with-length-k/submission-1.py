class Solution:
    def maximumSubarraySum(self, nums: List[int], k: int) -> int:
        # 2,3,2,5
        # k = 3
        count = defaultdict(int)
        currentSum = 0
        left = 0
        maxSum = 0
        for right in range(len(nums)):
            currentSum += nums[right]
            count[nums[right]] += 1
                
            if right - left + 1 == k: 
                if len(count) == k:
                    maxSum = max(maxSum, currentSum)
 
                count[nums[left]] -= 1
                if count[nums[left]] == 0:
                    del count[nums[left]]
                currentSum -= nums[left]
                left += 1
                
        return maxSum

        
