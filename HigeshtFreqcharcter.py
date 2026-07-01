def highestfreqcharacter(s):
    freq = [0] * 128
    res = ""

    for c in s:
        freq[ord(c)] += 1
        
    res=s[0]
    max=1

    for i in range(len(freq)):
        if( freq[i] > max):
            max= freq[i]
            res=chr(i)
    print("Max Freq char is:", res, "is:", freq, "times")

    


s = "dcbaaaabbc"
highestfreqcharacter(s)