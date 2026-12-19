class Solution:
    def distanceBetweenBusStops(self, distance: List[int], start: int, destination: int) -> int:
        # Distance from A to B == distance from B to A.
        # range(start, destination) only counts forward, so if start > destination
        # (e.g. 3 to 1), swap them to (1, 3) so the loop actually runs instead of doing nothing.
        if start > destination:
            start, destination = destination, start

        total = 0       # Full circle distance
        clockwise = 0   # Distance along the [start, destination) slice

        for d in distance:
            total += d

        for i in range(start, destination):
            clockwise += distance[i]

        counterclockwise = total - clockwise
        return min(clockwise, counterclockwise)
