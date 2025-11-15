
# prime number
# def c(n):
#     return sum(all(i%d != 0 for d in range(2,int(i**0.5)+1))for i in range(2,n+1))
# n=int(input())
# print(c(n))

n=5
count=0
for num in range(2,n+1):
    for i in range(2,int(num**0.5)+1):
        if num%i==0:
            break
    else:
        count+=1
print(count)
#gcd of number
# import math
# n1,n2=map(int,input().split())
# print(math.gcd(n1,n2))
#sum of elements of array
n=7
l=list(map(int,input().split()[:n]))
s=sum(i for i in l if i%2!=0)
print(s)

#is it sorted r no
# n=int(input())
# l=list(map(int,input().split()[0:n]))
# li=l==sorted(l)
# print(li)
#duplicates , reverse
l=list(map(int,input().split()))
s=sorted(l)
li=s[::-1]
se=set(li)
print(list(se))


ni=list(map(int,input().split()))
count=-100
import math
for i in ni:
    while i>0:
        count+=i
        i//=10
        s=sum(ni)
print(math.gcd(s))