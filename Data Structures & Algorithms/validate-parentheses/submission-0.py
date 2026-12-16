class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        match = { "(": ")", "{": "}", "[": "]" }

        for c in s:
            if c in match: stack.append(c) # open
            else: # close
                if stack and c == match[stack[-1]]: stack.pop()
                else: return False

        return not stack
        
"""


check
"[(])"
c, stack
[, [(
]
"""