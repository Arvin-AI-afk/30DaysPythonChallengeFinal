# Day 24: 30 Days Of Python Programming

print('IMPORTING NUMPY')
# How to import numpy
import numpy as np
# How to check the version of the numpy package
print('numpy:', np.__version__)
# Checking the available methods
print(dir(np))
print('')

print('CREATING NUMPY ARRAY USING LIST')
# Creating int numpy arrays
# Creating python list
python_list = [1, 2, 3, 4, 5]
# Checking data types
print('Type:', type(python_list))                                                   # Type: <class 'list'>
# Python list
print(python_list)                                                                  # [1, 2, 3, 4, 5]
# Creating two dimensional list
two_dimensional_list = [[0, 1, 2], [3, 4, 5], [6, 7, 8]]
# Python two dimensional list
print(two_dimensional_list)                                                         # [[0, 1, 2], [3, 4, 5], [6, 7, 8]]
# Creating Numpy(Numerical Python) array from python list
numpy_array_from_list = np.array(python_list)
# Checking data types
print('Type:', type(numpy_array_from_list))                                         # Type: <class 'numpy.ndarray'>
# Python numpy array from list
print(numpy_array_from_list)                                                        # [1 2 3 4 5]
print('')

print('CREATING FLOAT NUMPY ARRAYS')
# Creating a float numpy array from list with a float data type parameter
# Python list
python_list_two = [1, 2, 3, 4, 5]
# Creating float Numpy(Numerical Python) array from python list
numpy_array_from_list_two = np.array(python_list_two, dtype=float)
# Python float numpy array from list
print(numpy_array_from_list_two)                                                    # [1. 2. 3. 4. 5.]
print('')

print('CREATING BOOLEAN NUMPY ARRAYS')
# Creating a boolean a numpy array from list
numpy_bool_array = np.array([0, 1, -1, 0, 0], dtype=bool)
# Python boolean numpy array from list
print(numpy_bool_array)                                                             # [False  True  True False False]
print('')

print('CREATING MULTIDIMENSIONAL ARRAY USING NUMPY')
# A numpy array may have one or multiple rows and columns
two_dimensional_list = [[0, 1, 2], [3, 4, 5], [6, 7, 8]]
numpy_two_dimensional_list = np.array(two_dimensional_list)
print('Type:', type(numpy_two_dimensional_list))                                    # Type: <class 'numpy.ndarray'>
print(numpy_two_dimensional_list)                                                   # [[0 1 2] [3 4 5] [6 7 8]]
print('')

print('CONVERTING NUMPY ARRAY TO LIST')
# We can always convert an array back to a python list using tolist().
np_to_list = numpy_array_from_list.tolist()
print('Type:', type(np_to_list))                                                    # Type: <class 'list'>
print('one dimensional array:', np_to_list)                                         # one dimensional array: [1, 2, 3, 4, 5]
print('two dimensional array:', numpy_two_dimensional_list.tolist())                # two dimensional array: [[0, 1, 2], [3, 4, 5], [6, 7, 8]]
print('') 
 
print('CREATING NUMPY ARRAY FROM TUPLE')
# Numpy array from tuple
# Creating tuple in Python
python_tuple = (1, 2, 3, 4, 5)
print('Type:', type(python_tuple))                                                  # Type: <class 'tuple'>
print('python_tuple:', python_tuple)                                                # python_tuple: (1, 2, 3, 4, 5)

# Array from tuple
numpy_array_from_tuple = np.array(python_tuple)
print('Type:', type(numpy_array_from_tuple))                                        # Type: <class 'numpy.ndarray'>
print('numpy_array_from_tuple:', numpy_array_from_tuple)                            # numpy_array_from_tuple: [1 2 3 4 5]
print('')

