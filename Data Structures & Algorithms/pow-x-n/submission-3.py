class Solution:
    def myPow(self, x: float, n: int) -> float:
        self.cache = {}
        res = self.power(x, abs(n))
        return res if n>=0 else 1/res

    def power(self, x, n):
        if n == 0:
            return 1
        
        if n == 1:
            return x
        
        if n not in self.cache:
            halfPower = n // 2
            anotherHalfPower = halfPower if n % 2 == 0 else halfPower + 1
            res = self.power(x, halfPower) * self.power(x, anotherHalfPower)
            self.cache[n] = res
            return res
        else:
            return self.cache[n]