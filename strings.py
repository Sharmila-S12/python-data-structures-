a='abcd'
b=a.upper()
print(b.isupper())
print(b.isdigit())
c=input("enter the number ")
print(c.count('7'))
print(c.count('1',5,11))
s="1237871111871871"
print(s.count('11'))
a='abcdABC'
print(a.count('A'))
S='HI HOW r u '
print(S.find("how"))#-1 ther is no index present for this
print(S.find("HOW",2,4))
#join
A=['1','2','3','5']
print("-".join(A))
#split
B="apple bannana cherry"
print(B.split(' '))
#replace
B="apple bannana cherry"
print(B.replace('a','p',1))
#strip
s=" apple bannana cherry "
print(s.strip())
#bool
print(bool("hello"))
print(bool(1))
print(bool(True))
#task
inp="Hello All22"

#Anagram
ip1="batman"
ip2="manbats"
s1=sorted(ip1)
s2=sorted(ip2)
if (s1==s2):
    print(True)
else:
    print(False)
#anagram without sorting
ip1="batman"
ip2="manbat"
dic={}
for x in ip1:
    dic[x]=dic.get(x,0)+1
for x in ip2:
    dic[x]=dic.get(x,0)-1
flag=True
for x in dic.values():
    if(x!=0):
        print("not anagram")
        flag=False
        break
if(flag):
    print("Anagram")
#strings swapping
# a=5
# b=3
# print(a,b)
# # a,b=b,a
# # print(a,b)
# temp=a
# a=b
# b=temp
# print(a,b)
l="abcdefgh"
res=""
for x in range(0,len(l),2):
    if (x==len(l)-1):
        res+=l[x]
        continue
    else:
        res+=l[x+1]
    res+=l
print(res)

s=input()
t=input()
# print(sorted(s))
if sorted(s)==sorted(t):
    print(True)
else:
    print(False)

#unoin
n1=list(map(int,input().split()))
print(n1[1:]+n1[:1])