print('SHAPE OF NUMPY ARRAY')
# The shape method provide the shape of the array as a tuple. The first is the row and the second is the column. If the array is just one dimensional it returns the size of the array.
nums = np.array([1, 2, 3, 4, 5])
print(nums)                                                                         # [1 2 3 4 5]
print('shape of nums:', nums.shape)                                                 # shape of nums: (5,)
print(numpy_two_dimensional_list)                                                   # [[0 1 2] [3 4 5] [6 7 8]]
print('shape of numpy_two_dimensionnal_list:', numpy_two_dimensional_list.shape)    # shape of numpy_two_dimensionnal_list: (3, 3)
three_by_four_array = np.array([[0, 1, 2, 3], [4, 5, 6, 7], [8, 9, 10, 11]])
print(three_by_four_array.shape)                                                    # shape of numpy_two_dimensionnal_list: (3, 3)
print('')

print('DATA TYPE OF NUMPY ARRAY')
# Type of data types: str, int, float, complex, bool, list, None
int_lists = [-3, -2, -1, 0, 1, 2, 3]
int_array = np.array(int_lists)
float_array = np.array(int_lists, dtype=float)

print(int_array)                                                                     # [-3 -2 -1  0  1  2  3]
print(int_array.dtype)                                                               # int64
print(float_array)                                                                   # [-3. -2. -1.  0.  1.  2.  3.]
print(float_array.dtype)                                                             # float64
print('')

print('SIZE OF A NUMPY ARRAY')
# In numpy to know the number of items in a numpy array list we use size
numpy_array_from_list = np.array([[1, 2, 3, 4, 5]])
two_dimensional_list = np.array([[0, 1, 2], [3, 4, 5], [6, 7, 8]])
print('The size:', numpy_array_from_list.size)                                       # The size: 5
print('The size:', two_dimensional_list.size)                                        # The size: 9
print('')

print('MATHEMATICAL OPERATIONS USING NUMPY')
# NumPy array is not like exactly like python list. To do mathematical operation in Python list we have to loop through the items but numpy can allow to do any mathematical operation without looping. Mathematical Operation:
# Addition (+)
# Subtraction (-)
# Multiplication (*)
# Division (/)
# Modules (%)
# Floor Division (//)
# Exponential (**)

# Addition
print('Addition')
numpy_array_from_list = np.array([1, 2, 3, 4, 5])
print('original array:', numpy_array_from_list)                                      # original array: [1 2 3 4 5]
ten_plus_original = numpy_array_from_list + 10
print(ten_plus_original)                                                             # [11 12 13 14 15]

# Subtraction
print('Subtraction')
numpy_array_from_list = np.array([1, 2, 3, 4, 5])
print('original array:', numpy_array_from_list)                                      # original array: [1 2 3 4 5]
ten_minus_orignal = numpy_array_from_list - 10
print(ten_minus_orignal)                                                             # [-9 -8 -7 -6 -5]

# Multiplication
print('Multiplication')
numpy_array_from_list = np.array([1, 2, 3, 4, 5])
print('original array:', numpy_array_from_list)                                      # original array: [1 2 3 4 5]
ten_times_original = numpy_array_from_list * 10
print(ten_times_original)                                                            # [10 20 30 40 50]

# Division
numpy_array_from_list = np.array([1, 2, 3, 4, 5])
print('original array:', numpy_array_from_list)                                      # original array: [1 2 3 4 5]
ten_divided_by_original = numpy_array_from_list / 10
print(ten_divided_by_original)                                                       # [0.1 0.2 0.3 0.4 0.5]

# Modulus
print('Modulus')
# Modulus: Finding the remainder
numpy_array_from_list = np.array([1, 2, 3, 4, 5])
print('original array:', numpy_array_from_list)                                      # original array: [1 2 3 4 5]
three_modulus_orignal = numpy_array_from_list % 3
print(three_modulus_orignal)                                                         # [1 2 0 1 2]

# Floor Division
print('Floor Division')
# Floor division: the division result without remainder
numpy_array_from_list = np.array([1, 2, 3, 4, 5])                                    # original array: [1 2 3 4 5]
print('original array:', numpy_array_from_list)
ten_floor_division_original = numpy_array_from_list // 10
print(ten_floor_division_original)                                                   # [0 0 0 0 0]

