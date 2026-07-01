def codedString(s):
    result = ""
    freq = [0] * 128      # ASCII characters

    for c in s:
        freq[ord(c)] += 1

    for i in range(len(freq)):
        if freq[i] > 0:
            result = result + chr(i) + str(freq[i])

    return result


s = "cedc+@!@f+++dTTBceaabbedde"
print(s)
print("Coded String:", codedString(s))