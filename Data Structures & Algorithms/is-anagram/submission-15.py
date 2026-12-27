class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dict_one , dict_two = {},{}
    
        for char in s:
            dict_one[char] = dict_one.get(char,0)+1
        
        for char in t:
            dict_two[char] = dict_two.get(char,0)+1

        return dict_one == dict_two