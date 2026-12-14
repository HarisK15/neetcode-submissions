from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        # go trhough the strings, for each word create a 26 long array, get ascii of each letter and update the corresponant index of the array by 1, then use this array as a key in our hashmap, and all other words that have same exact array are addded to thjis key in the hasmpa, at the end return a lsit of all these


        prevmap = defaultdict(list)
        for i in strs:
            arr = [0] * 26
            for j in i:
                arr[ord("z") - ord(j)] += 1
            prevmap[tuple(arr)].append(i)

        returnslist = []

        for i in prevmap.values():
            returnslist.append(i)

        return(returnslist)


        

        
        
        
