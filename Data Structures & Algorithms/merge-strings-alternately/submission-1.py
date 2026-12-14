class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        res = []
        shortestRange = min(len(word1), len(word2))
        for i in range(shortestRange):
            res.append(word1[i])
            res.append(word2[i])
        res.append(word1[shortestRange:])
        res.append(word2[shortestRange:])
        return "".join(res)
