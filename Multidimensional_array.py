import numpy as np 
array = np.array('1')
arrayTwo = np.array([[1,2,3],
                     [4,5,6],
                     [8,9,0]])
arrayThree = np.array([[[1,2,3],[4,5,6],[8,9,0]],
                       [[1,2,3],[4,5,6],[8,9,0]],
                       [[1,2,3],[4,5,6],[8,9,0]]])
print(array.ndim)
print(arrayTwo.ndim)
print(arrayThree.ndim)
#If list has three lists then all list in the same array must have the same number of elements , inorder to maintain homogienity else error would come.
print(arrayThree.shape)
print(arrayThree[1][2][2]) #second row, third element, third digit
print(arrayThree[1,1,0])
word= arrayThree[1,1,1] + arrayThree[0,0,1]
print(word)