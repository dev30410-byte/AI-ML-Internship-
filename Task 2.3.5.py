import numpy as np
board =np.zeros((5,5),dtype=int)#array
board[::2,::2]=1
board[1::2,1::2]=1
print(board)