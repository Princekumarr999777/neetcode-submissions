class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        uniq_no=set(nums)
        count=0
        for i in uniq_no:
            if i-1 not in uniq_no:
                curren_count=1
                while (i+1 in uniq_no):
                    curren_count +=1
                    
                    i +=1
                count=max(count,curren_count)
        return count
        