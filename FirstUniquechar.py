''' First Unique Character in a String

Given a string s, find the first non-repeating character in it and return its index. If it does not exist, return -1.

Input: s = "leetcode"
Output: 0
The character 'l' at index 0 is the first character that does not occur at any other index.
Input: s = "loveleetcode"

Output: 2'''

def firstUniqChar(s):
        freq = [0] * 26

        # Count frequency of each character
        for ch in s:
            freq[ord(ch) - ord('a')] += 1

        # Find first unique character
        for i in range(len(s)):
            if freq[ord(s[i]) - ord('a')] == 1:
                return i

        return -1
    
s="aaaadc"
print(firstUniqChar(s))