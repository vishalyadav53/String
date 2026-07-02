'''Valid Anagram

Given two strings s and t, return true if t is an anagram of s, and false otherwise.

Input: s = "anagram", t = "nagaram"
Output: true

Input: s = "rat", t = "car"
Output: false'''

def isAnagram(s, t):
        if len(s) != len(t):
            return False

        freq = [0] * 26

        for c in s:
            freq[ord(c) - ord('a')] += 1

        for c in t:
            freq[ord(c) - ord('a')] -= 1

        for count in freq:
            if count != 0:
                return False

        return True
s="anagram"
t="nagaram"
print(isAnagram(s,t))