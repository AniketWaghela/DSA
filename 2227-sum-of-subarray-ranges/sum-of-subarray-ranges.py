class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        
        n = len(nums)
        ans =0
        for i in range(0,n):
            min_val , max_val = float('inf'),float('-inf')
            for j in range(i+1,n):
                min_val = min(min_val,nums[i],nums[j])
                max_val = max(max_val,nums[i],nums[j])
                ans += max_val-min_val
        return ans