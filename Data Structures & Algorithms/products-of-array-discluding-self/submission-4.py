class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        N, Z = len(nums), nums.count(0)
        output = [0] * N
        if Z > 1: return output

        if Z == 1: 
            product, zpos = 1, -1
            for i, n in enumerate(nums): 
                if n == 0: zpos = i
                else: product *= n

            output[zpos] = product
            return output

        freq = Counter(nums)
        for i, n in enumerate(nums):
            product = 1
            for k, v in freq.items():
                if k == n: 
                    if v-1 > 0: product *= (k ** (v-1))
                else: product *= (k ** v)
            output[i] = product

        return output