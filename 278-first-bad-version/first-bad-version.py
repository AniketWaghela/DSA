# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:

        # for i in range(1,n+1):
        #     print(i," ",isBadVersion(i))

        l,r=1,n
        ans = 1
        while l<=r:
            mid = int((l+r)/2)
            if(isBadVersion(mid)):
                r=mid-1
                ans = mid
                # print(mid," ",isBadVersion(mid))
            else: 
                l= mid+1
                # print(mid," ",isBadVersion(mid))
        return ans
        