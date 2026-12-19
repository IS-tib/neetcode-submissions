class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        h = {}
        for i in nums:
            if i in h:
                h[i] += 1
            else:
                h[i] = 1
        
        heap = []
        for num, freq in h.items():
            heapq.heappush(heap, (-freq, num))
        
        total = []
        for i in range(k):
            total.append(heapq.heappop(heap)[1])
        return total
        
