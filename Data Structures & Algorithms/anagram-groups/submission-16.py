from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #we want to iterate through strs, for each word, itereate again getting the ascii of each character, then we use this ascii as our key in a new defaultdict, values being a list of all anagrams, we then simply add the values (a already lsit, to a new lsit which we return)
        anagrams = defaultdict(list)
        for i in strs:
            newarr = [0]*26

            for j in i:
                newarr[ord(j) - ord("a")] +=1
            anagrams[tuple(newarr)].append(i)
            # print(anagrams)

        returnslist = []

        for i in anagrams.values():
            returnslist.append(i)

        return returnslist
            
        

        
        
        
