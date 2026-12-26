class Solution:
    def trap(self, height: List[int]) -> int:
        # water between peak to h
        def trapped(s, e, h):
            if e - s <= 1: return 0
            w = (e - s - 1) * h

            # remove bar
            for i in range(s+1, e): w -= height[i]
            return w

         # (i, h) maintain down and peak will be the 1st item
        stack = [] 
        water = 0
        for i, h in enumerate(height): 
            if h == 0: continue
            if not stack:
                stack.append(i)
                continue

            pi = stack[0]
            while stack and h >= height[stack[-1]]: 
                stack.pop()

            # new peak
            if not stack: water += trapped(pi, i, height[pi])
            stack.append(i)
             
        # calculate trapped right side from stack
        N = len(stack)
        for i in range(N-1):
            water += trapped(stack[i], stack[i+1], height[stack[i+1]])

        return water
"""
check
[0,2,0,3,1,0,1,3,2,1]
stack: [3,6]
i, water
1, 0
3, 2
4, 2
6, 2
7, 

maintain 
left (up) | right (down stack)
left set and for right, you need a stack and keep invariant true
"""