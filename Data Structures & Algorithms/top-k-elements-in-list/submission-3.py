class Solution:

    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        hMap = {}
        for i in nums:
            if i not in hMap:
                hMap[i] = 1
            else:
                hMap[i] = hMap[i]+1
        
        heap = []
        for key, val in hMap.items():
            heapq.heappush(heap, (-1*val, key))
        print(heap)

        rList = []
        for i in range(k):
            item = heapq.heappop(heap)
            
            rList.append(item[1])
        
        return rList

