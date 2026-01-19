import numpy as np
arr=np.array([1,2,3,4])     #1D array
print(arr)
print(arr.ndim)       #for checking dimensioan of an array

a=np.array([[2,3,4],[3,2,4]])       #2D array
print(a)
print(a.ndim)


#creating higher dimensional array
ar=np.array([1,2,3,4,5],ndmin=10)
print(ar)
print(ar.ndim)


l=[]                     #list into array conversion
for i in range(1,5):
    int_1=int(input("Enter:"))
    l.append(int_1)
print(np.array(l))