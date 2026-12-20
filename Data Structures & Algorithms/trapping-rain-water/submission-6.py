class Solution:
    def trap(self, height: List[int]) -> int:
        maxh = 0
        ranges = {} # h: (s, e)
        for i, h in enumerate(height):
            if h not in ranges: ranges[h] = (i, i)
            else: 
                s, e = ranges[h]
                ranges[h] = (min(s, i), max(e, i))
            maxh = max(maxh, h)

        # 2 0 5 0 2 only minus 2 
        def water(s, e, h):
            if e - s < 1: return 0
            return (e - s - 1) * h - sum(min(x, h) for x in height[s+1:e])

        # init with maxh
        start, end = ranges[maxh]
        total = water(start, end, maxh)

        for h in range(maxh-1, 0, -1):
            if h not in ranges: continue

            s, e = ranges[h]
            total += water(s, start, h)
            total += water(end, e, h)

            # update start, end
            start, end = min(start, s), max(end, e)

        return total

# this is not working 
