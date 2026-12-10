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

        all = 1
        for n in nums: all *= n

        for i, n in enumerate(nums):
            output[i] = all//n
        return output     