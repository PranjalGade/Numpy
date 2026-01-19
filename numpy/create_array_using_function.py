import numpy as np

ar_zero=np.zeros(3)             #create 0's filled array
print(ar_zero)


ar_zero1=np.zeros((3,4))      #3d array
print(ar_zero1)

ar_zero1=np.ones((3,4))        #1's filled array
print(ar_zero1)

ar_emp=np.empty(2)            #empty array
print(ar_emp)

ar_rn=np.arange(6)            #range function
print(ar_rn)


ar_dia=np.eye(4)            #diagonal with 1's
print(ar_dia)

ar_lin=np.linspace(0,10,num=4)       #spaced linearily in array
print(ar_lin)