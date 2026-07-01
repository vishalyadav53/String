'''Reverse the Word in a String
i/p="the sky is blue"
o/p: "blue is sky the" .'''


def reverseWord(s):
    temp=""
    result=""
    for i in range(len(s)):
        c=s[i]
        
        if c!='':
            temp=temp+c
        if c==' 'or i==len(s)-1:
            result=temp+" "+result
            temp=""
    return result.strip()
string="the sky is blue"
print(reverseWord(string))