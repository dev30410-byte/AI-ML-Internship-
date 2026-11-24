import numpy as np
scores=np.random.randint(0,101,size=10)
grades=np.where(scores>=80,'A',np.where(scores>=60,'B','C'))
print("Scores:",scores)
print("Grades:",grades)