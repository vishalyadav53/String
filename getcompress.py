'''i/p:aaabbcccddaae
o/p:a3b2c3d2a2e'''


def getCompress(s):
    if len(s) == 1:
        return s + "1"

    res = ""
    count = 1

    for i in range(1, len(s)):
        if s[i] == s[i-1]:
            count += 1
        else:
            res = res + s[i-1] + str(count)
            count = 1

    return res + s[len(s)-1] + str(count)


string = "aaabbcccddaae"
print(getCompress(string))