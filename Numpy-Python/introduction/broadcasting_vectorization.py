# BROADCASTING QUESTIONS USED FOR SHAPES

# import numpy as np                 
# price dicount final_price
# price = np.array([100,200,300])
# discount = 10

# final_price = price - (price * discount/100)
# print(final_price)

# vectorization how shapes can be added

# import numpy as np             
# arr = np.array([100,200,300])
# result = arr * 2
# result_1 = arr + 50
# print(result)
# print(result_1)

# 2d to 1d 

# import numpy as np              
# arr = np.array([[1,2,3],[4,5,6]])
# vector = np.array([5,7,12])

# result = arr + vector
# print(result)

# INCOMPATIBLE SHAPES

# import numpy as np            
# arr = np.array([[1,2,3],[4,5,6]])
# vector = np.array([1,2])
# result = arr + vector
# print(result)

# VECTORIZATION USED FOR MATRIX MULTIPLICATIONS AND OPERATIONS FASTER THAN LOOPS 100X

# import numpy as np        
# arr = np.array([10,20,30])
# multiplied = arr * 3
# print(multiplied)


# HANDLING MISSING VALUES
# #to check the missing value is there or not 
# import numpy as np              
# arr = np.array([1,2,np.nan,4,5,np.nan])
# print(np.isnan(arr))

# to put specific value in nan 

# import numpy as np              
# arr = np.array([1,2,np.nan,4,5,np.nan])
# print(np.nan_to_num(arr))
# print(np.nan_to_num(arr,nan=37))


# to check infinity value in array

import numpy as np                
arr = np.array([1,2,np.inf,4,-np.inf,6])
print(np.isinf(arr))
# to replace infinity values with num
cleaned_arr = np.nan_to_num(arr,posinf=100,neginf=-90)
print(cleaned_arr)
