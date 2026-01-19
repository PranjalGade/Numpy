import numpy as np
var1=np.array([2,3,4])                       #1d array
var2=np.array([5,6,7])
arr=np.concatenate((var1,var2))
print(arr)

print()

vr1=np.array([[1,2],[3,4]])                 #2d array
vr2=np.array([[5,6],[7,8]])
ar=np.concatenate((vr1,vr2),axis=0)
print(ar)

print()

var_1=np.array([2,3,4])                       #1d array using stack
var_2=np.array([5,6,7])
arr_=np.stack((var1,var2),axis=0)
arr_1=np.hstack((var1,var2))       #rows
arr_2=np.vstack((var1,var2))      #columns
arr_3=np.dstack((var1,var2))      #height

print(arr_)
print(arr_1)
print(arr_2)
print(arr_3)

#split 

var=np.array([1,2,3,4,4,7])
var1=np.array([[3,4,5],[6,7,8]])
ar1=np.array_split(var1,1)
print(ar1)