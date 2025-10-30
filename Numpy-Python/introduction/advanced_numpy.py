# MODIFYING ARRAY 
# for 1d arrays
# import numpy as np         
# arr = np.array([1,2,3,4,5,6])
# print(arr)
# new_arr = np.insert(arr,3,[37],axis=None)
# print(new_arr)




# for 2d arrays

# import numpy as np                 
# arr = np.array([[1,2,3],
#                 [4,5,6]])
# print(arr)
# new_arr = np.insert(arr,1,[7,8,9],axis=0)
# print(new_arr)


# APPEND

# import numpy as np                  
# arr = np.array([10,30,40])
# print(arr)
# new_arr =np.append(arr,[52,49,87])
# print(new_arr)



# CONCENTONATE

# import numpy as np                  
# arr1 = np.array([10,30,40])
# arr2 = np.array([20,50,60])
# print(arr1)
# print(arr2)
# new_arr =np.concatenate((arr1,arr2))
# print(new_arr)

# DELETE
# 1d
# import numpy as np                  
# arr = np.array([10,30,40])
# print(arr)
# new_arr =np.delete(arr,[1],axis=None)
# print(new_arr)

# 2d


# import numpy as np                  
# arr = np.array([[10,30,40],
#                 [20,50,60]])
# print(arr)
# new_arr =np.delete(arr,[1],axis=0)
# print(new_arr)


# stacking

# import numpy as np                  
# arr1 = np.array([10,30,40])
# arr2 = np.array([20,50,60])

# print(np.vstack((arr1,arr2)))
# print(np.hstack(((arr1,arr2))))

# spliting

import numpy as np               
arr = np.array([1,2,3,4,5,6])
arr2 = np.array([[1,2,3],
                 [4,5,6]])
print(np.split(arr,2))
print(np.hsplit(arr,2))
print(np.vsplit(arr2,2))

