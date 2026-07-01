def stringDecode(s):
    count = 0
    res = ""

    for i in range(len(s)):
        c = s[i]

        if '0' <= c <= '9':
            count = count * 10 + int(c)

        else:
            for j in range(count):
                res = res + c
            count = 0

    return res


print(stringDecode("3a2b4c"))