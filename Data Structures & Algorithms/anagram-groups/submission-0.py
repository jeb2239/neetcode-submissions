from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d=defaultdict(lambda : [])
        for s in strs:
            d[''.join(sorted(s))].append(s)
        
        output=[]
        for k,v in d.items():
            output.append(v)
        return output

        
        
        
        