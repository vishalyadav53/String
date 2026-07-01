'''i/p: Mr Ding
o/p: rM griD'''

def reverseWord(s):
    temp=""
    result=""
    for i in range(len(s)):
        c=s[i]
        
        if c!='':
            temp=c+temp
        if c==' 'or i==len(s)-1:
            result=result+" "+temp
            temp=""
    return result.strip()
string="Mr Ding"
print(reverseWord(string))