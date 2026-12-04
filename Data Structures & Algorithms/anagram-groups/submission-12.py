from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        prevmap = defaultdict(list)

        for i in strs:
            alph = [0]*26
            for j in i:
                alph[ord("z")-ord(j)] += 1
            prevmap[tuple(alph)].append(i)
        return list(prevmap.values())
        


            


        
        
        
