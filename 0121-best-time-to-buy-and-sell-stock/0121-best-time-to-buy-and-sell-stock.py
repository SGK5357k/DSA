class Solution:
    def maxProfit(self, nums: List[int]) -> int:
        if len(nums)==0:
            return 0
        buy = nums[0]
        mxprofit = 0
        for i in range(1,len(nums)):
            buy = min(buy,nums[i])
            mxprofit = max(mxprofit,nums[i]-buy)
        return mxprofit