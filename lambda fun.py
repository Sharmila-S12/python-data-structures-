# a=lambda *n1:print(min(n1))
# a=lambda*n1:print(sorted(n1))
a=lambda*n1:print(list(reversed(n1)))
a(4,2,3,4,5)
a=lambda n1=0, n2=0: print(n1,n2)
a(0,6)
#map(function,iterator)
l=[1,2,3]
def add2(n1):
    return n1+10
res = map(add2,l)
print(list(res))
#ex2
# l=[1,2,3]
# def mul(n1):
#     return n1**2
# res = map(mul,l)
# print(list(res))
#ex3
l=[[2,1],[3,5,6],[8,7,1]]
def add2(n1):
    mul = 1
    for x in n1:
        mul*=x
    return mul
res = map(add2,l)
print(list(res))
l=[[3,2,3,1],[3,5,6],[9,8,7,0]]
def add2(n1):
    return sorted(n1)
res = map(add2,l)
print(list(res))

#filter (applicable only for list tuple dict
l=[4,5,6,1,77,2,3]
def fil(n1):
    return n1<=4
res = filter(fil,l)
print(list(res))
#2
name=["abishek","hansika","arjun","surya","jo","haarith"]
def fil(n1):
    return len(n1)<=5
res = filter(fil,name)
print(list(res))
#reduce function(func,iterable,initial)
from functools import reduce
add=(7,3,1,4)
def doubleTuple(num1,num2):
    print(num1,num2)
    # return num1+num2
res=reduce(doubleTuple,add)
print(res)
#2
from functools import reduce
name=["abishek","hansikaaa","arjun","surya","jo","haaritha"]
def maxlen(f1,f2):
    if len(f1)>len(f2):
        return f1
    return f2
res=reduce(maxlen,name)
print(res)
#recursion

def a(n1):
    if n1>5:
        return 0
    print(n1)
    a(n1+1)
a(1)
#
# #ex2
# n=1
# def a(n1):
#     global n
#     print(n)
#     if n1==n:
#         return 0
#     n+=1
#     a(n1)
# a(5)

#factorial

def fact(num):
    if num==1:
        return 1
    return num * fact(num-1)
    # print(a(n1-1*n1))
print(fact(4))
#sum of list
l=[2,4,5,6,7]
def sumLi(nums,index):
    if (index==len(nums)):
        return 0
    return nums[index]+sumLi(nums,index+1)
print(sumLi((l),0))
#ex2
def sumLi(num,sp):
    print(sp)
    if (num==sp):
        return num
    return sumLi(num, sp+1)
print(sumLi(5,1))
