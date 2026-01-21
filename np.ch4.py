import numpy as np
# array insertion np.insert(array,idx,val,axis=None) 
#axis 0 mean vertical
#axis 1 mean horizontal
arr1D = np.array([10,20,30,40,50]) #1D
print(arr1D)
new1D = np.insert(arr1D,2,100)
print(new1D)
arr2D = np.array([[20,30],[40,50]]) #2D
print(arr2D)
new2D = np.insert(arr2D,1,[2,3],axis=0)
print(new2D)

#Append
aparr = np.array([10,20,30,40,50])
naprr = np.append(aparr,[60,70,80])
print(naprr)

#Concatinate:
arr1 = np.array([1,2])
arr2 = np.array([3,4])
a1a2 = np.concatenate((arr1,arr2),axis=0)
print(a1a2) 

#Removing element
rarr1 = np.delete(arr1,1)
print(rarr1)
rarr2 = np.delete(arr2D,1,axis=0)
print(rarr2)
rarr2 = np.delete(arr2D,1,axis=1)
print(rarr2)

# merge arrays 
arr1 = np.array([1,2,3,4])
arr2 = np.array([4,5,6,7])

# print(np.vstack((arr1,arr2))) #verticaly
# print(np.hstack((arr1,arr2))) #horizontaly

#split
print(np.split(arr1,2))
arr1 = np.array([[1,2,3,4],[5,6,7,8]])
print(np.hsplit(arr1,2)) #for 2d 
print(np.vsplit(arr1,2)) #for 2d 

#Broadcasting - expand smaller to larger
prices = np.array([100,200,300])
pricess = np.array([100,200,300])
discount = 10
final_price = prices - (prices * discount/100)
print(final_price)
print(prices*10)
print(pricess*prices)

#vectorization - can apply on entire array 
list1 = np.array([1,2,3])
list2 = np.array([4,5,6])
print(list1+list2)
print(list1*list2)

#  handling missing  values
arr = np.array([1,2,np.nan,4,np.nan,5,6])
print(np.isnan(arr))
# to change nan with something
clear_arr = np.nan_to_num(arr, nan = 10)
clear_arr = np.nan_to_num(arr,)
print(clear_arr)

# to handle infinite number
arr = np.array([1,2,np.inf,4,-np.inf,5,6])
print(np.isinf(arr))
not_inf = np.nan_to_num(arr,posinf = 10,neginf = -10)
print(not_inf)