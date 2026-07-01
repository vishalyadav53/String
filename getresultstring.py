'''i/p-ab2ac32d3
o/p-abacd2323'''

def getresultstring(s):
    alph=""
    num=""
    for i in range(len(s)):
        c=s[i]
        if 'a' <= c <= 'z':
            alph=alph+c
        else:
            num=num+c
    return alph+num
string="ab2ac32d3"
print(getresultstring(string))
            