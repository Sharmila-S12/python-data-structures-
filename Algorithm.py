#3types sorting,searching,graph
#2complexity time-,space-memory req by algo to store variables(fixedpart,variable)
#for 1 for loop n times time complexity
# n=len(l)

#( for x in range(0,n):
#     for y in range(0,n,2))time complexity o(nlog(n))

# ( for x in range(0,n):
#     for y in range(0,n)) tc=n*n

# ( for x in range(0,n):
#     for y in range(0,n,2))
arr=[39,12,28,90,1,3,55,34,21]
print("unsorted list is :",'\n',arr)
n = len(arr)
for i in range(n):
    for j in range(n-i-1):
        if arr[j]>arr[j+1]:
           arr[j],arr[j+1]=arr[j+1],arr[j]
# arr=[39,12,28,90,1,3,55,34,21]
print("sorted list is:")
print(arr)
# def bubble_sort(arr):
#     n=len(arr)
# for i in range(n):
#     for j in range(n-i-1):
#         if arr[j]>arr[j+1]:
#            arr[j],arr[j+1]=arr[j+1],arr[j]
# arr=[39,12,28,90,1,3,55,34,21]
# bubble_sort(arr)
# print(arr)

#searching linear o(n),binary o(log(n))
#linear
l=list(map(int,input().split()))
target=4
ispresent=False
for i in l:
    if(target==i):
        print('target present in the list ')
        ispresent=True
        break
if(not ispresent): print("target not present")
#binary
def binary(list1,target):
    low=0
    high=len(list1)-1
    mid=0
    while low<=high:
        mid=(high+low)//2
        if list1[mid]<target:
            low=mid+1
        elif list1[mid]>target:
            high=mid-1
        else:
            return mid
    return-1
#initial list1
list1=[1,2,3,4,5,6,7,8,9,10]
target=111
result=binary(list1,target)
if result != -1:
    print("element is present at index",result)
else:
    print("element is not present in list1")