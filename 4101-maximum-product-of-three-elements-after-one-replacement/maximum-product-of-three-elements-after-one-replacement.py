class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        
        n= len(nums)
        max , smax = 0,0

        for i in range(0,n):
            curr = abs(nums[i])
            if( curr > max ):
                max , smax = curr , max
            elif curr > smax:
                smax = curr

        return max * smax * 100000