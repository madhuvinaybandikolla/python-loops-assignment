import numpy as np
import time

# Task 1: Create an Array and Basic Math
print("=" * 50)
print("TASK 1: Temperature Data Processing")
print("=" * 50)

# 1. Create NumPy array with temperatures in Celsius
temps_celsius = np.array([22, 25, 28, 24, 26])

# 2. Convert to Fahrenheit using vectorized operation
temps_fahrenheit = temps_celsius * 1.8 + 32

# 3. Print both arrays
print("Celsius:", temps_celsius)
print("Fahrenheit:", temps_fahrenheit)

# 4. Calculate average temperature in Fahrenheit
avg_fahrenheit = np.mean(temps_fahrenheit)
print(f"Average Fahrenheit: {avg_fahrenheit:.1f}")
print()


# Task 2: Array Shape and Statistics
print("=" * 50)
print("TASK 2: Array Shape and Statistics")
print("=" * 50)

# Create the test scores array
scores = np.array([85, 90, 78, 92, 88, 76, 95, 82, 89, 91, 87, 84])

# 1. Print the shape
print("Shape:", scores.shape)

# 2. Find total number of elements
print("Total elements:", scores.size)

# 3. Calculate highest score
highest = np.max(scores)
print("Highest score:", highest)

# 4. Calculate lowest score
lowest = np.min(scores)
print("Lowest score:", lowest)

# 5. Calculate range
range_scores = highest - lowest
print("Range:", range_scores)
print()


# Task 3: Performance Comparison
print("=" * 50)
print("TASK 3: Performance Comparison")
print("=" * 50)

# 1. Create NumPy array
np_array = np.arange(1, 50001)

# 2. Create Python list
py_list = list(range(1, 50001))

# 3. Time NumPy sum
start_time = time.time()
np_sum = np.sum(np_array)
np_time = time.time() - start_time

# 4. Time Python sum
start_time = time.time()
py_sum = sum(py_list)
py_time = time.time() - start_time

# 5. Print results
print(f"NumPy sum: {np_sum}")
print(f"Python sum: {py_sum}")
print(f"NumPy time: {np_time:.4f} seconds")
print(f"Python time: {py_time:.4f} seconds")

# 6. Calculate speed factor
speed_factor = py_time / np_time
print(f"NumPy is {speed_factor:.1f}x faster")
print()

print("=" * 50)
print("All tasks completed successfully!")
print("=" * 50)