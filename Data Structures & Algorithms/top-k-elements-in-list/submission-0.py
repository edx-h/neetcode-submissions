class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        numFreq = collections.Counter(nums)
        tlps = [(v, k) for k, v in numFreq.items()]
        output = []
        for _, value in heapq.nlargest(k, tlps):
            output.append(value)
        
        return output