class Solution:
    def reverse(self, x: int) -> int:
        res = 0
        sign = -1 if x < 0 else 1
        x = abs(x)
        
        while x:
            digit = x % 10
            x //= 10
            
            if res > (2147483647 - digit) // 10:
                return 0
                
            res = res * 10 + digit
            
        return res * sign
