import numpy as np 
#scalar arithmetic
array = np.array([1,2,3])
print(array+1)
print(array-2)
print(array*3)
print(array/4)
print(array**5) #** represents power

#vectorized math functions
print(np.sqrt(array))
arrayTwo= np.array([4.09,6.08,7.77])
print(np.round(arrayTwo))
print(np.floor(arrayTwo))
print(np.ceil(arrayTwo))
print(np.pi) #returns upto 10 decimal places

#Area using given radii
radii = np.array([1,2,3])
print(np.pi * radii**2)