1. Create a NumPy Array from a List, Print Shape and Data Type

import numpy as np

# Python list
my_list = [1, 2, 3, 4, 5]

# Convert to NumPy array
arr = np.array(my_list)

print("Array:", arr)
print("Shape:", arr.shape)
print("Data type:", arr.dtype)

2. Create a 2D Array of Size 4x4 with Random Numbers

import numpy as np

# Create 4x4 array with random floats in [0, 1)
random_array = np.random.rand(4, 4)

print("4x4 Random Array:\n", random_array)

3. Generate a NumPy array of 10 evenly spaced values between 1 and 100.

import numpy as np

# Generate 10 evenly spaced values from 1 to 100
evenly_spaced = np.linspace(1, 100, 10)

print("10 Evenly Spaced Values Between 1 and 100:\n", evenly_spaced)

4. Perform addition, subtraction, and multiplication on two NumPy arrays.

import numpy as np

# Define two NumPy arrays
a = np.array([10, 20, 30])
b = np.array([1, 2, 3])

# Element-wise operations
addition = a + b
subtraction = a - b
multiplication = a * b  # Element-wise multiplication

print("Array a:", a)
print("Array b:", b)

print("\nAddition:", addition)
print("Subtraction:", subtraction)
print("Multiplication:", multiplication)

5. Reshape a 1D NumPy array of 12 elements into a 3x4 matrix.

import numpy as np

# Create a 1D array with 12 elements
arr_1d = np.arange(1, 13)  # Values from 1 to 12

# Reshape to 3x4 matrix
arr_2d = arr_1d.reshape(3, 4)

print("Original 1D Array:\n", arr_1d)
print("\nReshaped 3x4 Matrix:\n", arr_2d)

6. Calculate mean, median, and standard deviation of a NumPy array.

import numpy as np

# Example array
arr = np.array([10, 20, 30, 40, 50])

# Mean
mean = np.mean(arr)

# Median
median = np.median(arr)

# Standard Deviation
std_dev = np.std(arr)

print("Array:", arr)
print("Mean:", mean)
print("Median:", median)
print("Standard Deviation:", std_dev)

7. Use slicing to extract a subarray from a larger 2D NumPy array

import numpy as np

# Create a 2D array
arr = np.array([[1, 2, 3, 4, 5],
                [6, 7, 8, 9, 10],
                [11, 12, 13, 14, 15],
                [16, 17, 18, 19, 20]])

print("Original Array:\n", arr)

# Extract subarray: rows 1 to 3 and columns 2 to 4
sub_arr = arr[1:3, 2:5]

print("\nSubarray:\n", sub_arr)

8. Save a NumPy array to a .npy file and reload it

import numpy as np

# Create array
arr = np.array([10, 20, 30, 40, 50])

# Save array to .npy file
np.save("my_array.npy", arr)

# Load array back
loaded_arr = np.load("my_array.npy")

print("Original Array:", arr)
print("Loaded Array:", loaded_arr)

9. Element-wise comparison operations in NumPy

import numpy as np

# Example arrays
a = np.array([10, 20, 30, 40, 50])
b = np.array([15, 20, 25, 40, 55])

print("Array a:", a)
print("Array b:", b)

# Element-wise comparisons
print("\na > b:", a > b)
print("a < b:", a < b)
print("a == b:", a == b)
print("a != b:", a != b)
print("a >= b:", a >= b)
print("a <= b:", a <= b)

10. Create an identity matrix using NumPy

import numpy as np

# Create a 4x4 identity matrix
identity_matrix = np.eye(4)

print("Identity Matrix (4x4):\n", identity_matrix)

11. Create a Pandas DataFrame using a dictionary of lists

import pandas as pd

# Dictionary of lists
data = {
    "Name": ["Alice", "Bob", "Charlie", "David"],
    "Age": [24, 27, 22, 32],
    "City": ["New York", "London", "Paris", "Tokyo"]
}

# Create DataFrame
df = pd.DataFrame(data)

print(df)

12. Filter rows in a DataFrame where a specific column value is greater than a threshold.

import pandas as pd

# Sample DataFrame
data = {
    "Name": ["Alice", "Bob", "Charlie", "David"],
    "Age": [24, 27, 22, 32],
    "City": ["New York", "London", "Paris", "Tokyo"]
}

df = pd.DataFrame(data)

print("Original DataFrame:\n", df)

# Filter rows where Age > 25
filtered_df = df[df["Age"] > 25]

print("\nFiltered DataFrame (Age > 25):\n", filtered_df)

