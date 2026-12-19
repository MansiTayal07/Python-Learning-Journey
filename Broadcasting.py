import numpy as np 
 #Conditions: 1)All dimensions should have the same size.
 #            2)One dimension has the size one.
 
array1=np.array([[1],[2],[3],[4]])
array2=np.array([[1,2,3,4]])
print(array1.shape)
print(array2.shape)
print(array1*array2)

#Multiplication Table
digits1 = np.array([[1,2,3,4,5,6,7,8,9,10]])
digits2  = np.array([[1],[2],[3],[4],[5],[6],[7],[8],[9],[10]]) 
print(digits1.shape)
print(digits2.shape)
print(digits1*digits2)
