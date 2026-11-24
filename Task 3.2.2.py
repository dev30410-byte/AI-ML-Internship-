import numpy as np
a=np.arange(10,dtype=np.int64)
b=a.astype(np.float32)
print("int 64 nbyte ",a.nbytes)        #80
print("float 32 nbyte ",b.nbytes)       #40