# Exponential is finding some number the power of another:
print('Exponential')
numpy_array_from_list = np.array([1, 2, 3, 4, 5])
print('original array:', numpy_array_from_list)                                      # original array: [1 2 3 4 5]
two_exponent_original = numpy_array_from_list ** 2
print(two_exponent_original)                                                         # [ 1  4  9 16 25]
print('')

print('CHECKING DATA TYPES')
# Int numbers and Float numbers
numpy_int_arr = np.array([1, 2, 3, 4])
numpy_float_arr = np.array([1.1, 2.0, 3.2])
numpy_bool_arr = np.array([-3, -2, 1, 0, 1, 2, 3], dtype='bool')

print(numpy_int_arr.dtype)                                                           # int64
print(numpy_float_arr.dtype)                                                         # float64
print(numpy_bool_arr.dtype)                                                          # bool
print('')

print('CONVERTING TYPES')
# We can convert the data types of numpy array
# 1. Int to Float
print('Int to Float')
numpy_int_arr = np.array([1, 2, 3, 4], dtype='float')
print(numpy_int_arr)                                                                 # [1. 2. 3. 4.]

# 2. Float to Int
print('Float to Int')
numpy_float_arr = np.array([1., 2., 3., 4.], dtype='int')
print(numpy_float_arr)                                                               # [1 2 3 4]

# 3. Int to Boolean
print('Int to Boolean')
numpy_bool_arr = np.array([-3, -2, -1, 0, 1, 2, 3], dtype='bool')
print(numpy_bool_arr)                                                                # [ True  True  True False  True  True  True]

# 4. Int to String
print('Int to String')
numpy_string_arr = numpy_float_arr.astype('int').astype('str')
print(numpy_string_arr)                                                              # ['1' '2' '3' '4']
print('')

print('MULTI-DIMENSIONAL ARRAYS')
# Two Dimension Array
two_dimensional_array = np.array([(1, 2, 3), (4, 5, 6), (7, 8, 9)])
print('Type:', type(two_dimensional_array))                                          # Type: <class 'numpy.ndarray'>
print(two_dimensional_array)                                                         # [[1 2 3] [4 5 6] [7 8 9]]
print('Shape:', two_dimensional_array.shape)                                         # Shape: (3, 3)
print('Size:', two_dimensional_array.size)                                           # Size: 9
print('Data type:', two_dimensional_array.dtype)                                     # Data type: int64
print('')

print('GETTING ITEMS FROM A NUMPY ARRAY')
# 2 Dimension Array
two_dimension_array = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
first_row = two_dimensional_array[0]
second_row = two_dimension_array[1]
third_row = two_dimension_array[2]
print('First row:', first_row)                                                       # First row: [1 2 3]
print('Second row:', second_row)                                                     # Second row: [4 5 6]
print('Third row:', third_row)                                                       # Third row: [7 8 9]

first_column = two_dimension_array[:,0]
second_column = two_dimension_array[:,1]
third_column = two_dimension_array[:,2]
print('First column:', first_column)                                                 # First column: [1 4 7]
print('Second column:', second_column)                                               # Second column: [2 5 8]
print('Third column:', third_column)                                                 # Third column: [3 6 9]
print(two_dimension_array)
print('')

print('SLICING NUMPY ARRAY')
# Slicing in numpy is similar to slicing in python list
two_dimension_array = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
first_two_rows_and_columns = two_dimension_array[0:2, 0:2]
print(first_two_rows_and_columns)                                                    # [[1 2] [4 5]]
print('')

print('HOW TO REVERSE THE ROWS AND THE WHOLE ARRAY?')
print(two_dimension_array[::])                                                       # [[1 2 3] [4 5 6] [7 8 9]]
print('')

print('REVERSE THE ROW AND COLUMN POSITIONS')
two_dimension_array = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print(two_dimension_array[::-1, ::-1])                                               # [[9 8 7] [6 5 4] [3 2 1]]

print('HOW TO REPRESENT MISSING VALUES?')
print(two_dimension_array)                                                           # [[1 2 3] [4 5 6] [7 8 9]]
two_dimension_array[1, 1] = 55
two_dimension_array[1, 2] = 44
print(two_dimension_array)                                                           # [[ 1  2  3] [ 4 55 44] [ 7  8  9]]

