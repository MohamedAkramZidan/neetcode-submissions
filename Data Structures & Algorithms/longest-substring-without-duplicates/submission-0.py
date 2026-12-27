class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        unrepeated = set()
        max_length = 0
        i,j = 0,0
        while j < len(s):
            if s[j] not in unrepeated:
                unrepeated.add(s[j])
                max_length = max(max_length, j - i + 1)
                j = j + 1
            else:
                unrepeated.remove(s[i])
                i = i + 1
        return max_length
        