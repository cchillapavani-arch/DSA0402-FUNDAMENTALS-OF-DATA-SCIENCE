import numpy as np

# Sales data for four quarters
sales_data = np.array([10000, 12000, 15000, 18000])

# Calculate total annual sales
total_sales = np.sum(sales_data)

# First and fourth quarter sales
first_quarter = sales_data[0]
fourth_quarter = sales_data[3]

# Calculate percentage increase
percentage_increase = (
    (fourth_quarter - first_quarter)
    / first_quarter
) * 100

# Display results
print("Quarterly Sales:", sales_data)
print("Total Annual Sales:", total_sales)
print("Percentage Increase:", percentage_increase, "%")
