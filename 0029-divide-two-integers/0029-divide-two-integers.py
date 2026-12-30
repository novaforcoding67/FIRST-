class Solution(object):
    def divide(self, dividend, divisor):
        """
        :type dividend: int
        :type divisor: int
        :rtype: int
        """
        INT_MAX = 2**31 - 1
        INT_MIN = -2**31

        # Edge case: 32-bit signed integer overflow (-2^31 / -1 = 2^31)
        if dividend == INT_MIN and divisor == -1:
            return INT_MAX

        # Determine the sign of the quotient (True if signs differ)
        negative = (dividend < 0) ^ (divisor < 0)

        # Work with positive values
        a = abs(dividend)
        b = abs(divisor)
        quotient = 0

        # Subtract the largest doubled multiple of divisor we can fit into a
        while a >= b:
            temp = b
            multiple = 1
            while a >= (temp << 1):
                temp <<= 1
                multiple <<= 1
            a -= temp
            quotient += multiple

        return -quotient if negative else quotient