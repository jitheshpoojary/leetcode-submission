import math

class Solution:
    def myPow(self, x: float, n: int) -> float:
        if n == 0:
            return 1.0

        if x == 0:
            return 0.0

        if x > 0:
            return math.exp(n * math.log(x))

        result = math.exp(n * math.log(-x))

        if n % 2 != 0:
            return -result

        return result