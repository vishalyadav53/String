def printFrequency(s):
    freq = [0] * 128

    for c in s:
        freq[ord(c)] += 1

    for i in range(len(freq)):
        if freq[i] > 0:
            print(chr(i), "is", freq[i], "times")


s = "cedc+@!@f+++dTTBceaabbedde"
printFrequency(s)

