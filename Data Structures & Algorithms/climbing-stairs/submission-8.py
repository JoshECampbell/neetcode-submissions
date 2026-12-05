class Solution:
    def climbStairs(self, n: int) -> int:    
        options = [1,2]
        if n == 1: 
            return options[0]
        elif n == 2: 
            return options[1]       
        
        for i in range(2, n): 
            options.append(options[i-1] + options[i-2])
        
        return options[-1]
