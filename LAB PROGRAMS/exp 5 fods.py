import numpy as np

# Fuel efficiency of different car models
fuel_efficiency = np.array([25, 30, 35, 40, 45])

# Calculate average fuel efficiency
average = np.mean(fuel_efficiency)

# Select two car models
model1 = 30
model2 = 40

# Calculate percentage improvement
improvement = ((model2 - model1) / model1) * 100

# Display results
print("Fuel Efficiency:", fuel_efficiency)
print("Average Fuel Efficiency:", average, "MPG")
print("Model 1 Efficiency:", model1, "MPG")
print("Model 2 Efficiency:", model2, "MPG")
print("Percentage Improvement:", improvement, "%")
