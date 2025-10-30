import numpy as np
from collections import Counter

# Step 1: Get data input from the user
data = input("Enter numbers separated by commas: ")

# Step 2: Convert input into a NumPy array
try:
    numbers = np.array([float(i) for i in data.split(",")])
except ValueError:
    print("Please enter valid numbers only.")
    exit()

# Step 3: Compute statistics using NumPy functions
mean = np.mean(numbers)                   # Average value
median = np.median(numbers)               # Middle value when sorted
std_dev = np.std(numbers)                 # Spread of values
variance = np.var(numbers)                # Square of std deviation

# Step 4: Custom function to calculate mode
def calculate_mode(arr):
    count = Counter(arr)
    mode_data = count.most_common(1)
    return mode_data[0][0]

mode = calculate_mode(numbers)

# Step 5: Show results
print("\n📊 Statistics Result:")
print(f"Mean: {mean}")
print(f"Median: {median}")
print(f"Mode: {mode}")
print(f"Standard Deviation: {std_dev}")
print(f"Variance: {variance}")
