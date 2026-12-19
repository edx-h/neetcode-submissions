class Solution:
    def countSubstrings(self, s: str) -> int:
        matrix = [[0 for _ in range(len(s))] for _ in range(len(s))]

        for i in range(len(s)):
            matrix[i][i] = 1 # single letter is for sure.

        for distance in range(len(s)):
            for left in range(len(s)-distance):
                right = left + distance
                if distance == 0:
                    matrix[left][right] = 1
                elif distance == 1:
                    if s[left] == s[right]:
                        matrix[left][right] = 1
                else:
                    if matrix[left+1][right-1] == 1 and s[left] == s[right]:
                        matrix[left][right] = 1
            
        return sum([sum(i) for i in matrix])