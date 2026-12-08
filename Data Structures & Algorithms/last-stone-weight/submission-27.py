import heapq
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:

        #each step/iteration choose the 2 heaviest stones
        #using weights x and y
        #if x == y then both stones are destroyed
        #if x < y stone x is destroyed and stone y = y - x
        #return weight of last remaining stone or return 0

        heap = [-i for i in stones]
        heapq.heapify(heap)

        while len(heap) > 1:
            y = -(heapq.heappop(heap))
            x = -(heapq.heappop(heap))

            if x < y:
                heapq.heappush(heap, -(y - x))

            elif x == y:
                continue

        if len(heap) > 0:
            return -heap[-1]

        else:
            return 0



        