# Numpy Zeroes
# numpy.zeros(shape, dtype=float, order='C')
numpy_zeroes = np.zeros((3,3), dtype=int, order='C')
print(numpy_zeroes)                                                                  # [[0 0 0] [0 0 0] [0 0 0]]

# Numpy Ones
numpy_ones =np.ones((3,3), dtype=int, order='C')
print(numpy_ones)                                                                    # [[1 1 1] [1 1 1] [1 1 1]]
twoes = numpy_ones * 2
print(twoes)                                                                         # [[2 2 2] [2 2 2] [2 2 2]]

# Reshape
# numpy.reshape(), numpy.flatten()
first_shape = np.array([(1, 2, 3), (4, 5, 6)])
print(first_shape)                                                                   # [[1 2 3] [4 5 6]]
reshaped = first_shape.reshape(3, 2)
print(reshaped)                                                                      # [[1 2] [3 4] [5 6]]

flattened = reshaped.flatten()
print(flattened)                                                                     # [1 2 3 4 5 6]

# Horizontal Stack
np_list_one = np.array([1, 2, 3])
np_list_two =  np.array([4, 5, 6])
print(np_list_one + np_list_two)                                                     # [5 7 9]
print('Horizontal Append:', np.hstack((np_list_one, np_list_two)))                   # Horizontal Append: [1 2 3 4 5 6]

# Vertical Stack
print('Vertical Append:', np.vstack((np_list_one, np_list_two)))                     # Vertical Append: [[1 2 3] [4 5 6]]
print('')

print('GENERATING RANDOM NUMBERS')
# Generate a random float number
random_float = np.random.random()
print(random_float)                                                                  # 0.5587930349711755

# Generate a random float number
random_floats = np.random.random(5)
print(random_floats)                                                                 # [0.07697049 0.47058404 0.5465321  0.63501738 0.178331  ]

# Generating a random integers between 0 and 10
random_int = np.random.randint(0, 11)
print(random_int)                                                                    # 2

# Generating a random integers between 2 and 11, and creating a one row array
random_int = np.random.randint(2, 10, size=4)
print(random_int)                                                                    # [9 7 9 3]

# Generating a random integers between 0 and 10
random_int = np.random.randint(0, 10, size=(3, 3))
print(random_int)                                                                    # [[0 7 5] [4 5 3] [0 5 5]]
print('')

print('GENERATING RANDOM NUMBERS')
# np.random.normal(mu, sigma, size)
normal_array = np.random.normal(79, 15, 80)
print(normal_array)
print('')

print('NUMPY AND STATISTICS')
import matplotlib.pyplot as plt
import seaborn as sns
sns.set_theme()
plt.hist(normal_array, color="grey", bins=50)
plt.show()

print('MATRIX IN NUMPY')
four_by_four_matrix = np.matrix(np.ones((4, 4), dtype=float))
print(four_by_four_matrix)                                                           # [[1. 1. 1. 1.] [1. 1. 1. 1.] [1. 1. 1. 1.] [1. 1. 1. 1.]]

np.asarray(four_by_four_matrix)[2] = 2
print(four_by_four_matrix)                                                           # [[1. 1. 1. 1.] [1. 1. 1. 1.] [2. 2. 2. 2.] [1. 1. 1. 1.]]
print('')

print('NUMPY numpy.arange()')
# What is Arrange?
# Sometimes, you want to create values that are evenly spaced within a defined interval. For instance, you want to create values from 1 to 10. You can use numpy.arrange() function.
# Creating list using range(starting, stop, step)
lst = range(0, 11, 2)
print(lst)                                                                           # range(0, 11, 2)

for l in lst:
    print(l)                                                                         # 0 2 4 6 8 10

# Similar to range arange numpy.arange(start, stop, step)
whole_numbers = np.arange(0, 20, 1)
print(whole_numbers)                                                                 # [ 0  1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19]

natural_numbers = np.arange(1, 20, 1)
print(natural_numbers)                                                               # [ 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19]

odd_numbers = np.arange(1, 20, 2)
print(odd_numbers)                                                                   # [ 1  3  5  7  9 11 13 15 17 19]

