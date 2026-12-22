class Solution:
    def jump(self, n: list[int]) -> int:      
        far=0
        near=0
        
        jumps=0
        while far<len(n)-1 :
            m=0
            for i in range(near,far+1):
                m=max(m,n[i]+i)
            
            near=far+1
            far=m
            jumps+=1
           
        
        return jumps

            
      

            

