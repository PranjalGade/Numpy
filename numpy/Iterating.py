import numpy as np
var=np.array([1,2,3,4,5,6])                      #1d array
for i in var:
    print(i)

    print()

var1=np.array([[2,3,4],[4,5,6]])                   #2d array
for j in var1:
    print(j)
for k in var1:
    for l in k:
        print(l)

        print()


var2=np.array([[[1,2,3],[4,5,6],[6,7,8]]])              #3d  array
for i in var2:
    for j in i:
        for k in j:
            print(k)

