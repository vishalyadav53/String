def SortCharacters(s):
    freq = [0] * 128
    res = ""

    for c in s:
        freq[ord(c)] += 1
    
    for i in range(len(freq)):
        while freq[i] > 0:
            res += chr(i)
            freq[i] -= 1

    return res


s = "dcbaaaabbc"
print(SortCharacters(s))