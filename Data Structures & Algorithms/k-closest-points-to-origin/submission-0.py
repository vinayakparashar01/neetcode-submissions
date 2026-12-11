class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        import heapq
        heap=[]
        for i in range(len(points)):
            x=(points[i][0])**2+(points[i][1])**2
            heapq.heappush(heap,(-x,i))
            if len(heap)>k:
                heapq.heappop(heap)
        res=[]
        for dis , i in heap:
            res.append(points[i])
        return res
            