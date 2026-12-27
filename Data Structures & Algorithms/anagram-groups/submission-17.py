class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        dict_one = {}
        final_result = []

        for word in strs:
            sorted_word = "".join(sorted(word))
            if sorted_word not in dict_one:
                dict_one[sorted_word] = []
            
            dict_one[sorted_word].append(word)
            
                

        for key,value in dict_one.items():
            final_result.append(value)
        return final_result
        