even_numbers = np.arange(2, 20, 2)
print(even_numbers)                                                                  # [ 2  4  6  8 10 12 14 16 18]
print('')

print('CREATING SEQUENCE OF NUMBERS USING LINSPACE')
# numpy.linspace()
# numpy.logspace() in Python with Example
# For instance, it can be used to create 10 values from 1 to 5 evenly spaced.
print(np.linspace(1.0, 5.0, num=10))                                                 # [1.         1.44444444 1.88888889 2.33333333 2.77777778 3.22222222 3.66666667 4.11111111 4.55555556 5.        ]

# not to include the last value in the interval
print(np.linspace(1.0, 5.0, num=5, endpoint=False))                                  # [1.  1.8 2.6 3.4 4.2]

# LogSpace
# LogSpace returns even spaced numbers on a log scale. Logspace has the same parameters as np.linspace.

# Syntax

# numpy.logspace(start, stop, num, endpoint)
print(np.logspace(2, 4.0, num=4))                                                    # [  100.           464.15888336  2154.43469003 10000.        ]

# To check the size of an array
x = np.array([1, 2, 3], dtype=np.complex128)                                         
print(x)                                                                             # [1.+0.j 2.+0.j 3.+0.j]
print(x.itemsize)                                                                    # 16

# Indexing and Slicing NumPy Array in Python
np_list = np.array([(1, 2, 3), (4, 5, 6)])
print(np_list)                                                                       # [[1 2 3] [4 5 6]]
print('First row:', np_list[0])                                                      # First row: [1 2 3]
print('Second row:', np_list[1])                                                     # Second row: [4 5 6]
print('First column:', np_list[:,0])                                                 # First column: [1 4]
print('Second column:', np_list[:,1])                                                # Second column: [2 5]
print('Third column:', np_list[:,2])                                                 # Third column: [3 6]
print('')

# Numpy Statistical Functions With Example
# NumPy has quite useful statistical functions for finding minimum, maximum, mean, median, percentile, standard deviation and variance, etc from given elements in the array. The functions are explained as follows - Statistical function numpy is equiped with the robust statistical function as listed below.
# Numpy Functions
# Min np.min()
# Mean np.mean()
# Median np.median()
# Varience
# Percentile
# Standard deviation np.std()
np_normal_dis = np.random.normal(5, 0.5, 100)
print(np_normal_dis)

# min, max, mean, median, sd
print('min:', two_dimension_array.min())                                             # min: 1
print('max:', two_dimension_array.max())                                             # max: 55
print('mean:', two_dimension_array.mean())                                           # mean: 14.777777777777779
print('sd:', two_dimension_array.std())                                              # sd:  18.913709183069525

print(two_dimension_array)
print('== Column ==')
print('Column with minimum:', np.amin(two_dimension_array, axis=0))                  # Column with minimum: [1 2 3]
print('Column with maximum:', np.amax(two_dimension_array, axis=0))                  # Column with maximum: [ 7 55 44]
print('== Row ==')
print('Row with minimum:', np.amin(two_dimension_array, axis=1))                     # Row with minimum: [1 4 7]
print('Row with maximum:', np.amax(two_dimension_array, axis=1))                     # Row with maximum: [ 3 55  9]
print('')

print('HOW TO CREATE REPEATING SEQUENCES?')
a = [1, 2, 3]

# Repeat whole of 'a' two times
print('Tile:', np.tile(a, 2))                                                        # Tile: [1 2 3 1 2 3]

# Repeat each element of 'a' two times
print('Repeat:', np.repeat(a, 2))                                                    # Repeat: [1 1 2 2 3 3]
print('')

print('HOW TO GENERATE RANDOM NUMBERS?')
# One random number between [0, 1]
one_random_num = np.random.random()
print(one_random_num)                                                                # 0.5494278051574707

# Random numbers between [0, 1] of shape 2, 3
r = np.random.random(size=[2, 3])
print(r)                                                                             # [[0.45764214 0.01192343 0.35605472] [0.17080905 0.79662964 0.20690848]]

