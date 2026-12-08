class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        heap = []
        frequency = {}
        res = []

        for num in nums:
            frequency[num] = frequency.get(num, 0) + 1 


        for num, count in frequency.items():
            heapq.heappush(heap, (count, num))


        while len(heap) > k:
            heapq.heappop(heap)

        for final_tuple in heap:
            res.append(final_tuple[1])

        return res






        