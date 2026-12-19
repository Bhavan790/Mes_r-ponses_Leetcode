class Solution:
    def distanceBetweenBusStops(self, distance: List[int], start: int, destination: int) -> int:
        if start > destination:
            start, destination = destination, start
        a,b,c=0,0,0
        for i in distance :
            a+=i
        for i in range(start,destination) :
            b+=distance[i]
        c=a-b
        return min(b,c)