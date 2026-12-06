class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        buckets = [[] for _ in range(len(nums)+1)]

        #we want to create buckets for however many values we have
        #then we create a hashmap of each value in our nums, value being the frequency of how often that numnber appears, then in bucket[frequency] we append our key. then ti return k most frequent elements, we itrerate in reverse thorugh our buckets, inside each buket we add to a new list until we hit k amounts


        freq = {}

        for i in nums:
            if i in freq:
                freq[i] +=1
            else:
                freq[i] = 1


        for key,value in freq.items():
            buckets[value].append(key)


        newlist = []
        for i in range(len(buckets)-1, -1, -1):
            for j in buckets[i]:
                if len(newlist) == k:
                    return newlist
                else:
                    newlist.append(j)
                



        return(newlist)


        







        

               

                

    





        
       
        
        
            
        