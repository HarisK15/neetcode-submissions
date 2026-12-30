from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        #{1:1, 2:2, 3:3}
        numsdict = Counter(nums)


        buckets = [[] for _ in range(len(nums)+1)]


        for num,freq in numsdict.items():
            buckets[freq].append(num)



        res = []
        for i in range(len(buckets)-1, -1, -1):
            if len(buckets[i]) == 0:
                continue
            for j in buckets[i]:
                if len(res)<k:
                    res.append(j)

        return res





        
       





        

               

                

    





        
       
        
        
            
        