class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        rs, cs = 0, 0
        re, ce = len(matrix) - 1, len(matrix[0]) - 1
        output = []

        while re > rs and ce > cs:
            # process 4 parts 
            for ci in range(cs, ce): output.append(matrix[rs][ci])
            for ri in range(rs, re): output.append(matrix[ri][ce])
            for ci in range(ce, cs, -1): output.append(matrix[re][ci])
            for ri in range(re, rs, -1): output.append(matrix[ri][cs])

            rs, cs = rs + 1, cs + 1
            re, ce = re - 1, ce - 1

        # handle special case at the end
        # just print all as usual 
        for r in range(rs, re+1):
            for c in range(cs, ce+1):
                output.append(matrix[r][c])

        return output