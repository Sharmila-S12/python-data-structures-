# list=[1,2,3]
# tuple=(1,3,5,6)
# set={2,6,7,8,0}
# dict={"a":4,"b":0}#used to store key value pair
# print(f'{list}\n {tuple}\n {set}\n {dict}')
# #list
# list1=["hi",34,True,34.5,"helo"]
# print(list[0:4])
# #ex1
li=[2,4,6,8,10]
print(list[4:0])
# #ex2
li1=[1,0,9,"hi",5]
for x in range(len(li1)):
    print(li1[x])#print(li1 also try x)
# #ex3
li2=[1,0,9,"hi",5,"hello",7.0,True]
sum=0
for x in li2:
        if (type(x)==int or type(x)==float):
            sum=x+sum
print(sum)
#ex min,max,sum,del
li3=[1,2,3,4,5]
#print(len(li3))
#print(sum(li3))
#print(max(li3))
#print(min(li3))
#del li
#to update
li3=[1,2,3,4,5]
li3[0]=6
# print(li3)#list.append(328470),list.extend,l.insert(o,44),li.insert(len(li)-1,44,li.sort(),li.sort(reverse=true),li.reverse(),pop(),li2=li.copy(),index
l=[1,2,3,4,1,1,5,1]
count=0
for x in l:
    if x==1:
        count+=1
print(count)
l1=[-5,-7,-4]
l1.sort()
print(l1[len(l1)-1])
#another method
li=[-3,-5,-1]
max_num=li[0]
for x in li:
    if(x>max_num):
        max_num=x
        print(max_num)
#tuple
n1,n2,n3=(1,2,3)
print(n1,n2,n3)
#set-it does not allow duplicate values,unordered
#we hav frozen set also we cant change
#.union(|),.intersection(-),.symmetrical(^)
#to remove
l2=[6,5,7,2,6,1]
s=list(set(l2))
print(s)
#ex
l2=[6,5,7,2,6,1,5]
l3=[]
for i in l1:
    if i not in l3:
        l3.append(i)
print(l3)
#ex
# l4=[3,4,1,6,7,8]
# k=4
# for x in range(len(l4)-k+1):
#     print(sum(l4[x:x+k]))




#
# L=[3,2,5,1]
# cumsum=[sum(L[:i+1]) for i in range(len(L))]
# print(cumsum)
# # print()
# L=[3,2,5,1]
# sum=0
# for i in range(len(L)):
#     sum=L[i]+L[i+1]
#     print(sum)
# print()

L=[3,2,5,1]
sum=0
for i in range(len(L)):
    try:
        sum=L[i]+L[i+1]
        print(sum)
    except IndexError:
        print("i dono")
print()
#dict
dic={
    1:0,
    2:0,
    3:0
}
for i in dic:
    dic[i]=dic.get(i)+1
    print(dic[i])
#ex2
dic={
}
for i in range(10):
    dic[i]=dic.get(i,i+1)
    # print(dic)
    print(11 in dic)
#nested dict
#fromkeys()
#ex3
n=int(input("enter the num"))
while n>0:
    print(n%10,end="")
    n//=10


