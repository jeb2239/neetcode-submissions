class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        """
        brute force , just sort and scan
        """
        num_set=set(nums)
        count_max=0
        for i,v in enumerate(num_set):
            if v - 1 not in num_set:
                number=v
                count=1
                while True:
                    number+=1
                    if number not in num_set:
                        break
                    count+=1
                count_max=max(count_max,count)
        return count_max