# Project: NumPy Comprehensive Practice
# Author: Yasir (Python Developer)
# Description: This file contains all foundational and advanced NumPy concepts for Data Science.

# Section 1: Basic Array Operations and Statistics
# Practice on mean, standard deviation, and array creation

import numpy as np
arr = np.arange(1,11)
print(arr)
print(arr*10)
print(arr.ndim)
print(arr.sum())
print(arr.min())
print(arr.max())
print(arr.std())
print(arr.mean())

matrix = np.array([
    [1, 2, 3], 
    [4, 5, 6]
])
print(matrix.sum())
print(matrix.shape)

# Section 2: Matrix Reshaping and 2D Indexing
# Changing data structure and accessing specific elements

arr1 = np.arange(1,13)
print(arr1)
matrix_A = arr1.reshape(3,4)
print(matrix_A)
num = matrix_A[1,2] #7
print(num)

# Section 3: Random Data Generation and Logical Filtering
# Extracting data based on specific conditions

line_spacing =  np.linspace(0,1,4)
print(line_spacing)
random_number = np.random.randint(1,50,15)
print(random_number)
greater_then = random_number[random_number > 25]
print(greater_then) 

# Section 4: Axis-based Calculations
# Performing Sum operations on Rows and Columns

matrix = np.arange(1,10)
matrix1 = matrix.reshape(3,3)
print(matrix1)
column_sum = matrix1.sum(axis=0)
print(column_sum)
row_sum =  matrix1.sum(axis=1)
print(row_sum)

# Section 5: Matrix Slicing and Corner Extraction
# Accessing sub-sections of a large matrix

large_matrix = np.arange(1,17).reshape(4,4)
print(large_matrix)
two_row = large_matrix[:2]
print(two_row)
last_column = large_matrix[:,-1]
print(last_column)
two_row = large_matrix[large_matrix % 2 == 0]
print(two_row)

# Section 6: Handling Missing Values (Data Cleaning)
# Identifying and replacing NaN (Not a Number) values with mean

data = ([10, 20, np.nan, 40]) 
print(np.isnan(data))
data1 =  np.nanmean(data)
print(data1)
data2 = np.where(np.isnan(data),data1,data)
print(data2)

# Section 7: Array Manipulation (Stacking and Splitting)
# Combining and dividing matrices vertically and horizontally

a = np.array([1, 2, 3]) 
b = np.array([4, 5, 6])
vertical_stock = np.vstack((a,b))
horizontal_stock = np.hstack((b,a))
print(vertical_stock)
print(horizontal_stock)
 
large_matrix = np.arange(1,17).reshape(4,4)
shape = np.vsplit(large_matrix,2)
print(shape) #row only 3 ho ge  

c = np.array([1, 2, 3])
d = c + 10
print(d)

marks1 = np.array([50, 60])
marks2 = np.array([70, 80])
vertical = np.vstack((marks1,marks2))
horizontal = np.hstack((marks1,marks2))
print(vertical)
print(horizontal)

part = np.arange(1,17).reshape(4,4)
corner = part[::3,::3]
print(corner)
print(corner.sum())

part1 = np.arange(1,21)
condition = part1[(part1 > 5) & (part1 < 15)]
print(condition)

a =np.array([10, 20]) 
b =np.array([30, 40])

c = np.vstack((a,b))
print(c)    


large_matrix = np.arange(1, 17).reshape(4, 4)
vertical_parts = np.hsplit(large_matrix, 2)
print(vertical_parts)

d = np.array([1, 2, 3, 4, 5])
e = d + 5
print(e)

number = np.arange(1,11)
odd_number =  number[number % 2 != 0]
print(f"Odd number : {odd_number}")

matrix3 = np.random.randint(1,50,9)
matrix4 = matrix3.reshape(3,3)
print(matrix4)
print(f"maximum : {matrix4.max()}")

# Section 8: Real-world Logic Scenarios
# Salary hike calculations and temperature monitoring logic

tempreture = np.array([32, 35, 40, 28, 30, 42, 38])
print(f"Tempreture : {tempreture}")
tempreture_mean =  tempreture.mean()
print(f"mean : {tempreture_mean}")
count =  tempreture[tempreture > 35]
print(f"length : {len(count)}")


salary = np.array([50000, 45000, 60000, 35000, 55000])
increase_salary =  salary * 1.10
print(f"salary increase : {increase_salary}")
Final_salary = np.where(salary  < 50000 , increase_salary + 5000, increase_salary)
print(f"Final_salary is : {Final_salary} ")

matrix8 = np.random.randint(1,100,12)
matrix4 = matrix8.reshape(4,3)
print(f"matrix4 : {matrix4}")
total = matrix4.sum(axis=1)
print(f"total : {total}")
print(f"maximum : {total.argmax()}")

# Section 9: Advanced Logic and Data Transformation
# Using clip to limit values and np.where for binary classification

array2 = np.array([10, 500, 30, -50, 80])
print(f"array2 : {array2}")
new_array = np.clip(array2,0,100)
print(f"new_array : {new_array}")
mean = np.mean(new_array)
print(f"mean : {mean}")
print(f"maximum : {new_array.argmax()}")
print(f"minimum : {new_array.argmin()}")

w1 = np.array([50, 120, 30, 85, 200])
w2 = np.array([40, 150, 60, 90, 180])
print(f"data type : {w1.dtype}")
vertical_stock = np.vstack((w1,w2))
print(f"vertical_stock : {vertical_stock}")
matrix = vertical_stock.reshape(5,2)
print(f"natrix : {matrix}")
ten = matrix * 0.90
print(f"ten : {ten}")
print(f"mean : {ten.mean()}")
sum = ten.sum(axis=1)
print(f"sum : {sum}")
clip = np.clip(sum,50,150)
print(f"clip : {clip}")
value_refresh = np.where(clip > 100,1,0)
print(f"value_refresh : {value_refresh}")
print(f"maximum argument : {value_refresh.argmax()}")
print(f"sort : {np.sort(value_refresh)}")