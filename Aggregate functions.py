import numpy as np 
#Aggregate function summarize data and typically return a single value
array = np.array([[1,2,3,4,5],
                 [6,7,8,9,10]])
print(np.sum(array))
print(np.mean(array))
print(np.std(array)) #Standard Deviation
print(np.var(array)) #Variance = (Standard Deviation)^2
print(np.min(array))
print(np.max(array))
print(np.argmin(array)) #argmin = Arguement Minimum = index of minimum element
print(np.argmax(array)) #ardmax = Arguement Maximum = index of maximum element
print(np.sum(array , axis = 0)) #Sum of coloumns
print(np.sum(array , axis = 1)) #Sum of rows 
