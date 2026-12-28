import numpy as np

# House data: Bedrooms, Square Feet, Sale Price
house_data = np.array([
    [3, 1200, 150000],
    [5, 1800, 250000],
    [4, 1500, 200000],
    [6, 2200, 350000],
    [5, 2000, 300000]
])

# Select houses with more than 4 bedrooms
filtered_houses = house_data[house_data[:, 0] > 4]

# Calculate average sale price
average_price = np.mean(filtered_houses[:, 2])

print("Houses with more than 4 bedrooms:")
print(filtered_houses)

print("Average Sale Price:", average_price)
