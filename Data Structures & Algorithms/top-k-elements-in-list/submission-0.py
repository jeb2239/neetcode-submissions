
from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        cnt = Counter(nums)
        freq = [[] for i in range(len(nums)+1)]
        for key, val in cnt.items():
            freq[val].append(key)
        
        output=[]
        for i in range(len(freq)-1,0,-1):
            for num in freq[i]:
                output.append(num)
                if len(output) == k:
                    return output
            




            



        

        