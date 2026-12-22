class Solution:
    def myAtoi(self, s: str) -> int:
        i, n = 0, len(s)
        while i < n and s[i] == ' ':
            i += 1
            
        sign = 1
        if i < n and s[i] in ('+', '-'):
            if s[i] == '-':
                sign = -1
            i += 1
            
        res = 0
        INT_MAX = 2147483647
        INT_MIN = -2147483648
        
        while i < n and '0' <= s[i] <= '9':
            digit = ord(s[i]) - ord('0')
            if res > (INT_MAX - digit) // 10:
                return INT_MAX if sign == 1 else INT_MIN
            res = res * 10 + digit
            i += 1
            
        return sign * res