13. Add a new column to a DataFrame based on an existing column’s values.

import pandas as pd

# Sample DataFrame
data = {
    "Name": ["Alice", "Bob", "Charlie", "David"],
    "Age": [24, 27, 22, 32],
    "City": ["New York", "London", "Paris", "Tokyo"]
}

df = pd.DataFrame(data)

print("Original DataFrame:\n", df)

# Add a new column "Age_Group" based on Age values
df["Age_Group"] = df["Age"].apply(lambda x: "Young" if x < 25 else "Adult")

print("\nDataFrame with new column:\n", df)

14. Group data by a categorical column and calculate the average of numeric columns

import pandas as pd

# Sample DataFrame
data = {
    "Department": ["HR", "IT", "IT", "HR", "Finance", "Finance"],
    "Employee": ["Alice", "Bob", "Charlie", "David", "Eve", "Frank"],
    "Salary": [50000, 60000, 65000, 52000, 70000, 72000],
    "Experience": [2, 5, 4, 3, 7, 6]
}

df = pd.DataFrame(data)

print("Original DataFrame:\n", df)

# Group by Department and calculate average Salary & Experience
grouped = df.groupby("Department")[["Salary", "Experience"]].mean()

print("\nAverage by Department:\n", grouped)

15. Plot a line graph using Matplotlib for a dataset column over time

import pandas as pd
import matplotlib.pyplot as plt

# Create a simple dataset
data = {
    "Date": pd.date_range(start="2023-01-01", periods=6, freq="M"),
    "Sales": [200, 220, 250, 270, 300, 320]
}

df = pd.DataFrame(data)

print("Dataset:\n", df)

# Plot line graph
plt.plot(df["Date"], df["Sales"], marker="o", linestyle="-")
plt.xlabel("Date")
plt.ylabel("Sales")
plt.title("Sales Over Time")
plt.grid(True)
plt.show()

16. Create a bar chart showing frequency of categories in a dataset column

import pandas as pd
import matplotlib.pyplot as plt

# Sample dataset
data = {
    "Department": ["HR", "IT", "IT", "Finance", "HR", "IT", "Finance", "HR"]
}
df = pd.DataFrame(data)

# Count frequency of each category
freq = df["Department"].value_counts()

print("Category Frequency:\n", freq)

# Bar chart
plt.bar(freq.index, freq.values, color="skyblue", edgecolor="black")
plt.xlabel("Department")
plt.ylabel("Frequency")
plt.title("Frequency of Departments")
plt.show()

17. Generate a histogram of a numerical column from a dataset using Matplotlib

import pandas as pd
import matplotlib.pyplot as plt

# Sample dataset
data = {
    "Salary": [40000, 45000, 50000, 52000, 60000, 62000, 70000, 72000, 75000, 80000]
}
df = pd.DataFrame(data)

# Histogram of Salary column
plt.hist(df["Salary"], bins=5, color="orange", edgecolor="black")
plt.xlabel("Salary Range")
plt.ylabel("Frequency")
plt.title("Salary Distribution")
plt.show()

18. Plot a scatter plot of two numerical variables using Matplotlib

import matplotlib.pyplot as plt

# Sample data
x = [5, 7, 8, 7, 6, 9, 5, 6, 7, 8]
y = [99, 86, 87, 88, 100, 86, 103, 87, 94, 78]

# Scatter plot
plt.scatter(x, y, color="blue", marker="o")
plt.title("Scatter Plot Example")
plt.xlabel("Variable X")
plt.ylabel("Variable Y")
plt.show()

19. Customize your plot: add title, axis labels, and legend

# Another scatter with two groups
x1 = [5, 6, 7, 8, 7]
y1 = [99, 86, 87, 88, 100]

x2 = [5, 7, 8, 7, 6]
y2 = [103, 87, 94, 78, 85]

plt.scatter(x1, y1, color="red", label="Group 1")
plt.scatter(x2, y2, color="green", label="Group 2")

plt.title("Customized Scatter Plot")
plt.xlabel("Variable X")
plt.ylabel("Variable Y")
plt.legend()
plt.grid(True)
plt.show()

20. Save a Matplotlib plot to a file and display inline in Jupyter Notebook

import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [10, 20, 25, 30, 40]

plt.plot(x, y, marker="o", label="Line")
plt.title("Line Plot Example")
plt.xlabel("X Axis")
plt.ylabel("Y Axis")
plt.legend()

# Save to file (PNG format)
plt.savefig("line_plot.png", dpi=300)

# Show inline (works in Jupyter Notebook)
plt.show()


