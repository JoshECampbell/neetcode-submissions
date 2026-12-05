class Solution:
    def climbStairs(self, n: int) -> int:    
        if n ==1: 
            return 1 
        if n == 2: 
            return 2
        
        one = 2
        two = 1

        for i in range(2, n): 
            temp = one + two 
            two = one 
            one = temp 
        
        return temp