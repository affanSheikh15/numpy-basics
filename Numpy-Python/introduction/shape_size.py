# SIZE AND SHAPE

# import numpy as np                  
# arr = np.array([[1,2,3],
#                 [4,5,6]])
# print(arr.shape)
# print(arr.size)

# TO FIND WHICH DIMENSION

# import numpy as np                  
# arr = np.array([[1,2,3],
#                  [4,5,6]])
# arr_2 = np.array([1,2,3,4,5,6])
# arr_3 = np.array([[[1,2],[3,4],[5,6],[7,8]]])
# print(arr.ndim)
# print(arr_2.ndim)
# print(arr_3.ndim)

#TO CHECK DATATYPE AND NEWTYPE

# import numpy as np          
# arr = np.array([1,2,3.8,4,5.7,6])
# print(arr.dtype)
# conv = arr.astype(int)
# print(conv)
# print(conv.dtype)

# NO NEED FOR LOOP FOR OPERATORS CALCULATIONS

import numpy as np         
arr = np.array([15,30,60])

print(arr + 4)
print(arr * 3)
print(arr / 9)

