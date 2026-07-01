'''String Compression 
Begin with an empty string comp. While word is not empty, use the following operation:
Remove a maximum length prefix of word made of a single character c repeating at most 9 times.
Append the length of the prefix followed by c to comp.
Return the string comp.

Input: word = "abcde"
Output: "1a1b1c1d1e"'''

def compressedString(w):
    if len(w) == 1:
        return "1" + w

    count = 1
    comp = ""

    for i in range(1, len(w)):
        if w[i] == w[i-1] and count < 9:
            count += 1
        else:
            comp = comp + str(count) + w[i-1]
            count = 1

        if i == len(w)-1:
            comp = comp + str(count) + w[i]

    return comp


print(compressedString("abcde"))