print(np.random.choice(['a', 'e', 'i', 'o', 'u'], size = 10))                        # ['e' 'i' 'a' 'a' 'e' 'u' 'e' 'u' 'e' 'o']

# Random numbers between [0, 1] of shape 2, 2
rand = np.random.rand(2, 2)
print(rand)                                                                          # [[0.14013816 0.47315167] [0.18964402 0.38297779]]

# Random integers between [0, 10] of shape 2, 5
rand_int = np.random.randint(0, 10, size = [5, 3])
print(rand_int)                                                                      # [[9 3 0] [8 2 1] [1 4 3] [9 7 2] [8 5 0]]

from scipy import stats
np_normal_dis = np.random.normal(5, 0.5, 1000)                                       # mean, standard deviation, number of samples
print(np_normal_dis)
# min, max, mean, median, sd
print('min:', np.min(np_normal_dis))                                                 # min: 3.491854019671745
print('max:', np.max(np_normal_dis))                                                 # max: 6.788921930737735
print('mean:', np.mean(np_normal_dis))                                               # mean: 5.013211133176052
print('median:', np.median(np_normal_dis))                                           # median: 5.018603027831836
print('mode:', stats.mode(np_normal_dis))                                            # mode: ModeResult(mode=np.float64(3.491854019671745), count=np.int64(1))
print('sd:', np.std(np_normal_dis))                                                  # sd: 0.5118341591917878
plt.hist(np_normal_dis, color="grey", bins=21)
plt.show()
print('')

# numpy.dot(): Dot Product in Python using Numpy
# Dot Product
# Numpy is powerful library for matrices computation. For instance, you can compute the dot product with np.dot
# Syntax
# numpy.dot(x, y, out=None)

print('LINEAR ALGEBRA')
# 1. Dot Product
# Dot product: product of two arrays
f = np.array([1, 2, 3])
g = np.array([4, 5, 6])
# 1 * 4 + 2 * 5 + 3 * 6
print(np.dot(f, g))
print('')

print('NUMPY MATRIX MULTIPLICATION WITH np.matmul()')
# Matmul: matrix product of two arrays
h = [[1, 2], [3, 4]]
i = [[5, 6], [7, 8]]
# 1 * 5 + 2 * 7 = 19
# 1 * 6 + 2 * 8 = 22
# 3 * 5 + 4 * 7 = 43
# 3 * 6 + 4 * 8 = 50
print(np.matmul(h, i))

# Determinant 2 * 2 matrix
# 5 * 8 - 7 * 6 np.linalg.det(i)
print(np.linalg.det(i))

Z = np.zeros((8, 8))
Z[1::2, ::2] = 1
Z[::2, 1::2] = 1
print(Z)

new_list = [x + 2 for x in range(0, 11)]
print(new_list)

np_arr = np.array(range(0, 11))
print(np_arr + 2)

# We use linear equation for quantities which have linear relationship. Let's see the example below:
temp = np.array([1, 2, 3, 4, 5])
pressure = temp * 2 + 5
print(pressure)
plt.plot(temp, pressure)
plt.xlabel('Temperature in degree celcius')
plt.ylabel('Pressure in atm')
plt.title('Temperature vs Pressure')
plt.xticks(np.arange(0, 6, step=0.5))
plt.show()

# To draw the Gaussian normal distribution using numpy. As you can see below, the numpy can generate random numbers. To create random sample, we need the mean(mu), sigma(standard deviation), number of data points.
mu = 28
sigma = 15
samples = 100000
x = np.random.normal(mu, sigma, samples)
ax = sns.distplot(x)
ax.set(xlabel="x", ylabel="y")
plt.show()

# Summary
# To summarize, the main differences with python lists are:
# 1. Arrays support vectorized operations, while lists don't.
# 2. Once an array is created, you cannot change its size. You will have to create a new array or overwrite the existing one.
# 3. Every array has one and only one dtype. All items in it should be of that dtype.
# 4. An equivalent numpy array occupies much less space than a python list of lists.
# 5. Numpy arrays support boolean indexing.

# Exercises: Day 24
# 1. Repeat all the examples