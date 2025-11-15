import numpy as np
arr=np.array([[1,2,3,4,5]])
arr1=np.array([[1,2,3,4,5],[6,7,8,9,10]])
print(arr[::2])
#2
import numpy as np
arr1=np.array([1,2,3,4,5])
arr2=np.array([[1,2,3],[4,5,6]])
for i in arr1:
    print(i)

#3
import numpy as np
arr1=np.array([1,2,3,4,5])
arr2=np.array([[1,2,3],[4,5,6]])
for i in range(0,len(arr1)):
    print(i)

#4
import numpy as np
arr1=np.array([1,2,3,4,5])
arr2=np.array([[1,2,3],[4,5,6]])
for i in arr2:
    for j in i:
        print(i, end="")
    print()

#5
import numpy as np
arr1=np.array([1,2,3,4,5])
arr2=np.array([[1,2,3],[4,5,6]])
for i in (0, len(arr2)):
    for j in (0, len(arr2[0])):
        print(i,j, end="")
    print()
#6(row adding)



arr2=np.array([1,2,3],[4,5,6],[7,8,9])
for x in range(len(arr2)):
    sumArr=0
    for y in range(len(arr2[0])):
        sumArr+=arr2[x][y]
    print(sumArr)
