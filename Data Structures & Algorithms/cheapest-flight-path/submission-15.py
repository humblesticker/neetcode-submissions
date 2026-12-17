class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        adj = defaultdict(list)
        for fr, to, price in flights:
            adj[fr].append((to, price))

        MAX = float("inf")
        stops = [ MAX ] * n
        min_cost = MAX

        pq = [ (0, -1, src) ] # cost, stop, id
        while pq:
            cost, stop, id = heapq.heappop(pq)
            if stop >= stops[id]: continue
            
            stops[id] = stop 
            # stop decreases? no stop can increase if price decreases

            if id == dst: 
                min_cost = min(min_cost, cost)
                continue
            if stop >= k: continue

            for to, price in adj[id]:
                # queue again if stop is less
                if stop + 1 >= stops[to]: continue
                heapq.heappush(pq, (cost + price, stop + 1, to))

        return -1 if min_cost == MAX else min_cost
"""
check
dest=4, k=2
pq: [(102, 2, 4)] 
stops: [-1, 0, 0, 1, 2]
explore
(0, -1, 0)
(1, 0, 1)
(2, 1, 2)
(3, 2, 3) - contiue
(100, 0, 2)
(101, 1, 3)
(102, 2, 4)
"""