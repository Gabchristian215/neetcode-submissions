class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1] * (len(nums)) # all 4 in array are 1s


        prefix = 1
        for i in range(len(nums)):
            res[i] = prefix
            prefix *= nums[i] 

        postfix = 1
        for i in range(len(nums)-1, -1, -1):
            res[i] *= postfix # multiplying with results thats already in `results` 
            postfix *= nums[i]
        return res
            

        


       


            

        