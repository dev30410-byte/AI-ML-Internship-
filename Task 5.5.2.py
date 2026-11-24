import numpy as np
#create 10 random values (from a normal distribution with non-zero mean and std)
x  = np.random.normal(loc=50, scale=15, size=10)
#Z-score normalization: subtract the mean and divide by the standard deviation
z=(x - x.mean()) / x.std()
print("Original Mean:",x.mean())
print("Original Standard Deviation:",x.std())
print("normalized mean :",z.mean())
print("normalized standard deviation:",z.std()) 
#Mean is only approximately 0 due to floating point errors,so use np.isclose
print("mean ~0:",np.isclose(z.mean(),0))
print("std ~1:",np.isclose(z.std(),1))