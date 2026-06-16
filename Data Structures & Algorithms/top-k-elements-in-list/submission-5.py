class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        results = {}
        for x in nums:
            results[x] = results.get(x,0) + 1
        sorted_items = sorted(results.items(), key= lambda x:x[1], reverse=True)
        return [x[0] for x in sorted_items[:k]]