class Solution:
    def minWindow(self, s: str, t: str) -> str:
        S, T = len(s), len(t)
        pos, pos_count, freq = defaultdict(deque), 0, Counter(t)
        start, min_len, min_s, min_e = 0, S, 0, S

        for i, c in enumerate(s):
            if c not in freq: continue
            pos[c].append(i)
            pos_count += 1
            
            # maintain max freq
            if len(pos[c]) > freq[c]: 
                pos[c].popleft()
                pos_count -= 1

            # update start as long as it can cover all t chars
            while s[start] not in freq or start < pos[s[start]][0]:
                start += 1 

            # if all t chars are covered, update min substring 
            if pos_count == T and i - start + 1 < min_len:
                min_len = i - start + 1
                min_s, min_e = start, i+1

        return s[min_s:min_e] if pos_count == T else ""
"""
test 
t=XYZZ
OUZODYXAZVZ
i, pos, pos_count, start, min_len, (min_s, min_e)
2, {Z:[2]}, 1, 2, 
5, {Z:[2], Y:[5]}, 2,
6, {Z:[2], Y:[5], X:[6]}, 3, 
8, {Z:[2,8], Y:[5], X:[6]}, 4, 2, 7, (2,9)
10, {Z:[8,10], Y:[5], X:[6]}, 4, 5, 6, (5,11)


step 3: handle dup
AHA! 
    track additional data, Z: [2,8]: queue, append and leftpop
    freq for t 

min substr
BF: check all substrings N^2 and check if t's char are all included -> N^3

sliding window
freq

1: no dup, any substring, slow check [x]
2: min substring [x]
3: handle dup [x]
4: how to check all t chars fast [x]
    - track total count so that no need to check every time ~ O(1)

step 2
# track start, end of index 
# end will be current i
# track min substr while updating start as needed, AHA! from specialization,
# generalization starts to apear


step 1

X, Y, Z
YXAZ: if you see Y again you can move left so that you can track min substr
AHA!

english letters only 26 x 2
STUCK! 
how to check easily all t chars are included? let's do this in N for now
specialization 

AHA! let's track index of the char, so that you can get the range?

# when to replace index of char
# if c is min index you can 

for i, c in enumerate(s):
    if c in t: 
        pos[c] = i

start, i
for c in t:
    if pos[c] < 0: return ""
return s[start, end+1]

OUZODYXAZV
Z(2), Y(5), X(6) - 5(2,6)
Z(8) - 4(5,8) min 
"""