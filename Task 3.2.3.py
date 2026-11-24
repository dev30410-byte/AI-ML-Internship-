import numpy as np
def describe(arr):
    arr=np.asarray (arr)
    print("ndim",arr.ndim)          #Ndim
    print("shape",arr.shape)        #Shape
    print("size",arr.size)          #size
    print("dtype",arr.dtype)        #data type
    print("itemsize",arr.itemsize)  #size of each element in bytes
    print("nbytes",arr.nbytes)      # total memory in bytes.
describe(np.ones((4,3,2)))