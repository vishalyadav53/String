"How to remove Duplicates "

def RemoveDuplicates(s):
    freq = [0] * 128

    for c in s:
        freq[ord(c)] += 1
        
    res=""

    for i in range(len(freq)):
        if (freq[i]>0):
            res=res+chr(i)
    return res

s = "aaaaabbbbcz"
print(RemoveDuplicates(s))