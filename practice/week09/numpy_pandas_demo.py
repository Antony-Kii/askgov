
import numpy as np
import pandas as pd

# NumPy: Analyze ticket resolution times in hours
resolution_times = np.array([2, 4, 6, 8, 10])

print("=== NumPy Analysis ===")
print("Average:", np.mean(resolution_times))
print("Minimum:", np.min(resolution_times))
print("Maximum:", np.max(resolution_times))

# pandas: Analyze synthetic service ticket data
data = {
    "department": ["IT", "HR", "IT", "HR", "IT"],
    "resolution_hours": [2, 4, 6, 8, 10],
}

df = pd.DataFrame(data)

print("\n=== pandas DataFrame ===")
print(df)

print("\n=== Average Resolution by Department ===")
print(df.groupby("department")["resolution_hours"].mean())
