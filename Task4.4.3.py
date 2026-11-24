import numpy as np
arr=np.array([34,-5,0,-8,99,47,-1])
nagative=arr[arr<0]
print("Negative numbers in the array:",nagative)    
arr[arr<0]=np.abs(arr[arr<0])
print("Array after replacing negative numbers with their absolute values:",arr)