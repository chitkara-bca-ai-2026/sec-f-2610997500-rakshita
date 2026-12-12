import numpy as np

print("SCIENTIFIC DATA PROCESSING TOOL")

# Taking number of readings
n = int(input("How many readings do you want to enter? "))

readings = []

# Taking readings from user
for i in range(n):
    value = float(input("Enter reading " + str(i + 1) + ": "))
    readings.append(value)

# Converting list into NumPy array
readings = np.array(readings)

# Displaying array details
print("\n--- Array Details ---")
print("Original Readings:", readings)
print("Dimensions (ndim):", readings.ndim)
print("Shape:", readings.shape)
print("Total Items (size):", readings.size)
print("Data Type (dtype):", readings.dtype)

# Creating baseline array of zeros
baseline = np.zeros(n)
print("Baseline (Zeros):", baseline)

# Taking adjustment values
offset = float(input("\nEnter adjustment value to add: "))
factor = float(input("Enter multiplier value to scale: "))

# Vectorized adjustments
print("\n--- Adjusted Arrays ---")
print("After adding", offset, ":", readings + offset)
print("After multiplying by", factor, ":", readings * factor)