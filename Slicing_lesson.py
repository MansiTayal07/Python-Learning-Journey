import numpy as np 
array = np.array([[1,2,3],
                 [4,5,6],
                 [7,8,9]])
#array[start:end:step]
print(array[0])
print(array[-1])
print(array[0:2])
print(array[0:3:2])
print(array[::2])
print(array[::-1]) #reversed rows
print(array[::-2])
print(array[:,0]) #array[rows,columns]