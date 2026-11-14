class Solution:
    def minimumSumSubarray(self, nums: List[int], l: int, r: int) -> int:
        
        ans=2**31-1
        for i in range(0,len(nums)):
            sum=0
            for j in range(i,len(nums)):
                sum+= nums[j]
                if(( l<= j-i+1 <= r)and sum >0):
                    ans = min(ans,sum)

        return ans if ans != 2**31-1 else -1