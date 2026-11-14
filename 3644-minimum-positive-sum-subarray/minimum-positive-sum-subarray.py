class Solution:
    def minimumSumSubarray(self, nums: List[int], l: int, r: int) -> int:
        
        ans= float('inf')
        for i in range(0,len(nums)):
            sum=0
            for j in range(i,len(nums)):
                sum+= nums[j]
                if(( l<= j-i+1 <= r)and sum >0):
                    ans = min(ans,sum)

        if ans != float('inf'): return ans 
        else: return -1