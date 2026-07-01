def getUnique(s):
    freq = [0] * 128

    for c in s:
        freq[ord(c)] += 1
        
    count=0

    for i in range(len(freq)):
        if (freq[i] ==1):
            count+=1
    return count

s = "aaaaz"
print(getUnique(s))
