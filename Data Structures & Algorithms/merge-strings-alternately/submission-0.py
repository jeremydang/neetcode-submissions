class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        res = ""
        longerWord = word1 if len(word1) > len(word2) else word2
        shorterWord = word1 if word1 != longerWord else word2
        for i in range(len(shorterWord)):
            res += word1[i] + word2[i]
        res += longerWord[len(shorterWord):]
        return res
