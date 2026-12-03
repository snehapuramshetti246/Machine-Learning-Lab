import numpy as np
from scipy import stats

students = np.array([[85, 90, 80],[75, 80, 85],[90, 95, 92],[60, 70, 65],[85, 85, 90]])

print("Standard Deviation:", np.std(students, axis=0))
print("Variance:", np.var(students, axis=0))
print("Minimum Marks:", np.min(students, axis=0))
print("Maximum Marks:", np.max(students, axis=0))
print("Total Marks:", np.sum(students, axis=1))