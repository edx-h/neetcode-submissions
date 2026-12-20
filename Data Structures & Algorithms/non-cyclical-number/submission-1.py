class Solution:
    def isHappy(self, n: int) -> bool:
        history = set()
        number = n
        while True:
            roundSum = 0
            for digit in str(number):
                roundSum += int(digit)**2
            
            if roundSum == 1:
                return True

            if roundSum not in history:
                history.add(roundSum)
                number = roundSum
            else:
                return False