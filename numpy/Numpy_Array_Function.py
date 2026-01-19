import numpy as np
var=np.array([2,3,4,6,3,6,7,8,3,5,9])
x=np.where(var == 3)             #search array
print(x)

var1=np.array([1,2,3,4,5,6,7,8,9])
x1=np.searchsorted(var1,5,side="right")             #search sorted array
print(x1)


var2=np.array(["g","d","o","a","i"])           #sort array
print(np.sort(var2))

var3=np.array([6,8,3,9])
f=[True,False,False,True]
new_a=var3[f]
print(new_a)