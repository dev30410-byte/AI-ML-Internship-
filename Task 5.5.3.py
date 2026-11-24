#  Given a 4×5 matrix of random integers 1–50, find: overall sum, row-wise max, column wise mean, and the index of the global minimum. 

import numpy as np 

arr =np.random.randint(1,50,size=(4,5))
a = arr.sum()
print(arr)

print("Overall Sum of matrix is : ", a)