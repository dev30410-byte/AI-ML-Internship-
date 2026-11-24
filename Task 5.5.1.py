import numpy as np
A =np.random.randint(1,10,size=(3,3))
B =np.random.randint(1,5,size=(3,3))
prod=A*B
div=A/B
power=A**B
print("A:\n",A)
print("B:\n",B)
print("Product of A and B:\n",prod)
print("Division of A and B:\n",div)
print("A raised to the power of B:\n",power)    