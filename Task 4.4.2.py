import numpy as np
m=np.random.randint(0,100,size=(4,4))
rev =m[:,::-1]
print("Original matrix:",m)
print("Reversed matrix:",rev)