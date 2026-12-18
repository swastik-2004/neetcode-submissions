class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if not strs:
            return ""
        prefix=strs[0]
        for i in range(len(strs[0])):
            for s in strs:
                if i==len(s) or prefix[i]!=s[i]:
                    return prefix[:i]
        return prefix        