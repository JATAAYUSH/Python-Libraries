import numpy as np
grid = np.array([[1,2,3],[4,5,6]])
print(grid.shape) #shape of array
print(grid.size) #size of array
#dimentions of array
arr_1d = np.array([1,2,3])
arr_2d = np.array([[1,2,3],[4,5,6]])
arr_3d = np.array([[[1,2,3],[4,5,6]],[[1,2,3],[4,5,6]]])
print(arr_1d.ndim,arr_2d.ndim,arr_3d.ndim)
#data type of array
print(grid.dtype) 

# changinging of datatype(type casting) 
arr1 = np.array([1.2,11.3])
arr2 = np.array(['11','123'])
print(arr1.astype(int)) 
print(arr2.astype(int)) 

#maths
arrm = np.array([1,2,3,4,5]) 
print(arrm+5)
print(arrm*5)
print(arrm**2)

#agrigation function
print(np.sum(arrm))
print(np.mean(arrm))
print(np.min(arrm))
print(np.max(arrm))
print(np.std(arrm))
print(np.var(arrm))
print(np.average(arrm))

#Indexing
IS = np.array([1,2,3,4,5,6,7,8,9])
print(IS[0])
print(IS[-1])

#Slicing[start:end:step]
print(IS[0:5:2])
print(IS[5:0:-2])
print(IS[0:-1])
print(IS[:-1])
print(IS[0: ])
print(IS[::1])
print(IS[::-1])
 
 #fancy indexing - selecting multiple element
print(IS[[1,5,8]])

#boolean masking
print(IS[IS>7])
print(IS[IS % 2 == 0])
print(IS[IS % 2 != 0])

#Reshape 1D to 2D: it does not create copy only view
print(IS.reshape(3,3))
#2D to 1D ravel() , flatten() -> copy
arr = np.array([[1,2,3],[4,5,6],[7,8,9]])
print(arr)
print(arr.ravel()) # -> view
print(arr)
print(arr.flatten()) #-> copy
print(arr)