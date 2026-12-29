class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        grouped = defaultdict(list)
        
        for i in strs:
            arr = [0]*26
            for j in i:
                arr[ord("z") - ord(j)] += 1
            grouped[tuple(arr)].append(i)

        returnslist = []
        for i in grouped.values():
            returnslist.append(i)

        return(returnslist) 


            

        