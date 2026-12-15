class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # 1,2,2,3,3,3,4,4
        # {1: 1, 2: 2, 3: 3, 4: 2}
        # [[], [1], [2, 4], [3]]
        count = defaultdict(int)
        freq = [[] for i in range(len(nums) + 1)]
        for num in nums:
            count[num] += 1
        for num, cnt in count.items():
            freq[cnt].append(num)
      
        res = []
        for bucket in reversed(freq):
            for num in bucket:
                res.append(num)
                if len(res) == k:
                    return res
            
        return res
