class Solution:
    def climbStairs(self, n: int) -> int:    
        if n == 1: 
            return 1
        one, two = 2,1
              
        for i in range(n-2): 
            temp = one + two 
            two = one 
            one = temp
        
        return one
