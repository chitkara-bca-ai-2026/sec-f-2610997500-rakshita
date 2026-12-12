import numpy as np

print("DATA ANALYSIS & VARIATION TOOL")

# Taking number of values
n = int(input("How many values do you want to analyze? "))

data = []

# Taking values from user
for i in range(n):
    value = float(input("Enter value " + str(i + 1) + ": "))
    data.append(value)

# Converting list into NumPy array
data = np.array(data)

# Dataset Summary
print("\n--- Dataset Summary ---")
print("Values Entered:", data)
print("Total Count:", data.size)
print("Sum:", np.sum(data))
print("Mean (Average):", round(np.mean(data), 2))
print("Minimum:", np.min(data))
print("Maximum:", np.max(data))

# Spread and Variation Measures
variance = np.var(data)
std = np.std(data)

print("\n--- Spread & Variation Measures ---")
print("Variance (var):", round(variance, 2))
print("Std Deviation (std):", round(std, 2))

# Spread Insight
if std < 10:
    print("Spread Insight: Low variation (values stay close to the mean).")
else:
    print("Spread Insight: High variation (values are widely spread out).")

# Values Above Mean
above_mean = data[data > np.mean(data)]

print("\n--- Values Above Mean ---")
print("Above-Mean Values:", above_mean)
print("Count Above Mean:", above_mean.size)