# BASIC OPERATIONS HAI YEH

# import numpy as np  
# arr = np.array([10,15,26,40,50,68])

# print(np.sum(arr))
# print(np.mean(arr))
# print(np.median(arr))
# print(np.min(arr))
# print(np.max(arr))
# print(np.std(arr))
# print(np.var(arr))

# import numpy as np                  
# arr = np.array([10,20,30,40,50,60])
# print(arr[1:4])
# print(arr[:3])
# print(arr[1:6:2])
# print(arr[::2])
# print(arr[::-1])

#FANCY INDEXING
# print(arr[[0,1,5]])

#BOOLEAN MASKING AND FILTERIN CONDITIONS REQUIRED HOTI

# print(arr[arr > 25])

# import numpy as np 
                 
# arr = np.array([1,2,3,4,5,6])
# reshape_arr = arr.reshape(2,3)#2D
# print(reshape_arr)
# d_1 = arr.reshape(3,2)#MULTI
# print(d_1)



# TO CHANGE DIMENSION INTO 1D

import numpy as np         
arr = np.array([[1,2,3],
                [4,5,6]])
print(arr.ravel())      # VIEW CHANGE
print(arr.flatten())        # DATA COPY