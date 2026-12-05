class Solution:
    def isValid(self, s: str) -> bool:
        hold = [] 
        
        check ={
            "}": "{", 
            "]": "[", 
            ")": "("
        }   
        

        for ele in s: 
            if ele in check: 
                if not hold: 
                    return False
                elif hold.pop() != check[ele]: 
                    return False 
                else: 
                    continue
            else: 
                hold.append(ele)
        
        if not hold: 
            return True 
        else:
            return False 