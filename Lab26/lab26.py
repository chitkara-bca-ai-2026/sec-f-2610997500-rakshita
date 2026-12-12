import numpy as np

print("IMAGE DATA PROCESSING TOOL")

# 1. Creating 4x4 Pixel Grid
pixels = np.arange(10, 170, 10)
image = pixels.reshape(4, 4)

print("\n--- Original 4x4 Pixel Grid ---")
print(image)

print("Shape:", image.shape)
print("Dimensions:", image.ndim)

# 2. Pixel Indexing
print("\n--- Pixel Indexing ---")
print("Top-left pixel [0, 0]:", image[0, 0])
print("Bottom-right pixel [-1, -1]:", image[-1, -1])

row = int(input("Enter row index (0-3) to inspect: "))
col = int(input("Enter column index (0-3) to inspect: "))

if row >= 0 and row < 4 and col >= 0 and col < 4:
    print("Pixel at", (row, col), ":", image[row, col])
else:
    print("Invalid index!")

# 3. Slicing and Cropping
print("\n--- Slicing and Cropping ---")

col_index = int(input("Enter column index (0-3) to extract full column: "))

if col_index >= 0 and col_index < 4:
    print("Column pixels:", image[:, col_index])
else:
    print("Invalid column index!")

# Extracting top-left 2x2 region
crop = image[0:2, 0:2].copy()

print("\nCropped Top-Left 2x2 Region:")
print(crop)

brightness = int(input("Enter brightness value to add to cropped patch: "))

bright_crop = crop + brightness

print("Brightened Crop:")
print(bright_crop)

print("Original Image Top-Left [0, 0] Still Unchanged:",
      image[0, 0])

# 4. Reshaping and Orientation
print("\n--- Reshaping and Orientation ---")

reshaped = image.reshape(2, 8)
print("Reshaped (2x8):")
print(reshaped)

print("Transposed:")
print(image.T)

flat = image.flatten()

print("Flattened Back to 1D:", flat)
print("Flattened Shape:", flat.shape)