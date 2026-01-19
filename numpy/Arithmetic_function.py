import numpy as np

var=np.array([1,2,3,4,5])
np.random.shuffle(var)                      #shuffle func
print(var)

var1=np.array([3,5,2,4,3,2,6,5])
x=np.unique(var1,return_index=True,return_counts=True)              #unique func
print(x)

var2=np.array([1,2,3,4,5])
y=np.resize(var2,(3,2))                                #resize func
print(y)

print(y.flatten())            #flatten func
print(y.ravel())            #ravel func