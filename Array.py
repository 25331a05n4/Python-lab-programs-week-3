import numpy as np
a = np.array([[1, 2, 3],
              [4, 5, 6]])
print("Original Array:")
print(a)
print("Element at (0,1):", a[0, 1])
print("First Row:", a[0])
print("Second Column:", a[:, 1])
print("Addition:")
print(a + 5)
print("Multiplication:")
print(a * 2)
print("Transpose:")
print(a.T)
