class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # 1,2,2,3,3,3,4,4
        # {1: 1, 2: 2, 3: 3}
        # [[], [1], [2, 4], [3]]
        count = defaultdict(int)
        freq = [[] for i in range(len(nums) + 1)]
        for num in nums:
            count[num] += 1
        for num, cnt in count.items():
            freq[cnt].append(num)
      
        res = []
        while len(res) < k:
            bucket = freq.pop()
            if bucket:
                for num in bucket:
                    res.append(num)
                    if len(res) == k:
                        return res
        return res
