class Solution:

    def encode(self, strs: List[str]) -> str:
        result=""
        for s in strs:
            result+=f"{len(s)}#{s}"
        return result

    def decode(self, s: str) -> List[str]:
        output=[]
        idx=0
        while idx < len(s):
            currNum=''
            while s[idx]!='#':
                currNum+=s[idx]
                idx+=1
            currString=''
            for _ in range(int(currNum)):
                idx+=1
                currString+=s[idx]
            # advance past last letter
            idx+=1
            output.append(currString)
        return output


            


            
            
