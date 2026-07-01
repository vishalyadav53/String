# c='d'
# print(c)
# print(ord(c))
# print((ord('@')))
# print((chr(65)))

'''String:"ddceaabbedde"
o/p:'''

def codedString(s):
    result=""
    freq=[0]*9
    for c in s:
        freq[ord(c)-ord('a')]+=1
    for i in range(len(freq)):
        if freq[i]>0:
            result=result+chr(i+ord('a'))+str(freq[i])
    return result
s="ddceaabbedde"
print(s)
print("Coded String:", codedString(s))        