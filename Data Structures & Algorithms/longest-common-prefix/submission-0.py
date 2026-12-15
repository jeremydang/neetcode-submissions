class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        i = 1
        prefix = strs[0]
        while i < len(strs):
            j = 0
            while j < min(len(prefix), len(strs[i])):
                if strs[i][j] != prefix[j]:
                    break
                j+=1
            prefix = prefix[:j]
            i += 1
        return prefix
        