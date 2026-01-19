#Indexing :
import numpy as np
arr=np.array([2,3,4,1])
arr1=np.array([[1,7,5,4],[5,3,7,5]])
arr2=np.array([[[1,2,3,4],[5,7,8,6],[9,8,7,4]]])
print(arr[-1])
print(arr1[0,2])
print(arr2[0,1,2])

print()

#Slicing : 
var=np.array([1,2,3,4,5])
print(var)
print("2 to 5:",var[2:])
print("till end 5:",var[:5])
print("start from 1:",var[1:])
print("stop:",var[::2])