'''A phrase is palindrome if, the converting all uppercase letters into lowercase
i/p: "A man,a plan,a canal: Panama"
o/p: True
Expalin: "amanaplanacanalpanama        ......is  palindrome'''


def palindrome(s):
    s = s.lower()

    start = 0
    end = len(s) - 1

    while start < end:

            # Skip non-alphanumeric characters from left
            while start < end and not (('a' <= s[start] <= 'z') or ('0' <= s[start] <= '9')):
                start += 1

            # Skip non-alphanumeric characters from right
            while start < end and not (('a' <= s[end] <= 'z') or ('0' <= s[end] <= '9')):
                end -= 1

            if s[start] != s[end]:
                return False

            start += 1
            end -= 1

    return True
string="A man,a plan,a canal: Panama"
print(palindrome(string))