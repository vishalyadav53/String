def highestfreqcharacter(s):
    freq = [0] * 128

    for c in s:
        freq[ord(c)] += 1

    res = s[0]
    max_freq = 1

    for i in range(len(freq)):
        if freq[i] > max_freq:
            max_freq = freq[i]
            res = chr(i)

    print("Max Freq char is:", res, "appears", max_freq, "times")


s = "dcbaaaabbc"
highestfreqcharacter(s)