class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        temp=set(nums)
        cnt = 0
        ans = 0
        for i in nums:
            if i-1 not in temp:
                while i in temp:
                    cnt += 1
                    i+=1
                ans = max(ans,cnt)
                cnt = 0
        return ans