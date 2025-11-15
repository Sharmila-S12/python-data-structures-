l=list(map(int,input().split()))
for i in range(1,len(l)):
    e=l[i]
    j=i-1
    while j>=0 and l[j]>e:
       j-=1
       l[j+1]=e
print(l)

#
def mrg(a):
    if len(a)<2:return a
    m=len(a)//2
    l,r=mrg(a[:m]),mrg(a[m:])
    return sorted(l+r)
print(mrg(list(map(int,input().split()))))