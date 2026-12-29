class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #nums = [1,2,6,6,9,2], k = 2
        #output = [6,9]

        #thjinking approach: naive way is to create a hashmpa of each number in nums and how often it appears, sort the hashmap in decreasing order, then slice/ just return top k elements:

        seen = {}
        for i in nums:
            if i in seen:
                seen[i] += 1
            else:
                seen[i] = 1



        sorted_items = sorted(seen.items(), key=lambda x: x[1], reverse = True)
        return [key for key,value in sorted_items[:k]]




        
       





        

               

                

    





        
       
        
        
            
        