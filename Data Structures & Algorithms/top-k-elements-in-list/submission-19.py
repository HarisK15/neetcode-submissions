from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # create a hashmap of number : frequency, create an array of size len(nums), the index of array indicates reqeuncy, inside taht store as a list the actual number for that freqeuncy, loop in reverse through this new array appending to a new list until we hit size K


         counts = Counter(nums)

         buckets = [[] for _ in range(len(nums)+1)]

         for num,freq in counts.items():
            buckets[freq].append(num)
            
         res = []
         for i in range(len(buckets)-1, -1, -1):
            for j in buckets[i]:
                if len(res) <k:
                    res.append(j)


         return(res)






        
       





        

               

                

    





        
       
        
        
            
        