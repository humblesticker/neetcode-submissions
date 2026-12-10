class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        N = len(nums)
        output = [0] * N

        zeros = []
        for i, n in enumerate(nums):
            if n == 0: zeros.append(i)
        
        Z = len(zeros)
        if Z > 1: return output
        if Z == 1: 
            product = 1
            for n in nums: 
                if n != 0: product *= n
            output[zeros[0]] = product
            return output

        all = 1
        for n in nums: all *= n

        for i, n in enumerate(nums):
            output[i] = all//n
        return output     