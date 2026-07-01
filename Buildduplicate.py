def BuildDuplicates(s):
    freq = [0] * 128

    for c in s:
        freq[ord(c)] += 1
        
    res=""

    for i in range(len(freq)):
        if (freq[i]>1):
            res=res+chr(i)
    return res

s = "aaaaabbbbc"
print(BuildDuplicates(s))