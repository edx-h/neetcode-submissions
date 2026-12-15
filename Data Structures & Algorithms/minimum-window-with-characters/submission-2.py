class Solution:
    def minWindow(self, s: str, t: str) -> str:
        # 
        length = float("inf")
        minSlice = None
        self.tFreq = Counter(t)

        slow = 0
        fast = 0
        formed = set()
        if s[0] in self.tFreq.keys():
            windowFreq = Counter([s[0]])
            if self.tFreq[s[0]] == 1:
                formed.add(s[0])
        else:
            windowFreq = Counter([])

        while True:
            if len(formed) < len(self.tFreq.keys()): # move fast
                if fast == len(s) - 1:
                    break

                fast += 1
                if s[fast] in self.tFreq.keys():
                    windowFreq.update(s[fast])
                    if windowFreq[s[fast]] >= self.tFreq[s[fast]] and s[fast] not in formed:
                        formed.add(s[fast])

            else: # matched, shrink     
                if (fast - slow + 1) < length:
                    minSlice = (slow, fast)
                    length = fast - slow + 1   

                if s[slow] in self.tFreq.keys(): # 
                    windowFreq.subtract(s[slow])
                    if windowFreq[s[slow]] < self.tFreq[s[slow]]:
                        formed.remove(s[slow])

                if slow == len(s) - 1:
                    break
                slow += 1    
        
        if minSlice:
            return s[minSlice[0]: minSlice[1] + 1]
        else:
            return ""