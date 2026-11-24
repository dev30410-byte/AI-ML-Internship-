#Create a 4×4 matrix of zeros and then set the diagonal elements to 1 (without using np.eye). Hint: use indexing with range(). 
import numpy as np
m=np.zeros((4,4))
for i in range(4):
    m[i,i]=1
print(m)